import json, sys, html
words = json.load(open(sys.argv[1])); cfg = json.load(open(sys.argv[2]))
out = sys.argv[3]; TOTAL = float(sys.argv[4])
groups = [tuple(g) for g in cfg["groups"]]; hl = set(cfg.get("highlight", []))
assert groups[-1][1] == len(words)
parts, js = [], []
for gi, (a, b) in enumerate(groups):
    spans = [f'<span id="cw{wi}" class="{"w hl" if wi in hl else "w"}">{html.escape(words[wi][0])}</span>' for wi in range(a, b)]
    parts.append(f'    <div id="cg{gi}" class="cap-group"><span class="cap-pill">{" ".join(spans)}</span></div>')
    first, last = words[a][1], words[b-1][2]
    open_t = max(0.12, first - 0.08)
    if gi + 1 < len(groups):
        nxt = max(0.12, words[groups[gi+1][0]][1] - 0.08)
        end = nxt if nxt - last < 0.6 else last + 0.35
    else:
        end = min(TOTAL - 0.05, last + 0.35)
    js.append(f'  tl.fromTo("#cg{gi}", {{opacity:0, y:18, scale:0.94}}, {{opacity:1, y:0, scale:1, duration:0.16, ease:"power3.out"}}, {open_t:.3f});')
    js.append(f'  tl.set("#cg{gi}", {{visibility:"visible"}}, {open_t:.3f});')
    for wi in range(a, b):
        js.append(f'  tl.fromTo("#cw{wi}", {{opacity:0.45}}, {{opacity:1, duration:0.08, ease:"none"}}, {max(open_t, words[wi][1]):.3f});')
    js.append(f'  tl.to("#cg{gi}", {{opacity:0, duration:0.1, ease:"power2.in"}}, {end-0.1:.3f});')
    js.append(f'  tl.set("#cg{gi}", {{opacity:0, visibility:"hidden"}}, {end:.3f});')
NL = chr(10)
doc = f'''<template>
  <style>
    #root {{ position:absolute; inset:0; pointer-events:none; }}
    .cap-group {{ position:absolute; left:150px; width:780px; bottom:684px; text-align:center; visibility:hidden; opacity:0; overflow:visible; }}
    .cap-pill {{ display:inline-block; padding:14px 28px 16px; border-radius:24px; background:rgba(7,18,38,0.86); box-shadow:0 10px 30px rgba(0,0,0,0.25); font-family:Inter, sans-serif; font-weight:900; font-size:48px; line-height:1.16; letter-spacing:-0.01em; color:#ffffff; }}
    .w {{ display:inline-block; }}
    .w.hl {{ color:#FFD23F; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
{NL.join(parts)}
  </div>
  <script>
  const tl = gsap.timeline({{ paused: true }});
{NL.join(js)}
  window.__timelines["captions"] = tl;
  </script>
</template>
'''
open(out, "w").write(doc)
print("groups:", len(groups), "words:", len(words))
