#!/usr/bin/env python3
"""Builds docs/go-live-leaflet.html (the go-live guide). Print it to PDF in a browser, A4, with backgrounds on.
Usage: python3 scripts/make_leaflet.py docs/go-live-leaflet.html"""
import sys
OUT = sys.argv[1]
P = {"connect": ("#dd5c90", "#f8c3d8"), "learn": ("#8f6fd0", "#ddcdf6"), "support": ("#c9780a", "#ffd99e")}
seq = [0]
def flower(kind, size, petals=7, rot=10, stem=True, heart="#ffe39a"):
    c1, c2 = P[kind]; seq[0] += 1; i = f"g{seq[0]}"
    outer = "".join(f'<path d="M0 -7 C 10 -13 10 -26 0 -30 C -10 -26 -10 -13 0 -7Z" transform="rotate({rot + k*360/petals:.1f})"/>' for k in range(petals))
    inner = "".join(f'<path d="M0 -6 C 6 -10 6 -18 0 -21 C -6 -18 -6 -10 0 -6Z" transform="rotate({rot + 180/petals + k*360/petals:.1f})"/>' for k in range(petals))
    st = ('<path d="M0 12 C 4 32 -4 46 1 64" stroke="#4f8a35" stroke-width="3.4" fill="none" stroke-linecap="round"/>'
          '<path d="M1 42 C 11 31 21 33 26 25 C 15 22 5 29 1 42Z" fill="#82b552"/><path d="M0 53 C -10 45 -18 46 -23 38 C -13 35 -4 41 0 53Z" fill="#5e9a3d"/>') if stem else ""
    vb, h = ("-32 -32 64 98", size*98/64) if stem else ("-32 -32 64 64", size)
    return (f'<svg class="fl" viewBox="{vb}" width="{size}" height="{h:.0f}" aria-hidden="true"><defs><radialGradient id="{i}" gradientUnits="userSpaceOnUse" r="30">'
            f'<stop offset=".3" stop-color="{c2}"/><stop offset="1" stop-color="{c1}"/></radialGradient></defs>{st}'
            f'<g fill="url(#{i})" stroke="rgba(255,255,255,.8)" stroke-width=".9">{outer}</g><g fill="{c2}" stroke="rgba(255,255,255,.6)" stroke-width=".6">{inner}</g>'
            f'<circle r="14.6" fill="none" stroke="{c1}" stroke-width="2.2"/><circle r="13" fill="{heart}"/></svg>')
def icon(name):
    paths = {
      "pencil": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M14 6l4 4"/>',
      "upload": '<path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v4h16v-4"/>',
      "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
      "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
      "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
      "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
      "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
      "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
      "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
      "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 17l-6-6-9 9"/>',
      "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.6-3.5 3.3-5.5 6.5-5.5s5.9 2 6.5 5.5"/><circle cx="17" cy="9" r="2.8"/><path d="M16.5 14.6c2.6.3 4.4 2.1 5 5.4"/>',
    }[name]
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{paths}</svg>'

