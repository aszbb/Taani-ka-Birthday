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

# Full-screen clean layout (hide Streamlit header/footer/menu)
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


def load_photos_from_folder(folder_name: str = "photos", limit: int = 6) -> dict:
    """Reads up to 6 image files from ./photos/ and returns base64 data URIs."""
    photos_dir = Path(__file__).parent / folder_name
    if not photos_dir.exists() or not photos_dir.is_dir():
        return {}

    allowed_ext = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
    files = sorted(
        [p for p in photos_dir.iterdir() if p.is_file() and p.suffix.lower() in allowed_ext],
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


PRELOADED_PHOTOS = load_photos_from_folder("photos", limit=6)
PRELOADED_PHOTOS_JSON = json.dumps(PRELOADED_PHOTOS)

# Read your uploaded HTML if present in the same repo, otherwise use the embedded copy below
html_path = Path(__file__).parent / "Happy 25th Birthday Taniya (1).html"

if html_path.exists():
    HTML_APP = html_path.read_text(encoding="utf-8")
else:
    HTML_APP = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>Happy 25th Birthday Taniya ❤️</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
  <script>
    tailwind.config = {
      theme: { extend: { fontFamily: { serif: ['"Playfair Display"', 'Georgia', 'serif'], sans: ['"Poppins"', 'system-ui', 'sans-serif'] } } }
    };
  </script>
  <style>
    :root { --bg-deep:#12060e; --bg-wine:#250b1c; --rose-gold:#f4c2c2; --champagne:#ffd89b; --glass-border:rgba(244,194,194,0.24); }
    * { box-sizing:border-box; -webkit-tap-highlight-color:transparent; }
    html,body { margin:0; padding:0; width:100%; height:100%; overflow:hidden; background:linear-gradient(155deg,#12060e 0%,#1d0815 45%,#250b1c 75%,#12060e 100%); color:#fff6f7; font-family:'Poppins',system-ui,sans-serif; user-select:none; }
    #fxCanvas { position:fixed; inset:0; width:100%; height:100%; pointer-events:none; z-index:1; }
    .orb { position:fixed; border-radius:999px; filter:blur(85px); opacity:0.34; pointer-events:none; z-index:0; animation:orbDrift 13s ease-in-out infinite alternate; }
    .orb-1 { width:320px; height:320px; background:#9f1239; top:-80px; left:-60px; }
    .orb-2 { width:290px; height:290px; background:#701a75; bottom:-75px; right:-55px; animation-delay:-4s; }
    .orb-3 { width:220px; height:220px; background:#b45309; top:45%; left:50%; transform:translate(-50%,-50%); opacity:0.16; }
    @keyframes orbDrift { 0%{transform:translate(0,0) scale(1);} 100%{transform:translate(24px,-20px) scale(1.1);} }
    .app-shell { position:relative; z-index:10; width:100vw; height:100dvh; display:flex; align-items:center; justify-content:center; }
    .stage-container { position:relative; width:100%; height:100%; max-width:460px; overflow:hidden; display:flex; flex-direction:column; }
    .glass-card { background:linear-gradient(145deg,rgba(255,240,245,0.09),rgba(255,220,232,0.04)); border:1px solid var(--glass-border); backdrop-filter:blur(22px); -webkit-backdrop-filter:blur(22px); border-radius:28px; box-shadow:0 24px 60px rgba(0,0,0,0.55),inset 0 1px 0 rgba(255,255,255,0.18); }
    .shimmer-gold { background:linear-gradient(110deg,#f4c2c2 0%,#ffd89b 30%,#ffffff 50%,#f4c2c2 72%,#ffd89b 100%); background-size:220% auto; -webkit-background-clip:text; background-clip:text; color:transparent; animation:shimmerFlow 4.5s linear infinite; }
    @keyframes shimmerFlow { 0%{background-position:0% center;} 100%{background-position:220% center;} }
    .btn-rose { background:linear-gradient(135deg,#be123c 0%,#e11d48 45%,#d97706 100%); background-size:180% 180%; color:#fff; box-shadow:0 12px 28px rgba(225,29,72,0.38),inset 0 1px 0 rgba(255,255,255,0.35); transition:transform 0.2s cubic-bezier(0.34,1.56,0.64,1); }
    .btn-rose:active { transform:scale(0.95); }
    .scene { position:absolute; inset:0; display:flex; flex-direction:column; align-items:center; justify-content:center; padding:68px 20px 24px; opacity:0; visibility:hidden; transform:translateY(22px) scale(0.96); transition:opacity 0.55s ease,transform 0.6s cubic-bezier(0.22,1,0.36,1),visibility 0.55s; overflow-y:auto; }
    .scene.active { opacity:1; visibility:visible; transform:translateY(0) scale(1); }
    @keyframes floatSoft { 0%,100%{transform:translateY(0) rotate(-1deg);} 50%{transform:translateY(-9px) rotate(1.5deg);} }
    .float-soft { animation:floatSoft 3.6s ease-in-out infinite; }
    @keyframes heartbeat { 0%,100%{transform:scale(1);} 14%{transform:scale(1.13);} 28%{transform:scale(1);} 42%{transform:scale(1.1);} 70%{transform:scale(1);} }
    .heartbeat { animation:heartbeat 1.8s ease-in-out infinite; }
    @keyframes cardShake { 0%,100%{transform:translateX(0);} 15%{transform:translateX(-10px) rotate(-1deg);} 30%{transform:translateX(10px) rotate(1deg);} 45%{transform:translateX(-8px);} 60%{transform:translateX(8px);} }
    .shake-card { animation:cardShake 0.48s ease; }
    @keyframes cuteBurst { 0%{opacity:0;transform:translate(-50%,0) scale(0.4);} 20%{opacity:1;transform:translate(calc(-50% + var(--tx,0px)),-26px) scale(1.25) rotate(var(--rot,12deg));} 100%{opacity:0;transform:translate(calc(-50% + var(--tx,0px)*1.6),-110px) scale(0.85);} }
    .cute-emoji { position:absolute; left:50%; top:45%; font-size:1.85rem; pointer-events:none; z-index:60; animation:cuteBurst 1.4s ease forwards; }
    @keyframes clapFloat { 0%{opacity:0;transform:translate(-50%,24px) scale(0.5);} 20%{opacity:1;transform:translate(calc(-50% + var(--tx,0px)),-30px) scale(1.25);} 100%{opacity:0;transform:translate(calc(-50% + var(--tx,0px)*1.35),-270px) scale(0.95);} }
    .clap-emoji { position:fixed; bottom:70px; left:50%; font-size:2.1rem; pointer-events:none; z-index:50; animation:clapFloat 2.4s ease-out forwards; }
    .flip-card { perspective:900px; cursor:pointer; }
    .flip-inner { position:relative; width:100%; height:112px; transition:transform 0.65s cubic-bezier(0.22,1,0.36,1); transform-style:preserve-3d; }
    .flip-card.flipped .flip-inner { transform:rotateY(180deg); }
    .flip-front,.flip-back { position:absolute; inset:0; backface-visibility:hidden; -webkit-backface-visibility:hidden; border-radius:20px; display:flex; flex-direction:column; align-items:center; justify-content:center; padding:12px; text-align:center; }
    .flip-front { background:linear-gradient(145deg,rgba(244,194,194,0.14),rgba(255,216,155,0.06)); border:1px solid rgba(244,194,194,0.25); }
    .flip-back { transform:rotateY(180deg); background:linear-gradient(145deg,rgba(190,18,60,0.42),rgba(112,26,117,0.42)); border:1px solid rgba(255,216,155,0.38); }
    @keyframes balloonBob { 0%,100%{transform:translateY(0) rotate(-2deg);} 50%{transform:translateY(-12px) rotate(2deg);} }
    .balloon-btn { animation:balloonBob var(--dur,3s) ease-in-out var(--delay,0s) infinite; }
    .balloon-btn.popped { pointer-events:none; animation:none; }
    @keyframes flameFlicker { 0%,100%{transform:scaleX(1) scaleY(1) rotate(-2deg);opacity:1;} 50%{transform:scaleX(0.84) scaleY(1.16) rotate(3deg);opacity:0.9;} }
    .candle-flame { transform-origin:bottom center; animation:flameFlicker 0.2s ease-in-out infinite alternate; transition:opacity 0.35s,transform 0.35s; }
    .candle-flame.out { opacity:0 !important; transform:scale(0) translateY(-10px) !important; }
    .cake-glow-aura { position:absolute; top:4px; left:50%; width:170px; height:68px; transform:translateX(-50%); border-radius:999px; background:radial-gradient(circle,rgba(255,216,155,0.48) 0%,rgba(251,146,60,0.16) 45%,transparent 72%); pointer-events:none; transition:opacity 0.6s ease; }
    .cake-glow-aura.off { opacity:0; }
    @keyframes smokeDrift { 0%{opacity:0;transform:translate(0,0) scale(0.5);} 25%{opacity:0.75;} 100%{opacity:0;transform:translate(12px,-46px) scale(2);} }
    .smoke-puff { position:absolute; top:-12px; left:50%; width:10px; height:10px; margin-left:-5px; border-radius:999px; background:radial-gradient(circle,rgba(241,245,249,0.85),rgba(148,163,184,0.05) 70%); opacity:0; pointer-events:none; }
    .smoke-puff.rise { animation:smokeDrift 1.6s ease-out forwards; }
    .cake-half { transition:transform 0.9s cubic-bezier(0.22,1,0.36,1); }
    .cake-sliced .cake-left { transform:translateX(-48px) rotate(-5deg); }
    .cake-sliced .cake-right { transform:translateX(48px) rotate(5deg); }
    .knife-wrap { position:absolute; top:-34px; left:50%; width:22px; height:130px; transform:translate(-50%,-18px) rotate(-20deg); opacity:0; pointer-events:none; z-index:25; transition:opacity 0.35s,transform 0.85s cubic-bezier(0.22,1,0.36,1); }
    .knife-wrap.ready { opacity:1; }
    .knife-wrap.slicing { opacity:1; transform:translate(-50%,145px) rotate(-2deg); }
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
