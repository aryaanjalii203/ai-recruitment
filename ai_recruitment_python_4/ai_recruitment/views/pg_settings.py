import streamlit as st
from core.ui import page_header
from core.scoring import DEFAULT_CONFIG, FACTOR_LABELS
def render():
    page_header("settings", "Settings", "Tune the scoring weights, benchmarks, and completeness penalty.")
    cfg = st.session_state.cfg
    t1,t2,t3 = st.tabs(["Factor Weights","Benchmarks","Completeness"])
    with t1:
        st.markdown('<div style="font-size:13px;color:#8b93a7;margin-bottom:10px;">Relative importance of each scoring factor.</div>', unsafe_allow_html=True)
        keys=list(cfg["weights"].keys())
        c1,c2=st.columns(2)
        for i,k in enumerate(keys):
            tgt=c1 if i%2==0 else c2
            with tgt:
                cfg["weights"][k]=st.slider(FACTOR_LABELS.get(k,k),0,40,cfg["weights"][k],key=f"w_{k}")
        st.markdown(f'<div style="font-size:13px;color:#8b93a7;">Total: <b style="color:#fff">{sum(cfg["weights"].values())}</b></div>', unsafe_allow_html=True)
    with t2:
        st.markdown('<div style="font-size:13px;color:#8b93a7;margin-bottom:10px;">The "good" benchmark each metric is scored against.</div>', unsafe_allow_html=True)
        b=cfg["benchmarks"]
        c1,c2=st.columns(2)
        with c1:
            b["earnings_good"]=st.number_input("Earnings benchmark ($)",value=b["earnings_good"],step=5000)
            b["hours_good"]=st.number_input("Hours benchmark",value=b["hours_good"],step=500)
            b["reviews_good"]=st.number_input("Reviews benchmark",value=b["reviews_good"])
        with c2:
            b["job_success_good"]=st.number_input("JSS benchmark (%)",value=b["job_success_good"])
            b["rating_good"]=st.number_input("Rating benchmark",value=float(b["rating_good"]),step=0.1,format="%.1f")
            b["portfolio_good"]=st.number_input("Portfolio benchmark",value=b["portfolio_good"])
    with t3:
        cp=cfg["completeness"]
        cp["penalty_strength"]=st.slider("Penalty strength",0.0,1.0,float(cp["penalty_strength"]),0.05)
        cp["flag_below"]=st.slider("Flag profiles below (%)",0,100,int(cp["flag_below"]))
        st.caption("Penalty strength scales how much an incomplete profile reduces the final score.")
    st.session_state.cfg=cfg
    st.markdown("<hr>", unsafe_allow_html=True)
    c1,c2=st.columns([2,5])
    with c1:
        if st.button("Reset to defaults", use_container_width=True):
            st.session_state.cfg={"weights":dict(DEFAULT_CONFIG["weights"]),"completeness":dict(DEFAULT_CONFIG["completeness"]),"benchmarks":dict(DEFAULT_CONFIG["benchmarks"]),"english_rank":dict(DEFAULT_CONFIG["english_rank"])}
            st.rerun()
    with c2:
        st.markdown('<div style="font-size:12.5px;color:#8b93a7;padding-top:9px;">Re-run AI Scoring after changing these to apply them.</div>', unsafe_allow_html=True)
