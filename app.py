import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="4 January • Happy 25th Birthday Taniya",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hide Streamlit chrome so it feels like a standalone app link
st.markdown(
    """
    <style>
        #MainMenu, header, footer, .stDeployButton {display: none !important;}
        .block-container {padding: 0 !important; margin: 0 !important; max-width: 100% !important;}
        iframe {border: none !important; width: 100vw !important; height: 100vh !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

HTML_APP = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<title>4 January • Happy 25th Birthday Taniya</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
  :root {
    --bg-1: #12060e;
    --bg-2: #260b1c;
    --rose: #ff4d8d;
    --rose-soft: #ff9ebb;
    --gold: #f5c77e;
    --glass: rgba(255, 255, 255, 0.08);
    --border: rgba(255, 200, 220, 0.22);
    --text: #fff7fa;
    --muted: #f2c8d8;
  }
  * { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
  html, body {
    margin: 0; padding: 0; min-height: 100%;
    background: radial-gradient(circle at top, #3b1029 0%, var(--bg-2) 45%, var(--bg-1) 100%);
    color: var(--text); font-family: 'Poppins', sans-serif; overflow-x: hidden;
  }
  #fxCanvas {
    position: fixed; inset: 0; width: 100%; height: 100%;
    pointer-events: none; z-index: 1;
  }
  .app {
    position: relative; z-index: 2; max-width: 520px; margin: 0 auto;
    min-height: 100vh; padding: 20px 16px 48px; display: flex; flex-direction: column;
  }
  .topbar {
    display: flex; align-items: center; justify-content: space-between;
    gap: 8px; margin-bottom: 14px;
  }
  .badge {
    background: var(--glass); border: 1px solid var(--border);
    padding: 6px 12px; border-radius: 999px; font-size: 12px; color: var(--gold);
    backdrop-filter: blur(10px);
  }
  .icon-btn {
    background: var(--glass); border: 1px solid var(--border); color: var(--text);
    padding: 7px 12px; border-radius: 999px; font-size: 12px; cursor: pointer;
    backdrop-filter: blur(10px);
  }
  .card {
    background: var(--glass); border: 1px solid var(--border);
    border-radius: 24px; padding: 24px 20px; backdrop-filter: blur(16px);
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.45); position: relative;
  }
  h1, h2, h3 { font-family: 'Playfair Display', serif; margin: 0 0 8px; }
  .subtitle { color: var(--muted); font-size: 13px; margin: 0 0 18px; line-height: 1.5; }
  .lock-icon {
    width: 72px; height: 72px; margin: 0 auto 14px; border-radius: 22px;
    background: linear-gradient(135deg, rgba(245,199,126,0.25), rgba(255,77,141,0.3));
    border: 1px solid rgba(245,199,126,0.45); display: grid; place-items: center;
    font-size: 34px; box-shadow: 0 10px 30px rgba(255,77,141,0.25);
  }
  .input-wrap { position: relative; margin-bottom: 12px; }
  .input-wrap input {
    width: 100%; padding: 14px 46px 14px 16px; border-radius: 16px;
    border: 1px solid var(--border); background: rgba(12, 4, 9, 0.65);
    color: var(--text); font-size: 15px; outline: none;
  }
  .eye-btn {
    position: absolute; right: 10px; top: 50%; transform: translateY(-50%);
    background: none; border: none; color: var(--muted); font-size: 18px; cursor: pointer;
  }
  .btn {
    width: 100%; padding: 13px 18px; border-radius: 16px; border: none;
    background: linear-gradient(135deg, #ff4d8d, #d9266d);
    color: #fff; font-weight: 600; font-size: 15px; cursor: pointer;
    box-shadow: 0 10px 26px rgba(255, 77, 141, 0.35);
  }
  .btn.secondary {
    background: rgba(255,255,255,0.1); border: 1px solid var(--border);
    box-shadow: none; margin-top: 10px;
  }
  .shake { animation: shake 0.45s ease; }
  @keyframes shake {
    0%,100% { transform: translateX(0); }
    20% { transform: translateX(-10px) rotate(-1.5deg); }
    40% { transform: translateX(10px) rotate(1.5deg); }
    60% { transform: translateX(-8px); }
    80% { transform: translateX(8px); }
  }
  .err-msg {
    min-height: 24px; color: #ffb3cc; font-size: 13px; text-align: center;
    margin-top: 10px; font-weight: 500;
  }
  .float-emoji {
    position: fixed; pointer-events: none; z-index: 50; font-size: 26px;
    animation: popFloat 1.15s ease-out forwards;
  }
  @keyframes popFloat {
    0% { opacity: 1; transform: translate(-50%, 0) scale(0.6); }
    100% { opacity: 0; transform: translate(-50%, -110px) scale(1.35); }
  }
  .stage { display: none; }
  .stage.active { display: block; animation: fadeIn 0.45s ease; }
  @keyframes fadeIn {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
  }
  .steps-bar {
    display: flex; gap: 6px; margin-bottom: 14px;
  }
  .step-pill {
    flex: 1; text-align: center; padding: 7px 4px; border-radius: 12px;
    font-size: 11px; background: rgba(255,255,255,0.06); border: 1px solid var(--border);
    color: var(--muted);
  }
  .step-pill.active {
    background: linear-gradient(135deg, rgba(255,77,141,0.35), rgba(245,199,126,0.25));
    color: #fff; border-color: var(--gold); font-weight: 600;
  }
  .flip-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin: 14px 0; }
  .flip-card {
    height: 116px; perspective: 800px; cursor: pointer;
  }
  .flip-inner {
    position: relative; width: 100%; height: 100%; transition: transform 0.6s;
    transform-style: preserve-3d;
  }
  .flip-card.flipped .flip-inner { transform: rotateY(180deg); }
  .flip-face {
    position: absolute; inset: 0; backface-visibility: hidden; border-radius: 18px;
    padding: 12px; display: flex; flex-direction: column; align-items: center;
    justify-content: center; text-align: center; border: 1px solid var(--border);
  }
  .flip-front { background: rgba(255,255,255,0.07); font-size: 13px; color: var(--gold); }
  .flip-back {
    background: linear-gradient(135deg, rgba(255,77,141,0.28), rgba(45,10,32,0.9));
    transform: rotateY(180deg); font-size: 12px; line-height: 1.4;
  }
  #gameArena {
    position: relative; height: 270px; border-radius: 20px; overflow: hidden;
    background: radial-gradient(circle at center, rgba(255,77,141,0.18), rgba(10,3,8,0.85));
    border: 1px solid var(--border); touch-action: none; margin-bottom: 12px;
  }
  .falling-item {
    position: absolute; font-size: 28px; cursor: pointer; user-select: none;
    filter: drop-shadow(0 4px 10px rgba(255,77,141,0.45));
  }
  .scratch-box {
    position: relative; height: 120px; border-radius: 18px; overflow: hidden;
    border: 1px solid var(--gold); margin: 12px 0;
  }
  .scratch-under {
    position: inset; width: 100%; height: 100%; display: flex; align-items: center;
    justify-content: center; text-align: center; padding: 14px;
    background: linear-gradient(135deg, #3a0d25, #1b0612); color: var(--gold);
    font-weight: 600; font-size: 14px;
  }
  #scratchCanvas { position: absolute; inset: 0; width: 100%; height: 100%; touch-action: none; }
  .balloons-box {
    display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin: 16px 0;
  }
  .balloon {
    height: 104px; border-radius: 50% 50% 46% 46%; display: flex; flex-direction: column;
    align-items: center; justify-content: center; font-weight: 600; font-size: 12px;
    cursor: pointer; transition: transform 0.2s, opacity 0.35s;
    box-shadow: inset -8px -10px 18px rgba(0,0,0,0.28), 0 10px 20px rgba(0,0,0,0.3);
  }
  .balloon:active { transform: scale(0.92); }
  .balloon.popped { opacity: 0; transform: scale(1.45); pointer-events: none; }
  .cake-stage {
    position: relative; margin: 16px auto; width: 250px; height: 240px;
    display: flex; flex-direction: column; align-items: center; justify-content: flex-end;
  }
  .candle-aura {
    position: absolute; top: 10px; width: 140px; height: 70px; border-radius: 50%;
    background: radial-gradient(circle, rgba(255,214,120,0.55), transparent 70%);
    transition: opacity 0.5s; pointer-events: none;
  }
  .candles { display: flex; gap: 14px; margin-bottom: 4px; z-index: 3; }
  .candle {
    width: 10px; height: 34px; border-radius: 4px; position: relative;
    background: repeating-linear-gradient(45deg, #fff, #fff 5px, #ff4d8d 5px, #ff4d8d 10px);
  }
  .flame {
    position: absolute; top: -16px; left: 50%; transform: translateX(-50%);
    width: 12px; height: 18px; border-radius: 50% 50% 50% 50% / 65% 65% 35% 35%;
    background: radial-gradient(circle at 50% 70%, #fff7b2, #ff9900 65%, #ff3b6b);
    box-shadow: 0 0 16px #ffbe44; animation: flicker 0.25s infinite alternate;
  }
  .flame.out { display: none; }
  .smoke {
    position: absolute; top: -22px; left: 50%; transform: translateX(-50%);
    font-size: 14px; opacity: 0; pointer-events: none;
  }
  .smoke.rise { animation: smokeUp 1.8s ease-out forwards; }
  @keyframes smokeUp {
    0% { opacity: 0.85; transform: translate(-50%, 0) scale(0.8); }
    100% { opacity: 0; transform: translate(-50%, -55px) scale(1.7); }
  }
  @keyframes flicker {
    from { transform: translateX(-50%) scale(0.95) rotate(-2deg); }
    to { transform: translateX(-50%) scale(1.08) rotate(3deg); }
  }
  .cake-body {
    width: 210px; border-radius: 18px 18px 12px 12px; overflow: hidden;
    position: relative; box-shadow: 0 14px 30px rgba(0,0,0,0.45);
  }
  .tier-top {
    height: 54px; background: linear-gradient(180deg, #ffd6e6, #f59ab9);
    border-bottom: 4px dashed #fff5f8; display: flex; align-items: center;
    justify-content: center; color: #5b1133; font-weight: 700; font-size: 13px;
  }
  .tier-mid {
    height: 56px; background: linear-gradient(180deg, #8b264d, #5c1330);
    border-bottom: 4px solid #f5c77e; display: flex; align-items: center;
    justify-content: center; color: #ffe8c2; font-size: 12px;
  }
  .tier-bot {
    height: 58px; background: linear-gradient(180deg, #4b0d26, #2b0616);
    display: flex; align-items: center; justify-content: center; color: var(--gold); font-size: 12px;
  }
  .cut-line {
    position: absolute; top: 0; bottom: 0; left: 58%; width: 3px;
    background: linear-gradient(to bottom, #fff, #ffd27d, transparent);
    opacity: 0; transition: opacity 0.4s;
  }
  .cut-line.show { opacity: 1; }
  .knife {
    position: absolute; right: 10px; top: 16px; font-size: 38px;
    transform: rotate(-35deg); transition: transform 0.7s ease, top 0.7s ease;
    pointer-events: none; z-index: 6;
  }
  .knife.slice { top: 145px; transform: rotate(-65deg) translateX(-45px); }
  .slice-card {
    display: none; margin-top: 10px; padding: 12px; border-radius: 16px;
    background: rgba(245,199,126,0.14); border: 1px solid var(--gold);
    text-align: center; font-size: 13px;
  }
  .gift-box {
    width: 112px; height: 112px; margin: 16px auto; border-radius: 20px;
    background: linear-gradient(135deg, #ff4d8d, #b51754); border: 2px solid var(--gold);
    display: grid; place-items: center; font-size: 48px; cursor: pointer;
    box-shadow: 0 14px 35px rgba(255,77,141,0.4); transition: transform 0.3s;
  }
  .gift-box:hover { transform: scale(1.06); }
  .letter-box {
    display: none; margin-top: 14px; padding: 18px; border-radius: 20px;
    background: rgba(15, 4, 11, 0.72); border: 1px solid rgba(245,199,126,0.35);
    white-space: pre-line; line-height: 1.75; font-size: 14px; color: #fff4f8;
  }
  .clap-banner {
    display: none; margin-top: 12px; padding: 12px; border-radius: 16px;
    background: linear-gradient(135deg, rgba(245,199,126,0.22), rgba(255,77,141,0.28));
    border: 1px solid var(--gold); text-align: center; font-weight: 600;
  }
</style>
</head>
<body>
<canvas id="fxCanvas"></canvas>
<div class="app">
  <div class="topbar">
    <div class="badge">4 January • Taniya (25)</div>
    <button class="icon-btn" id="soundBtn" onclick="toggleSound()">🔊 Sound ON</button>
  </div>

  <!-- LOCK SCREEN -->
  <section class="card stage active" id="lockStage">
    <div class="lock-icon">🔐</div>
    <h1 style="text-align:center;">Secret Surprise</h1>
    <p class="subtitle" style="text-align:center;">Hint: Special Name 💕</p>
    <form onsubmit="unlockApp(event)">
      <div class="input-wrap">
        <input type="password" id="passInput" placeholder="Enter secret code..." autocomplete="off" />
        <button type="button" class="eye-btn" onclick="togglePass()">👁️</button>
      </div>
      <button type="submit" class="btn">Unlock Surprise ✨</button>
    </form>
    <div class="err-msg" id="errMsg"></div>
  </section>

  <!-- MAIN EXPERIENCE -->
  <section class="stage" id="mainStage">
    <div class="steps-bar">
      <div class="step-pill active" id="pill-love">1. Love</div>
      <div class="step-pill" id="pill-game">2. Game</div>
      <div class="step-pill" id="pill-balloons">3. Balloons</div>
      <div class="step-pill" id="pill-cake">4. Cake</div>
      <div class="step-pill" id="pill-finale">5. Finale</div>
    </div>

    <!-- STAGE 1: LOVE CARDS -->
    <div class="card stage active" id="stage-love">
      <h2>Happy 25th Birthday, Taniya 🌹</h2>
      <p class="subtitle">Tap each card to reveal a little piece of my heart.</p>
      <div class="flip-grid">
        <div class="flip-card" onclick="this.classList.toggle('flipped'); chime();">
          <div class="flip-inner">
            <div class="flip-face flip-front">💌 Card 1</div>
            <div class="flip-face flip-back">Tum meri zindagi ki sab se khoobsurat dua ho ❤️</div>
          </div>
        </div>
        <div class="flip-card" onclick="this.classList.toggle('flipped'); chime();">
          <div class="flip-inner">
            <div class="flip-face flip-front">✨ Card 2</div>
            <div class="flip-face flip-back">25 saal ki chandni aur meri har khushi ki wajah ✨</div>
          </div>
        </div>
        <div class="flip-card" onclick="this.classList.toggle('flipped'); chime();">
          <div class="flip-inner">
            <div class="flip-face flip-front">👑 Card 3</div>
            <div class="flip-face flip-back">Meri duniya, mera sukoon, meri jaan Taniya 👑</div>
          </div>
        </div>
        <div class="flip-card" onclick="this.classList.toggle('flipped'); chime();">
          <div class="flip-inner">
            <div class="flip-face flip-front">♾️ Card 4</div>
            <div class="flip-face flip-back">Har janam mein sirf tumhara saath chahiye ♾️</div>
          </div>
        </div>
      </div>
      <button class="btn" onclick="goStage('game')">Next: Love Game 🎮</button>
    </div>

    <!-- STAGE 2: LOVE HEART CATCHER + SCRATCH CARD (NO MEMORIES) -->
    <div class="card stage" id="stage-game">
      <h2>Love Heart Catcher 💖</h2>
      <p class="subtitle">Catch <b>25</b> hearts/roses/stars before time runs out!</p>
      <div style="display:flex;justify-content:space-between;margin-bottom:8px;font-size:13px;">
        <span>Score: <b id="scoreVal">0</b> / 25</span>
        <span>Time: <b id="timeVal">30</b>s</span>
      </div>
      <div id="gameArena"></div>

      <h3 style="margin-top:14px;">Scratch Your Golden Wish 🪙</h3>
      <div class="scratch-box">
        <div class="scratch-under">🎁 Aaj ka sab se bara gift: Meri poori zindagi sirf tumhari! ❤️</div>
        <canvas id="scratchCanvas"></canvas>
      </div>
      <button class="btn" id="gameNextBtn" onclick="goStage('balloons')">Continue to Step 1: Pop Balloons 🎈</button>
    </div>

    <!-- FINALE STEP 1: POP BALLOONS -->
    <div class="card stage" id="stage-balloons">
      <h2>Step 1 of 3: Pop Balloons 🎈</h2>
      <p class="subtitle">Tap all 6 balloons one by one!</p>
      <div class="balloons-box" id="balloonsBox"></div>
      <button class="btn" id="balloonNextBtn" style="display:none;" onclick="goStage('cake')">Step 2: Realistic Cake Cutting 🎂</button>
    </div>

    <!-- FINALE STEP 2: REALISTIC CAKE CUTTING + TALIYAN -->
    <div class="card stage" id="stage-cake">
      <h2>Step 2 of 3: Cake Cutting 🎂</h2>
      <p class="subtitle">First blow out the candles, then slice the cake for taliyan!</p>
      <div class="cake-stage">
        <div class="candle-aura" id="candleAura"></div>
        <div class="knife" id="knife">🔪</div>
        <div class="candles">
          <div class="candle"><div class="flame"></div><div class="smoke">💨</div></div>
          <div class="candle"><div class="flame"></div><div class="smoke">💨</div></div>
          <div class="candle"><div class="flame"></div><div class="smoke">💨</div></div>
        </div>
        <div class="cake-body">
          <div class="tier-top">25 • TANIYA</div>
          <div class="tier-mid">Velvet Rose Cream</div>
          <div class="tier-bot">4 January</div>
          <div class="cut-line" id="cutLine"></div>
        </div>
      </div>
      <button class="btn" id="blowBtn" onclick="blowCandles()">💨 Blow Out Candles</button>
      <button class="btn secondary" id="cutBtn" onclick="cutCake()">🔪 Slice Cake Realistic</button>
      <div class="slice-card" id="sliceCard">🍰 Soft sponge & cream slice revealed! Yum!</div>
      <div class="clap-banner" id="clapBanner">👏🎉 Yayyy! Happy 25th Birthday Taniya! 🎉👏</div>
      <button class="btn" id="cakeNextBtn" style="display:none;margin-top:12px;" onclick="goStage('finale')">Step 3: Open Final Gift & Letter 🎁</button>
    </div>

    <!-- FINALE STEP 3: GIFT BOX & TYPEWRITER MESSAGE -->
    <div class="card stage" id="stage-finale">
      <h2>Step 3 of 3: Final Surprise 🎁</h2>
      <p class="subtitle">Tap the luxury gift box to read my heart.</p>
      <div class="gift-box" id="giftBox" onclick="openGift()">🎁</div>
      <div class="letter-box" id="letterBox"></div>
    </div>
  </section>
</div>

<script>
const FINAL_MESSAGE = `❤️🌹 Happy Birthday Meri Mohabbat, Meri Jaan! ❤️

Tum sirf meri wife nahi, meri zindagi ki sab se khoobsurat dua, mere dil ka sukoon aur meri har khushi ki wajah ho. ❤️

Meri bas itni si khwahish hai ke tumhari zindagi ka har din meri mohabbat se roshan rahe. Main har janam mein tumhein hi apni humsafar banana chahunga. 🥹❤️

Tumhari muskurahat meri duniya hai, tumhara saath meri jannat aur tumhari mohabbat meri sab se qeemti daulat hai.

I LOVE YOU BEYOND WORDS, MERI JAAN! ❤️😘

Aaj tumhara birthday hai, lekin gift mujhe mila hai — woh gift tum ho, jo meri zindagi mein ho. 💋

Hamesha meri rehna, kyun ke mera dil sirf tumhara hai. ❤️♾️`;

let soundOn = true;
let audioCtx = null;
function getCtx() {
  if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
  if (audioCtx.state === "suspended") audioCtx.resume();
  return audioCtx;
}
function toggleSound() {
  soundOn = !soundOn;
  document.getElementById("soundBtn").textContent = soundOn ? "🔊 Sound ON" : "🔇 Sound OFF";
}
function chime(freq = 660, dur = 0.14) {
  if (!soundOn) return;
  try {
    const ctx = getCtx(), o = ctx.createOscillator(), g = ctx.createGain();
    o.type = "sine"; o.frequency.value = freq;
    g.gain.setValueAtTime(0.12, ctx.currentTime);
    g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + dur);
    o.connect(g); g.connect(ctx.destination); o.start(); o.stop(ctx.currentTime + dur);
  } catch(e) {}
}
function boop() {
  if (!soundOn) return;
  try {
    const ctx = getCtx(), o = ctx.createOscillator(), g = ctx.createGain();
    o.type = "triangle";
    o.frequency.setValueAtTime(240, ctx.currentTime);
    o.frequency.exponentialRampToValueAtTime(120, ctx.currentTime + 0.22);
    g.gain.setValueAtTime(0.16, ctx.currentTime);
    g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.24);
    o.connect(g); g.connect(ctx.destination); o.start(); o.stff);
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
