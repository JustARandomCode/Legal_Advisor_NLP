import streamlit as st
from nlp_engine import analyse
from knowledge_base import get_response, LEGAL_DOMAINS_REF

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────

st.set_page_config(
    page_title="LexBot — Legal Advisor",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────
# CSS
# ─────────────────────────────────────────────

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=IBM+Plex+Mono:wght@400;500&family=Source+Sans+3:wght@300;400;500;600&display=swap');

:root {
    --bg:      #0c0d0e;
    --bg2:     #111214;
    --card:    #181a1d;
    --card2:   #1d1f23;
    --gold:    #c8a84b;
    --gold2:   #896e2f;
    --red:     #b83232;
    --green:   #2e7d52;
    --t1:      #e6e1d6;
    --t2:      #918c80;
    --t3:      #524f4a;
    --border:  #272829;
    --borda:   #362e18;
    --ub:      #1b1f38;
    --bb:      #181c16;
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    font-family: 'Source Sans 3', sans-serif;
    color: var(--t1);
}
[data-testid="stSidebar"] {
    background: var(--bg2) !important;
    border-right: 1px solid var(--border);
}

/* ── Header ── */
.lex-hdr { text-align:center; padding:2rem 0 1.4rem; border-bottom:1px solid var(--border); margin-bottom:1.6rem; }
.lex-logo { font-family:'Playfair Display',serif; font-size:3rem; font-weight:700; color:var(--gold); letter-spacing:.04em; line-height:1; }
.lex-sub  { font-family:'IBM Plex Mono',monospace; font-size:.7rem; color:var(--t3); letter-spacing:.22em; text-transform:uppercase; margin-top:.45rem; }
.lex-badge { display:inline-block; font-family:'IBM Plex Mono',monospace; font-size:.65rem; color:var(--green); background:#0f1f17; border:1px solid #1e4d33; padding:.18rem .7rem; border-radius:3px; margin-top:.6rem; letter-spacing:.08em; }

/* ── NLP Panel ── */
.nlp-wrap { background:var(--card); border:1px solid var(--borda); border-radius:7px; padding:.9rem 1rem; margin-bottom:.9rem; }
.nlp-head { font-family:'IBM Plex Mono',monospace; font-size:.62rem; color:var(--gold2); text-transform:uppercase; letter-spacing:.15em; margin-bottom:.65rem; }
.nlp-row  { display:flex; justify-content:space-between; font-family:'IBM Plex Mono',monospace; font-size:.7rem; color:var(--t2); margin-bottom:.2rem; }
.nlp-val  { color:var(--t1); }
.nlp-urg  { color:var(--red); font-weight:600; }
.kw-wrap  { display:flex; flex-wrap:wrap; gap:.28rem; margin-top:.55rem; }
.kw       { background:var(--borda); color:var(--gold); font-family:'IBM Plex Mono',monospace; font-size:.62rem; padding:.15rem .48rem; border-radius:3px; }
.acts-wrap { margin-top:.6rem; }
.act-item { font-family:'IBM Plex Mono',monospace; font-size:.63rem; color:var(--t3); margin-bottom:.15rem; }
.act-item::before { content:"▸ "; color:var(--gold2); }

/* ── Confidence bar ── */
.conf-bar-bg { background:var(--border); border-radius:2px; height:4px; margin-top:.4rem; }
.conf-bar-fg { background:var(--gold); border-radius:2px; height:4px; }

/* ── Chat bubbles ── */
.chat-wrap { margin-bottom:.9rem; }
.msg-lbl   { font-family:'IBM Plex Mono',monospace; font-size:.58rem; text-transform:uppercase; letter-spacing:.12em; color:var(--t3); margin-bottom:.3rem; }
.msg-lbl.b { color:var(--gold2); }
.msg-u { background:var(--ub); border:1px solid #252840; border-radius:8px 8px 2px 8px; padding:.9rem 1.1rem; margin-left:2.5rem; font-size:.92rem; line-height:1.65; color:var(--t1); }
.msg-b { background:var(--bb); border:1px solid var(--border); border-left:3px solid var(--gold); border-radius:2px 8px 8px 8px; padding:1rem 1.25rem; margin-right:2.5rem; font-size:.88rem; line-height:1.75; color:var(--t1); }

/* ── Input ── */
[data-testid="stTextArea"] textarea {
    background:var(--card) !important;
    border:1px solid var(--border) !important;
    border-radius:6px !important;
    color:var(--t1) !important;
    font-family:'Source Sans 3',sans-serif !important;
    font-size:.92rem !important;
    resize:none;
}
[data-testid="stTextArea"] textarea:focus {
    border-color:var(--gold2) !important;
    box-shadow:0 0 0 1px var(--gold2) !important;
}

/* ── Buttons ── */
[data-testid="stButton"] > button {
    background: linear-gradient(135deg,#c8a84b,#896e2f) !important;
    color: #0c0d0e !important;
    border: none !important;
    border-radius: 5px !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: .78rem !important;
    font-weight: 500 !important;
    letter-spacing: .1em !important;
    text-transform: uppercase !important;
    transition: opacity .2s !important;
}
[data-testid="stButton"] > button:hover { opacity:.82 !important; }

/* ── Sidebar ── */
.ss { font-family:'IBM Plex Mono',monospace; font-size:.6rem; text-transform:uppercase; letter-spacing:.15em; color:var(--t3); margin:1.1rem 0 .4rem; }
.db { background:var(--card); border:1px solid var(--borda); border-radius:5px; padding:.45rem .75rem; margin-bottom:.38rem; font-family:'IBM Plex Mono',monospace; font-size:.68rem; color:var(--t2); }
.db strong { color:var(--gold); }

/* ── Alert boxes ── */
.urg-box { background:#1a0808; border:1px solid var(--red); border-radius:5px; padding:.65rem .9rem; font-family:'IBM Plex Mono',monospace; font-size:.72rem; color:#d44; margin-bottom:.8rem; }
.disc-box { background:#15120a; border:1px solid var(--borda); border-radius:5px; padding:.6rem .9rem; font-family:'IBM Plex Mono',monospace; font-size:.67rem; color:var(--gold2); margin-top:1rem; line-height:1.55; }
.empty-panel { color:var(--t3); text-align:center; padding:3rem 1rem; font-family:'IBM Plex Mono',monospace; font-size:.65rem; letter-spacing:.1em; }
.entity-row { font-family:'IBM Plex Mono',monospace; font-size:.65rem; color:var(--t3); margin-bottom:.18rem; }
.entity-row span { color:var(--t2); }

#MainMenu, footer, header { visibility:hidden; }
[data-testid="stDecoration"] { display:none; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────

for key, default in [
    ("history", []),
    ("domain_stats", {}),
    ("last_analysis", None),
]:
    if key not in st.session_state:
        st.session_state[key] = default


# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────

with st.sidebar:
    st.markdown('<div style="font-family:\'Playfair Display\',serif;font-size:1.35rem;color:#c8a84b;padding:1rem 0 .6rem;">⚖ LexBot</div>', unsafe_allow_html=True)
    st.markdown('<div style="font-family:\'IBM Plex Mono\',monospace;font-size:.6rem;color:#524f4a;margin-bottom:1rem;letter-spacing:.06em;">100% Offline · No API · No LLM</div>', unsafe_allow_html=True)

    st.markdown('<div class="ss">Session</div>', unsafe_allow_html=True)
    qc = len(st.session_state.history) // 2
    st.markdown(f'<div class="db">Queries: <strong>{qc}</strong></div>', unsafe_allow_html=True)

    if st.session_state.domain_stats:
        st.markdown('<div class="ss">Domains Queried</div>', unsafe_allow_html=True)
        for d, c in st.session_state.domain_stats.items():
            st.markdown(f'<div class="db">{d.upper()} <strong>×{c}</strong></div>', unsafe_allow_html=True)

    st.markdown('<div class="ss">NLP Stack</div>', unsafe_allow_html=True)
    for item in ["spaCy — tokenizer, sentencizer, PhraseMatcher", "NLTK — PorterStemmer, RegexpTokenizer", "Custom — domain classifier, entity extractor", "Rule engine — intent matcher, knowledge base"]:
        st.markdown(f'<div class="db" style="font-size:.62rem;">{item}</div>', unsafe_allow_html=True)

    st.markdown('<div class="ss">Legal Domains</div>', unsafe_allow_html=True)
    DOMAIN_COLORS = {
        "criminal":"#c0392b","civil":"#2980b9","family":"#8e44ad",
        "property":"#27ae60","employment":"#d68910","consumer":"#17a589",
        "corporate":"#2471a3","constitutional":"#ca6f1e","general":"#717d7e"
    }
    for d in LEGAL_DOMAINS_REF:
        if d == "general": continue
        col = DOMAIN_COLORS.get(d, "#888")
        st.markdown(f'<div class="db" style="font-size:.63rem;border-left:3px solid {col};padding-left:.6rem;">{d.title()}</div>', unsafe_allow_html=True)

    st.markdown('<div class="disc-box">⚠ Legal Information Only<br>Not a substitute for professional advice. Consult a licensed advocate for your specific case.</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────

st.markdown("""
<div class="lex-hdr">
    <div class="lex-logo">⚖ LexBot</div>
    <div class="lex-sub">Indian Legal Advisor · spaCy + NLTK · Zero API</div>
    <div class="lex-badge">▶ Fully Offline · Open Source NLP</div>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# LAYOUT
# ─────────────────────────────────────────────

col_chat, col_nlp = st.columns([3, 1])


# ─── NLP Panel ───────────────────────────────
with col_nlp:
    a = st.session_state.last_analysis
    if a:
        domain  = a["domain"]
        color   = DOMAIN_COLORS.get(domain, "#888")
        conf_w  = int(a["confidence"] * 100)
        kw_html = "".join(f'<span class="kw">{k}</span>' for k in a["keywords"][:6])
        urg_html= '<span class="nlp-urg">⚠ URGENT</span>' if a["urgent"] else '<span style="color:#524f4a">—</span>'
        acts_html = "".join(f'<div class="act-item">{act}</div>' for act in a["relevant_acts"][:4])
        ents = a["entities"]

        st.markdown(f"""
        <div class="nlp-wrap">
            <div class="nlp-head">◈ NLP Analysis</div>
            <div class="nlp-row"><span>Domain</span>
                <span class="nlp-val" style="color:{color}">■ {domain.upper()}</span></div>
            <div class="nlp-row"><span>Confidence</span>
                <span class="nlp-val">{conf_w}%</span></div>
            <div class="conf-bar-bg"><div class="conf-bar-fg" style="width:{conf_w}%"></div></div>
            <div class="nlp-row" style="margin-top:.5rem"><span>Jurisdiction</span>
                <span class="nlp-val">{a['jurisdiction']}</span></div>
            <div class="nlp-row"><span>High Court</span>
                <span class="nlp-val" style="font-size:.63rem">{a['high_court']}</span></div>
            <div class="nlp-row"><span>Urgency</span>{urg_html}</div>
            <div class="nlp-row"><span>Tokens</span>
                <span class="nlp-val">{a['token_count']}</span></div>
            <div class="kw-wrap">{kw_html}</div>
        </div>
        """, unsafe_allow_html=True)

        # Entities
        if any(ents.values()):
            ent_lines = []
            if ents["durations"]: ent_lines.append(f'<div class="entity-row">Duration: <span>{", ".join(ents["durations"][:2])}</span></div>')
            if ents["money"]:     ent_lines.append(f'<div class="entity-row">Amount: <span>₹{", ".join(ents["money"][:2])}</span></div>')
            if ents["dates"]:     ent_lines.append(f'<div class="entity-row">Date ref: <span>{", ".join(ents["dates"][:2])}</span></div>')
            if ent_lines:
                st.markdown(f'<div class="nlp-wrap">{"".join(ent_lines)}</div>', unsafe_allow_html=True)

        # Acts
        if acts_html:
            st.markdown(f'<div class="nlp-wrap"><div class="nlp-head">◈ Relevant Acts</div><div class="acts-wrap">{acts_html}</div></div>', unsafe_allow_html=True)

        if a["urgent"]:
            st.markdown('<div class="urg-box">⚠ URGENT DETECTED<br>Immediate steps listed first in response.</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="nlp-wrap"><div class="empty-panel">NLP ANALYSIS<br><br>appears here<br>after first query</div></div>', unsafe_allow_html=True)


# ─── Chat Panel ──────────────────────────────
with col_chat:
    # Chat history
    for msg in st.session_state.history:
        if msg["role"] == "user":
            st.markdown(f'<div class="chat-wrap"><div class="msg-lbl">You</div><div class="msg-u">{msg["content"]}</div></div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="chat-wrap"><div class="msg-lbl b">⚖ LexBot</div></div>', unsafe_allow_html=True)
            st.markdown(msg["content"])

    # Input
    user_input = st.text_area(
        "query",
        height=115,
        key="uinput",
        placeholder="Describe your legal situation in detail...\ne.g. My landlord is refusing to return my security deposit of ₹50,000 after I vacated the flat in Pune last month.",
        label_visibility="collapsed"
    )

    c1, c2, c3 = st.columns([1.2, 1, 5])
    with c1:
        submit = st.button("ANALYZE →")
    with c2:
        if st.button("Clear"):
            st.session_state.history = []
            st.session_state.domain_stats = {}
            st.session_state.last_analysis = None
            st.rerun()

    if submit and user_input.strip():
        with st.spinner("Running NLP pipeline..."):
            analysis = analyse(user_input)
            response = get_response(analysis)

        st.session_state.last_analysis = analysis
        d = analysis["domain"]
        st.session_state.domain_stats[d] = st.session_state.domain_stats.get(d, 0) + 1
        st.session_state.history.append({"role": "user",      "content": user_input})
        st.session_state.history.append({"role": "assistant", "content": response})
        st.rerun()