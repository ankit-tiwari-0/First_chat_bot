import streamlit as st
from chat import CHATbot

st.set_page_config(
    page_title="Ritik_bot | AI Analyst",
    page_icon="✦",
    layout="centered",
    initial_sidebar_state="collapsed",
)

QUICK_ACTIONS = [
    ("story", "📖", "Tell me an interesting story"),
    ("ideas", "💡", "Give me a creative idea"),
]

PROMPT_MAP = {
    "generate_image": "Write a detailed, high-craft image generation prompt for a modern dark UI concept.",
    "learning_skills": "Give me a focused, step-by-step learning plan with practical exercises.",
    "programming": "Help me review and improve my code architecture, edge cases, and performance.",
    "research": "Analyze this topic objectively with pros, cons, and trade-offs.",
}

action_key = st.query_params.get("action")
if action_key == "reset":
    st.session_state.chatbot = CHATbot()
    st.session_state.chat_history = []
    st.session_state.pop("pending_prompt", None)
    st.query_params.clear()
elif action_key in PROMPT_MAP:
    st.session_state["pending_prompt"] = PROMPT_MAP[action_key]
    st.query_params.clear()

st.markdown(
    """
    <style>
    /* Remove sidebar completely */
    [data-testid="stSidebar"],
    [data-testid="stSidebarCollapseButton"],
    [data-testid="collapsedControl"] {
        display: none !important;
    }

    /* Zentro-inspired crimson + obsidian backdrop */
    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(circle at 55% 8%, rgba(185, 28, 28, 0.52) 0%, rgba(127, 29, 29, 0.22) 34%, transparent 62%),
            radial-gradient(circle at 12% 88%, rgba(15, 118, 110, 0.16) 0%, transparent 45%),
            linear-gradient(180deg, #16090c 0%, #0b0d14 52%, #07080d 100%);
        color: #f8fafc;
    }
    [data-testid="stHeader"] { background: transparent; }

    .block-container {
        max-width: 540px;
        padding-top: 1.1rem;
        padding-bottom: 7.5rem;
    }

    /* Clean single-row header (no stretched button) */
    .topbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 1.25rem;
    }
    .brand {
        display: inline-flex;
        align-items: center;
        gap: 0.55rem;
        font-weight: 700;
        font-size: 1.05rem;
        letter-spacing: -0.02em;
    }
    .brand-mark {
        width: 30px;
        height: 30px;
        border-radius: 10px;
        display: grid;
        place-items: center;
        background: rgba(255, 255, 255, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.16);
        backdrop-filter: blur(12px);
    }
    .reset-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        padding: 0.38rem 0.8rem;
        border-radius: 999px;
        text-decoration: none;
        font-size: 0.82rem;
        font-weight: 600;
        color: #f8fafc;
        background: rgba(255, 255, 255, 0.07);
        border: 1px solid rgba(255, 255, 255, 0.14);
        backdrop-filter: blur(12px);
        transition: background 0.2s ease, border-color 0.2s ease;
    }
    .reset-pill:hover {
        background: rgba(185, 28, 28, 0.35);
        border-color: rgba(252, 165, 165, 0.5);
    }

    /* 3D Flip Hero Card */
    .flip-scene {
        perspective: 1100px;
        margin-bottom: 1.2rem;
    }
    .flip-card {
        position: relative;
        min-height: 215px;
        transform-style: preserve-3d;
        transition: transform 0.75s cubic-bezier(0.22, 1, 0.36, 1);
        animation: gentleFloat 5.5s ease-in-out infinite;
    }
    .flip-scene:hover .flip-card,
    .flip-scene:active .flip-card {
        transform: rotateY(180deg);
        animation-play-state: paused;
    }
    @keyframes gentleFloat {
        0%, 100% { transform: translateY(0px) rotateX(0deg); }
        50% { transform: translateY(-5px) rotateX(2.5deg); }
    }
    .flip-face {
        position: relative;
        min-height: 215px;
        backface-visibility: hidden;
        -webkit-backface-visibility: hidden;
        border-radius: 26px;
        padding: 1.5rem 1.35rem;
        text-align: center;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        border: 1px solid rgba(255, 255, 255, 0.14);
        box-shadow: 0 24px 60px rgba(0, 0, 0, 0.45);
        backdrop-filter: blur(18px);
    }
    .flip-front {
        background: linear-gradient(160deg, rgba(255, 255, 255, 0.11), rgba(15, 23, 42, 0.55));
    }
    .flip-back {
        position: absolute;
        inset: 0;
        transform: rotateY(180deg);
        background: linear-gradient(160deg, rgba(153, 27, 27, 0.45), rgba(15, 23, 42, 0.85));
    }
    .app-icon {
        width: 64px;
        height: 64px;
        border-radius: 20px;
        display: grid;
        place-items: center;
        font-size: 1.7rem;
        margin-bottom: 0.85rem;
        background: linear-gradient(145deg, rgba(248, 113, 113, 0.28), rgba(15, 23, 42, 0.7));
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    .hero-title {
        font-size: clamp(1.45rem, 5vw, 1.9rem);
        line-height: 1.18;
        font-weight: 500;
        letter-spacing: -0.03em;
        margin: 0;
    }
    .hero-title strong { font-weight: 700; }
    .flip-note {
        margin-top: 0.65rem;
        font-size: 0.78rem;
        color: rgba(226, 232, 240, 0.72);
    }
    .back-reset {
        margin-top: 0.9rem;
        display: inline-block;
        padding: 0.42rem 0.95rem;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 600;
        color: #fff;
        text-decoration: none;
        background: rgba(255, 255, 255, 0.14);
        border: 1px solid rgba(255, 255, 255, 0.24);
    }

    /* 2x2 Frosted Quick-Action Grid */
    .tile-grid {
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 0.85rem;
        margin-bottom: 1.2rem;
    }
    .tile {
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        min-height: 108px;
        padding: 1rem;
        border-radius: 22px;
        text-decoration: none;
        color: #f8fafc;
        background: linear-gradient(155deg, rgba(255, 255, 255, 0.09), rgba(15, 23, 42, 0.42));
        border: 1px solid rgba(255, 255, 255, 0.13);
        backdrop-filter: blur(14px);
        transition: transform 0.22s ease, border-color 0.22s ease, background 0.22s ease;
    }
    .tile:hover {
        transform: translateY(-3px);
        border-color: rgba(252, 165, 165, 0.45);
        background: linear-gradient(155deg, rgba(220, 38, 38, 0.24), rgba(15, 23, 42, 0.65));
    }
    .tile-icon { font-size: 1.15rem; opacity: 0.9; }
    .tile-label { font-size: 0.95rem; font-weight: 600; margin-top: 1rem; }

    /* Messages */
    [data-testid="stChatMessage"] {
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        background: rgba(15, 23, 42, 0.62);
        backdrop-filter: blur(12px);
    }

    /* Fix bottom chat input bar: match column width + glass pill */
    [data-testid="stBottom"],
    [data-testid="stBottom"] > div {
        background: transparent !important;
    }
    [data-testid="stBottomBlockContainer"] {
        max-width: 540px !important;
        padding: 0 0.85rem 1rem 0.85rem !important;
        background: transparent !important;
    }
    [data-testid="stChatInput"] {
        background: rgba(20, 14, 18, 0.78) !important;
        border: 1px solid rgba(255, 255, 255, 0.16) !important;
        border-radius: 999px !important;
        backdrop-filter: blur(18px);
        box-shadow: 0 14px 36px rgba(0, 0, 0, 0.5);
    }
    [data-testid="stChatInput"] textarea {
        color: #f8fafc !important;
    }
    [data-testid="stChatInput"] button {
        border-radius: 999px !important;
        background: rgba(185, 28, 28, 0.55) !important;
        color: #fff !important;
    }

    @media (max-width: 480px) {
        .block-container { padding-left: 0.85rem; padding-right: 0.85rem; }
        .tile { min-height: 98px; padding: 0.85rem; border-radius: 18px; }
    }

/* Smooth page entrance */
.block-container {
    animation: pageEnter 0.8s ease both;
}

@keyframes pageEnter {
    from {
        opacity: 0;
        transform: translateY(15px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Cute floating brand icon */
.brand-mark {
    animation: cuteBounce 3s ease-in-out infinite;
}

@keyframes cuteBounce {
    0%, 100% { transform: translateY(0) rotate(0deg); }
    50% { transform: translateY(-4px) rotate(8deg); }
}

/* Glowing app icon */
.app-icon {
    animation: iconGlow 3s ease-in-out infinite;
}

@keyframes iconGlow {
    0%, 100% {
        box-shadow: 0 0 8px rgba(248, 113, 113, 0.08);
    }
    50% {
        box-shadow: 0 0 25px rgba(248, 113, 113, 0.35);
    }
}

/* Hero card entrance */
.flip-scene {
    animation: heroEnter 1s cubic-bezier(.2,.8,.2,1) both;
}

@keyframes heroEnter {
    from {
        opacity: 0;
        transform: translateY(25px) scale(0.96);
    }
    to {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
}

/* Quick action stagger animation */
.tile {
    animation: tileEnter 0.65s ease both;
}

.tile:nth-child(1) { animation-delay: 0.15s; }
.tile:nth-child(2) { animation-delay: 0.25s; }
.tile:nth-child(3) { animation-delay: 0.35s; }
.tile:nth-child(4) { animation-delay: 0.45s; }

@keyframes tileEnter {
    from {
        opacity: 0;
        transform: translateY(18px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Beautiful hover effect */
.tile:hover {
    transform: translateY(-6px) scale(1.025);
    box-shadow: 0 12px 30px rgba(185, 28, 28, 0.18);
}

/* Chat message smooth appearance */
[data-testid="stChatMessage"] {
    animation: messageEnter 0.45s ease both;
}

@keyframes messageEnter {
    from {
        opacity: 0;
        transform: translateY(12px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Chat input subtle focus glow */
[data-testid="stChatInput"]:focus-within {
    border-color: rgba(248, 113, 113, 0.65) !important;
    box-shadow: 0 0 22px rgba(185, 28, 28, 0.2);
    transition: all 0.3s ease;
}

/* Respect reduced-motion preferences */
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
    }
}

    </style>
    """,
    unsafe_allow_html=True,
)

