import base64
import json
import mimetypes
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Happy 25th Birthday Taniya ❤️",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        #MainMenu, header, footer, .stDeployButton { display: none !important; }
        .block-container { padding: 0 !important; margin: 0 !important; max-width: 100% !important; }
        iframe { border: none !important; width: 100vw !important; height: 100vh !important; }
    </style>
    """,
    unsafe_allow_html=True,
)


def load_photos(limit: int = 6) -> dict:
    base_dir = Path(__file__).parent
    photos_dir = base_dir / "photos"
    allowed_ext = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
    skip_names = {"readme.md", "requirements.txt", "app.py"}

    if photos_dir.exists() and photos_dir.is_dir():
        files = sorted(
            [p for p in photos_dir.iterdir() if p.is_file() and p.suffix.lower() in allowed_ext],
            key=lambda p: p.name.lower(),
        )[:limit]
    else:
        files = sorted(
            [
                p for p in base_dir.iterdir()
                if p.is_file() and p.suffix.lower() in allowed_ext and p.name.lower() not in skip_names
            ],
            key=lambda p: p.name.lower(),
        )[:limit]

    result = {}
    for idx, file_path in enumerate(files):
        mime, _ = mimetypes.guess_type(str(file_path))
        if not mime:
            mime = "image/jpeg"
        encoded = base64.b64encode(file_path.read_bytes()).decode("utf-8")
        result[str(idx)] = f"data:{mime};base64,{encoded}"
    return result


PRELOADED_PHOTOS_JSON = json.dumps(load_photos(limit=6))

html_path = Path(__file__).parent / "Happy 25th Birthday Taniya (1).html"
if html_path.exists():
    HTML_APP = html_path.read_text(encoding="utf-8")
    inject = (
        f"<script>try{{const sp={PRELOADED_PHOTOS_JSON};"
        f"const cur=JSON.parse(localStorage.getItem('taniya_25_memories_v1')||'{{}}');"
        f"localStorage.setItem('taniya_25_memories_v1',JSON.stringify(Object.assign({{}},sp,cur)));}}catch(e){{}}</script>"
    )
    HTML_APP = HTML_APP.replace("</head>", inject + "</head>", 1)
else:
    HTML_APP = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<title>Happy 25th Birthday Taniya ❤️</title>
<script src="https://cdn.tailwindcss.com"></script>
<style>
  html,body {{ margin:0; padding:0; min-height:100vh; background:#190713; color:#fff6f7; font-family:sans-serif; }}
  .card {{ max-width:440px; margin:24px auto; padding:20px; border-radius:24px; background:rgba(255,255,255,0.08); border:1px solid rgba(255,200,220,0.25); }}
  .btn {{ width:100%; padding:12px; border:0; border-radius:14px; background:#e11d48; color:#fff; font-weight:700; cursor:pointer; margin-top:10px; }}
  img.mem {{ width:100%; height:260px; object-fit:cover; border-radius:16px; }}
</style>
</head>
<body>
<div class="card" id="lockBox">
  <h2 style="text-align:center;">4 January • Taniya (25)</h2>
  <input id="pw" type="password" placeholder="Enter password..." style="width:100%;padding:12px;border-radius:12px;border:1px solid #f4c2c2;background:#12060e;color:#fff;text-align:center;" />
  <button class="btn" onclick="unlock()">Unlock ❤️</button>
  <p id="err" style="text-align:center;color:#fda4af;min-height:20px;"></p>
</div>
<div class="card" id="appBox" style="display:none;">
  <h2 style="text-align:center;">Memories ❤️</h2>
  <div id="memView"></div>
  <div style="display:flex;gap:10px;margin-top:10px;">
    <button class="btn" onclick="prevM()">← Prev</button>
    <button class="btn" onclick="nextM()">Next →</button>
  </div>
  <button class="btn" onclick="cutCake()">🎂 Cut Cake & Taliyan</button>
  <div id="clapMsg" style="display:none;text-align:center;margin-top:12px;color:#ffd89b;font-weight:700;">Yayyy! Happy 25th Birthday Taniya! 👏🎉❤️</div>
  <pre id="letter" style="white-space:pre-wrap;margin-top:14px;font-size:13px;line-height:1.6;"></pre>
</div>
<script>
const PHOTOS = {PRELOADED_PHOTOS_JSON};
const KEYS = Object.keys(PHOTOS);
let idx = 0;
const MSG = `❤️🌹 Happy Birthday Meri Mohabbat, Meri Jaan! ❤️

Tum sirf meri wife nahi, meri zindagi ki sab se khoobsurat dua, mere dil ka sukoon aur meri har khushi ki wajah ho. ❤️

Meri bas itni si khwahish hai ke tumhari zindagi ka har din meri mohabbat se roshan rahe. Main har janam mein tumhein hi apni humsafar banana chahunga. 🥹❤️

Tumhari muskurahat meri duniya hai, tumhara saath meri jannat aur tumhari mohabbat meri sab se qeemti daulat hai.

I LOVE YOU BEYOND WORDS, MERI JAAN! ❤️😘

Aaj tumhara birthday hai, lekin gift mujhe mila hai — woh gift tum ho, jo meri zindagi mein ho. 💋

Hamesha meri rehna, kyun ke mera dil sirf tumhara hai. ❤️♾️`;
function unlock() {{
  const v = (document.getElementById('pw').value || '').trim().toLowerCase();
  if (v === 'skijan') {{
    document.getElementById('lockBox').style.display = 'none';
    document.getElementById('appBox').style.display = 'block';
    document.getElementById('letter').textContent = MSG;
    renderM();
  }} else {{
    document.getElementById('err').textContent = 'Oops Taniya! Ye galat hai 🥺 Phir se koshish karo! 💕';
  }}
}}
function renderM() {{
  const el = document.getElementById('memView');
  if (!KEYS.length) {{ el.innerHTML = '<p style="text-align:center;">No photos found</p>'; return; }}
  const k = KEYS[((idx % KEYS.length) + KEYS.length) % KEYS.length];
  el.innerHTML = '<img class="mem" src="' + PHOTOS[k] + '" /><p style="text-align:center;margin-top:8px;">Photo ' + (idx + 1) + ' / ' + KEYS.length + '</p>';
}}
function prevM() {{ idx = (idx - 1 + KEYS.length) % KEYS.length; renderM(); }}
function nextM() {{ idx = (idx + 1) % KEYS.length; renderM(); }}
function cutCake() {{
  document.getElementById('clapMsg').style.display = 'block';
  try {{
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const buf = ctx.createBuffer(1, ctx.sampleRate * 2.5, ctx.sampleRate);
    const d = buf.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * Math.sin((i / d.length) * Math.PI) * 0.4;
    const s = ctx.createBufferSource(); s.buffer = buf; s.connect(ctx.destination); s.start();
  }} catch (e) {{}}
}}
</script>
</body>
</html>"""

