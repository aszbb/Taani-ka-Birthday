import base64
import json
import mimetypes
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Happy 25th Birthday Taniya",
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
    allowed = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
    skip = {"readme.md", "requirements.txt", "app.py"}

    if photos_dir.exists() and photos_dir.is_dir():
        files = sorted(
            [p for p in photos_dir.iterdir() if p.is_file() and p.suffix.lower() in allowed],
            key=lambda p: p.name.lower(),
        )[:limit]
    else:
        files = sorted(
            [
                p for p in base_dir.iterdir()
                if p.is_file() and p.suffix.lower() in allowed and p.name.lower() not in skip
            ],
            key=lambda p: p.name.lower(),
        )[:limit]

    out = {}
    for i, fp in enumerate(files):
        mime, _ = mimetypes.guess_type(str(fp))
        mime = mime or "image/jpeg"
        b64 = base64.b64encode(fp.read_bytes()).decode("utf-8")
        out[str(i)] = f"data:{mime};base64,{b64}"
    return out


FINAL_MESSAGE = (
    "Happy Birthday Meri Mohabbat, Meri Jaan!\n\n"
    "Tum sirf meri wife nahi, meri zindagi ki sab se khoobsurat dua, mere dil ka sukoon aur meri har khushi ki wajah ho.\n\n"
    "Meri bas itni si khwahish hai ke tumhari zindagi ka har din meri mohabbat se roshan rahe. Main har janam mein tumhein hi apni humsafar banana chahunga.\n\n"
    "Tumhari muskurahat meri duniya hai, tumhara saath meri jannat aur tumhari mohabbat meri sab se qeemti daulat hai.\n\n"
    "I LOVE YOU BEYOND WORDS, MERI JAAN!\n\n"
    "Aaj tumhara birthday hai, lekin gift mujhe mila hai - woh gift tum ho, jo meri zindagi mein ho.\n\n"
    "Hamesha meri rehna, kyun ke mera dil sirf tumhara hai."
)

