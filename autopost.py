#!/usr/bin/env python3
"""
autopost: upload one vertical video to YouTube Shorts, TikTok and Instagram Reels.

Usage:
  python autopost.py auth youtube            # one-time sign-in per platform
  python autopost.py auth tiktok
  python autopost.py auth instagram
  python autopost.py post video.mp4 --title "..." --caption "..." [--only youtube,tiktok]
  python autopost.py status                  # show which platforms are connected

App keys come from config.json; sign-in tokens are saved to tokens.json.
Keep both files private: never commit them or paste them in chat.
"""
import argparse, base64, hashlib, json, math, os, secrets, sys, time, urllib.parse
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
CONFIG = HERE / "config.json"
TOKENS = HERE / "tokens.json"
IG_API = "https://graph.instagram.com/v21.0"
TT_API = "https://open.tiktokapis.com/v2"


# ---------- storage ----------
def load(path):
    return json.loads(path.read_text()) if path.exists() else {}


def save_tokens(tokens):
    TOKENS.write_text(json.dumps(tokens, indent=2))
    os.chmod(TOKENS, 0o600)


def cfg(platform):
    c = load(CONFIG).get(platform)
    if not c:
        sys.exit(f"config.json has no '{platform}' section. See SETUP.md.")
    return c


# ---------- YouTube ----------
YT_SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def youtube_auth():
    from google_auth_oauthlib.flow import InstalledAppFlow
    c = cfg("youtube")
    flow = InstalledAppFlow.from_client_config(
        {"installed": {"client_id": c["client_id"], "client_secret": c["client_secret"],
                       "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                       "token_uri": "https://oauth2.googleapis.com/token",
                       "redirect_uris": ["http://localhost"]}},
        YT_SCOPES)
    creds = flow.run_local_server(port=0, open_browser=True)
    t = load(TOKENS)
    t["youtube"] = json.loads(creds.to_json())
    save_tokens(t)
    print("YouTube connected.")


def youtube_post(video, title, caption, tags):
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload

    t = load(TOKENS)
    creds = Credentials.from_authorized_user_info(t["youtube"], YT_SCOPES)
    if not creds.valid:
        creds.refresh(Request())
        t["youtube"] = json.loads(creds.to_json())
        save_tokens(t)
    yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
    if "#shorts" not in (title + caption).lower():
        caption = (caption + "\n\n#Shorts").strip()
    body = {
        "snippet": {"title": title[:100], "description": caption[:5000],
                    "tags": tags, "categoryId": "24"},  # 24 = Entertainment
        "status": {"privacyStatus": cfg("youtube").get("privacy", "public"),
                   "selfDeclaredMadeForKids": False},
    }
    req = yt.videos().insert(part="snippet,status", body=body,
                             media_body=MediaFileUpload(str(video), chunksize=8 << 20, resumable=True))
    resp = None
    while resp is None:
        _, resp = req.next_chunk()
    return f"https://youtube.com/shorts/{resp['id']}"


# ---------- TikTok ----------
def tiktok_auth():
    c = cfg("tiktok")
    verifier = secrets.token_urlsafe(64)
    # TikTok's desktop PKCE uses a hex SHA-256 of the verifier
    challenge = hashlib.sha256(verifier.encode()).hexdigest()
    state = secrets.token_urlsafe(16)
    url = "https://www.tiktok.com/v2/auth/authorize/?" + urllib.parse.urlencode({
        "client_key": c["client_key"], "scope": "user.info.basic,video.publish",
        "response_type": "code", "redirect_uri": c["redirect_uri"], "state": state,
        "code_challenge": challenge, "code_challenge_method": "S256"})
    print("1) Open this link, sign in to TikTok and approve:\n\n" + url + "\n")
    print("2) You'll land on your redirect page. Copy the FULL address from the browser bar.")
    back = input("Paste that address here: ").strip()
    q = urllib.parse.parse_qs(urllib.parse.urlparse(back).query)
    if q.get("state", [""])[0] != state:
        sys.exit("State mismatch: start the sign-in again.")
    r = requests.post(f"{TT_API}/oauth/token/", data={
        "client_key": c["client_key"], "client_secret": c["client_secret"],
        "code": q["code"][0], "grant_type": "authorization_code",
        "redirect_uri": c["redirect_uri"], "code_verifier": verifier}, timeout=30)
    data = r.json()
    if "access_token" not in data:
        sys.exit(f"TikTok sign-in failed: {data}")
    data["obtained_at"] = int(time.time())
    t = load(TOKENS); t["tiktok"] = data; save_tokens(t)
    print("TikTok connected.")


