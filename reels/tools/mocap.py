"""Turn a CMU motion recording (.bvh) into flat 2D poses for the cartoon narrator.
Usage: python tools/mocap.py <file.bvh> <name> <view: 0 front, 90 side facing right> [start_s end_s] [--loop]
The CMU recordings (mocap.cs.cmu.edu) are free for research and commercial use. Writes tools/moves/<name>.json"""
import json, sys
from pathlib import Path
import numpy as np
def load(path):
    names, par, off, chan, stack = [], [], [], [], []; lines = Path(path).read_text().splitlines(); i = 0; end = False
    while "MOTION" not in lines[i]:
        w = lines[i].split(); i += 1
        if not w: continue
        if w[0] in ("ROOT", "JOINT"): names.append(w[1]); par.append(stack[-1] if stack else -1); chan.append([]); cur = len(names) - 1
        elif w[0] == "End": cur = None
        elif w[0] == "{": stack.append(cur)
        elif w[0] == "}": stack.pop()
        elif w[0] == "OFFSET" and stack[-1] is not None: off.append([float(x) for x in w[1:4]])
        elif w[0] == "CHANNELS": chan[stack[-1]] = w[2:]
    dt = float(lines[i + 2].split()[-1]); M = np.array([[float(x) for x in l.split()] for l in lines[i + 3:] if l.strip()])
    return names, par, np.array(off), chan, dt, M
def rot(ax, d):
    c, s = np.cos(np.radians(d)), np.sin(np.radians(d)); R = np.tile(np.eye(3), (len(d), 1, 1)); a, b = {"X": (1, 2), "Y": (2, 0), "Z": (0, 1)}[ax]
    R[:, a, a] = c; R[:, b, b] = c; R[:, a, b] = -s; R[:, b, a] = s; return R
def solve(names, par, off, chan, M):
    n = len(M); pos, glo, k = {}, {}, 0
    for j, name in enumerate(names):
        R = np.tile(np.eye(3), (n, 1, 1)); p = np.tile(off[j], (n, 1))
        for c in chan[j]:
            v = M[:, k]; k += 1
            if c.endswith("position"): p[:, "XYZ".index(c[0])] = v
            else: R = R @ rot(c[0], v)
        if par[j] < 0: pos[j], glo[j] = p, R
        else: g = glo[par[j]]; pos[j] = pos[par[j]] + np.einsum("nij,nj->ni", g, p); glo[j] = g @ R
    return {names[j]: pos[j] for j in pos}
J = dict(hip="Hips", neck="Neck", head="Head", sl="LeftArm", el="LeftForeArm", hl="LeftHand", sr="RightArm", er="RightForeArm", hr="RightHand",
         tl="LeftUpLeg", kl="LeftLeg", fl="LeftFoot", tr="RightUpLeg", kr="RightLeg", fr="RightFoot")
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--loop"]; view = np.radians(float(a[2])); names, par, off, chan, dt, M = load(a[0]); step = max(1, round(1 / 30 / dt))
    M = M[1::step]; M = M[int(float(a[3]) * 30):int(float(a[4]) * 30)] if len(a) > 3 else M; P = solve(names, par, off, chan, M); Q = {k: P[v] for k, v in J.items()}
    left = (Q["tl"] - Q["tr"])[:8].mean(0); left[1] = 0; left /= np.linalg.norm(left); fwd = np.cross(left, [0, 1, 0]); axis = np.cos(view) * left + np.sin(view) * fwd
    leg = np.linalg.norm(Q["tl"] - Q["kl"], axis=1).mean() + np.linalg.norm(Q["kl"] - Q["fl"], axis=1).mean(); floor = min(np.percentile(Q["fl"][:, 1], 3), np.percentile(Q["fr"][:, 1], 3))
    x0 = Q["hip"][0] @ axis; F = np.stack([np.stack([(Q[k] @ axis - x0) / leg, (floor - Q[k][:, 1]) / leg], 1) for k in J], 1)   # unit = one leg, y down, floor at 0
    if "--loop" in sys.argv:
        G = F - F[:, :1] * [1, 0]; best = min(((np.abs(G[i] - G[j]).mean() + np.abs((G[i + 1] - G[i]) - (G[j + 1] - G[j])).mean(), i, j) for i in range(len(G) - 1) for j in range(i + 14, min(i + 45, len(G) - 1))))
        _, i, j = best; n = j - i; d = (G[i] - G[j]); F = np.stack([G[i + q] + d * (q / n) for q in range(n)]); print("loop", i, j, round(best[0], 3))
    sp = np.linalg.norm(np.diff(F[:, list(J).index("fr")], axis=0), axis=1); o = dict(name=a[1], joints=list(J), loop="--loop" in sys.argv, peak=int(sp.argmax()), frames=np.round(F, 3).tolist())
    out = Path(__file__).parent / "moves" / f"{a[1]}.json"; out.write_text(json.dumps(o, separators=(",", ":"))); print(a[1], len(F), "frames, fastest foot at", o["peak"], "x range", F[:, 0, 0].min().round(2), F[:, 0, 0].max().round(2), "hip y", F[:, 0, 1].min().round(2), F[:, 0, 1].max().round(2), out.stat().st_size)