html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Put the website live</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap">
<style>
@page {{ size: A4; margin: 0; }}
:root {{ --pink:#dd5c90; --pink-600:#c94a7e; --pink-700:#a83565; --pink-50:#fdf1f6; --pink-100:#f9dce8; --lime:#ccce37; --lime-50:#f8f9e4; --lime-100:#eef0bd; --lime-800:#5c5e12;
  --lav:#c1a4e9; --lav-50:#faf7ff; --lav-100:#efe5fc; --purple-700:#6b4aa8; --ink:#1e1b26; --ink-soft:#4a4556; --muted:#6d6879; --line:#e9e4f0; --gh-green:#1f883d; }}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; font-family: Inter, system-ui, sans-serif; color: var(--ink); -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.page {{ width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; background: #fff; }}
.page:last-child {{ page-break-after: auto; }}
.ic {{ width: 22px; height: 22px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; flex: none; }}
.bubble {{ position: absolute; border-radius: 50%; background: radial-gradient(120% 120% at 25% 20%, rgba(255,255,255,.7), rgba(255,255,255,.1) 55%), linear-gradient(140deg, rgba(193,164,233,.55), rgba(221,92,144,.28)); border: 1px solid rgba(255,255,255,.7); }}

/* hero */
.hero {{ position: relative; height: 80mm; padding: 15mm 16mm 0; background: linear-gradient(160deg, var(--lav-50), var(--pink-50) 60%, var(--lime-50)); overflow: hidden; }}
.brand {{ display: flex; align-items: center; gap: 10px; font-size: 13px; font-weight: 700; color: var(--pink-700); }}
.brand img {{ width: 44px; height: 44px; object-fit: contain; }}
.hero h1 {{ margin: 7mm 0 0; font-size: 46px; line-height: 1.02; letter-spacing: -0.035em; font-weight: 800; max-width: 120mm; }}
.hero h1 em {{ font-style: normal; color: var(--pink); }}
.pills {{ display: flex; gap: 8px; margin-top: 6mm; }}
.pill {{ display: inline-flex; align-items: center; gap: 7px; padding: 7px 13px; border-radius: 999px; background: #fff; border: 1px solid var(--line); font-size: 13px; font-weight: 600; color: var(--ink-soft); box-shadow: 0 2px 6px rgba(46,30,80,.06); }}
.pill .ic {{ width: 16px; height: 16px; color: var(--pink); }}
.garden {{ position: absolute; right: 10mm; bottom: -2mm; display: flex; align-items: flex-end; gap: 2mm; }}
.garden .fl {{ filter: drop-shadow(0 8px 10px rgba(46,30,80,.18)); }}

/* steps */
.steps {{ padding: 8mm 16mm 0; display: flex; flex-direction: column; gap: 5mm; }}
.step {{ display: grid; grid-template-columns: 50mm 1fr; gap: 7mm; align-items: center; }}
.step__label {{ display: flex; flex-direction: column; gap: 6px; }}
.num {{ width: 38px; height: 38px; border-radius: 50%; display: grid; place-items: center; background: var(--pink); color: #fff; font-weight: 800; font-size: 18px; box-shadow: 0 6px 14px -6px rgba(168,53,101,.6); }}
.step h2 {{ margin: 6px 0 0; font-size: 20px; letter-spacing: -0.02em; line-height: 1.15; }}
.step p {{ margin: 0; font-size: 13px; line-height: 1.45; color: var(--muted); }}
.mock {{ border: 1px solid var(--line); border-radius: 14px; background: #fff; box-shadow: 0 10px 24px -12px rgba(46,30,80,.28); overflow: hidden; font-size: 12px; }}
.mock__bar {{ display: flex; align-items: center; gap: 6px; padding: 7px 10px; background: #f6f8fa; border-bottom: 1px solid #e5e7eb; color: #57606a; font-size: 11px; }}
.dots i {{ display: inline-block; width: 8px; height: 8px; border-radius: 50%; background: #e5e7eb; margin-right: 3px; }}
.mock__url {{ flex: 1; margin-left: 6px; padding: 3px 10px; border-radius: 999px; background: #fff; border: 1px solid #e5e7eb; font-size: 11px; color: #24292f; }}
.mock__body {{ padding: 11px 13px; }}
.gh-tabs {{ display: flex; gap: 14px; padding: 0 13px; border-bottom: 1px solid #e5e7eb; color: #57606a; font-size: 11.5px; }}
.gh-tabs span {{ padding: 8px 0; }}
.gh-tabs .on {{ color: #1f2328; font-weight: 600; border-bottom: 2px solid #fd8c73; }}
.gh-row {{ display: flex; align-items: center; justify-content: space-between; gap: 10px; }}
.gh-title {{ font-weight: 600; font-size: 13px; color: #1f2328; }}
.gh-sub {{ color: #57606a; font-size: 11px; margin-top: 2px; }}
.gh-btn {{ display: inline-flex; align-items: center; gap: 6px; padding: 6px 11px; border-radius: 6px; font-weight: 600; font-size: 11.5px; border: 1px solid rgba(31,35,40,.15); background: #f6f8fa; color: #24292f; white-space: nowrap; }}
.gh-btn--green {{ background: var(--gh-green); color: #fff; border-color: rgba(31,35,40,.15); }}
.hl {{ position: relative; }}
.hl::after {{ content: ""; position: absolute; inset: -5px; border-radius: 10px; border: 2.5px solid var(--pink); box-shadow: 0 0 0 5px rgba(221,92,144,.18); }}
.tap {{ position: absolute; right: -7px; bottom: -9px; width: 20px; height: 20px; border-radius: 50%; background: var(--pink); color: #fff; font-size: 11px; font-weight: 800; display: grid; place-items: center; z-index: 2; box-shadow: 0 3px 8px rgba(168,53,101,.45); }}
.gh-side {{ display: grid; grid-template-columns: 30mm 1fr; }}
.gh-nav {{ border-right: 1px solid #e5e7eb; padding: 8px 0; color: #57606a; font-size: 11px; }}
.gh-nav div {{ padding: 4px 10px; }}
.gh-nav .on {{ color: #1f2328; font-weight: 600; background: #f6f8fa; box-shadow: inset 3px 0 0 #fd8c73; }}
.gh-main {{ padding: 10px 12px; display: flex; flex-direction: column; gap: 7px; }}
.gh-h {{ font-weight: 600; font-size: 13px; color: #1f2328; }}
.gh-lab {{ font-size: 10.5px; font-weight: 600; color: #1f2328; }}
.gh-sel {{ display: inline-flex; align-items: center; justify-content: space-between; gap: 10px; padding: 5px 9px; border-radius: 6px; border: 1px solid #d0d7de; background: #f6f8fa; font-size: 11px; font-weight: 600; color: #24292f; min-width: 30mm; }}
.gh-sel::after {{ content: "▾"; color: #57606a; }}
.gh-inline {{ display: flex; gap: 7px; align-items: center; flex-wrap: wrap; }}
.site-mini {{ display: grid; grid-template-columns: 1fr 1.25fr; gap: 9px; align-items: center; }}
.site-mini__map {{ position: relative; height: 22mm; border-radius: 10px; background: #f1f6e4; border: 1px solid var(--lime-100); overflow: hidden; }}
.site-mini__map > span {{ position: absolute; }}
.site-mini h3 {{ margin: 0; font-size: 14px; letter-spacing: -0.02em; }}
.site-mini p {{ margin: 4px 0 0; color: var(--muted); font-size: 11px; }}
.live {{ display: inline-flex; align-items: center; gap: 6px; margin-top: 8px; padding: 4px 10px; border-radius: 999px; background: #dafbe1; color: #116329; font-weight: 700; font-size: 11px; }}
.live i {{ width: 7px; height: 7px; border-radius: 50%; background: #1a7f37; }}

.qr-strip {{ position: absolute; left: 16mm; right: 16mm; bottom: 10mm; display: grid; grid-template-columns: 30mm 1fr auto; gap: 7mm; align-items: center; padding: 5mm 7mm; border-radius: 20px; background: var(--ink); color: #fff; }}
.qr-strip img {{ width: 30mm; height: 30mm; border-radius: 10px; background: #fff; padding: 2mm; }}
.qr-strip b {{ display: block; font-size: 19px; letter-spacing: -0.02em; }}
.qr-strip span {{ display: block; margin-top: 5px; font-size: 13px; color: rgba(255,255,255,.75); }}
.qr-strip code {{ display: inline-block; margin-top: 8px; padding: 5px 10px; border-radius: 8px; background: rgba(255,255,255,.12); font: 600 12px Inter, sans-serif; color: #fff; }}

/* page 2 */
.p2 {{ padding: 15mm 16mm 0; }}
.p2 h2.big {{ margin: 0; font-size: 30px; letter-spacing: -0.03em; line-height: 1.1; }}
.p2 .lead {{ margin: 3mm 0 0; font-size: 14px; color: var(--muted); }}
.flow {{ margin-top: 7mm; display: grid; grid-template-columns: 1fr 9mm 1fr 9mm 1fr; align-items: center; }}
.flow__card {{ position: relative; padding: 6mm 4mm 5mm; border-radius: 18px; background: var(--lav-50); border: 1px solid var(--lav-100); text-align: center; }}
.flow__card:nth-child(3) {{ background: var(--pink-50); border-color: var(--pink-100); }}
.flow__card:nth-child(5) {{ background: var(--lime-50); border-color: var(--lime-100); }}
.flow__icon {{ width: 44px; height: 44px; margin: 0 auto 8px; border-radius: 14px; display: grid; place-items: center; background: #fff; color: var(--pink-700); box-shadow: 0 6px 14px -8px rgba(46,30,80,.4); }}
.flow__card b {{ display: block; font-size: 15px; }}
.flow__card span {{ display: block; margin-top: 3px; font-size: 11.5px; color: var(--muted); }}
.arrow {{ height: 2px; background: repeating-linear-gradient(90deg, var(--pink) 0 5px, transparent 5px 9px); position: relative; margin: 0 1mm; }}
.arrow::after {{ content: ""; position: absolute; right: -2px; top: -4px; border: 5px solid transparent; border-left-color: var(--pink); }}
.never {{ margin-top: 5mm; display: flex; align-items: center; gap: 10px; padding: 4mm 5mm; border-radius: 14px; background: #fff; border: 1.5px dashed var(--pink-100); font-size: 13px; font-weight: 600; }}
.never .ic {{ color: var(--pink); }}
.cols {{ margin-top: 9mm; display: grid; grid-template-columns: 1.15fr 1fr; gap: 7mm; }}
.box {{ border-radius: 20px; border: 1px solid var(--line); padding: 6mm; background: #fff; box-shadow: 0 10px 24px -16px rgba(46,30,80,.3); }}
.box h3 {{ margin: 0 0 4mm; font-size: 17px; letter-spacing: -0.02em; display: flex; align-items: center; gap: 8px; }}
.box h3 .ic {{ color: var(--pink); }}
.checks {{ list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 3.2mm; }}
.checks li {{ display: grid; grid-template-columns: 22px 30px 1fr; gap: 8px; align-items: center; font-size: 13px; line-height: 1.35; }}
.checks .tick {{ width: 20px; height: 20px; border-radius: 6px; border: 2px solid var(--line); }}
.checks .ci {{ width: 30px; height: 30px; border-radius: 10px; display: grid; place-items: center; background: var(--pink-50); color: var(--pink-700); }}
.checks .ci .ic {{ width: 17px; height: 17px; }}
.checks small {{ display: block; color: var(--muted); font-size: 11px; }}
.domain {{ display: flex; flex-direction: column; gap: 3mm; }}
.dom-row {{ display: flex; align-items: center; gap: 8px; font-size: 12px; }}
.chip {{ display: inline-flex; padding: 5px 10px; border-radius: 999px; background: var(--lav-50); border: 1px solid var(--lav-100); font-weight: 600; font-size: 11.5px; color: var(--purple-700); white-space: nowrap; }}
.chip--pink {{ background: var(--pink-50); border-color: var(--pink-100); color: var(--pink-700); }}
.down {{ width: 2px; height: 5mm; margin-left: 14mm; background: repeating-linear-gradient(180deg, var(--lav) 0 4px, transparent 4px 7px); }}
.note {{ font-size: 11px; color: var(--muted); line-height: 1.4; }}
.help {{ margin: 7mm 16mm 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 5mm; }}
.help div {{ padding: 4.5mm 5mm; border-radius: 16px; background: var(--lime-50); border: 1px solid var(--lime-100); font-size: 11.5px; color: var(--ink-soft); }}
.help b {{ display: block; margin-bottom: 3px; font-size: 12.5px; color: var(--ink); }}
.foot {{ position: absolute; left: 0; right: 0; bottom: 0; height: 62mm; padding: 0 16mm 12mm; display: flex; align-items: flex-end; justify-content: space-between; background: linear-gradient(0deg, var(--lime-50), var(--pink-50) 55%, rgba(255,255,255,0)); overflow: hidden; }}
.foot__text b {{ display: block; font-size: 18px; letter-spacing: -0.02em; }}
.foot__text span {{ display: block; margin-top: 4px; font-size: 13px; color: var(--muted); }}
.foot__garden {{ display: flex; align-items: flex-end; gap: 1mm; margin-bottom: -14mm; }}
.foot__garden .fl {{ filter: drop-shadow(0 8px 10px rgba(46,30,80,.16)); }}
.p2-garden {{ position: absolute; right: 14mm; top: 11mm; display: flex; gap: 1mm; align-items: flex-end; }}
</style></head><body>

<section class="page">
  <header class="hero">
    <span class="bubble" style="width:46mm;height:46mm;right:58mm;top:-16mm"></span>
    <span class="bubble" style="width:16mm;height:16mm;right:30mm;top:18mm"></span>
    <div class="brand"><img src="../assets/icons/logo.png" alt="">Kracht(vrouwen) in de Wijk</div>
    <h1>Put the website <em>live</em></h1>
    <div class="pills"><span class="pill">{icon("check")}3 steps</span><span class="pill">{icon("clock")}5 minutes</span><span class="pill">{icon("shield")}Free</span></div>
    <div class="garden">{flower("learn", 58, 6, 5)}{flower("connect", 86, 7, 20)}{flower("support", 64, 8, 0)}{flower("connect", 48, 6, 30)}</div>
  </header>

  <div class="steps">
    <div class="step">
      <div class="step__label"><span class="num">1</span><h2>Approve the changes</h2><p>Open the pull request and merge it into <b>main</b>.</p></div>
      <div class="mock">
        <div class="mock__bar"><span class="dots"><i></i><i></i><i></i></span><span class="mock__url">github.com/popisoso/PS2COPWITHEDITS/pull/2</span></div>
        <div class="mock__body" style="display:flex;flex-direction:column;gap:9px">
          <div><div class="gh-title">Community Map, impact section and verified organization content</div><div class="gh-sub">Draft · claude/relaxed-ride-hd7uh1 → main</div></div>
          <div class="gh-row" style="padding:9px 10px;border:1px solid #d0d7de;border-radius:8px">
            <span style="font-size:11px;color:#57606a">✓ All checks have passed</span>
            <span style="display:flex;gap:10px"><span class="gh-btn hl">Ready for review<span class="tap">a</span></span><span class="gh-btn gh-btn--green hl">Merge pull request<span class="tap">b</span></span></span>
          </div>
        </div>
      </div>
    </div>

    <div class="step">
      <div class="step__label"><span class="num">2</span><h2>Switch on Pages</h2><p><b>Settings</b> → <b>Pages</b>. Pick <b>main</b> and <b>/ (root)</b>, then <b>Save</b>.</p></div>
      <div class="mock">
        <div class="gh-tabs"><span>Code</span><span>Pull requests</span><span>Actions</span><span class="on">Settings</span></div>
        <div class="gh-side">
          <div class="gh-nav"><div>General</div><div>Branches</div><div>Actions</div><div class="on">Pages</div></div>
          <div class="gh-main">
            <div class="gh-h">GitHub Pages</div>
            <div class="gh-lab">Build and deployment · Source</div>
            <div><span class="gh-sel hl">Deploy from a branch<span class="tap">a</span></span></div>
            <div class="gh-lab">Branch</div>
            <div class="gh-inline"><span class="gh-sel hl">main<span class="tap">b</span></span><span class="gh-sel" style="min-width:20mm">/ (root)</span><span class="gh-btn hl">Save<span class="tap">c</span></span></div>
          </div>
        </div>
      </div>
    </div>

    <div class="step">
      <div class="step__label"><span class="num">3</span><h2>It's live</h2><p>After about a minute, the site is online for everyone.</p></div>
      <div class="mock">
        <div class="mock__bar"><span class="dots"><i></i><i></i><i></i></span><span class="mock__url">popisoso.github.io/PS2COPWITHEDITS</span></div>
        <div class="mock__body site-mini">
          <div class="site-mini__map">
            <span style="left:12%;top:8%">{flower("connect", 22, 7, 10)}</span><span style="left:40%;top:30%">{flower("learn", 20, 6, 0)}</span>
            <span style="left:62%;top:4%">{flower("support", 22, 8, 5)}</span><span style="left:72%;top:42%">{flower("connect", 18, 6, 25)}</span><span style="left:20%;top:50%">{flower("support", 18, 7, 15)}</span>
          </div>
          <div><h3>Find your place. Grow together.</h3><p>Women’s organizations in The Hague</p><span class="live"><i></i>Your site is live</span></div>
        </div>
      </div>
    </div>
  </div>

  <div class="qr-strip">
    <img src="../qr/website-qr.png" alt="QR code to the website">
    <div><b>Scan to open the website</b><span>Share this code. It keeps working after every update.</span><code>popisoso.github.io/PS2COPWITHEDITS</code></div>
    {flower("connect", 50, 7, 15)}
  </div>
</section>

<section class="page">
  <div class="p2-garden">{flower("support", 40, 8, 5)}{flower("learn", 52, 6, 15)}</div>
  <div class="p2">
    <h2 class="big">Updating is just as easy</h2>
    <p class="lead">Change a file on GitHub, and the website follows.</p>
    <div class="flow">
      <div class="flow__card"><div class="flow__icon">{icon("pencil")}</div><b>Edit</b><span>Open a file on GitHub, click the pencil</span></div>
      <div class="arrow"></div>
      <div class="flow__card"><div class="flow__icon">{icon("upload")}</div><b>Commit</b><span>Click “Commit changes”</span></div>
      <div class="arrow"></div>
      <div class="flow__card"><div class="flow__icon">{icon("globe")}</div><b>Live</b><span>Online in about 1 minute</span></div>
    </div>
    <div class="never">{icon("link")}The web address and the QR code never change.</div>

    <div class="cols">
      <div class="box">
        <h3>{icon("check")}Before you share it</h3>
        <ul class="checks">
          <li><span class="tick"></span><span class="ci">{icon("users")}</span><span>Permission from the women quoted<small>Names and quotes appear publicly</small></span></li>
          <li><span class="tick"></span><span class="ci">{icon("mail")}</span><span>Connect the forms<small>For example with Formspree, so messages arrive</small></span></li>
          <li><span class="tick"></span><span class="ci">{icon("doc")}</span><span>Confirm the legal pages<small>Terms, Privacy, Cookies are drafts</small></span></li>
          <li><span class="tick"></span><span class="ci">{icon("image")}</span><span>Add missing logos and photos<small>4 logos, 7 event photos</small></span></li>
        </ul>
      </div>
      <div class="box">
        <h3>{icon("globe")}Optional: your own domain</h3>
        <div class="domain">
          <div class="dom-row"><span class="chip chip--pink">your-domain.nl</span></div>
          <div class="down"></div>
          <div class="dom-row"><span class="chip">Settings → Pages → Custom domain</span></div>
          <div class="down"></div>
          <div class="dom-row"><span class="chip">At your domain provider: CNAME → popisoso.github.io</span></div>
          <p class="note">Then make a new QR code for the new address.</p>
        </div>
      </div>
    </div>
  </div>

  <div class="help">
    <div><b>Website files</b>github.com/popisoso/PS2COPWITHEDITS</div>
    <div><b>Content of the map</b>js/orgs.js · one block per organization</div>
    <div><b>Activities</b>js/events.js · one line per activity</div>
  </div>
  <div class="foot">
    <span class="bubble" style="width:30mm;height:30mm;left:96mm;top:8mm"></span>
    <div class="foot__text"><div class="brand" style="margin-bottom:5mm"><img src="../assets/icons/logo.png" alt="">Kracht(vrouwen) in de Wijk</div><b>Questions?</b><span>KenniscentrumGUTs@hhs.nl</span></div>
    <div class="foot__garden">{flower("support", 52, 8, 5)}{flower("connect", 78, 7, 20)}{flower("learn", 60, 6, 10)}{flower("connect", 46, 6, 30)}{flower("support", 40, 7, 0)}</div>
  </div>
</section>
</body></html>'''
open(OUT, "w").write(html)
print("written", OUT)