def tiktok_token():
    t = load(TOKENS); tt = t["tiktok"]
    if time.time() < tt["obtained_at"] + tt["expires_in"] - 300:
        return tt["access_token"]
    c = cfg("tiktok")
    r = requests.post(f"{TT_API}/oauth/token/", data={
        "client_key": c["client_key"], "client_secret": c["client_secret"],
        "grant_type": "refresh_token", "refresh_token": tt["refresh_token"]}, timeout=30).json()
    if "access_token" not in r:
        sys.exit(f"TikTok token refresh failed (run `auth tiktok` again): {r}")
    r["obtained_at"] = int(time.time())
    t["tiktok"] = r; save_tokens(t)
    return r["access_token"]


def tiktok_post(video, title, caption, tags):
    tok = tiktok_token()
    h = {"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8"}
    info = requests.post(f"{TT_API}/post/publish/creator_info/query/", headers=h, timeout=30).json()
    allowed = info.get("data", {}).get("privacy_level_options", [])
    want = cfg("tiktok").get("privacy", "PUBLIC_TO_EVERYONE")
    privacy = want if want in allowed else "SELF_ONLY"  # unaudited apps only get SELF_ONLY

    size = video.stat().st_size
    # TikTok chunk rules: 5-64 MB per chunk; a file under 64 MB goes up as one chunk
    chunk = size if size <= 64 << 20 else 10 << 20
    count = max(1, size // chunk)
    text = caption if caption else title
    init = requests.post(f"{TT_API}/post/publish/video/init/", headers=h, timeout=30, json={
        "post_info": {"title": text[:2200], "privacy_level": privacy,
                      "disable_comment": False, "disable_duet": False, "disable_stitch": False},
        "source_info": {"source": "FILE_UPLOAD", "video_size": size,
                        "chunk_size": chunk, "total_chunk_count": count}}).json()
    if init.get("error", {}).get("code") != "ok":
        raise RuntimeError(f"TikTok init failed: {init}")
    upload_url, pid = init["data"]["upload_url"], init["data"]["publish_id"]
    with open(video, "rb") as f:
        for i in range(count):
            start = i * chunk
            end = size - 1 if i == count - 1 else start + chunk - 1  # last chunk takes the remainder
            f.seek(start); part = f.read(end - start + 1)
            r = requests.put(upload_url, data=part, timeout=300, headers={
                "Content-Type": "video/mp4", "Content-Length": str(len(part)),
                "Content-Range": f"bytes {start}-{end}/{size}"})
            r.raise_for_status()
    for _ in range(60):
        s = requests.post(f"{TT_API}/post/publish/status/fetch/", headers=h, timeout=30,
                          json={"publish_id": pid}).json().get("data", {})
        if s.get("status") == "PUBLISH_COMPLETE":
            note = "" if privacy == "PUBLIC_TO_EVERYONE" else f" (posted as {privacy}: app not audited yet)"
            return f"published{note}"
        if s.get("status") == "FAILED":
            raise RuntimeError(f"TikTok publish failed: {s}")
        time.sleep(5)
    return f"still processing (publish_id {pid})"


# ---------- Instagram (Instagram API with Instagram Login) ----------
def instagram_auth():
    print("In the Meta app dashboard: Instagram > API setup with Instagram login >")
    print("'Generate access tokens' > add your account > Generate token.")
    tok = input("Paste the token here (it is saved to tokens.json only): ").strip()
    me = requests.get(f"{IG_API}/me", params={"fields": "user_id,username", "access_token": tok}, timeout=30).json()
    if "user_id" not in me:
        sys.exit(f"That token didn't work: {me}")
    t = load(TOKENS)
    t["instagram"] = {"access_token": tok, "user_id": me["user_id"], "username": me.get("username"),
                      "refreshed_at": int(time.time())}
    save_tokens(t)
    print(f"Instagram connected as @{me.get('username')}.")


def instagram_token():
    t = load(TOKENS); ig = t["instagram"]
    # long-lived tokens last 60 days; refresh every ~7 days
    if time.time() > ig["refreshed_at"] + 7 * 86400:
        r = requests.get("https://graph.instagram.com/refresh_access_token", timeout=30, params={
            "grant_type": "ig_refresh_token", "access_token": ig["access_token"]}).json()
        if "access_token" in r:
            ig["access_token"], ig["refreshed_at"] = r["access_token"], int(time.time())
            save_tokens(t)
    return ig["access_token"], ig["user_id"]


def instagram_post(video, title, caption, tags):
    tok, uid = instagram_token()
    text = caption if caption else title
    c = requests.post(f"{IG_API}/{uid}/media", timeout=60, data={
        "media_type": "REELS", "upload_type": "resumable", "caption": text[:2200],
        "share_to_feed": "true", "access_token": tok}).json()
    if "id" not in c:
        raise RuntimeError(f"Instagram container failed: {c}")
    cid = c["id"]
    up = c.get("uri") or f"https://rupload.facebook.com/ig-api-upload/v21.0/{cid}"
    size = video.stat().st_size
    with open(video, "rb") as f:
        r = requests.post(up, data=f, timeout=600, headers={
            "Authorization": f"OAuth {tok}", "offset": "0", "file_size": str(size)})
    if not r.ok:
        raise RuntimeError(f"Instagram upload failed: {r.status_code} {r.text}")
    for _ in range(60):
        st = requests.get(f"{IG_API}/{cid}", timeout=30,
                          params={"fields": "status_code,status", "access_token": tok}).json()
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") == "ERROR":
            raise RuntimeError(f"Instagram processing failed: {st}")
        time.sleep(5)
    else:
        raise RuntimeError("Instagram is still processing after 5 minutes; try publishing later.")
    p = requests.post(f"{IG_API}/{uid}/media_publish", timeout=60,
                      data={"creation_id": cid, "access_token": tok}).json()
    if "id" not in p:
        raise RuntimeError(f"Instagram publish failed: {p}")
    link = requests.get(f"{IG_API}/{p['id']}", timeout=30,
                        params={"fields": "permalink", "access_token": tok}).json()
    return link.get("permalink", f"media id {p['id']}")


# ---------- CLI ----------
PLATFORMS = {
    "youtube": (youtube_auth, youtube_post),
    "tiktok": (tiktok_auth, tiktok_post),
    "instagram": (instagram_auth, instagram_post),
}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("auth"); a.add_argument("platform", choices=PLATFORMS)
    p = sub.add_parser("post")
    p.add_argument("video", type=Path)
    p.add_argument("--title", required=True, help="YouTube title (also the fallback caption)")
    p.add_argument("--caption", default="", help="caption / description, hashtags included")
    p.add_argument("--tags", default="", help="comma-separated YouTube tags")
    p.add_argument("--only", default="", help="comma-separated subset, e.g. youtube,instagram")
    sub.add_parser("status")
    args = ap.parse_args()

    if args.cmd == "auth":
        PLATFORMS[args.platform][0]()
    elif args.cmd == "status":
        t = load(TOKENS)
        for name in PLATFORMS:
            print(f"{name:10} {'connected' if name in t else 'not connected'}")
    else:
        if not args.video.exists():
            sys.exit(f"No such file: {args.video}")
        targets = [x for x in args.only.split(",") if x] or [n for n in PLATFORMS if n in load(TOKENS)]
        if not targets:
            sys.exit("No platforms connected yet: run `python autopost.py auth <platform>` first.")
        tags = [x.strip() for x in args.tags.split(",") if x.strip()]
        failed = False
        for name in targets:
            try:
                print(f"{name}: uploading...", flush=True)
                print(f"{name}: {PLATFORMS[name][1](args.video, args.title, args.caption, tags)}")
            except Exception as e:  # keep going so one platform can't block the others
                failed = True
                print(f"{name}: FAILED - {e}")
        sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
