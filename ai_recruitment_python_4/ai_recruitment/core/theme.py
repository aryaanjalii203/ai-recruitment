import streamlit as st


def apply_theme():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        :root {
            --bg:        #0B1020;
            --card-1:    #131b2f;
            --card-2:    #111827;
            --border:    #1f2940;
            --border-2:  #2a3550;
            --primary:   #3B82F6;
            --violet:    #6366f1;
            --success:   #22C55E;
            --warning:   #F59E0B;
            --danger:    #EF4444;
            --text:      #e6e9f0;
            --muted:     #8b93a7;
            --dim:       #5a6478;
        }

        html, body, [class*="css"] { font-family: 'Inter', system-ui, sans-serif !important; }
        .stApp {
            background:
                radial-gradient(60rem 40rem at 15% -10%, rgba(59,130,246,0.10), transparent 60%),
                radial-gradient(50rem 40rem at 100% 0%, rgba(139,92,246,0.08), transparent 55%),
                #0B1020 !important;
        }
        .main .block-container { padding-top: 1.4rem !important; max-width: 1240px !important; }

        ::-webkit-scrollbar { width: 9px; height: 9px; }
        ::-webkit-scrollbar-thumb { background: #232c44; border-radius: 8px; }

        /* ── Sidebar ── */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, rgba(22,30,52,0.75), rgba(17,24,39,0.85)) !important;
            backdrop-filter: blur(12px);
            border-right: 1px solid rgba(255,255,255,0.06) !important;
            min-width: 264px !important; max-width: 264px !important;
        }
        [data-testid="stSidebar"] > div { padding: 0 !important; }
        [data-testid="stSidebar"] .stButton > button {
            background: transparent !important; border: 1px solid transparent !important;
            color: #8b93a7 !important; font-size: 14px !important; font-weight: 500 !important;
            text-align: left !important; padding: 9px 12px !important; border-radius: 10px !important;
            width: 100% !important; margin: 1px 0 !important; transition: all 0.15s !important;
        }
        [data-testid="stSidebar"] .stButton > button *,
        [data-testid="stSidebar"] .stButton > button p {
            color: inherit !important; font-size: 14px !important; font-weight: inherit !important;
        }
        [data-testid="stSidebar"] .stButton > button:hover { background: #141c30 !important; color: #cbd3e6 !important; }
        [data-testid="stSidebar"] [data-testid="stHorizontalBlock"] { gap: 0 !important; margin-bottom: -8px; align-items: center; }
        [data-testid="stSidebar"] [data-testid="column"]:first-child { display:flex; justify-content:center; }
        .nav-ic { display:flex; align-items:center; justify-content:center; height: 38px; }
        .nav-ic-active svg { color: #fff !important; }

        .brand { display: flex; align-items: center; gap: 12px; padding: 20px 16px 14px; }
        .brand-logo {
            width: 40px; height: 40px; border-radius: 12px;
            background: linear-gradient(135deg, #3B82F6, #6366f1);
            display: flex; align-items: center; justify-content: center;
            box-shadow: 0 4px 16px rgba(59,130,246,0.35);
        }
        .brand-name { font-size: 15px; font-weight: 700; color: #fff; }
        .brand-sub { font-size: 12px; color: var(--muted); }
        .sec-label { font-size: 10px; font-weight: 600; color: #64748b; text-transform: uppercase; letter-spacing: 1px; padding: 14px 15px 5px; }
        .side-div { border-top: 1px solid var(--border); margin: 8px 12px; }

        .plan {
            background: linear-gradient(135deg, rgba(59,130,246,0.10), rgba(99,102,241,0.10));
            border: 1px solid rgba(59,130,246,0.20); border-radius: 14px;
            margin: 8px 12px; padding: 12px;
        }
        .plan-h { display:flex; align-items:center; gap:7px; color:#fff; font-size:13px; font-weight:600; }
        .plan-d { color: var(--muted); font-size: 11.5px; margin-top: 4px; line-height: 1.45; }
        .uf { display:flex; align-items:center; gap:10px; padding: 6px 16px 14px; }
        .uf-av { width:32px; height:32px; border-radius:50%; background:linear-gradient(135deg,#22C55E,#0d9488); display:flex; align-items:center; justify-content:center; color:#fff; font-size:12px; font-weight:700; }
        .uf-n { color:#fff; font-size:13px; font-weight:500; } .uf-r { color:var(--muted); font-size:11px; }

        /* ── Cards ── */
        .card {
            background: linear-gradient(180deg, #131b2f, #111827);
            border: 1px solid #1f2940; border-radius: 16px;
            padding: 20px 22px; margin-bottom: 14px;
        }
        .card-tight { padding: 16px 18px; }

        /* ── Metrics ── */
        [data-testid="stMetric"] {
            background: linear-gradient(180deg, #131b2f, #111827) !important;
            border: 1px solid #1f2940 !important; border-radius: 16px !important; padding: 16px 18px !important;
        }
        [data-testid="stMetricLabel"] p { color: var(--muted) !important; font-size: 12px !important; }
        [data-testid="stMetricValue"] { color: #fff !important; font-size: 26px !important; font-weight: 800 !important; }

        .stat-card { background: linear-gradient(180deg, #131b2f, #111827); border: 1px solid #1f2940; border-radius: 16px; padding: 16px 18px; height: 100%; }
        .stat-ic { width: 38px; height: 38px; border-radius: 11px; display:flex; align-items:center; justify-content:center; margin-bottom: 12px; }
        .stat-v { font-size: 27px; font-weight: 800; color: #fff; line-height: 1; }
        .stat-l { font-size: 12.5px; color: var(--muted); margin-top: 6px; font-weight: 500; }
        .stat-n { font-size: 11px; color: var(--dim); margin-top: 5px; }

        /* ── Hero ── */
        .hero-title { font-size: 26px; font-weight: 800; color: #fff; letter-spacing: -0.5px; }
        .hero-sub { font-size: 14px; color: var(--muted); margin-top: 4px; }

        /* ── Workflow stepper ── */
        .wf { display:flex; align-items:center; gap: 8px; flex-wrap: wrap; }
        .wf-step { display:flex; align-items:center; gap: 9px; }
        .wf-num { width: 30px; height: 30px; border-radius: 50%; display:flex; align-items:center; justify-content:center; font-size:12px; font-weight:700; background: rgba(59,130,246,0.12); color: #93c5fd; border: 1px solid rgba(59,130,246,0.3); }
        .wf-txt { font-size: 12.5px; color: var(--muted); font-weight: 500; }
        .wf-arr { color: var(--dim); }

        /* ── Score badge / ring ── */
        .score-badge { display:inline-flex; align-items:center; gap:6px; font-size:13px; font-weight:700; padding: 3px 11px; border-radius: 20px; }
        .sb-strong { background: rgba(34,197,94,0.14); color: #4ade80; border: 1px solid rgba(34,197,94,0.3); }
        .sb-mod    { background: rgba(245,158,11,0.14); color: #fbbf24; border: 1px solid rgba(245,158,11,0.3); }
        .sb-weak   { background: rgba(239,68,68,0.14); color: #f87171; border: 1px solid rgba(239,68,68,0.3); }

        .ring { display:inline-flex; align-items:center; justify-content:center; width:46px; height:46px; border-radius:50%; font-size:13px; font-weight:700; }
        .ring-s { background: conic-gradient(#22C55E var(--pct), #1a2238 0); }
        .ring-m { background: conic-gradient(#F59E0B var(--pct), #1a2238 0); }
        .ring-w { background: conic-gradient(#EF4444 var(--pct), #1a2238 0); }
        .ring-i { width:36px; height:36px; border-radius:50%; background:#111827; display:flex; align-items:center; justify-content:center; color:#fff; }

        /* ── Table rows ── */
        .row { display:grid; align-items:center; gap:10px; padding: 12px 16px; background: linear-gradient(180deg,#131b2f,#111827); border: 1px solid #1f2940; border-radius: 12px; margin-bottom: 6px; transition: all 0.15s; }
        .row:hover { border-color: #2a3550; }
        .r-name { font-weight: 600; font-size: 13px; color: #fff; }
        .r-title { font-size: 11.5px; color: var(--muted); }
        .r-col { font-size: 12.5px; color: var(--muted); text-align: right; }
        .r-rank { font-size: 14px; font-weight: 700; color: var(--dim); text-align: center; }

        /* ── Tags ── */
        .tag { display:inline-block; background:#0d1428; border:1px solid #1f2940; color:var(--muted); border-radius:5px; font-size:11px; padding:2px 8px; margin:2px 3px 2px 0; }

        /* ── Page header ── */
        .ph { display:flex; align-items:center; gap:12px; margin-bottom: 6px; }
        .ph-title { font-size: 24px; font-weight: 800; color: #fff !important; letter-spacing: -0.4px; margin: 0; }
        .ph-sub { font-size: 13.5px; color: var(--muted); margin: 0; }

        /* ── Buttons ── */
        .main .stButton > button, .main .stButton > button *, .main .stButton > button p {
            color: #fff !important; font-weight: 600 !important; font-size: 13.5px !important;
        }
        .main .stButton > button {
            background: linear-gradient(135deg, #3B82F6, #6366f1) !important;
            border: none !important; border-radius: 10px !important; padding: 9px 18px !important;
            box-shadow: 0 4px 14px rgba(59,130,246,0.25) !important;
        }
        .main .stButton > button:hover { filter: brightness(1.08) !important; }
        .stDownloadButton > button { background: #131b2f !important; border: 1px solid #2a3550 !important; border-radius: 10px !important; color: #cbd3e6 !important; }
        .stDownloadButton > button *, .stDownloadButton > button p { color: #cbd3e6 !important; font-weight: 600 !important; }

        /* ── Inputs ── */
        .stTextInput input, .stNumberInput input, .stTextArea textarea {
            background: #0d1428 !important; border: 1px solid #1f2940 !important; color: #e6e9f0 !important; border-radius: 10px !important;
        }
        .stTextInput input:focus, .stNumberInput input:focus { border-color: #3B82F6 !important; box-shadow: 0 0 0 3px rgba(59,130,246,0.12) !important; }
        .stSelectbox > div > div { background: #0d1428 !important; border: 1px solid #1f2940 !important; color: #e6e9f0 !important; border-radius: 10px !important; }
        .stMultiSelect > div { background: #0d1428 !important; border: 1px solid #1f2940 !important; border-radius: 10px !important; }
        .stProgress > div > div { background: linear-gradient(90deg,#3B82F6,#6366f1) !important; }

        [data-testid="stFileUploader"] { background: #0d1428 !important; border: 2px dashed #2a3550 !important; border-radius: 14px !important; padding: 18px !important; }
        [data-testid="stFileUploader"] label { color: #e6e9f0 !important; }

        .stTabs [data-baseweb="tab-list"] { border-bottom: 1px solid var(--border) !important; gap: 0 !important; }
        .stTabs [data-baseweb="tab"] { color: var(--muted) !important; font-size: 13.5px !important; padding: 8px 18px !important; border-bottom: 2px solid transparent !important; }
        .stTabs [aria-selected="true"] { color: #3B82F6 !important; border-bottom-color: #3B82F6 !important; }
        .stExpander { background: linear-gradient(180deg,#131b2f,#111827) !important; border: 1px solid #1f2940 !important; border-radius: 12px !important; }

        /* ── Status / badges ── */
        .ai-on  { display:inline-flex; align-items:center; gap:6px; background: rgba(34,197,94,0.12); color:#4ade80; border:1px solid rgba(34,197,94,0.3); border-radius:20px; font-size:12px; font-weight:600; padding:4px 11px; }
        .ai-off { display:inline-flex; align-items:center; gap:6px; background:#131b2f; color:var(--muted); border:1px solid #2a3550; border-radius:20px; font-size:12px; font-weight:500; padding:4px 11px; }

        /* ── Factor bar ── */
        .fb-row { margin: 8px 0; }
        .fb-bg { background:#0d1428; border-radius:4px; height:6px; }
        .fb-fill { height:6px; border-radius:4px; background:linear-gradient(90deg,#3B82F6,#6366f1); }

        /* ── Log ── */
        .log { font-family: monospace; font-size: 12px; padding: 5px 9px; border-radius: 6px; margin-bottom: 3px; }
        .log-info { background:#0d1428; color:var(--muted); }
        .log-success { background: rgba(34,197,94,0.12); color:#4ade80; }
        .log-warning { background: rgba(245,158,11,0.12); color:#fbbf24; }

        /* ── Pipeline columns ── */
        .pipe-col { background:#0d1428; border:1px solid #1f2940; border-radius:12px; padding:10px 12px; min-height:120px; }
        .pipe-h { font-size:11px; color:var(--dim); text-transform:uppercase; letter-spacing:0.5px; }
        .pipe-c { background:linear-gradient(180deg,#131b2f,#111827); border:1px solid #1f2940; border-radius:8px; padding:8px 10px; margin-bottom:5px; }

        .link { display:inline-flex; align-items:center; gap:6px; font-size:12px; color:#3B82F6; text-decoration:none; background:rgba(59,130,246,0.10); border:1px solid rgba(59,130,246,0.3); border-radius:6px; padding:4px 10px; }

        h1,h2,h3,h4 { color:#fff !important; }
        p, li { color: var(--muted); }
        label { color: var(--muted) !important; }
        hr { border-color: var(--border) !important; margin: 14px 0 !important; }
        code { background:#0d1428 !important; color:#93c5fd !important; }
        </style>
    """, unsafe_allow_html=True)