PHOTOS_JSON = json.dumps(load_photos(6))
MSG_JSON = json.dumps(FINAL_MESSAGE)

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<title>Happy 25th Birthday Taniya</title>
<script src="https://cdn.tailwindcss.com"></script>
<style>
html, body {
  margin: 0; padding: 0; width: 100%; min-height: 100%; overflow-x: hidden;
  background: linear-gradient(155deg, #12060e 0%, #1d0815 45%, #250b1c 75%, #12060e 100%);
  color: #fff6f7; font-family: system-ui, -apple-system, sans-serif;
}
.glass {
  background: rgba(255, 240, 245, 0.08);
  border: 1px solid rgba(244, 194, 194, 0.24);
  border-radius: 24px;
  box-shadow: 0 18px 45px rgba(0, 0, 0, 0.45);
}
.btn-rose {
  background: linear-gradient(135deg, #be123c, #e11d48 55%, #d97706);
  color: #fff; font-weight: 600; border: 0; cursor: pointer;
}
.scene { display: none; }
.scene.active { display: block; }
.knife {
  position: absolute; top: -24px; left: 50%;
  transform: translate(-50%, 0) rotate(-18deg);
  transition: transform 0.7s ease, opacity 0.3s ease;
  opacity: 0; pointer-events: none; z-index: 20;
}
.knife.ready { opacity: 1; }
.knife.slice { opacity: 1; transform: translate(-50%, 135px) rotate(-2deg); }
.flame.out { opacity: 0; transform: scale(0); transition: 0.35s; }
.cake-cut .cake-l { transform: translateX(-30px) rotate(-4deg); transition: 0.7s; }
.cake-cut .cake-r { transform: translateX(30px) rotate(4deg); transition: 0.7s; }
@keyframes shake {
  0%,100% { transform: translateX(0); }
  25% { transform: translateX(-8px); }
  50% { transform: translateX(8px); }
  75% { transform: translateX(-4px); }
}
.shake { animation: shake 0.4s ease; }
</style>
</head>
<body class="p-4">
<div class="max-w-md mx-auto space-y-4">
  <div class="flex items-center justify-between">
    <span class="px-3 py-1 rounded-full text-xs bg-black/35 border border-rose-200/20 text-[#ffd89b]">4 Jan • Taniya (25)</span>
    <button id="soundBtn" type="button" class="px-3 py-1 rounded-full text-xs bg-black/35 border border-rose-200/20 text-white">Sound ON</button>
  </div>

  <section id="sec-lock" class="scene active glass p-6 text-center space-y-4">
    <div class="text-5xl">🔐</div>
    <h1 class="text-2xl font-bold text-[#ffd89b]">Enter Secret Code</h1>
    <p class="text-xs text-rose-100/75">Hint: Special Name</p>
    <form id="lockForm" class="space-y-3">
      <div class="relative">
        <input id="passInput" type="password" placeholder="Type password..." class="w-full py-3 px-4 pr-11 rounded-2xl bg-black/45 border border-rose-200/30 text-white text-center outline-none" />
        <button id="eyeBtn" type="button" class="absolute right-3 top-1/2 -translate-y-1/2 text-lg">👁️</button>
      </div>
      <p id="lockErr" class="text-xs text-rose-200 min-h-[20px]"></p>
      <button type="submit" class="btn-rose w-full py-3 rounded-2xl text-sm">Unlock Surprise</button>
    </form>
  </section>

  <section id="sec-main" class="scene space-y-4">
    <div class="glass p-4 space-y-3">
      <div class="flex items-center justify-between">
        <h2 class="text-xl font-bold text-[#ffd89b]">Memories</h2>
        <span id="memCount" class="text-xs text-rose-100/80">0 / 0</span>
      </div>
      <div id="memFrame" class="h-60 rounded-2xl overflow-hidden bg-black/40 border border-rose-200/20 flex items-center justify-center"></div>
      <p id="memCaption" class="text-center text-xs text-rose-100/85"></p>
      <div class="grid grid-cols-2 gap-2">
        <button id="prevBtn" type="button" class="py-2 rounded-xl bg-white/10 border border-rose-200/20 text-xs font-semibold">Prev</button>
        <button id="nextBtn" type="button" class="py-2 rounded-xl bg-white/10 border border-rose-200/20 text-xs font-semibold">Next</button>
      </div>
      <label class="block w-full py-2.5 px-3 rounded-xl bg-rose-500/20 border border-rose-200/35 text-center text-xs font-semibold text-[#ffd89b] cursor-pointer">
        Upload Photos (One Tap)
        <input id="uploadInput" type="file" accept="image/*" multiple class="hidden" />
      </label>
    </div>

    <div class="glass p-4 space-y-3 text-center">
      <h2 class="text-xl font-bold text-[#ffd89b]">Step 1: Pop Balloons</h2>
      <div id="balloonGrid" class="grid grid-cols-3 gap-2"></div>
      <p id="balloonStatus" class="text-xs text-rose-100/80">0 / 6 popped</p>
    </div>

    <div class="glass p-4 space-y-3 text-center">
      <h2 class="text-xl font-bold text-[#ffd89b]">Step 2: Cake Cutting</h2>
      <div id="cakeWrap" class="relative w-64 h-52 mx-auto flex items-end justify-center overflow-hidden">
        <div id="knife" class="knife text-4xl">🔪</div>
        <div class="cake-l w-1/2 flex flex-col items-end pr-0.5">
          <div class="flex gap-3 mr-3 mb-1"><div class="flame text-lg">🕯️</div><div class="flame text-lg">🕯️</div></div>
          <div class="w-24 h-12 rounded-tl-xl bg-rose-300 text-rose-950 font-bold text-xs flex items-center justify-end pr-2">TANI</div>
          <div class="w-28 h-16 rounded-bl-2xl bg-rose-700 text-white font-bold text-xs flex items-center justify-end pr-2">25</div>
        </div>
        <div class="cake-r w-1/2 flex flex-col items-start pl-0.5">
          <div class="flex gap-3 ml-3 mb-1"><div class="flame text-lg">🕯️</div><div class="flame text-lg">🕯️</div></div>
          <div class="w-24 h-12 rounded-tr-xl bg-amber-200 text-rose-950 font-bold text-xs flex items-center justify-start pl-2">YA</div>
          <div class="w-28 h-16 rounded-br-2xl bg-rose-900 text-[#ffd89b] font-bold text-xs flex items-center justify-start pl-2">4 JAN</div>
        </div>
      </div>
      <div id="clapBanner" class="hidden py-2 px-3 rounded-xl bg-amber-400/20 border border-[#ffd89b]/40 text-xs font-semibold text-[#ffd89b]">
        Yayyy! Happy 25th Birthday Taniya! 👏🎉❤️
      </div>
      <div class="grid grid-cols-2 gap-2">
        <button id="blowBtn" type="button" class="btn-rose py-2.5 rounded-xl text-xs">Blow Candles</button>
        <button id="cutBtn" type="button" class="btn-rose py-2.5 rounded-xl text-xs">Cut Cake + Taliyan</button>
      </div>
    </div>

    <div class="glass p-4 space-y-3 text-center">
      <h2 class="text-xl font-bold text-[#ffd89b]">Step 3: Final Gift</h2>
      <button id="giftBtn" type="button" class="btn-rose px-6 py-3 rounded-2xl text-sm">Open Birthday Letter</button>
      <div id="letterBox" class="hidden text-left whitespace-pre-line text-xs leading-relaxed p-4 rounded-2xl bg-black/40 border border-rose-200/20"></div>
    </div>
  </section>
</div>

<script>
(function () {
  const SERVER_PHOTOS = __PHOTOS_JSON__;
  const FINAL_MESSAGE = __MSG_JSON__;
  const STORAGE_KEY = "taniya_25_memories_v1";
  const CAPTIONS = [
    "Haathon Mein Haath", "Humara Dil, Ek Jaan", "Khoobsurat Mulaqat",
    "Sukoon-e-Zindagi", "Choodiyan & Mehndi", "Mera Sahara, Meri Jaan"
  ];

  let muted = false, audioCtx = null;
  function getAudio() {
    if (muted) return null;
    if (!audioCtx) {
      const C = window.AudioContext || window.webkitAudioContext;
      if (C) audioCtx = new C();
    }
    if (audioCtx && audioCtx.state === "suspended") audioCtx.resume().catch(function () {});
    return audioCtx;
  }
  function playApplause() {
    const ctx = getAudio();
    if (!ctx) return;
    try {
      for (let i = 0; i < 45; i++) {
        const off = Math.random() * 3.2;
        const len = Math.floor(ctx.sampleRate * 0.08);
        const buf = ctx.createBuffer(1, len, ctx.sampleRate);
        const d = buf.getChannelData(0);
        for (let j = 0; j < len; j++) d[j] = (Math.random() * 2 - 1) * Math.pow(1 - j / len, 1.8);
        const src = ctx.createBufferSource();
        src.buffer = buf;
        const f = ctx.createBiquadFilter();
        f.type = "bandpass";
        f.frequency.setValueAtTime(1000 + Math.random() * 1400, ctx.currentTime + off);
        const g = ctx.createGain();
        g.gain.setValueAtTime(0.11, ctx.currentTime + off);
        g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + off + 0.08);
        src.connect(f); f.connect(g); g.connect(ctx.destination);
        src.start(ctx.currentTime + off);
      }
    } catch (e) {}
  }

  document.getElementById("soundBtn").addEventListener("click", function () {
    muted = !muted;
    document.getElementById("soundBtn").textContent = muted ? "Sound OFF" : "Sound ON";
  });

  const passInput = document.getElementById("passInput");
  const lockCard = document.getElementById("sec-lock");
  document.getElementById("eyeBtn").addEventListener("click", function () {
    passInput.type = passInput.type === "password" ? "text" : "password";
  });
  document.getElementById("lockForm").addEventListener("submit", function (e) {
    e.preventDefault();
    if ((passInput.value || "").trim().toLowerCase() === "skijan") {
      lockCard.classList.remove("active");
      document.getElementById("sec-main").classList.add("active");
      renderMem();
      buildBalloons();
    } else {
      document.getElementById("lockErr").textContent = "Oops Taniya! Ye galat hai. Phir se koshish karo!";
      lockCard.classList.remove("shake");
      void lockCard.offsetWidth;
      lockCard.classList.add("shake");
    }
  });

  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}"); } catch (e) {}
  let photos = Object.assign({}, SERVER_PHOTOS, saved);
  let memIdx = 0;

  function renderMem() {
    const keys = Object.keys(photos);
    const frame = document.getElementById("memFrame");
    if (!keys.length) {
      frame.innerHTML = '<div class="text-xs text-rose-100/70 p-4 text-center">No photos loaded yet</div>';
      document.getElementById("memCount").textContent = "0 / 0";
      document.getElementById("memCaption").textContent = CAPTIONS[0];
      return;
    }
    const k = keys[((memIdx % keys.length) + keys.length) % keys.length];
    frame.innerHTML = '<img src="' + photos[k] + '" class="w-full h-full object-cover" />';
    document.getElementById("memCount").textContent = ((memIdx % keys.length) + 1) + " / " + keys.length;
    document.getElementById("memCaption").textContent = CAPTIONS[memIdx % CAPTIONS.length];
  }
  document.getElementById("prevBtn").addEventListener("click", function () { memIdx--; renderMem(); });
  document.getElementById("nextBtn").addEventListener("click", function () { memIdx++; renderMem(); });
  document.getElementById("uploadInput").addEventListener("change", function (e) {
    const files = e.target.files ? Array.from(e.target.files).slice(0, 6) : [];
    if (!files.length) return;
    let done = 0;
    const nextPhotos = {};
    files.forEach(function (f, i) {
      const r = new FileReader();
      r.onload = function () {
        nextPhotos[String(i)] = r.result;
        done += 1;
        if (done === files.length) {
          photos = Object.assign({}, photos, nextPhotos);
          try { localStorage.setItem(STORAGE_KEY, JSON.stringify(photos)); } catch (err) {}
          memIdx = 0;
          renderMem();
        }
      };
      r.readAsDataURL(f);
    });
  });

  function buildBalloons() {
    const grid = document.getElementById("balloonGrid");
    grid.innerHTML = "";
    const words = ["H", "A", "P", "P", "Y", "25"];
    let popped = 0;
    words.forEach(function (w) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "py-5 rounded-2xl bg-rose-500/80 text-white font-bold text-lg";
      b.textContent = "🎈";
      b.addEventListener("click", function () {
        if (b.dataset.popped) return;
        b.dataset.popped = "1";
        b.textContent = w;
        b.className = "py-5 rounded-2xl bg-amber-400/20 border border-[#ffd89b]/50 text-[#ffd89b] font-bold text-lg";
        popped += 1;
        document.getElementById("balloonStatus").textContent = popped + " / 6 popped";
      });
      grid.appendChild(b);
    });
  }

  document.getElementById("blowBtn").addEventListener("click", function () {
    document.querySelectorAll(".flame").forEach(function (el) { el.classList.add("out"); });
    document.getElementById("knife").classList.add("ready");
  });
  document.getElementById("cutBtn").addEventListener("click", function () {
    document.querySelectorAll(".flame").forEach(function (el) { el.classList.add("out"); });
    document.getElementById("knife").classList.add("ready", "slice");
    setTimeout(function () {
      document.getElementById("cakeWrap").classList.add("cake-cut");
      document.getElementById("clapBanner").classList.remove("hidden");
      playApplause();
    }, 500);
  });

  let typed = false;
  document.getElementById("giftBtn").addEventListener("click", function () {
    const box = document.getElementById("letterBox");
    box.classList.remove("hidden");
    if (typed) return;
    typed = true;
    box.textContent = "";
    let i = 0;
    const t = setInterval(function () {
      box.textContent += FINAL_MESSAGE.charAt(i);
      i += 1;
      if (i >= FINAL_MESSAGE.length) clearInterval(t);
    }, 22);
  });
})();
</script>
</body>
</html>
"""

HTML_PAGE = HTML_PAGE.replace("__PHOTOS_JSON__", PHOTOS_JSON).replace("__MSG_JSON__", MSG_JSON)
components.html(HTML_PAGE, height=960, scrolling=True)
_JSON__;
  const FINAL_MESSAGE = __FINAL_MESSAGE_JSON__;
  const STORAGE_KEY = "taniya_25_memories_v1";
  const CAPTIONS = [
    "Haathon Mein Haath",
    "Humara Dil, Ek Jaan",
    "Khoobsurat Mulaqat",
    "Sukoon-e-Zindagi",
    "Choodiyan & Mehndi",
    "Mera Sahara, Meri Jaan"
  ];

  let muted = false;
  let audioCtx = null;
  function getAudio() {
    if (muted) return null;
    if (!audioCtx) {
      const C = window.AudioContext || window.webkitAudioContext;
      if (C) audioCtx = new C();
    }
    if (audioCtx && audioCtx.state === "suspended") audioCtx.resume().catch(function () {});
    return audioCtx;
  }
  function playApplause() {
    const ctx = getAudio();
    if (!ctx) return;
    try {
      for (let i = 0; i < 45; i++) {
        const off = Math.random() * 3.2;
        const len = Math.floor(ctx.sampleRate * 0.08);
        const buf = ctx.createBuffer(1, len, ctx.sampleRate);
        const d = buf.getChannelData(0);
        for (let j = 0; j < len; j++) d[j] = (Math.random() * 2 - 1) * Math.pow(1 - j / len, 1.8);
        const src = ctx.createBufferSource();
        src.buffer = buf;
        const f = ctx.createBiquadFilter();
        f.type = "bandpass";
        f.frequency.setValueAtTime(1000 + Math.random() * 1400, ctx.currentTime + off);
        const g = ctx.createGain();
        g.gain.setValueAtTime(0.11, ctx.currentTime + off);
        g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + off + 0.08);
        src.connect(f); f.connect(g); g.connect(ctx.destination);
        src.start(ctx.currentTime + off);
      }
    } catch (e) {}
  }

  document.getElementById("soundBtn").addEventListener("click", function () {
    muted = !muted;
    document.getElementById("soundBtn").textContent = muted ? "Sound OFF" : "Sound ON";
  });

  const passInput = document.getElementById("passInput");
  const lockCard = document.getElementById("sec-lock");
  document.getElementById("eyeBtn").addEventListener("click", function () {
    passInput.type = passInput.type === "password" ? "text" : "password";
  });
  document.getElementById("lockForm").addEventListener("submit", function (e) {
    e.preventDefault();
    const val = (passInput.value || "").trim().toLowerCase();
    if (val === "skijan") {
      lockCard.classList.remove("active");
      document.getElementById("sec-main").classList.add("active");
      renderMem();
      buildBalloons();
    } else {
      document.getElementById("lockErr").textContent = "Oops Taniya! Ye galat hai. Phir se koshish karo!";
      lockCard.classList.remove("shake");
      void lockCard.offsetWidth;
      lockCard.classList.add("shake");
    }
  });

  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}"); } catch (e) {}
  let photos = Object.assign({}, SERVER_PHOTOS, saved);
  let memIdx = 0;

  function renderMem() {
    const keys = Object.keys(photos);
    const frame = document.getElementById("memFrame");
    if (!keys.length) {
      frame.innerHTML = '<div class="text-xs text-rose-100/70 p-4 text-center">No photos loaded yet</div>';
      document.getElementById("memCount").textContent = "0 / 0";
      document.getElementById("memCaption").textContent = CAPTIONS[0];
      return;
    }
    const k = keys[((memIdx % keys.length) + keys.length) % keys.length];
    frame.innerHTML = '<img src="' + photos[k] + '" class="w-full h-full object-cover" />';
    document.getElementById("memCount").textContent = ((memIdx % keys.length) + 1) + " / " + keys.length;
    document.getElementById("memCaption").textContent = CAPTIONS[memIdx % CAPTIONS.length];
  }
  document.getElementById("prevBtn").addEventListener("click", function () { memIdx--; renderMem(); });
  document.getElementById("nextBtn").addEventListener("click", function () { memIdx++; renderMem(); });
  document.getElementById("uploadInput").addEventListener("change", function (e) {
    const files = e.target.files ? Array.from(e.target.files).slice(0, 6) : [];
    if (!files.length) return;
    let done = 0;
    const nextPhotos = {};
    files.forEach(function (f, i) {
      const r = new FileReader();
      r.onload = function () {
        nextPhotos[String(i)] = r.result;
        done += 1;
        if (done === files.length) {
          photos = Object.assign({}, photos, nextPhotos);
          try { localStorage.setItem(STORAGE_KEY, JSON.stringify(photos)); } catch (err) {}
          memIdx = 0;
          renderMem();
        }
      };
      r.readAsDataURL(f);
    });
  });

  function buildBalloons() {
    const grid = document.getElementById("balloonGrid");
    grid.innerHTML = "";
    const words = ["H", "A", "P", "P", "Y", "25"];
    let popped = 0;
    words.forEach(function (w) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "py-5 rounded-2xl bg-rose-500/80 text-white font-bold text-lg";
      b.textContent = "🎈";
      b.addEventListener("click", function () {
        if (b.dataset.popped) return;
        b.dataset.popped = "1";
        b.textContent = w;
        b.className = "py-5 rounded-2xl bg-amber-400/20 border border-[#ffd89b]/50 text-[#ffd89b] font-bold text-lg";
        popped += 1;
        document.getElementById("balloonStatus").textContent = popped + " / 6 popped";
      });
      grid.appendChild(b);
    });
  }

  document.getElementById("blowBtn").addEventListener("click", function () {
    document.querySelectorAll(".flame").forEach(function (el) { el.classList.add("out"); });
    document.getElementById("knife").classList.add("ready");
  });
  document.getElementById("cutBtn").addEventListener("click", function () {
    document.querySelectorAll(".flame").forEach(function (el) { el.classList.add("out"); });
    document.getElementById("knife").classList.add("ready", "slice");
    setTimeout(function () {
      document.getElementById("cakeWrap").classList.add("cake-cut");
      document.getElementById("clapBanner").classList.remove("hidden");
      playApplause();
    }, 500);
  });

  let typed = false;
  document.getElementById("giftBtn").addEventListener("click", function () {
    const box = document.getElementById("letterBox");
    box.classList.remove("hidden");
    if (typed) return;
    typed = true;
    box.textContent = "";
    let i = 0;
    const t = setInterval(function () {
      box.textContent += FINAL_MESSAGE.charAt(i);
      i += 1;
      if (i >= FINAL_MESSAGE.length) clearInterval(t);
    }, 22);
  });
})();
</script>
</body>
</html>
"""

