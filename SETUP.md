# Auto-posting setup (YouTube · TikTok · Instagram)

You do these steps once, in your own browser, signed in to your own accounts.
**Never paste passwords, client secrets or tokens into the chat.** They go into
`config.json` / `tokens.json` only.

Expected time: Instagram ≈ 20 min · YouTube ≈ 20 min · TikTok: 20 min plus waiting for TikTok's review.

---

## 1. Instagram (start here: fastest, and posts go public right away)

Requirement: your Instagram account must be a **Professional** account (Creator or Business).
In the Instagram app: Settings → Account type and tools → Switch to professional account.

1. Go to **developers.facebook.com** → My Apps → **Create app**.
2. Use case: **"Manage messaging & content on Instagram"**. App type: Business.
3. In the app: **Instagram → API setup with Instagram login**.
4. Under **"Generate access tokens"**, click **Add account**, sign in to your Instagram, approve.
5. Click **Generate token** next to your account and copy it.
6. Run: `python autopost.py auth instagram` and paste the token when asked.

Leaving the app in **Development mode** is fine. It can post to *your own* account
(you're the app's admin) without Meta's App Review.

## 2. YouTube Shorts

1. Go to **console.cloud.google.com** → create a project (e.g. "autopost").
2. **APIs & Services → Library** → enable **YouTube Data API v3**.
3. **OAuth consent screen** (Google Auth Platform): User type **External**, fill in app name + your email.
   - Under **Audience**, click **Publish app** (to "In production"). This avoids sign-ins expiring every 7 days.
     You'll see an "unverified app" warning when you sign in; click Advanced → Continue. That's expected.
4. **Credentials → Create credentials → OAuth client ID** → type **Desktop app**.
5. Copy the **Client ID** and **Client secret** into `config.json` (copy `config.example.json` to start).
6. Run `python autopost.py auth youtube` on a computer with a browser and approve.

⚠️ **Known limit:** until Google audits the app, YouTube marks API uploads **private**.
You can switch each one to Public in YouTube Studio (one tap), or apply for the audit:
search "YouTube API Services audit and quota extension form". Free, usually takes a few weeks.

## 3. TikTok

1. Go to **developers.tiktok.com** → sign in → **Manage apps → Connect an app**.
2. Fill in the app details. TikTok requires **Terms of Service** and **Privacy Policy** URLs,
   plus a **Redirect URI** (an https page you control). Claude can create simple pages for these.
3. Add products: **Login Kit** and **Content Posting API** → turn on **Direct Post**.
4. Scopes: `user.info.basic`, `video.publish`.
5. Copy the **Client key** and **Client secret** and the redirect URI into `config.json`.
6. Run `python autopost.py auth tiktok`, open the link, approve, and paste back the address you land on.
7. Submit the app for review.

⚠️ **Known limit:** until TikTok approves the app, posts go up as **private (only you)**.
You can switch them to public in the TikTok app. Approval usually takes a few days to a couple of weeks.

---

## Posting

```
python autopost.py status
python autopost.py post reel.mp4 --title "Mechanic reacts to..." --caption "Wait for it 😳 #cars #mechanic" --tags cars,mechanic
python autopost.py post reel.mp4 --title "..." --only instagram,youtube
```

Video specs that work on all three: MP4 (H.264 + AAC), 1080×1920 (9:16), 3–90 seconds, under 1 GB.

## If it's taking too long

If the TikTok or YouTube reviews drag on, switch to option 1 (Ayrshare / Blotato / Upload-Post).
They already have approved apps, so posts go public right away.