if "chatbot" not in st.session_state:
    st.session_state.chatbot = CHATbot()
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

st.markdown(
    """
    <div class="topbar">
      <div class="brand"><span class="brand-mark">✦</span><span>Ritik_bot</span></div>
      <a class="reset-pill" href="?action=reset" target="_self">↻ New chat</a>
    </div>
    """,
    unsafe_allow_html=True,
)

if not st.session_state.chat_history:
    st.markdown(
        """
        <div class="flip-scene">
          <div class="flip-card">
            <div class="flip-face flip-front">
              <div class="app-icon">✦</div>
              <h1 class="hero-title">Hello! I'm Ritik 👋<br>Think smarter <strong>to</strong> Achieve more.</h1>
              <div class="flip-note">Sawal tera, jawab mera! 😎</div>
            </div>
            <div class="flip-face flip-back">
              <div class="app-icon">⚡</div>
              <h2 class="hero-title"><strong>Ritik_bot</strong> Analyst</h2>
              <div class="flip-note">Code reviews · Roadmaps · Synthesis · Session memory</div>
              <a class="back-reset" href="?action=reset" target="_self">Start fresh session</a>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tiles_html = "".join(
        f'<a class="tile" href="?action={key}" target="_self">'
        f'<span class="tile-icon">{icon}</span>'
        f'<span class="tile-label">{label}</span>'
        f"</a>"
        for key, icon, label in QUICK_ACTIONS
    )
    st.markdown(f'<div class="tile-grid">{tiles_html}</div>', unsafe_allow_html=True)

for entry in st.session_state.chat_history:
    with st.chat_message(entry["role"]):
        st.markdown(entry["content"])

typed_prompt = st.chat_input("Ask Ritik_bot anything…")
prompt = typed_prompt or st.session_state.pop("pending_prompt", None)

if prompt:
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.chat_history.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        with st.spinner("Thinking…"):
            try:
                answer = (
                    st.session_state.chatbot.bot(prompt)
                    or "I couldn't generate a response. Please try again."
                )
                st.markdown(answer)
                st.session_state.chat_history.append({"role": "assistant", "content": answer})
            except Exception as error:
                st.error(f"Could not reach the chat service: {error}")