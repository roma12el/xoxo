import streamlit as st
import time
import random

st.set_page_config(
    page_title="Joyeux Anniversaire Imad 🎂",
    page_icon="🎂",
    layout="centered"
)

# ─── CSS & animations ───────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Poppins:wght@400;600&display=swap');

html, body, [class*="css"] {
    background: #1a0010 !important;
    color: #fff;
    font-family: 'Poppins', sans-serif;
}

/* confetti canvas */
#confetti-canvas {
    position: fixed; top: 0; left: 0;
    width: 100%; height: 100%;
    pointer-events: none; z-index: 9999;
}

/* titre */
.title {
    font-family: 'Dancing Script', cursive;
    font-size: 3.2rem;
    text-align: center;
    background: linear-gradient(135deg, #ff6ec7, #ffb347, #ff6ec7);
    background-size: 200%;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shimmer 3s linear infinite;
    margin-bottom: 0;
}
@keyframes shimmer { 0%{background-position:0%} 100%{background-position:200%} }

.subtitle {
    text-align: center;
    color: #ffb3de;
    font-size: 1.1rem;
    margin-top: 4px;
    letter-spacing: 2px;
}

/* ── GÂTEAU ── */
.cake-wrap {
    display: flex; justify-content: center; margin: 30px 0 10px;
}
.cake-svg { filter: drop-shadow(0 0 30px #ff69b4aa); }

/* bougies qui clignotent */
@keyframes flicker {
    0%,100%{opacity:1; transform:scaleY(1) translateX(0)}
    25%{opacity:.8; transform:scaleY(.92) translateX(1px)}
    50%{opacity:1; transform:scaleY(1.05) translateX(-1px)}
    75%{opacity:.85; transform:scaleY(.95) translateX(0)}
}
.flame { animation: flicker 0.9s ease-in-out infinite; transform-origin: bottom center; }
.flame:nth-child(2){animation-delay:.3s}
.flame:nth-child(3){animation-delay:.6s}

/* halo de lumière */
@keyframes glow-pulse {
    0%,100%{opacity:.35} 50%{opacity:.7}
}
.candle-glow { animation: glow-pulse 1.5s ease-in-out infinite; }

/* ── CARTES DE RAISONS ── */
.cards-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 16px;
    margin: 24px 0;
}
.card {
    background: linear-gradient(135deg, #2d0030, #4a0040);
    border: 1px solid #ff69b455;
    border-radius: 18px;
    padding: 20px 18px;
    text-align: center;
    transition: transform .25s, box-shadow .25s;
    cursor: default;
}
.card:hover {
    transform: translateY(-6px);
    box-shadow: 0 12px 32px #ff69b455;
}
.card-emoji { font-size: 2rem; margin-bottom: 8px; }
.card-text { color: #ffd6f0; font-size: .95rem; line-height: 1.5; }

/* ── MESSAGE CENTRAL ── */
.love-box {
    background: linear-gradient(135deg, #3d0035, #1a0010);
    border: 2px solid #ff69b4;
    border-radius: 24px;
    padding: 32px 28px;
    text-align: center;
    margin: 24px 0;
    box-shadow: 0 0 60px #ff69b433;
}
.love-box p {
    font-family: 'Dancing Script', cursive;
    font-size: 1.6rem;
    color: #ff9de2;
    line-height: 1.7;
    margin: 0;
}

/* ── BOUTON ── */
.stButton>button {
    background: linear-gradient(135deg, #e91e8c, #ff6b35) !important;
    color: white !important;
    border: none !important;
    border-radius: 50px !important;
    padding: 14px 40px !important;
    font-size: 1.1rem !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
    transition: transform .2s, box-shadow .2s !important;
    width: 100%;
}
.stButton>button:hover {
    transform: scale(1.05) !important;
    box-shadow: 0 8px 24px #e91e8c66 !important;
}

/* âge badge */
.age-badge {
    display: inline-block;
    background: linear-gradient(135deg,#ff6ec7,#ffb347);
    color: #1a0010;
    font-weight: 700;
    font-size: 1.05rem;
    border-radius: 50px;
    padding: 6px 22px;
    margin: 12px auto;
    letter-spacing: 1px;
}
.center { text-align: center; }

hr.fancy {
    border: none;
    height: 2px;
    background: linear-gradient(90deg, transparent, #ff69b4, transparent);
    margin: 28px 0;
}
</style>

<!-- confetti canvas -->
<canvas id="confetti-canvas"></canvas>

<script>
// ── confetti ──────────────────────────────────────────────────────
const canvas = document.getElementById('confetti-canvas');
const ctx = canvas.getContext('2d');
canvas.width = window.innerWidth;
canvas.height = window.innerHeight;
window.addEventListener('resize', () => { canvas.width=window.innerWidth; canvas.height=window.innerHeight; });

const colors = ['#ff6ec7','#ffb347','#ff4d6d','#ffd700','#c77dff','#48cae4'];
let pieces = Array.from({length:160}, () => ({
    x: Math.random()*canvas.width,
    y: Math.random()*canvas.height - canvas.height,
    w: 8 + Math.random()*8,
    h: 4 + Math.random()*4,
    color: colors[Math.floor(Math.random()*colors.length)],
    rot: Math.random()*360,
    rotSpeed: (Math.random()-0.5)*4,
    speed: 1.5 + Math.random()*2.5,
    drift: (Math.random()-0.5)*1.2,
    opacity: 0.8+Math.random()*0.2
}));

function drawConfetti(){
    ctx.clearRect(0,0,canvas.width,canvas.height);
    pieces.forEach(p => {
        ctx.save();
        ctx.globalAlpha = p.opacity;
        ctx.translate(p.x + p.w/2, p.y + p.h/2);
        ctx.rotate(p.rot * Math.PI/180);
        ctx.fillStyle = p.color;
        ctx.fillRect(-p.w/2, -p.h/2, p.w, p.h);
        ctx.restore();
        p.y += p.speed; p.x += p.drift; p.rot += p.rotSpeed;
        if(p.y > canvas.height){ p.y=-20; p.x=Math.random()*canvas.width; }
    });
    requestAnimationFrame(drawConfetti);
}
drawConfetti();
</script>
""", unsafe_allow_html=True)

# ─── TITRE ───────────────────────────────────────────────────────────
st.markdown('<h1 class="title">🎂 Joyeux Anniversaire Imad ! 🎂</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">✨ 23 ans de bonheur dans ma vie ✨</p>', unsafe_allow_html=True)

# ─── GÂTEAU SVG ANIMÉ ────────────────────────────────────────────────
st.markdown("""
<div class="cake-wrap">
<svg class="cake-svg" width="260" height="280" viewBox="0 0 260 280" xmlns="http://www.w3.org/2000/svg">

  <!-- lueur des bougies -->
  <ellipse class="candle-glow" cx="80" cy="90" rx="30" ry="18" fill="#ffb34755" />
  <ellipse class="candle-glow" cx="130" cy="78" rx="30" ry="18" fill="#ff6ec755" />
  <ellipse class="candle-glow" cx="180" cy="90" rx="30" ry="18" fill="#ffb34755" />

  <!-- assiette -->
  <ellipse cx="130" cy="248" rx="110" ry="16" fill="#2d0030" opacity=".6"/>

  <!-- étages du gâteau -->
  <!-- étage bas -->
  <rect x="20" y="190" width="220" height="55" rx="12" fill="#c0006e"/>
  <ellipse cx="130" cy="190" rx="110" ry="14" fill="#e0008a"/>
  <!-- décor bas : points blancs -->
  <circle cx="50" cy="215" r="5" fill="#fff" opacity=".5"/>
  <circle cx="80" cy="228" r="4" fill="#fff" opacity=".4"/>
  <circle cx="110" cy="210" r="5" fill="#fff" opacity=".5"/>
  <circle cx="150" cy="225" r="4" fill="#fff" opacity=".4"/>
  <circle cx="185" cy="213" r="5" fill="#fff" opacity=".5"/>
  <circle cx="215" cy="228" r="4" fill="#fff" opacity=".4"/>
  <!-- crème bas -->
  <path d="M20,190 Q35,175 50,190 Q65,175 80,190 Q95,175 110,190 Q125,175 140,190 Q155,175 170,190 Q185,175 200,190 Q215,175 230,190 Q240,183 240,190" stroke="#fff" stroke-width="3" fill="none" opacity=".6"/>

  <!-- étage milieu -->
  <rect x="45" y="140" width="170" height="52" rx="10" fill="#e0008a"/>
  <ellipse cx="130" cy="140" rx="85" ry="12" fill="#ff3da8"/>
  <!-- décor milieu -->
  <circle cx="70" cy="162" r="4" fill="#fff" opacity=".5"/>
  <circle cx="100" cy="175" r="3" fill="#fff" opacity=".4"/>
  <circle cx="130" cy="160" r="4" fill="#fff" opacity=".5"/>
  <circle cx="163" cy="173" r="3" fill="#fff" opacity=".4"/>
  <circle cx="195" cy="162" r="4" fill="#fff" opacity=".5"/>
  <!-- crème milieu -->
  <path d="M45,140 Q58,126 71,140 Q84,126 97,140 Q110,126 123,140 Q136,126 149,140 Q162,126 175,140 Q188,126 201,140 Q211,134 215,140" stroke="#fff" stroke-width="2.5" fill="none" opacity=".6"/>

  <!-- étage haut -->
  <rect x="75" y="100" width="110" height="43" rx="9" fill="#ff3da8"/>
  <ellipse cx="130" cy="100" rx="55" ry="10" fill="#ff6ec7"/>
  <!-- crème haut -->
  <path d="M75,100 Q88,87 101,100 Q114,87 127,100 Q140,87 153,100 Q166,87 179,100 Q185,95 185,100" stroke="#fff" stroke-width="2" fill="none" opacity=".6"/>

  <!-- inscription -->
  <text x="130" y="170" text-anchor="middle" font-family="'Dancing Script',cursive" font-size="17" fill="#fff" opacity=".9">Imad ♥</text>

  <!-- bougies -->
  <!-- bougie gauche -->
  <rect x="73" y="72" width="12" height="28" rx="4" fill="#ffb347"/>
  <rect x="73" y="72" width="12" height="10" rx="3" fill="#ff6ec7"/>
  <!-- flamme gauche -->
  <g class="flame">
    <ellipse cx="79" cy="69" rx="5" ry="8" fill="#ffdd57" opacity=".9"/>
    <ellipse cx="79" cy="67" rx="3" ry="5" fill="#fff" opacity=".6"/>
  </g>

  <!-- bougie centrale -->
  <rect x="124" y="60" width="12" height="28" rx="4" fill="#c77dff"/>
  <rect x="124" y="60" width="12" height="10" rx="3" fill="#ff6ec7"/>
  <!-- flamme centrale -->
  <g class="flame">
    <ellipse cx="130" cy="57" rx="5" ry="8" fill="#ffdd57" opacity=".9"/>
    <ellipse cx="130" cy="55" rx="3" ry="5" fill="#fff" opacity=".6"/>
  </g>

  <!-- bougie droite -->
  <rect x="175" y="72" width="12" height="28" rx="4" fill="#48cae4"/>
  <rect x="175" y="72" width="12" height="10" rx="3" fill="#ff6ec7"/>
  <!-- flamme droite -->
  <g class="flame">
    <ellipse cx="181" cy="69" rx="5" ry="8" fill="#ffdd57" opacity=".9"/>
    <ellipse cx="181" cy="67" rx="3" ry="5" fill="#fff" opacity=".6"/>
  </g>

  <!-- étoiles déco -->
  <text x="28" y="160" font-size="18" opacity=".7">⭐</text>
  <text x="218" y="148" font-size="16" opacity=".6">✨</text>
  <text x="18" y="210" font-size="14" opacity=".5">💫</text>
  <text x="225" y="205" font-size="14" opacity=".5">💖</text>
</svg>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="center"><span class="age-badge">🎉 23 ans de pure magie 🎉</span></div>', unsafe_allow_html=True)

st.markdown('<hr class="fancy">', unsafe_allow_html=True)

# ─── MESSAGE PRINCIPAL ───────────────────────────────────────────────
st.markdown("""
<div class="love-box">
<p>
Imad, aujourd'hui le monde a de la chance parce que tu es né.<br>
Moi, j'ai encore plus de chance parce que tu es mien. 💗<br><br>
23 ans de toi, c'est 23 ans de quelqu'un d'extraordinaire —<br>
et moi je suis là, aux premières loges, à t'aimer chaque jour un peu plus.
</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<hr class="fancy">', unsafe_allow_html=True)

# ─── RAISONS DE T'AIMER ──────────────────────────────────────────────
st.markdown('<h2 style="text-align:center;font-family:\'Dancing Script\',cursive;font-size:2rem;color:#ff9de2;margin-bottom:8px;">💌 Pourquoi je t\'aime...</h2>', unsafe_allow_html=True)

raisons = [
    ("😂", "Tu me fais rire même quand je suis de mauvaise humeur"),
    ("🤝", "Tu es là pour moi sans que j'aie besoin de demander"),
    ("💪", "Ta force et ta détermination m'inspirent chaque jour"),
    ("🥺", "Ton regard suffit à me faire fondre complètement"),
    ("🧠", "Tu es intelligent et ça me rend tellement fière"),
    ("🌙", "Même les silences avec toi sont doux et confortables"),
    ("🎯", "Tu sais exactement quoi dire quand j'en ai besoin"),
    ("♾️", "Avec toi, chaque moment devient un souvenir précieux"),
]

cards_html = '<div class="cards-grid">'
for emoji, texte in raisons:
    cards_html += f"""
    <div class="card">
        <div class="card-emoji">{emoji}</div>
        <div class="card-text">{texte}</div>
    </div>"""
cards_html += '</div>'
st.markdown(cards_html, unsafe_allow_html=True)

st.markdown('<hr class="fancy">', unsafe_allow_html=True)

# ─── BOUTON SURPRISE ─────────────────────────────────────────────────
st.markdown('<h3 style="text-align:center;color:#ffb3de;margin-bottom:16px;">🎁 Une surprise spéciale pour toi</h3>', unsafe_allow_html=True)

messages_surprise = [
    "Tu mérites tout le bonheur de ce monde, Imad. Joyeux anniversaire mon amour 🌹",
    "23 ans... et tu es déjà mon tout. Je n'imagine pas ma vie sans toi 💞",
    "Chaque jour avec toi est un cadeau. Merci d'exister, Imad. ✨",
    "Je t'aime aujourd'hui, demain, et tous les jours qui suivent. Happy birthday bébé 🎂",
    "Tu es la meilleure chose qui me soit arrivée. Que cette année t'apporte tout ce que tu mérites 💫",
    "Avec toi, je suis chez moi. Joyeux anniversaire, mon Imad 🏡❤️",
]

if st.button("💌 Révéler un message secret", use_container_width=True):
    msg = random.choice(messages_surprise)
    st.balloons()
    st.markdown(f"""
    <div class="love-box" style="margin-top:20px;">
    <p style="font-size:1.4rem;">💌 {msg}</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<br>', unsafe_allow_html=True)
st.markdown('<p style="text-align:center;color:#ff6ec799;font-size:.85rem;">Fait avec tout mon amour 💗 — rien que pour toi, Imad</p>', unsafe_allow_html=True)