components.html(HTML_APP, height=900, scrolling=True)
form:translate(-50%,145px) rotate(-2deg); }
    .slice-seam { position:absolute; top:48px; left:50%; width:3px; height:0; transform:translateX(-50%); border-radius:999px; background:linear-gradient(to bottom,#fef3c7,#ffd89b,#be123c); z-index:18; transition:height 0.82s; }
    .cake-sliced .slice-seam { height:154px; }
    .slice-reveal { position:absolute; bottom:8px; left:50%; width:72px; height:100px; transform:translate(-50%,10px) scale(0.7); opacity:0; pointer-events:none; z-index:20; transition:transform 0.85s,opacity 0.55s; }
    .cake-sliced .slice-reveal { opacity:1; transform:translate(-50%,16px) scale(1); }
    .gift-lid { transition:transform 0.7s cubic-bezier(0.34,1.56,0.64,1),opacity 0.5s ease; transform-origin:center bottom; }
    .gift-opened .gift-lid { transform:translateY(-56px) rotate(-18deg) scale(0.8); opacity:0; }
    .custom-scroll::-webkit-scrollbar { width:4px; }
    .custom-scroll::-webkit-scrollbar-thumb { background:rgba(244,194,194,0.4); border-radius:999px; }
  </style>
</head>
<body>
  <div class="orb orb-1"></div>
  <div class="orb orb-2"></div>
  <div class="orb orb-3"></div>
  <canvas id="fxCanvas"></canvas>

  <div class="app-shell">
    <main class="stage-container">
      <header class="absolute top-4 left-4 right-4 z-40 flex items-center justify-between pointer-events-none">
        <div class="pointer-events-auto px-3.5 py-1.5 rounded-full text-[11px] font-semibold tracking-widest uppercase bg-black/35 border border-rose-200/20 text-rose-100/90 backdrop-blur-md">4 Jan • For Taniya</div>
        <button id="soundToggleBtn" type="button" class="pointer-events-auto w-10 h-10 rounded-full bg-black/35 border border-rose-200/25 text-white flex items-center justify-center backdrop-blur-md active:scale-90 transition shadow-lg"><span id="soundIcon">🔊</span></button>
      </header>

      <section id="stage-1" class="scene active">
        <div id="lockCard" class="glass-card relative w-full p-7 text-center overflow-visible">
          <div id="lockBurstHost" class="absolute inset-0 pointer-events-none overflow-visible"></div>
          <div class="w-20 h-20 mx-auto mb-4 rounded-3xl bg-gradient-to-br from-rose-400/25 via-pink-500/20 to-amber-300/20 border border-rose-200/30 flex items-center justify-center text-4xl shadow-xl float-soft">🔐</div>
          <p class="text-[11px] uppercase tracking-[0.28em] text-[#ffd89b] font-semibold mb-1.5">Private Royal Vault</p>
          <h1 class="font-serif text-3xl font-bold shimmer-gold mb-2">Enter Secret Code</h1>
          <p class="text-xs text-rose-100/75 mb-6 leading-relaxed">Sirf meri jaan <span class="text-[#ffd89b] font-semibold">Taniya</span> ke liye 💕<br />4 January Birthday Surprise</p>
          <form id="unlockForm" class="space-y-3" novalidate>
            <div class="relative w-full">
              <input id="secretInput" type="password" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="Type secret password..." class="w-full pl-4 pr-12 py-3.5 rounded-2xl bg-black/45 border border-rose-200/30 text-white placeholder-rose-100/40 text-center text-base font-medium tracking-wider focus:outline-none focus:border-[#ffd89b]" />
              <button id="toggleEyeBtn" type="button" class="absolute right-2.5 top-1/2 -translate-y-1/2 w-9 h-9 rounded-full flex items-center justify-center text-rose-100/80"><span id="eyeIcon">👁️</span></button>
            </div>
            <p id="lockMsg" class="text-xs font-medium text-rose-200 min-h-[20px]"></p>
            <button id="unlockBtn" type="submit" class="btn-rose w-full py-3.5 rounded-2xl font-semibold text-sm tracking-wide flex items-center justify-center gap-2"><span>Unlock My Surprise</span><span>❤️</span></button>
          </form>
        </div>
      </section>

      <section id="stage-2" class="scene">
        <div class="text-center space-y-6 w-full">
          <div class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-rose-400/15 border border-rose-200/30 text-[#ffd89b] text-xs font-semibold tracking-widest uppercase"><span>🗓️</span><span>4 January • Milestone 25</span></div>
          <div class="relative mx-auto w-32 h-32 flex items-center justify-center"><div class="absolute inset-0 rounded-full bg-rose-500/30 blur-2xl animate-pulse"></div><div class="relative text-7xl heartbeat">💖</div></div>
          <div class="space-y-2.5 px-2">
            <h2 class="font-serif text-4xl font-bold shimmer-gold leading-tight">Happy 25th Birthday, Taniya</h2>
            <p class="text-sm text-rose-100/85 leading-relaxed">Meri jaan, aaj ka din sirf tumhare naam, tumhari muskurahat aur humari mohabbat ke naam hai. 🌹</p>
          </div>
          <button data-goto="3" class="btn-rose px-9 py-3.5 rounded-full font-semibold text-sm tracking-wide">Begin Surprise ✨</button>
        </div>
      </section>

      <section id="stage-3" class="scene">
        <div class="w-full space-y-4">
          <div class="text-center space-y-1">
            <p class="text-[11px] uppercase tracking-[0.26em] text-[#ffd89b] font-semibold">From My Heart</p>
            <h2 class="font-serif text-3xl font-bold shimmer-gold">Things I Love About You</h2>
            <p class="text-xs text-rose-100/70">Tap each card to reveal a sweet note 💕</p>
          </div>
          <div class="grid grid-cols-2 gap-3">
            <div class="flip-card"><div class="flip-inner"><div class="flip-front"><span class="text-3xl mb-1.5">✨</span><span class="text-xs font-semibold">Your Smile</span><span class="text-[10px] text-rose-200/60 mt-0.5">Tap to flip</span></div><div class="flip-back"><p class="text-[11px] leading-relaxed">Tumhari ek muskurahat meri poori duniya roshan kar deti hai. ❤️</p></div></div></div>
            <div class="flip-card"><div class="flip-inner"><div class="flip-front"><span class="text-3xl mb-1.5">🕊️</span><span class="text-xs font-semibold">Your Peace</span><span class="text-[10px] text-rose-200/60 mt-0.5">Tap to flip</span></div><div class="flip-back"><p class="text-[11px] leading-relaxed">Tum sirf meri wife nahi, mere dil ka sab se khoobsurat sukoon ho. 🥹</p></div></div></div>
            <div class="flip-card"><div class="flip-inner"><div class="flip-front"><span class="text-3xl mb-1.5">👑</span><span class="text-xs font-semibold">Your Grace</span><span class="text-[10px] text-rose-200/60 mt-0.5">Tap to flip</span></div><div class="flip-back"><p class="text-[11px] leading-relaxed">Har janam mein main tumhein hi apni queen banana chahunga. 👑</p></div></div></div>
            <div class="flip-card"><div class="flip-inner"><div class="flip-front"><span class="text-3xl mb-1.5">♾️</span><span class="text-xs font-semibold">Your Love</span><span class="text-[10px] text-rose-200/60 mt-0.5">Tap to flip</span></div><div class="flip-back"><p class="text-[11px] leading-relaxed">Tumhara saath meri jannat aur sab se qeemti daulat hai. 💕</p></div></div></div>
            <div class="flip-card"><div class="flip-inner"><div class="flip-front"><span class="text-3xl mb-1.5">🌹</span><span class="text-xs font-semibold">Your Care</span><span class="text-[10px] text-rose-200/60 mt-0.5">Tap to flip</span></div><div class="flip-back"><p class="text-[11px] leading-relaxed">Tumhara har chhota sa khayal mujhe aur zyada mohabbat mein dal deta hai. 🌹</p></div></div></div>
            <div class="flip-card"><div class="flip-inner"><div class="flip-front"><span class="text-3xl mb-1.5">🤲</span><span class="text-xs font-semibold">My Dua</span><span class="text-[10px] text-rose-200/60 mt-0.5">Tap to flip</span></div><div class="flip-back"><p class="text-[11px] leading-relaxed">Tum meri zindagi ki sab se khoobsurat dua aur Allah ka tohfa ho. 💫</p></div></div></div>
          </div>
          <button data-goto="4" class="btn-rose w-full py-3.5 rounded-full font-semibold text-sm tracking-wide">Our Beautiful Memories 📸 →</button>
        </div>
      </section>

      <section id="stage-4" class="scene">
        <div class="w-full space-y-3.5">
          <div class="text-center space-y-1">
            <p class="text-[11px] uppercase tracking-[0.26em] text-[#ffd89b] font-semibold">Precious Moments</p>
            <h2 class="font-serif text-3xl font-bold shimmer-gold">Our Memories Deck</h2>
            <p class="text-xs text-rose-100/70">Swipe or use arrows • Load all 6 photos in one tap</p>
          </div>
          <div id="memoryPolaroid" class="glass-card p-3.5 space-y-3 mx-auto w-full max-w-[335px]">
            <div id="memoryFrame" class="relative h-60 w-full rounded-2xl overflow-hidden border border-rose-200/25 flex items-center justify-center"></div>
            <div class="text-center px-1 pb-1">
              <p id="memoryTitle" class="font-serif text-lg font-semibold text-[#ffd89b]">Haathon Mein Haath</p>
              <p id="memoryCaption" class="text-xs text-rose-100/80 mt-0.5 leading-snug"></p>
            </div>
          </div>
          <div class="flex items-center justify-between gap-3">
            <button id="prevMemBtn" type="button" class="px-4 py-2.5 rounded-xl bg-white/10 border border-rose-200/20 text-xs font-semibold text-white">← Prev</button>
            <div class="flex flex-col items-center gap-1"><span id="memCounter" class="text-xs font-semibold text-rose-100/85">1 / 6</span><div id="memDots" class="flex items-center gap-1.5"></div></div>
            <button id="nextMemBtn" type="button" class="px-4 py-2.5 rounded-xl bg-white/10 border border-rose-200/20 text-xs font-semibold text-white">Next →</button>
          </div>
          <div class="flex items-center gap-2">
            <label class="flex-1 py-2.5 px-3 rounded-xl bg-rose-400/15 border border-[#f4c2c2]/45 text-center text-xs font-semibold text-[#ffd89b] cursor-pointer">
              📸 Upload All 6 Photos (One Tap)
              <input id="photoUploadInput" type="file" accept="image/*" multiple class="hidden" />
            </label>
            <button id="clearPhotosBtn" type="button" class="hidden p