HTML_APP = HTML_APP.replace("__PRELOADED_PHOTOS_JSON__", PRELOADED_PHOTOS_JSON)
HTML_APP = HTML_APP.replace("__FINAL_MESSAGE_JSON__", FINAL_MESSAGE_JSON)

components.html(HTML_APP, height=960, scrolling=True)
AGE = __FINAL_MESSAGE_JSON__;
  const STORAGE_KEY = "taniya_25_memories_v1";
  const CAPTIONS = [
    "Haathon Mein Haath ❤️",
    "Humara Dil, Ek Jaan 💕",
    "Khoobsurat Mulaqat 🌸",
    "Sukoon-e-Zindagi 🥹❤️",
    "Choodiyan & Mehndi 😘",
    "Mera Sahara, Meri Jaan ♾️❤️"
  ];

  let muted = false;
  let audioCtx = null;
  function getAudio() {
    if (muted) return null;
    if (!audioCtx) {
      const C = window.AudioContext || window.webkitAudioContext;
      if (C) audioCtx = new C();
    }
    if (audioCtx && audioCtx.state === "suspended") audioCtx.resume().catch(() => {});
    return audioCtx;
  }
  function playApplause() {
    const ctx = getAudio();
    if (!ctx) return;
    try {
      for (let i = 0; i < 45; i++) {
        const off = Math.random() * 3.2;
        const len = Math.floor(ctx.sampleRate * 0.08);
        const buf = ctx.createBuffer(1, len, ctx.sampleRate);
        const d = buf.getChannelData(0);
        for (let j = 0; j < len; j++) d[j] = (Math.random() * 2 - 1) * Math.pow(1 - j / len, 1.8);
        const src = ctx.createBufferSource();
        src.buffer = buf;
        const f = ctx.createBiquadFilter();
        f.type = "bandpass";
        f.frequency.setValueAtTime(1000 + Math.random() * 1400, ctx.currentTime + off);
        const g = ctx.createGain();
        g.gain.setValueAtTime(0.11, ctx.currentTime + off);
        g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + off + 0.08);
        src.connect(f); f.connect(g); g.connect(ctx.destination);
        src.start(ctx.currentTime + off);
      }
    } catch (e) {}
  }

  document.getElementById("soundBtn").addEventListener("click", () => {
    muted = !muted;
    document.getElementById("soundBtn").textContent = muted ? "🔇 Muted" : "🔊 Sound";
  });

  const passInput = document.getElementById("passInput");
  document.getElementById("eyeBtn").addEventListener("click", () => {
    passInput.type = passInput.type === "password" ? "text" : "password";
  });
  document.getElementById("lockForm").addEventListener("submit", (e) => {
    e.preventDefault();
    const val = (passInput.value || "").trim().toLowerCase();
    if (val === "skijan") {
      document.getElementById("sec-lock").classList.remove("active");
      document.getElementById("sec-main").classList.add("active");
      renderMem();
      buildBalloons();
    } else {
      document.getElementById("lockErr").textContent = "Oops Taniya! Ye galat hai 🥺 Phir se koshish karo! 💕";
    }
  });

  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}"); } catch (e) {}
  let photos = Object.assign({}, SERVER_PHOTOS, saved);
  let memIdx = 0;

  function renderMem() {
    const keys = Object.keys(photos);
    const frame = document.getElementById("memFrame");
    if (!keys.length) {
      frame.innerHTML = '<div class="text-xs text-rose-100/70 p-4 text-center">No photos loaded yet</div>';
      document.getElementById("memCount").textContent = "0 / 0";
      document.getElementById("memCaption").textContent = CAPTIONS[0];
      return;
    }
    const k = keys[((memIdx % keys.length) + keys.length) % keys.length];
    frame.innerHTML = '<img src="' + photos[k] + '" class="w-full h-full object-cover" />';
    document.getElementById("memCount").textContent = ((memIdx % keys.length) + 1) + " / " + keys.length;
    document.getElementById("memCaption").textContent = CAPTIONS[memIdx % CAPTIONS.length];
  }
  document.getElementById("prevBtn").addEventListener("click", () => { memIdx--; renderMem(); });
  document.getElementById("nextBtn").addEventListener("click", () => { memIdx++; renderMem(); });
  document.getElementById("uploadInput").addEventListener("change", (e) => {
    const files = e.target.files ? Array.from(e.target.files).slice(0, 6) : [];
    if (!files.length) return;
    let done = 0;
    const nextPhotos = {};
    files.forEach((f, i) => {
      const r = new FileReader();
      r.onload = () => {
        nextPhotos[String(i)] = r.result;
        if (++done === files.length) {
          photos = Object.assign({}, photos, nextPhotos);
          try { localStorage.setItem(STORAGE_KEY, JSON.stringify(photos)); } catch (err) {}
          memIdx = 0;
          renderMem();
        }
      };
      r.readAsDataURL(f);
    });
  });

  function buildBalloons() {
    const grid = document.getElementById("balloonGrid");
    grid.innerHTML = "";
    const words = ["H", "A", "P", "P", "Y", "❤️"];
    let popped = 0;
    words.forEach((w) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "py-5 rounded-2xl bg-rose-500/80 text-white font-bold text-lg";
      b.textContent = "🎈";
      b.addEventListener("click", () => {
        if (b.dataset.popped) return;
        b.dataset.popped = "1";
        b.textContent = w;
        b.className = "py-5 rounded-2xl bg-amber-400/20 border border-[#ffd89b]/50 text-[#ffd89b] font-bold text-lg";
        popped++;
        document.getElementById("balloonStatus").textContent = popped + " / 6 popped";
      });
      grid.appendChild(b);
    });
  }

  document.getElementById("blowBtn").addEventListener("click", () => {
    document.querySelectorAll(".flame").forEach((el) => el.classList.add("out"));
    document.getElementById("knife").classList.add("ready");
  });
  document.getElementById("cutBtn").addEventListener("click", () => {
    document.querySelectorAll(".flame").forEach((el) => el.classList.add("out"));
    document.getElementById("knife").classList.add("ready", "slice");
    setTimeout(() => {
      document.getElementById("cakeWrap").classList.add("cake-cut");
      document.getElementById("clapBanner").classList.remove("hidden");
      playApplause();
    }, 500);
  });

  let typed = false;
  document.getElementById("giftBtn").addEventListener("click", () => {
    const box = document.getElementById("letterBox");
    box.classList.remove("hidden");
    if (typed) return;
    typed = true;
    box.textContent = "";
    let i = 0;
    const t = setInterval(() => {
      box.textContent += FINAL_MESSAGE.charAt(i++);
      if (i >= FINAL_MESSAGE.length) clearInterval(t);
    }, 22);
  });
})();
</script>
</body>
</html>
"""

HTML_APP = HTML_APP.replace("__PRELOADED_PHOTOS_JSON__", PRELOADED_PHOTOS_JSON)
HTML_APP = HTML_APP.replace("__FINAL_MESSAGE_JSON__", FINAL_MESSAGE_JSON)

components.html(HTML_APP, height=960, scrolling=True)
text-xs font-medium text-rose-200 min-h-[20px]"></p>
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
