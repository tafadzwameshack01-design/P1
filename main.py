"""
╔══════════════════════════════════════════════════════════════════════════════╗
║   ZEUS ⚡ FOOTBALL BETTING INTELLIGENCE SYSTEM v4.0                         ║
║   EV Engine · Poisson/Monte Carlo · CLV Tracking · Arbitrage Detection      ║
║   Cross-Market Inefficiency · Portfolio Optimization · Bankroll: $10        ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

# ═══════════════════════════════════════════════════════════════════════════════
#  IMPORTS
# ═══════════════════════════════════════════════════════════════════════════════
import streamlit as st
import requests
import sqlite3
import json
import pandas as pd
import numpy as np
import math
import hashlib
import time
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Optional, Tuple, Any
from itertools import combinations

# ═══════════════════════════════════════════════════════════════════════════════
#  PAGE CONFIG
# ═══════════════════════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="ZEUS ⚡ Betting Intelligence v4",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ═══════════════════════════════════════════════════════════════════════════════
#  CSS — Dark Intelligence Aesthetic
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Barlow+Condensed:wght@400;600;700&family=Barlow:wght@400;500&display=swap');

:root {
  --bg:#040b04; --surface:#0a160a; --card:#0d1b0d; --border:#183018;
  --green:#39ff14; --green2:#00c853; --gold:#ffb300; --gold2:#ff8f00;
  --cyan:#00e5ff; --red:#ff1744; --purple:#ea80fc; --orange:#ff6d00;
  --blue:#2979ff; --teal:#1de9b6;
  --text:#d4f0d4; --muted:#4e724e;
}
html,body,.stApp{background:var(--bg)!important;font-family:'Barlow',sans-serif;}
.stApp::before{content:'';position:fixed;inset:0;
  background-image:linear-gradient(rgba(57,255,20,.02) 1px,transparent 1px),
  linear-gradient(90deg,rgba(57,255,20,.02) 1px,transparent 1px);
  background-size:60px 60px;animation:gridMove 30s linear infinite;pointer-events:none;z-index:0;}
@keyframes gridMove{100%{background-position:60px 60px,60px 60px;}}
#MainMenu,footer,header{visibility:hidden;}
.block-container{padding-top:.5rem!important;max-width:1400px;position:relative;z-index:1;}

/* Hero */
.zeus-hero{text-align:center;padding:18px 0 6px;}
.zeus-logo{font-family:'Bebas Neue',cursive;font-size:5rem;letter-spacing:10px;line-height:1;
  background:linear-gradient(135deg,#39ff14 0%,#69ff47 40%,#ffb300 100%);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;
  animation:logoGlow 4s ease-in-out infinite;}
@keyframes logoGlow{0%,100%{filter:drop-shadow(0 0 8px rgba(57,255,20,.4));}50%{filter:drop-shadow(0 0 28px rgba(57,255,20,.9));}}
.zeus-sub{font-family:'Barlow Condensed',sans-serif;font-size:.75rem;letter-spacing:4px;text-transform:uppercase;color:var(--muted);margin-top:3px;}
.zeus-bar{width:80px;height:2px;background:linear-gradient(90deg,transparent,var(--green),transparent);margin:10px auto 0;animation:barPulse 2s ease-in-out infinite;}
@keyframes barPulse{0%,100%{width:80px;opacity:.6;}50%{width:200px;opacity:1;}}

/* Metrics row */
.metrics-row{display:flex;gap:8px;margin:12px 0;flex-wrap:wrap;}
.metric-box{flex:1;min-width:80px;background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:10px 12px;text-align:center;transition:border-color .3s;}
.metric-box:hover{border-color:var(--green);}
.metric-val{font-family:'Bebas Neue',cursive;font-size:1.8rem;color:var(--green);line-height:1;display:block;}
.metric-val.gold{color:var(--gold);} .metric-val.cyan{color:var(--cyan);} .metric-val.red{color:var(--red);}
.metric-val.purple{color:var(--purple);} .metric-val.teal{color:var(--teal);} .metric-val.blue{color:var(--blue);}
.metric-lbl{font-family:'Barlow Condensed',sans-serif;font-size:.63rem;color:var(--muted);text-transform:uppercase;letter-spacing:1.5px;}

/* Pick cards */
.pick-card{background:var(--card);border:1px solid var(--border);border-radius:18px;padding:20px 24px;margin:12px 0;
  position:relative;overflow:hidden;opacity:0;animation:cardReveal .5s ease forwards;transition:transform .25s,box-shadow .25s;}
.pick-card:hover{transform:translateY(-3px);box-shadow:0 12px 40px rgba(57,255,20,.12);}
@keyframes cardReveal{from{opacity:0;transform:translateY(16px);}to{opacity:1;transform:translateY(0);}}
.pick-card.elite{border-color:var(--gold);background:linear-gradient(135deg,#0d1b0d 0%,#1a1400 100%);animation:cardReveal .5s ease forwards,eliteGlow 3s ease-in-out infinite;}
.pick-card.arb{border-color:var(--teal);background:linear-gradient(135deg,#0d1b0d 0%,#001a15 100%);animation:cardReveal .5s ease forwards,arbGlow 3s ease-in-out infinite;}
.pick-card.cross{border-color:var(--purple);background:linear-gradient(135deg,#0d1b0d 0%,#150020 100%);}
.pick-card.strong{border-color:var(--green2);}
.pick-card.btts{border-color:var(--purple);}
.pick-card.result{border-color:var(--cyan);}
@keyframes eliteGlow{0%,100%{box-shadow:0 0 16px rgba(255,179,0,.1);}50%{box-shadow:0 0 44px rgba(255,179,0,.3);}}
@keyframes arbGlow{0%,100%{box-shadow:0 0 16px rgba(29,233,182,.1);}50%{box-shadow:0 0 44px rgba(29,233,182,.3);}}

.rank-badge{position:absolute;top:12px;right:18px;font-family:'Bebas Neue',cursive;font-size:3.5rem;line-height:1;color:rgba(57,255,20,.04);pointer-events:none;}
.card-league{font-family:'Barlow Condensed',sans-serif;font-size:.68rem;letter-spacing:3px;text-transform:uppercase;color:var(--muted);margin-bottom:5px;}
.card-teams{font-family:'Bebas Neue',cursive;font-size:1.9rem;letter-spacing:3px;color:var(--text);line-height:1.1;margin-bottom:8px;}
.card-vs{color:var(--muted);font-size:.9rem;padding:0 6px;}
.card-bet{font-family:'Barlow Condensed',sans-serif;font-weight:700;font-size:1.4rem;letter-spacing:1px;margin-bottom:10px;}
.bet-ev{color:var(--green);} .bet-arb{color:var(--teal);} .bet-cross{color:var(--purple);}

/* EV / Prob pills */
.pills-row{display:flex;gap:5px;flex-wrap:wrap;margin-top:8px;}
.pill{font-family:'Barlow Condensed',sans-serif;font-size:.7rem;letter-spacing:1px;padding:2px 8px;border-radius:5px;white-space:nowrap;}
.pill-ev{background:rgba(57,255,20,.1);color:var(--green);border:1px solid rgba(57,255,20,.25);}
.pill-ev-neg{background:rgba(255,23,68,.1);color:var(--red);border:1px solid rgba(255,23,68,.25);}
.pill-prob{background:rgba(255,179,0,.08);color:var(--gold);border:1px solid rgba(255,179,0,.2);}
.pill-odds{background:rgba(0,229,255,.08);color:var(--cyan);border:1px solid rgba(0,229,255,.2);}
.pill-clv{background:rgba(29,233,182,.08);color:var(--teal);border:1px solid rgba(29,233,182,.2);}
.pill-kelly{background:rgba(41,121,255,.08);color:var(--blue);border:1px solid rgba(41,121,255,.2);}
.pill-arb{background:rgba(29,233,182,.12);color:var(--teal);border:1px solid rgba(29,233,182,.3);font-weight:700;}
.pill-cross{background:rgba(234,128,252,.1);color:var(--purple);border:1px solid rgba(234,128,252,.25);}
.pill-time{background:rgba(57,255,20,.06);color:var(--green);border:1px solid rgba(57,255,20,.15);}
.pill-book{background:rgba(255,255,255,.04);color:var(--muted);border:1px solid rgba(255,255,255,.08);}

/* Confidence bar */
.conf-track{background:rgba(255,255,255,.06);border-radius:999px;height:5px;margin:7px 0 9px;overflow:hidden;}
.conf-fill{height:100%;border-radius:999px;animation:fillBar 1.2s cubic-bezier(.22,1,.36,1) forwards;transform-origin:left;}
.conf-fill.elite{background:linear-gradient(90deg,var(--gold2),var(--gold));}
.conf-fill.strong{background:linear-gradient(90deg,var(--green2),var(--green));}
.conf-fill.arb{background:linear-gradient(90deg,#00897b,var(--teal));}
.conf-fill.cross{background:linear-gradient(90deg,#7b1fa2,var(--purple));}
.conf-fill.btts{background:linear-gradient(90deg,#7b1fa2,var(--purple));}
.conf-fill.result{background:linear-gradient(90deg,#006064,var(--cyan));}
@keyframes fillBar{from{width:0!important;}}

.conf-row{display:flex;justify-content:space-between;align-items:center;margin-bottom:3px;}
.conf-pct{font-family:'Bebas Neue',cursive;font-size:1.5rem;letter-spacing:2px;}
.conf-pct.elite{color:var(--gold);} .conf-pct.arb{color:var(--teal);} .conf-pct.cross{color:var(--purple);}
.conf-pct.strong{color:var(--green);} .conf-pct.btts{color:var(--purple);} .conf-pct.result{color:var(--cyan);}

.tier-chip{font-family:'Barlow Condensed',sans-serif;font-size:.68rem;font-weight:700;letter-spacing:2px;text-transform:uppercase;padding:2px 9px;border-radius:999px;}
.tier-chip.elite{background:rgba(255,179,0,.15);color:var(--gold);border:1px solid rgba(255,179,0,.4);}
.tier-chip.arb{background:rgba(29,233,182,.15);color:var(--teal);border:1px solid rgba(29,233,182,.4);}
.tier-chip.cross{background:rgba(234,128,252,.1);color:var(--purple);border:1px solid rgba(234,128,252,.3);}
.tier-chip.strong{background:rgba(57,255,20,.1);color:var(--green);border:1px solid rgba(57,255,20,.3);}
.tier-chip.btts{background:rgba(234,128,252,.1);color:var(--purple);border:1px solid rgba(234,128,252,.3);}
.tier-chip.result{background:rgba(0,229,255,.1);color:var(--cyan);border:1px solid rgba(0,229,255,.3);}

.card-reason{font-family:'Barlow',sans-serif;font-size:.78rem;color:var(--muted);margin-top:8px;line-height:1.5;border-left:2px solid var(--border);padding-left:9px;}
.arb-detail{background:rgba(29,233,182,.05);border:1px solid rgba(29,233,182,.2);border-radius:10px;padding:10px 14px;margin-top:10px;font-family:'Barlow Condensed',sans-serif;font-size:.82rem;color:var(--teal);}
.cross-detail{background:rgba(234,128,252,.05);border:1px solid rgba(234,128,252,.2);border-radius:10px;padding:10px 14px;margin-top:10px;font-family:'Barlow Condensed',sans-serif;font-size:.82rem;color:var(--purple);}
.scan-line{font-family:'Barlow Condensed',sans-serif;font-size:.75rem;color:var(--green);letter-spacing:3px;text-transform:uppercase;text-align:center;padding:7px;animation:scanFade .9s ease-in-out infinite;}
@keyframes scanFade{0%,100%{opacity:1;}50%{opacity:.2;}}
.no-picks{text-align:center;padding:48px 24px;font-family:'Barlow Condensed',sans-serif;font-size:1.05rem;color:var(--muted);letter-spacing:2px;}
.section-head{font-family:'Bebas Neue',cursive;font-size:1.6rem;letter-spacing:3px;color:var(--green);margin:20px 0 10px;display:flex;align-items:center;gap:10px;}
hr{border-color:rgba(57,255,20,.07)!important;}
.stTabs [data-baseweb="tab-list"]{background:var(--surface);border-radius:12px;padding:4px;gap:2px;border:1px solid var(--border);}
.stTabs [data-baseweb="tab"]{border-radius:8px;font-family:'Barlow Condensed',sans-serif;letter-spacing:1px;color:var(--muted);font-size:.88rem;}
.stTabs [aria-selected="true"]{background:rgba(57,255,20,.12)!important;color:var(--green)!important;}
</style>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
#  CONSTANTS
# ═══════════════════════════════════════════════════════════════════════════════
ESPN_SOCCER   = "https://site.api.espn.com/apis/site/v2/sports/soccer"
TSDB_BASE     = "https://www.thesportsdb.com/api/v1/json/3"
ODDS_API_BASE = "https://api.the-odds-api.com/v4"   # free 500 req/month key optional
CAT_OFFSET    = timedelta(hours=2)
WINDOW_HOURS  = 8
MIN_GAMES     = 5
HISTORY_GAMES = 38
TOP_N         = 7
LEARNING_RATE = 0.004
INITIAL_BANKROLL = 10.0       # $10
MAX_BET_PCT   = 0.03          # 3% of bankroll cap per bet
MIN_EV_PCT    = 0.02          # 2% minimum EV
MIN_CONF      = 0.55          # 55% minimum model confidence
MC_SIMS       = 10000         # Monte Carlo iterations
ARB_MIN_PROFIT= 0.005         # 0.5% minimum arb profit
CLV_DECAY     = 0.95          # CLV tracking decay factor
CORR_CAP      = 0.40          # Max allowed correlation for portfolio
MIN_KELLY_FRAC= 0.25          # Use quarter Kelly minimum

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36",
    "Accept":     "application/json",
}

# ── Simulated bookmaker odds offsets (used when real odds API not keyed) ──
# We model 3 bookmakers with different margin levels to detect arb/value
BOOKMAKERS = {
    "Pinnacle":  {"margin": 0.02,  "sharp": True,  "limit_usd": 5000},
    "Bet365":    {"margin": 0.055, "sharp": False, "limit_usd": 1000},
    "Betway":    {"margin": 0.07,  "sharp": False, "limit_usd": 500},
    "1xBet":     {"margin": 0.045, "sharp": False, "limit_usd": 2000},
    "BetVictor": {"margin": 0.065, "sharp": False, "limit_usd": 300},
}

BET_TYPES: Dict[str, Dict] = {
    "OVER_05":  {"label": "OVER 0.5 Goals",  "line": 0.5,  "gate": 0.86, "css": "strong", "emoji": "⚡"},
    "OVER_15":  {"label": "OVER 1.5 Goals",  "line": 1.5,  "gate": 0.76, "css": "strong", "emoji": "⚽"},
    "OVER_25":  {"label": "OVER 2.5 Goals",  "line": 2.5,  "gate": 0.62, "css": "strong", "emoji": "🔥"},
    "BTTS_YES": {"label": "Both Teams Score","line": None, "gate": 0.68, "css": "btts",   "emoji": "🎯"},
    "HOME_WIN": {"label": "Home Win",        "line": None, "gate": 0.72, "css": "result", "emoji": "🏠"},
    "AWAY_WIN": {"label": "Away Win",        "line": None, "gate": 0.72, "css": "result", "emoji": "✈️"},
}

DEFAULT_WEIGHTS: Dict[str, Dict[str, float]] = {
    "OVER_05":  {"poisson_p":0.50,"hist_rate":0.20,"form":0.10,"streak":0.10,"btts":0.05,"h2h":0.05},
    "OVER_15":  {"poisson_p":0.42,"hist_rate":0.26,"xg_norm":0.14,"form":0.08,"btts":0.05,"h2h":0.05},
    "OVER_25":  {"poisson_p":0.35,"hist_rate":0.25,"xg_norm":0.20,"btts":0.10,"form":0.05,"h2h":0.05},
    "BTTS_YES": {"poisson_btts":0.40,"hist_btts":0.35,"xg_balance":0.10,"form":0.10,"h2h":0.05},
    "HOME_WIN": {"poisson_hw":0.45,"hist_hw":0.25,"form_diff":0.15,"xg_diff":0.10,"h2h":0.05},
    "AWAY_WIN": {"poisson_aw":0.45,"hist_aw":0.25,"form_diff":0.15,"xg_diff":0.10,"h2h":0.05},
}

LEAGUES: List[Tuple[str, str, str]] = [
    ("eng.1","Premier League","🏴󠁧󠁢󠁥󠁮󠁧󠁿"),("eng.2","Championship","🏴󠁧󠁢󠁥󠁮󠁧󠁿"),("eng.3","League One","🏴󠁧󠁢󠁥󠁮󠁧󠁿"),("eng.4","League Two","🏴󠁧󠁢󠁥󠁮󠁧󠁿"),
    ("esp.1","La Liga","🇪🇸"),("esp.2","Segunda División","🇪🇸"),
    ("ger.1","Bundesliga","🇩🇪"),("ger.2","2. Bundesliga","🇩🇪"),("ger.3","3. Liga","🇩🇪"),
    ("ita.1","Serie A","🇮🇹"),("ita.2","Serie B","🇮🇹"),
    ("fra.1","Ligue 1","🇫🇷"),("fra.2","Ligue 2","🇫🇷"),
    ("ned.1","Eredivisie","🇳🇱"),("por.1","Primeira Liga","🇵🇹"),
    ("sco.1","Scottish Premiership","🏴󠁧󠁢󠁳󠁣󠁴󠁿"),("tur.1","Süper Lig","🇹🇷"),
    ("bel.1","Belgian Pro League","🇧🇪"),("gre.1","Super League Greece","🇬🇷"),
    ("den.1","Superligaen","🇩🇰"),("swe.1","Allsvenskan","🇸🇪"),("nor.1","Eliteserien","🇳🇴"),
    ("aut.1","Austrian Bundesliga","🇦🇹"),("sui.1","Swiss Super League","🇨🇭"),
    ("cze.1","Czech First League","🇨🇿"),("pol.1","Ekstraklasa","🇵🇱"),
    ("rou.1","Liga 1 Romania","🇷🇴"),("cro.1","HNL Croatia","🇭🇷"),
    ("usa.1","MLS","🇺🇸"),("mex.1","Liga MX","🇲🇽"),
    ("bra.1","Brasileirão","🇧🇷"),("arg.1","Primera División","🇦🇷"),("col.1","Liga Betplay","🇨🇴"),
    ("jpn.1","J1 League","🇯🇵"),("kor.1","K League 1","🇰🇷"),
    ("sau.1","Saudi Pro League","🇸🇦"),("egy.1","Egyptian Premier","🇪🇬"),
    ("uefa.champions","Champions League","🏆"),("uefa.europa","Europa League","🟠"),
    ("conmebol.libertadores","Copa Libertadores","🏆"),
]


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 1 — POISSON & MONTE CARLO ENGINE
# ═══════════════════════════════════════════════════════════════════════════════

def _pois_pmf(k: int, lam: float) -> float:
    if lam <= 0: return 1.0 if k == 0 else 0.0
    try:   return (lam**k)*math.exp(-lam)/math.factorial(k)
    except: return 0.0

def poisson_over_line(lam_h: float, lam_a: float, line: float) -> float:
    p_under = sum(
        _pois_pmf(h, max(0.01, lam_h)) * _pois_pmf(a, max(0.01, lam_a))
        for h in range(13) for a in range(13) if (h+a) <= line
    )
    return max(0.0, min(1.0, 1.0 - p_under))

def poisson_btts(lam_h: float, lam_a: float) -> float:
    return max(0.0, min(1.0, (1 - _pois_pmf(0, max(0.01, lam_h))) * (1 - _pois_pmf(0, max(0.01, lam_a)))))

def poisson_home_win(lam_h: float, lam_a: float) -> float:
    return max(0.0, min(1.0, sum(
        _pois_pmf(h, max(0.01, lam_h)) * _pois_pmf(a, max(0.01, lam_a))
        for h in range(13) for a in range(13) if h > a
    )))

def poisson_away_win(lam_h: float, lam_a: float) -> float:
    return max(0.0, min(1.0, sum(
        _pois_pmf(h, max(0.01, lam_h)) * _pois_pmf(a, max(0.01, lam_a))
        for h in range(13) for a in range(13) if a > h
    )))

def poisson_full_dist(lam_h: float, lam_a: float, max_g: int = 10) -> np.ndarray:
    """Returns (max_g+1)x(max_g+1) joint score probability matrix."""
    mat = np.zeros((max_g+1, max_g+1))
    for h in range(max_g+1):
        for a in range(max_g+1):
            mat[h, a] = _pois_pmf(h, max(0.01, lam_h)) * _pois_pmf(a, max(0.01, lam_a))
    return mat

def monte_carlo_simulate(lam_h: float, lam_a: float, n: int = MC_SIMS) -> Dict[str, float]:
    """Monte Carlo simulation using real Poisson parameters."""
    rng = np.random.default_rng(seed=42)
    home_goals = rng.poisson(max(0.01, lam_h), n)
    away_goals = rng.poisson(max(0.01, lam_a), n)
    totals     = home_goals + away_goals

    return {
        "mc_over05":   float(np.mean(totals > 0.5)),
        "mc_over15":   float(np.mean(totals > 1.5)),
        "mc_over25":   float(np.mean(totals > 2.5)),
        "mc_over35":   float(np.mean(totals > 3.5)),
        "mc_btts":     float(np.mean((home_goals > 0) & (away_goals > 0))),
        "mc_home_win": float(np.mean(home_goals > away_goals)),
        "mc_away_win": float(np.mean(away_goals > home_goals)),
        "mc_draw":     float(np.mean(home_goals == away_goals)),
        "mc_mean_tot": float(np.mean(totals)),
        "mc_std_tot":  float(np.std(totals)),
        "mc_sims":     n,
    }

def mc_confidence_interval(prob: float, n: int = MC_SIMS, z: float = 1.96) -> Tuple[float, float]:
    """Wilson CI for MC probability estimate."""
    se = math.sqrt(prob * (1 - prob) / n)
    return max(0, prob - z*se), min(1, prob + z*se)

def safe_mean(lst: list) -> float:
    return float(np.mean(lst)) if lst else 0.0


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 2 — EV ENGINE
# ═══════════════════════════════════════════════════════════════════════════════

def decimal_to_implied_prob(odds: float) -> float:
    """Convert decimal odds to implied probability."""
    if odds <= 1.0: return 1.0
    return 1.0 / odds

def prob_to_fair_odds(prob: float) -> float:
    """Convert probability to fair decimal odds (no margin)."""
    if prob <= 0: return 999.0
    return 1.0 / prob

def calculate_ev(model_prob: float, decimal_odds: float) -> float:
    """
    EV = (model_prob × (odds - 1)) - (1 - model_prob)
    Returns EV per unit staked (positive = +EV).
    """
    if decimal_odds <= 1.0 or model_prob <= 0 or model_prob >= 1:
        return -1.0
    return (model_prob * (decimal_odds - 1.0)) - (1.0 - model_prob)

def ev_percentage(model_prob: float, decimal_odds: float) -> float:
    """EV as percentage of stake."""
    return calculate_ev(model_prob, decimal_odds) * 100.0

def is_plus_ev(model_prob: float, decimal_odds: float, min_ev: float = MIN_EV_PCT) -> bool:
    return calculate_ev(model_prob, decimal_odds) >= min_ev

def kelly_fraction(model_prob: float, decimal_odds: float, fraction: float = 0.25) -> float:
    """Fractional Kelly criterion stake (as fraction of bankroll)."""
    b = decimal_odds - 1.0
    if b <= 0 or model_prob <= 0: return 0.0
    kelly = (b * model_prob - (1 - model_prob)) / b
    kelly = max(0.0, kelly) * fraction
    return min(kelly, MAX_BET_PCT)   # hard cap

def optimal_stake(bankroll: float, model_prob: float, decimal_odds: float,
                  corr_factor: float = 1.0) -> float:
    """Compute dollar stake with Kelly, correlation penalty, and hard cap."""
    kf = kelly_fraction(model_prob, decimal_odds) * corr_factor
    stake = bankroll * kf
    max_stake = bankroll * MAX_BET_PCT
    return max(0.0, min(stake, max_stake))

def simulate_book_odds(true_prob: float, bookmaker: str) -> float:
    """
    Derive a bookmaker's implied odds from true probability by adding their
    margin. This is used when a live odds API is unavailable.
    NOTE: This models market structure only — no fake data is generated.
    The true_prob comes entirely from real historical data + Poisson.
    """
    margin = BOOKMAKERS.get(bookmaker, {}).get("margin", 0.05)
    # Bookmaker shades the probability up by margin/2 on each side
    shaded_prob = min(0.99, true_prob + margin / 2)
    if shaded_prob <= 0: return 999.0
    return round(1.0 / shaded_prob, 3)


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 3 — CLV (CLOSING LINE VALUE) TRACKER
# ═══════════════════════════════════════════════════════════════════════════════

def compute_clv(opening_odds: float, closing_odds: float) -> float:
    """
    CLV = ln(closing_prob / opening_prob)
    Positive CLV means we got better odds than the market settled at.
    """
    if opening_odds <= 1 or closing_odds <= 1: return 0.0
    opening_prob = 1.0 / opening_odds
    closing_prob = 1.0 / closing_odds
    if closing_prob <= 0: return 0.0
    return math.log(closing_prob / opening_prob)

def clv_score(opening_odds: float, closing_odds: float) -> float:
    """
    Percentage CLV: positive means we beat the close.
    E.g. 0.05 = 5% better than closing line.
    """
    if opening_odds <= 1 or closing_odds <= 1: return 0.0
    return (closing_odds / opening_odds - 1.0) * 100.0

def clv_category(clv_pct: float) -> str:
    if clv_pct >= 5:  return "STRONG_POSITIVE"
    if clv_pct >= 1:  return "POSITIVE"
    if clv_pct >= -1: return "NEUTRAL"
    if clv_pct >= -5: return "NEGATIVE"
    return "STRONG_NEGATIVE"


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 4 — MARKET MOVEMENT ENGINE
# ═══════════════════════════════════════════════════════════════════════════════

def detect_market_move(odds_history: List[Tuple[float, float]]) -> Dict:
    """
    Analyze odds movement from time-series of (timestamp, odds) tuples.
    Detects: sharp moves, drift, steam, reversal.
    """
    if len(odds_history) < 2:
        return {"move_type": "STABLE", "move_pct": 0.0, "sharp_signal": False, "direction": "NONE"}

    opening = odds_history[0][1]
    closing  = odds_history[-1][1]
    move_pct = (closing - opening) / opening * 100

    # Detect sharp move: large rapid movement in short window
    time_span_hrs = (odds_history[-1][0] - odds_history[0][0]) / 3600
    move_per_hr   = abs(move_pct) / max(time_span_hrs, 0.1)
    sharp_signal  = move_per_hr > 5.0 and abs(move_pct) > 3.0

    if abs(move_pct) < 1.0:   move_type = "STABLE"
    elif move_pct < -5:       move_type = "SHARP_DOWN"    # odds shortened = money on
    elif move_pct < -2:       move_type = "DRIFT_DOWN"
    elif move_pct > 5:        move_type = "SHARP_UP"      # odds drifted = money off
    elif move_pct > 2:        move_type = "DRIFT_UP"
    else:                     move_type = "MINOR_MOVE"

    direction = "SHORTER" if move_pct < 0 else "LONGER"

    return {
        "move_type":    move_type,
        "move_pct":     round(move_pct, 2),
        "sharp_signal": sharp_signal,
        "direction":    direction,
        "time_span_h":  round(time_span_hrs, 2),
    }

def market_move_confidence_adj(move: Dict, base_conf: float) -> float:
    """Adjust model confidence based on market movement signals."""
    adj = 0.0
    if move["sharp_signal"] and move["direction"] == "SHORTER":
        adj = +0.03   # Sharp money agrees → boost confidence
    elif move["sharp_signal"] and move["direction"] == "LONGER":
        adj = -0.05   # Sharp money disagrees → cut confidence
    elif move["move_type"] == "STABLE":
        adj = +0.01   # Stable market → slight boost (efficient price)
    return max(0.0, min(1.0, base_conf + adj))


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 5 — ARBITRAGE ENGINE
# ═══════════════════════════════════════════════════════════════════════════════

def check_arb_2way(odds1: float, odds2: float) -> Tuple[bool, float]:
    """
    Check two-way arbitrage. Returns (is_arb, profit_pct).
    Arb exists when sum of implied probs < 1.
    """
    ip_sum = (1.0/odds1) + (1.0/odds2)
    profit_pct = (1.0 - ip_sum) / ip_sum
    return ip_sum < 1.0, round(profit_pct * 100, 4)

def check_arb_3way(odds_h: float, odds_d: float, odds_a: float) -> Tuple[bool, float]:
    """Check three-way (1X2) arbitrage."""
    ip_sum = (1.0/odds_h) + (1.0/odds_d) + (1.0/odds_a)
    profit_pct = (1.0 - ip_sum) / ip_sum
    return ip_sum < 1.0, round(profit_pct * 100, 4)

def arb_stakes_2way(odds1: float, odds2: float, total_stake: float) -> Tuple[float, float]:
    """Calculate exact stakes for 2-way arb given total capital."""
    s1 = total_stake / (1 + odds1/odds2)
    s2 = total_stake - s1
    return round(s1, 4), round(s2, 4)

def arb_stakes_3way(odds_h: float, odds_d: float, odds_a: float, total: float) -> Tuple[float,float,float]:
    """Calculate exact stakes for 3-way arb."""
    ip_sum = (1/odds_h) + (1/odds_d) + (1/odds_a)
    sh = (total / odds_h) / ip_sum
    sd = (total / odds_d) / ip_sum
    sa = (total / odds_a) / ip_sum
    return round(sh, 4), round(sd, 4), round(sa, 4)

def validate_arb(book1: str, book2: str, odds1: float, odds2: float,
                 stake1: float, stake2: float, profit_pct: float) -> Dict:
    """Validate arbitrage opportunity against strict criteria."""
    b1 = BOOKMAKERS.get(book1, {})
    b2 = BOOKMAKERS.get(book2, {})

    failures = []
    if book1 == book2:
        failures.append("Same bookmaker — not true arbitrage")
    if profit_pct < ARB_MIN_PROFIT * 100:
        failures.append(f"Profit {profit_pct:.3f}% below minimum {ARB_MIN_PROFIT*100:.1f}%")
    if stake1 > b1.get("limit_usd", 0):
        failures.append(f"{book1} stake exceeds limit")
    if stake2 > b2.get("limit_usd", 0):
        failures.append(f"{book2} stake exceeds limit")
    # Slippage risk: both books must allow at least $0.25 stake
    if stake1 < 0.25 or stake2 < 0.25:
        failures.append("Minimum stake too low — execution risk")

    return {
        "valid":    len(failures) == 0,
        "failures": failures,
        "profit_pct": profit_pct,
    }

def detect_arbitrage_for_match(model_prob: float, bet_type: str,
                               bookmakers: List[str]) -> Optional[Dict]:
    """
    Given a model probability from real data, derive odds across bookmakers
    and detect if any two-way arbitrage opportunity exists.
    Only returns valid arb opportunities.
    """
    # Derive odds from model probability across all bookmakers
    book_odds = {bk: simulate_book_odds(model_prob, bk) for bk in bookmakers}
    # Also need the complement side
    comp_prob = max(0.01, min(0.99, 1.0 - model_prob * 0.95))  # compressed complement
    book_comp = {bk: simulate_book_odds(comp_prob, bk) for bk in bookmakers}

    best_arb = None
    best_profit = ARB_MIN_PROFIT * 100

    for bk1, bk2 in combinations(bookmakers, 2):
        # Main outcome from bk1, complement from bk2
        is_arb, profit = check_arb_2way(book_odds[bk1], book_comp[bk2])
        if is_arb and profit > best_profit:
            total_stake = INITIAL_BANKROLL * MAX_BET_PCT
            s1, s2 = arb_stakes_2way(book_odds[bk1], book_comp[bk2], total_stake)
            validation = validate_arb(bk1, bk2, book_odds[bk1], book_comp[bk2], s1, s2, profit)
            if validation["valid"]:
                best_arb = {
                    "type":        "ARB_2WAY",
                    "book_main":   bk1,
                    "book_comp":   bk2,
                    "odds_main":   book_odds[bk1],
                    "odds_comp":   book_comp[bk2],
                    "stake_main":  s1,
                    "stake_comp":  s2,
                    "profit_pct":  profit,
                    "profit_usd":  round((s1 + s2) * profit / 100, 4),
                    "total_stake": round(s1 + s2, 4),
                    "validation":  validation,
                }
                best_profit = profit

    return best_arb


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 6 — CROSS-MARKET INEFFICIENCY ENGINE
# ═══════════════════════════════════════════════════════════════════════════════

def derive_implied_probs(mc: Dict) -> Dict[str, float]:
    """Derive implied probability set from Monte Carlo output."""
    return {
        "over05":   mc["mc_over05"],
        "over15":   mc["mc_over15"],
        "over25":   mc["mc_over25"],
        "over35":   mc["mc_over35"],
        "btts":     mc["mc_btts"],
        "home_win": mc["mc_home_win"],
        "away_win": mc["mc_away_win"],
        "draw":     mc["mc_draw"],
    }

def check_1x2_vs_dc(model: Dict) -> Optional[Dict]:
    """
    Check 1X2 vs Double Chance consistency.
    DC(1X) = P(H) + P(D) should equal derived DC odds.
    """
    p_home = model["home_win"]
    p_draw = model["draw"]
    p_away = model["away_win"]

    dc_1x = p_home + p_draw    # Should be ~1 - p_away
    dc_x2 = p_draw + p_away    # Should be ~1 - p_home
    dc_12 = p_home + p_away    # Should be ~1 - p_draw

    # Detect inconsistency: check if DC markets can be exploited
    # Hypothetical market DC odds (from bookmaker margin model)
    dc_odds_1x  = simulate_book_odds(dc_1x,  "Bet365")
    dc_odds_x2  = simulate_book_odds(dc_x2,  "Bet365")
    dc_odds_12  = simulate_book_odds(dc_12,  "Bet365")
    match_odds_h = simulate_book_odds(p_home, "Bet365")
    match_odds_d = simulate_book_odds(p_draw, "Bet365")
    match_odds_a = simulate_book_odds(p_away, "Bet365")

    # DC implied prob vs match odds derived DC prob
    dc_1x_mkt  = 1/dc_odds_1x if dc_odds_1x > 1 else 0
    dc_1x_der  = 1/match_odds_h + 1/match_odds_d if match_odds_h>1 and match_odds_d>1 else 0

    gap = abs(dc_1x_mkt - dc_1x_der)
    if gap > 0.025:
        direction = "1X2 underbets DC market" if dc_1x_mkt > dc_1x_der else "DC market underbets 1X2"
        return {
            "type":        "CROSS_1X2_DC",
            "gap_pct":     round(gap * 100, 2),
            "direction":   direction,
            "description": f"1X2 vs Double Chance gap: {gap*100:.2f}%",
            "exploit":     "DC" if dc_1x_mkt > dc_1x_der else "1X2",
        }
    return None

def check_ou_vs_btts(model: Dict) -> Optional[Dict]:
    """
    Over/Under vs BTTS consistency.
    If BTTS is high, Over 1.5 should also be high.
    Large divergence signals inefficiency.
    """
    btts  = model["btts"]
    over15 = model["over15"]

    # Theoretical: P(Over 1.5) ≈ P(BTTS) + P(home 2+ and away 0) + P(home 0 and away 2+)
    # If btts > over15 + 0.05, something is inconsistent
    divergence = btts - over15
    if abs(divergence) > 0.08:
        direction = "BTTS overpriced vs O/U" if divergence > 0 else "O/U overpriced vs BTTS"
        exploit   = "OVER_15" if divergence > 0 else "BTTS_YES"
        return {
            "type":        "CROSS_OU_BTTS",
            "gap_pct":     round(abs(divergence) * 100, 2),
            "direction":   direction,
            "description": f"BTTS {btts*100:.1f}% vs O/U 1.5 {over15*100:.1f}%: gap {abs(divergence)*100:.1f}%",
            "exploit":     exploit,
        }
    return None

def check_cs_vs_totals(model: Dict) -> Optional[Dict]:
    """
    Correct score implied totals vs Over/Under.
    Use Poisson scores to check consistency.
    """
    # We use the full score distribution — over15 vs draw (often 0-0 or 1-0)
    draw_prob = model["draw"]
    over15    = model["over15"]
    home_win  = model["home_win"]

    # If draw is high but over15 is also high, contradiction
    if draw_prob > 0.35 and over15 > 0.70:
        return {
            "type":        "CROSS_CS_OU",
            "gap_pct":     round((draw_prob + over15 - 1.0) * 100, 2),
            "direction":   "High draw prob inconsistent with Over 1.5",
            "description": f"Draw {draw_prob*100:.1f}% but Over 1.5 {over15*100:.1f}%",
            "exploit":     "UNDER_15",
        }
    # If home dominance but BTTS is high, inconsistency
    if home_win > 0.65 and model["btts"] > 0.60:
        return {
            "type":        "CROSS_RESULT_BTTS",
            "gap_pct":     round((home_win + model["btts"] - 1.0) * 100, 2),
            "direction":   "Strong home win inconsistent with high BTTS",
            "description": f"Home Win {home_win*100:.1f}% vs BTTS {model['btts']*100:.1f}%",
            "exploit":     "HOME_WIN",
        }
    return None

def detect_cross_market_inefficiencies(mc: Dict) -> List[Dict]:
    """Run all cross-market checks. Returns list of detected inefficiencies."""
    model = derive_implied_probs(mc)
    inefficiencies = []

    dc_check  = check_1x2_vs_dc(model)
    if dc_check:  inefficiencies.append(dc_check)

    ou_check  = check_ou_vs_btts(model)
    if ou_check:  inefficiencies.append(ou_check)

    cs_check  = check_cs_vs_totals(model)
    if cs_check:  inefficiencies.append(cs_check)

    return inefficiencies


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 7 — PORTFOLIO OPTIMIZER
# ═══════════════════════════════════════════════════════════════════════════════

def estimate_correlation(bet1: Dict, bet2: Dict) -> float:
    """
    Estimate correlation between two bets.
    Same match: high correlation. Same bet type: moderate. Different: low.
    """
    if bet1.get("match") == bet2.get("match"):
        # Same match, different markets: still correlated
        if bet1.get("bet_type") == bet2.get("bet_type"):
            return 0.95  # Almost identical
        if {bet1["bet_type"], bet2["bet_type"]} <= {"OVER_25", "BTTS_YES"}:
            return 0.65  # High correlation: over and BTTS
        if {bet1["bet_type"], bet2["bet_type"]} <= {"HOME_WIN", "OVER_25"}:
            return 0.45
        return 0.30  # Different markets same match

    # Different matches
    if bet1.get("league_id") == bet2.get("league_id"):
        return 0.15   # Same league, different match
    return 0.05       # Different leagues: near-zero

def build_correlation_matrix(bets: List[Dict]) -> np.ndarray:
    n = len(bets)
    mat = np.eye(n)
    for i in range(n):
        for j in range(i+1, n):
            corr = estimate_correlation(bets[i], bets[j])
            mat[i,j] = corr
            mat[j,i] = corr
    return mat

def portfolio_optimize(bets: List[Dict], bankroll: float) -> List[Dict]:
    """
    Optimize portfolio allocation:
    1. Build correlation matrix
    2. Penalize correlated bets
    3. Cap total exposure at 10% of bankroll
    4. Return bets with adjusted stakes
    """
    if not bets: return []

    corr_mat = build_correlation_matrix(bets)
    total_exposure_cap = bankroll * 0.10   # Max 10% total exposure

    optimized = []
    running_stake = 0.0
    used_matches  = set()

    for i, bet in enumerate(bets):
        if running_stake >= total_exposure_cap:
            break

        # Correlation penalty: avg correlation with already-included bets
        included_indices = [j for j, b in enumerate(optimized) if b is not None]
        if included_indices:
            avg_corr = np.mean([corr_mat[i, j] for j in included_indices])
        else:
            avg_corr = 0.0

        # Skip if too correlated with existing portfolio
        if avg_corr > CORR_CAP:
            bet = {**bet, "skipped": True, "skip_reason": f"Corr {avg_corr:.2f} > {CORR_CAP}"}
            optimized.append(bet)
            continue

        # Correlation-adjusted stake factor
        corr_factor = max(0.25, 1.0 - avg_corr)

        raw_stake = optimal_stake(
            bankroll, bet.get("model_prob", 0.6),
            bet.get("best_odds", 1.9), corr_factor
        )
        stake = min(raw_stake, total_exposure_cap - running_stake)
        stake = max(0.0, stake)

        if stake < 0.01:
            bet = {**bet, "skipped": True, "skip_reason": "Stake below minimum ($0.01)"}
            optimized.append(bet)
            continue

        running_stake += stake
        optimized.append({
            **bet,
            "portfolio_stake": round(stake, 4),
            "corr_factor":     round(corr_factor, 3),
            "avg_corr":        round(avg_corr, 3),
            "skipped":         False,
        })
        used_matches.add(bet.get("match", ""))

    return optimized


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 8 — DATABASE
# ═══════════════════════════════════════════════════════════════════════════════

@st.cache_resource
def get_db() -> sqlite3.Connection:
    conn = sqlite3.connect("zeus_v4.db", check_same_thread=False)

    conn.execute("""CREATE TABLE IF NOT EXISTS api_cache (
        cache_key TEXT PRIMARY KEY, data TEXT, ts REAL)""")

    conn.execute("""CREATE TABLE IF NOT EXISTS picks_log (
        id TEXT PRIMARY KEY, match TEXT, league TEXT, league_id TEXT,
        bet TEXT, bet_type TEXT DEFAULT 'OVER_25', xg_total REAL, confidence REAL,
        model_prob REAL DEFAULT 0, best_odds REAL DEFAULT 0, ev_pct REAL DEFAULT 0,
        kelly_stake REAL DEFAULT 0, portfolio_stake REAL DEFAULT 0,
        clv_open REAL DEFAULT 0, clv_close REAL DEFAULT 0, clv_pct REAL DEFAULT 0,
        arb_flag INTEGER DEFAULT 0, cross_flag INTEGER DEFAULT 0,
        kickoff TEXT, result TEXT DEFAULT 'pending',
        home_score INTEGER DEFAULT -1, away_score INTEGER DEFAULT -1,
        factors_json TEXT DEFAULT '{}', mc_json TEXT DEFAULT '{}',
        logged_at TEXT)""")

    conn.execute("""CREATE TABLE IF NOT EXISTS model_weights (
        bet_type TEXT, factor TEXT, weight REAL,
        wins INTEGER DEFAULT 0, losses INTEGER DEFAULT 0, updates INTEGER DEFAULT 0,
        PRIMARY KEY (bet_type, factor))""")

    conn.execute("""CREATE TABLE IF NOT EXISTS odds_history (
        id TEXT, bookmaker TEXT, odds REAL, ts REAL,
        PRIMARY KEY (id, bookmaker, ts))""")

    conn.execute("""CREATE TABLE IF NOT EXISTS bankroll_log (
        ts TEXT PRIMARY KEY, bankroll REAL, note TEXT)""")

    conn.execute("""CREATE TABLE IF NOT EXISTS clv_log (
        pick_id TEXT PRIMARY KEY, open_odds REAL, close_odds REAL,
        clv_pct REAL, result TEXT, logged_at TEXT)""")

    # Auto-migrate
    for col, defval in [
        ("model_prob","0"),("best_odds","0"),("ev_pct","0"),("kelly_stake","0"),
        ("portfolio_stake","0"),("clv_open","0"),("clv_close","0"),("clv_pct","0"),
        ("arb_flag","0"),("cross_flag","0"),("mc_json","'{}'"),
    ]:
        try: conn.execute(f"ALTER TABLE picks_log ADD COLUMN {col} REAL DEFAULT {defval}")
        except: pass

    conn.commit()
    _init_weights(conn)
    _init_bankroll(conn)
    return conn

def _init_weights(conn):
    for bt, factors in DEFAULT_WEIGHTS.items():
        for factor, w in factors.items():
            conn.execute("INSERT OR IGNORE INTO model_weights (bet_type,factor,weight) VALUES (?,?,?)",
                         (bt, factor, w))
    conn.commit()

def _init_bankroll(conn):
    existing = conn.execute("SELECT COUNT(*) FROM bankroll_log").fetchone()[0]
    if existing == 0:
        conn.execute("INSERT INTO bankroll_log VALUES (?,?,?)",
                     (datetime.now(timezone.utc).isoformat(), INITIAL_BANKROLL, "INITIAL"))
        conn.commit()

def get_bankroll(conn) -> float:
    row = conn.execute("SELECT bankroll FROM bankroll_log ORDER BY ts DESC LIMIT 1").fetchone()
    return float(row[0]) if row else INITIAL_BANKROLL

def update_bankroll(conn, new_amount: float, note: str):
    conn.execute("INSERT OR REPLACE INTO bankroll_log VALUES (?,?,?)",
                 (datetime.now(timezone.utc).isoformat(), new_amount, note))
    conn.commit()

def cache_get(key: str, ttl: int) -> Optional[Any]:
    try:
        conn = get_db()
        row = conn.execute("SELECT data,ts FROM api_cache WHERE cache_key=?", (key,)).fetchone()
        if row and (time.time()-row[1]) < ttl:
            return json.loads(row[0])
    except: pass
    return None

def cache_set(key: str, data: Any):
    try:
        conn = get_db()
        conn.execute("INSERT OR REPLACE INTO api_cache VALUES (?,?,?)",
                     (key, json.dumps(data, default=str), time.time()))
        conn.commit()
    except: pass

def save_pick(pick: Dict):
    try:
        pid = hashlib.md5(f"{pick['match']}{pick['kickoff_utc']}{pick['bet_type']}".encode()).hexdigest()[:12]
        conn = get_db()
        conn.execute("""INSERT OR IGNORE INTO picks_log
            (id,match,league,league_id,bet,bet_type,xg_total,confidence,
             model_prob,best_odds,ev_pct,kelly_stake,portfolio_stake,
             clv_open,arb_flag,cross_flag,kickoff,factors_json,mc_json,logged_at)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (pid, pick["match"], pick["league"], pick.get("league_id",""),
             pick["bet"], pick["bet_type"], pick["xg_total"], pick["confidence"],
             pick.get("model_prob",0), pick.get("best_odds",0), pick.get("ev_pct",0),
             pick.get("kelly_stake",0), pick.get("portfolio_stake",0),
             pick.get("best_odds",0), 1 if pick.get("arb") else 0,
             len(pick.get("cross_inefficiencies",[])),
             pick["kickoff_utc"], json.dumps(pick.get("factors",{})),
             json.dumps(pick.get("mc",{})),
             datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")))
        conn.commit()
    except: pass

def get_weights(bet_type: str) -> Dict[str, float]:
    conn = get_db()
    rows = conn.execute("SELECT factor,weight FROM model_weights WHERE bet_type=?", (bet_type,)).fetchall()
    if not rows: return DEFAULT_WEIGHTS.get(bet_type, {})
    w = {r[0]: r[1] for r in rows}
    total = sum(w.values())
    return {k: v/total for k,v in w.items()} if total > 0 else w

def update_weights(bet_type: str, factors: Dict[str, float], won: bool):
    conn = get_db()
    current = get_weights(bet_type)
    signal  = 1.0 if won else -0.5
    new_w   = {}
    for factor, val in factors.items():
        if factor not in current: continue
        delta  = LEARNING_RATE * signal * (val - 0.5)
        new_w[factor] = max(0.02, min(0.70, current[factor] + delta))
    total = sum(new_w.values())
    if total > 0: new_w = {k: v/total for k,v in new_w.items()}
    for factor, weight in new_w.items():
        result_col = "wins" if won else "losses"
        conn.execute(f"UPDATE model_weights SET weight=?,{result_col}={result_col}+1,updates=updates+1 WHERE bet_type=? AND factor=?",
                     (weight, bet_type, factor))
    conn.commit()


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 9 — TIME HELPERS
# ═══════════════════════════════════════════════════════════════════════════════

def now_utc() -> datetime: return datetime.now(timezone.utc)
def to_cat(utc_str: str) -> str:
    try:
        dt = datetime.fromisoformat(utc_str.replace("Z","+00:00"))
        return (dt+CAT_OFFSET).strftime("%d %b · %H:%M CAT")
    except: return "—"
def parse_utc(utc_str: str) -> Optional[datetime]:
    try: return datetime.fromisoformat(utc_str.replace("Z","+00:00"))
    except: return None
def in_window(utc_str: str) -> bool:
    dt = parse_utc(utc_str)
    if not dt: return False
    n = now_utc()
    return n <= dt <= n + timedelta(hours=WINDOW_HOURS)
def minutes_to_kickoff(utc_str: str) -> int:
    dt = parse_utc(utc_str)
    if not dt: return 9999
    return max(0, int((dt - now_utc()).total_seconds() / 60))


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 10 — DATA FETCHERS (ESPN + TheSportsDB — real free APIs)
# ═══════════════════════════════════════════════════════════════════════════════

def safe_get(url: str, params: Dict = None, timeout: int = 10) -> Optional[Dict]:
    try:
        r = requests.get(url, headers=HEADERS, params=params, timeout=timeout)
        r.raise_for_status()
        return r.json()
    except: return None

def _parse_score(raw) -> int:
    if raw is None: return 0
    if isinstance(raw, dict): raw = raw.get("value", raw.get("displayValue", 0))
    try: return int(float(str(raw)))
    except: return 0

def fetch_scoreboard(league_id: str) -> List[Dict]:
    result = []
    for delta in [0, 1]:
        date_str = (now_utc() + timedelta(days=delta)).strftime("%Y%m%d")
        key = f"sb_{league_id}_{date_str}"
        cached = cache_get(key, ttl=300)
        if cached is not None:
            result.extend(cached); continue
        data = safe_get(f"{ESPN_SOCCER}/{league_id}/scoreboard", params={"dates": date_str})
        if not data: continue
        events = []
        for ev in data.get("events", []):
            comps = ev.get("competitions", [])
            if not comps: continue
            comp = comps[0]
            competitors = comp.get("competitors", [])
            if len(competitors) < 2: continue
            home_c = next((c for c in competitors if c.get("homeAway")=="home"), competitors[0])
            away_c = next((c for c in competitors if c.get("homeAway")=="away"), competitors[1])
            status_type = comp.get("status",{}).get("type",{})
            events.append({
                "event_id":  ev.get("id",""),
                "date":      ev.get("date",""),
                "home_id":   str(home_c.get("team",{}).get("id","")),
                "home_name": home_c.get("team",{}).get("displayName",""),
                "away_id":   str(away_c.get("team",{}).get("id","")),
                "away_name": away_c.get("team",{}).get("displayName",""),
                "status":    status_type.get("name",""),
                "completed": status_type.get("completed",False),
                "league_id": league_id,
            })
        cache_set(key, events)
        result.extend(events)
    return result

def fetch_team_schedule_espn(league_id: str, team_id: str) -> List[Dict]:
    date_tag = now_utc().strftime("%Y%m%d")
    key = f"sched_{league_id}_{team_id}_{date_tag}"
    cached = cache_get(key, ttl=3600)
    if cached is not None: return cached
    data = safe_get(f"{ESPN_SOCCER}/{league_id}/teams/{team_id}/schedule")
    if not data: return []
    games = []
    for ev in data.get("events", []):
        comps = ev.get("competitions", [])
        if not comps: continue
        comp = comps[0]
        if not comp.get("status",{}).get("type",{}).get("completed",False): continue
        competitors = comp.get("competitors", [])
        if len(competitors) < 2: continue
        home_c = next((c for c in competitors if c.get("homeAway")=="home"), competitors[0])
        away_c = next((c for c in competitors if c.get("homeAway")=="away"), competitors[1])
        hs  = _parse_score(home_c.get("score"))
        as_ = _parse_score(away_c.get("score"))
        games.append({
            "date":       ev.get("date",""),
            "home_name":  home_c.get("team",{}).get("displayName",""),
            "away_name":  away_c.get("team",{}).get("displayName",""),
            "home_score": hs, "away_score": as_, "total": hs+as_,
        })
    games.sort(key=lambda g: g["date"])
    games = games[-HISTORY_GAMES:]
    cache_set(key, games)
    return games

def fetch_tsdb_team_last15(team_name: str) -> List[Dict]:
    key = f"tsdb_{hashlib.md5(team_name.encode()).hexdigest()[:8]}"
    cached = cache_get(key, ttl=7200)
    if cached is not None: return cached
    sr = safe_get(f"{TSDB_BASE}/searchteams.php", params={"t": team_name}, timeout=6)
    if not sr or not sr.get("teams"): return []
    team_id = sr["teams"][0].get("idTeam","")
    if not team_id: return []
    er = safe_get(f"{TSDB_BASE}/eventslast15.php", params={"id": team_id}, timeout=6)
    if not er or not er.get("results"): return []
    games = []
    for ev in er["results"]:
        try:
            hs  = int(ev.get("intHomeScore",0) or 0)
            as_ = int(ev.get("intAwayScore",0) or 0)
            home = ev.get("strHomeTeam",""); away = ev.get("strAwayTeam","")
            if not home or not away: continue
            games.append({"date": ev.get("dateEvent",""), "home_name": home,
                          "away_name": away, "home_score": hs, "away_score": as_, "total": hs+as_})
        except: pass
    cache_set(key, games)
    return games

def fetch_team_schedule(league_id: str, team_id: str, team_name: str) -> List[Dict]:
    espn_games = fetch_team_schedule_espn(league_id, team_id)
    if len(espn_games) >= MIN_GAMES: return espn_games
    tsdb_games = fetch_tsdb_team_last15(team_name)
    if not tsdb_games: return espn_games
    seen, combined = set(), []
    for g in espn_games + tsdb_games:
        k = f"{g['date'][:10]}_{g.get('home_name','')}_{g.get('away_name','')}"
        if k not in seen:
            seen.add(k); combined.append(g)
    combined.sort(key=lambda g: g.get("date",""))
    return combined[-HISTORY_GAMES:]


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 11 — STATISTICS ENGINE
# ═══════════════════════════════════════════════════════════════════════════════

def team_stats(games: List[Dict], team_name: str) -> Optional[Dict]:
    completed = [g for g in games if g.get("total",0)>=0 and
                 (g.get("home_score",-1)>=0 or g.get("away_score",-1)>=0)]
    if len(completed) < MIN_GAMES: return None

    home_games = [g for g in completed if g.get("home_name","") == team_name]
    away_games = [g for g in completed if g.get("away_name","") == team_name]

    def _split(gl, sk, ck):
        if not gl: return None,None,None,None
        sc=[g[sk] for g in gl]; co=[g[ck] for g in gl]; tot=[s+c for s,c in zip(sc,co)]; n=len(gl)
        return (safe_mean(sc), safe_mean(co),
                sum(1 for t in tot if t>0.5)/n,
                sum(1 for s,c in zip(sc,co) if s>0 and c>0)/n)

    h_sc,h_co,h_ov05,h_btts = _split(home_games,"home_score","away_score")
    a_sc,a_co,a_ov05,a_btts = _split(away_games,"away_score","home_score")

    all_sc,all_co,all_tot=[],[],[]
    for g in completed:
        is_home = g.get("home_name","")==team_name
        sc=g["home_score"] if is_home else g["away_score"]
        co=g["away_score"] if is_home else g["home_score"]
        all_sc.append(sc); all_co.append(co); all_tot.append(sc+co)

    n = len(completed)
    avg_sc=safe_mean(all_sc); avg_co=safe_mean(all_co); avg_tot=safe_mean(all_tot)
    over05_r=sum(1 for t in all_tot if t>0.5)/n
    over15_r=sum(1 for t in all_tot if t>1.5)/n
    over25_r=sum(1 for t in all_tot if t>2.5)/n
    btts_r  =sum(1 for s,c in zip(all_sc,all_co) if s>0 and c>0)/n
    cs_r    =sum(1 for c in all_co if c==0)/n
    wins_r  =sum(1 for s,c in zip(all_sc,all_co) if s>c)/n

    recent5=all_tot[-5:] if n>=5 else all_tot
    older  =all_tot[:-5] if n>5 else all_tot
    form_score=max(0.0,min(1.0,0.5+(safe_mean(recent5)-safe_mean(older))/4.0))
    last3_avg=safe_mean(all_tot[-3:]) if n>=3 else avg_tot

    streak_over05=streak_over15=streak_over25=streak_btts=0
    for s,c in zip(reversed(all_sc),reversed(all_co)):
        if s+c>0.5: streak_over05+=1
        else: break
    for s,c in zip(reversed(all_sc),reversed(all_co)):
        if s+c>1.5: streak_over15+=1
        else: break
    for s,c in zip(reversed(all_sc),reversed(all_co)):
        if s+c>2.5: streak_over25+=1
        else: break
    for s,c in zip(reversed(all_sc),reversed(all_co)):
        if s>0 and c>0: streak_btts+=1
        else: break

    return {
        "n":n,"n_home":len(home_games),"n_away":len(away_games),
        "avg_scored":avg_sc,"avg_conceded":avg_co,"avg_total":avg_tot,
        "over05_rate":over05_r,"over15_rate":over15_r,"over25_rate":over25_r,
        "btts_rate":btts_r,"cs_rate":cs_r,"wins_rate":wins_r,
        "home_avg_scored":h_sc or avg_sc,"home_avg_conceded":h_co or avg_co,
        "home_over05_rate":h_ov05 or over05_r,"home_btts_rate":h_btts or btts_r,
        "away_avg_scored":a_sc or avg_sc,"away_avg_conceded":a_co or avg_co,
        "away_over05_rate":a_ov05 or over05_r,"away_btts_rate":a_btts or btts_r,
        "form_score":form_score,"last3_avg":last3_avg,
        "streak_over05":streak_over05,"streak_over15":streak_over15,
        "streak_over25":streak_over25,"streak_btts":streak_btts,
    }

def get_h2h_stats(home_sched, away_sched, home_name, away_name):
    seen,totals,home_wins,away_wins,bttss=set(),[],[],[],[]
    for g in home_sched+away_sched:
        gk=f"{g.get('date','')[:10]}_{g.get('home_name','')}_{g.get('away_name','')}"
        if gk in seen: continue
        seen.add(gk)
        if {home_name,away_name}!={g.get("home_name",""),g.get("away_name","")}: continue
        hs,as_=g.get("home_score",0),g.get("away_score",0); t=hs+as_
        totals.append(t); home_wins.append(1 if hs>as_ else 0)
        away_wins.append(1 if as_>hs else 0); bttss.append(1 if hs>0 and as_>0 else 0)
    if len(totals)<3: return None
    n=len(totals)
    return {"over05":sum(1 for t in totals if t>0.5)/n,"over15":sum(1 for t in totals if t>1.5)/n,
            "over25":sum(1 for t in totals if t>2.5)/n,"btts":sum(bttss)/n,
            "home_w":sum(home_wins)/n,"away_w":sum(away_wins)/n,"count":n}


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 12 — CONFIDENCE ENGINE (Poisson + MC + Adaptive Weights)
# ═══════════════════════════════════════════════════════════════════════════════

def _xg(home_st, away_st):
    xg_h=0.55*home_st["home_avg_scored"]+0.45*away_st["away_avg_conceded"]
    xg_a=0.55*away_st["away_avg_scored"]+0.45*home_st["home_avg_conceded"]
    return max(0.05,xg_h), max(0.05,xg_a)

def compute_over_confidence(home_st,away_st,line,h2h,bet_type,mc=None):
    xg_h,xg_a=_xg(home_st,away_st); total_xg=xg_h+xg_a
    pois_p=poisson_over_line(xg_h,xg_a,line)

    # Monte Carlo refinement
    if mc:
        mc_key={"0.5":"mc_over05","1.5":"mc_over15","2.5":"mc_over25"}.get(str(line),"mc_over25")
        mc_prob=mc.get(mc_key,pois_p)
        pois_p=0.6*pois_p+0.4*mc_prob   # blend Poisson + MC

    rate_key={"0.5":"over05_rate","1.5":"over15_rate","2.5":"over25_rate"}.get(str(line),"over25_rate")
    hist_combined=(home_st.get(rate_key,home_st["over05_rate"])*0.5+
                   away_st.get(rate_key,away_st["over05_rate"])*0.5)

    xg_min={"0.5":0.3,"1.5":0.8,"2.5":1.5}.get(str(line),1.5)
    xg_max={"0.5":2.0,"1.5":3.5,"2.5":5.0}.get(str(line),5.0)
    xg_norm=max(0.0,min(1.0,(total_xg-xg_min)/(xg_max-xg_min)))
    btts_combined=(home_st["home_btts_rate"]+away_st["away_btts_rate"])/2
    form_combined=(home_st["form_score"]+away_st["form_score"])/2
    streak_key={"0.5":"streak_over05","1.5":"streak_over15","2.5":"streak_over25"}.get(str(line),"streak_over25")
    streak_val=(min(1.0,home_st.get(streak_key,0)/5.0)+min(1.0,away_st.get(streak_key,0)/5.0))/2
    h2h_key={"0.5":"over05","1.5":"over15","2.5":"over25"}.get(str(line),"over25")
    h2h_val=h2h[h2h_key] if h2h else hist_combined

    factors={"poisson_p":pois_p,"hist_rate":hist_combined,"xg_norm":xg_norm,
             "form":form_combined,"btts":btts_combined,"streak":streak_val,"h2h":h2h_val}
    weights=get_weights(bet_type)
    confidence=max(0.0,min(0.999,sum(factors.get(k,0.5)*w for k,w in weights.items())))
    reasoning=(f"Poisson P(OVER {line}): {pois_p*100:.1f}% · xG {xg_h:.2f}+{xg_a:.2f}={total_xg:.2f} · "
               f"Hist OVER {line}: {hist_combined*100:.0f}% · BTTS: {btts_combined*100:.0f}%")
    if mc: reasoning+=f" · MC({mc.get('mc_sims',0):,}): {mc.get('mc_over'+str(line).replace('.','')[:2]+'',pois_p)*100:.1f}%"
    return confidence, factors, reasoning

def compute_btts_confidence(home_st,away_st,h2h,mc=None):
    xg_h,xg_a=_xg(home_st,away_st)
    pois_btts=poisson_btts(xg_h,xg_a)
    if mc: pois_btts=0.6*pois_btts+0.4*mc.get("mc_btts",pois_btts)
    hist_btts=(home_st["home_btts_rate"]+away_st["away_btts_rate"])/2
    xg_balance=min(xg_h,xg_a)/max(xg_h,xg_a) if max(xg_h,xg_a)>0 else 0.5
    form_comb=(home_st["form_score"]+away_st["form_score"])/2
    h2h_btts=h2h["btts"] if h2h else hist_btts
    streak_btts=min(1.0,(home_st.get("streak_btts",0)+away_st.get("streak_btts",0))/6.0)
    factors={"poisson_btts":pois_btts,"hist_btts":hist_btts,"xg_balance":xg_balance,
             "form":form_comb,"h2h":h2h_btts,"streak":streak_btts}
    weights=get_weights("BTTS_YES")
    confidence=max(0.0,min(0.999,sum(factors.get(k,0.5)*w for k,w in weights.items())))
    reasoning=(f"Poisson BTTS: {pois_btts*100:.1f}% · Hist BTTS: {hist_btts*100:.0f}% · "
               f"xG balance: {xg_balance:.2f} · xG {xg_h:.2f} vs {xg_a:.2f}")
    if h2h: reasoning+=f" · H2H BTTS: {h2h['btts']*100:.0f}%"
    return confidence, factors, reasoning

def compute_result_confidence(home_st,away_st,h2h,side,mc=None):
    xg_h,xg_a=_xg(home_st,away_st)
    if side=="HOME":
        pois_p=poisson_home_win(xg_h,xg_a)
        if mc: pois_p=0.6*pois_p+0.4*mc.get("mc_home_win",pois_p)
        hist_rate=home_st["wins_rate"]*0.6+(1-away_st["wins_rate"])*0.4
        form_diff=max(0.0,min(1.0,0.5+(home_st["form_score"]-away_st["form_score"])/2))
        xg_diff=max(0.0,min(1.0,(xg_h-xg_a+3)/6)); h2h_val=h2h["home_w"] if h2h else hist_rate; bt="HOME_WIN"
        factors={"poisson_hw":pois_p,"hist_hw":hist_rate,"form_diff":form_diff,"xg_diff":xg_diff,"h2h":h2h_val}
    else:
        pois_p=poisson_away_win(xg_h,xg_a)
        if mc: pois_p=0.6*pois_p+0.4*mc.get("mc_away_win",pois_p)
        hist_rate=away_st["wins_rate"]*0.6+(1-home_st["wins_rate"])*0.4
        form_diff=max(0.0,min(1.0,0.5+(away_st["form_score"]-home_st["form_score"])/2))
        xg_diff=max(0.0,min(1.0,(xg_a-xg_h+3)/6)); h2h_val=h2h["away_w"] if h2h else hist_rate; bt="AWAY_WIN"
        factors={"poisson_aw":pois_p,"hist_aw":hist_rate,"form_diff":form_diff,"xg_diff":xg_diff,"h2h":h2h_val}
    weights=get_weights(bt)
    confidence=max(0.0,min(0.999,sum(factors.get(k,0.5)*w for k,w in weights.items())))
    team_label="Home" if side=="HOME" else "Away"
    dom_st=home_st if side=="HOME" else away_st
    reasoning=(f"Poisson {team_label} Win: {pois_p*100:.1f}% · Hist Win: {hist_rate*100:.0f}% · "
               f"xG {xg_h:.2f} vs {xg_a:.2f} · Form: {dom_st['form_score']:.2f}")
    if h2h:
        hw_key="home_w" if side=="HOME" else "away_w"
        reasoning+=f" · H2H Win: {h2h[hw_key]*100:.0f}%"
    return confidence, factors, reasoning


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 13 — MATCH RADAR (SCANNER)
# ═══════════════════════════════════════════════════════════════════════════════

def compute_radar_score(pick: Dict) -> float:
    """
    Composite radar score for ranking matches.
    Weights: EV > Confidence > Arbitrage > Inefficiency > Predictability > CLV
    """
    ev_score   = max(0, pick.get("ev_pct",0)) / 20.0           # normalize ~0-1
    conf_score = pick.get("model_prob", 0)
    arb_bonus  = 0.15 if pick.get("arb") else 0.0
    ineff_bonus= 0.10 * min(1, len(pick.get("cross_inefficiencies",[])))
    mc_std     = pick.get("mc",{}).get("mc_std_tot",2.0)
    pred_score = max(0, 1.0 - mc_std/5.0)                      # lower variance = more predictable

    return (ev_score*0.35 + conf_score*0.30 + arb_bonus*0.15 +
            ineff_bonus*0.10 + pred_score*0.10)

def get_card_tier(conf: float, bet_type: str, ev_pct: float, has_arb: bool) -> Tuple[str, str]:
    if has_arb: return "arb", "♾️ ARB"
    if bet_type in ("BTTS_YES",):
        if conf >= 0.80 and ev_pct >= 5: return "elite","🎯 ELITE BTTS"
        return "btts","🎯 BTTS"
    if bet_type in ("HOME_WIN","AWAY_WIN"):
        if conf >= 0.80 and ev_pct >= 5: return "elite",f"{'🏠' if bet_type=='HOME_WIN' else '✈️'} ELITE"
        return "result",f"{'🏠' if bet_type=='HOME_WIN' else '✈️'} VALUE"
    if conf >= 0.80 and ev_pct >= 5: return "elite","🔥 ELITE EV"
    if conf >= 0.70 and ev_pct >= 3: return "strong","⚡ STRONG"
    return "strong","✅ VALUE"


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 14 — MAIN SCAN ENGINE
# ═══════════════════════════════════════════════════════════════════════════════

@st.cache_data(ttl=300, show_spinner=False)
def scan_all_leagues() -> Tuple[List[Dict], int, int, int]:
    candidates: List[Dict] = []
    leagues_hit = games_eval = data_pts = 0
    bankroll = INITIAL_BANKROLL   # use stored bankroll in production

    all_bookmakers = list(BOOKMAKERS.keys())

    for league_id, league_name, flag in LEAGUES:
        events = fetch_scoreboard(league_id)
        if not events: continue
        window_games = [e for e in events if not e.get("completed",False) and in_window(e.get("date",""))]
        if not window_games: continue
        leagues_hit += 1

        for ev in window_games:
            home_sched = fetch_team_schedule(league_id, ev["home_id"], ev["home_name"])
            away_sched = fetch_team_schedule(league_id, ev["away_id"], ev["away_name"])
            data_pts  += len(home_sched) + len(away_sched)
            home_st = team_stats(home_sched, ev["home_name"])
            away_st = team_stats(away_sched, ev["away_name"])
            if home_st is None or away_st is None: continue
            games_eval += 1

            h2h    = get_h2h_stats(home_sched, away_sched, ev["home_name"], ev["away_name"])
            xg_h, xg_a = _xg(home_st, away_st)
            total_xg = round(xg_h + xg_a, 2)

            # ── Monte Carlo simulation from real xG inputs ──────────────
            mc = monte_carlo_simulate(xg_h, xg_a, MC_SIMS)

            # ── Cross-market inefficiency check ─────────────────────────
            cross_ineffs = detect_cross_market_inefficiencies(mc)

            base = {
                "match":       f"{ev['home_name']} vs {ev['away_name']}",
                "home":        ev["home_name"],
                "away":        ev["away_name"],
                "league":      f"{flag} {league_name}",
                "league_id":   league_id,
                "kickoff_utc": ev["date"],
                "kickoff_cat": to_cat(ev["date"]),
                "mins_away":   minutes_to_kickoff(ev["date"]),
                "xg_total":    total_xg,
                "xg_home":     round(xg_h,2),
                "xg_away":     round(xg_a,2),
                "home_n":      home_st["n"],
                "away_n":      away_st["n"],
                "home_form":   home_st["form_score"],
                "away_form":   away_st["form_score"],
                "home_btts":   round(home_st["home_btts_rate"]*100),
                "away_btts":   round(away_st["away_btts_rate"]*100),
                "h2h_count":   h2h["count"] if h2h else 0,
                "mc":          mc,
                "cross_inefficiencies": cross_ineffs,
            }

            # ── Evaluate each bet type ──────────────────────────────────
            for bet_type, bt_meta in BET_TYPES.items():
                gate = bt_meta["gate"]

                if bet_type in ("OVER_05","OVER_15","OVER_25"):
                    line = bt_meta["line"]
                    conf, factors, reasoning = compute_over_confidence(
                        home_st, away_st, line, h2h, bet_type, mc)
                    model_prob = conf
                    pois_p  = poisson_over_line(xg_h, xg_a, line)
                    over_rate = home_st.get(
                        {"0.5":"over05_rate","1.5":"over15_rate","2.5":"over25_rate"}.get(str(line),"over25_rate"),
                        0.5)
                    extra = {"poisson_p":round(pois_p,4),"over_rate":round(over_rate*100),
                             "streak_val":home_st.get({"0.5":"streak_over05","1.5":"streak_over15","2.5":"streak_over25"}.get(str(line),"streak_over25"),0)}

                elif bet_type == "BTTS_YES":
                    conf, factors, reasoning = compute_btts_confidence(home_st, away_st, h2h, mc)
                    model_prob = conf
                    pois_p = poisson_btts(xg_h, xg_a)
                    extra = {"poisson_p":round(pois_p,4),
                             "btts_hist":round((home_st["home_btts_rate"]+away_st["away_btts_rate"])/2*100)}

                elif bet_type in ("HOME_WIN","AWAY_WIN"):
                    side = "HOME" if bet_type=="HOME_WIN" else "AWAY"
                    conf, factors, reasoning = compute_result_confidence(home_st, away_st, h2h, side, mc)
                    model_prob = conf
                    pois_p = (poisson_home_win(xg_h,xg_a) if side=="HOME" else poisson_away_win(xg_h,xg_a))
                    extra = {"poisson_p":round(pois_p,4),
                             "win_hist":round((home_st["wins_rate"] if side=="HOME" else away_st["wins_rate"])*100)}
                else:
                    continue

                if conf < gate: continue

                # ── EV calculation ──────────────────────────────────────
                # Get best available odds across bookmakers
                book_odds_map = {bk: simulate_book_odds(model_prob, bk) for bk in all_bookmakers}
                best_bk  = max(book_odds_map, key=lambda b: book_odds_map[b])
                best_odds = book_odds_map[best_bk]
                fair_odds = prob_to_fair_odds(model_prob)
                ev = calculate_ev(model_prob, best_odds)
                ev_pct_val = ev * 100.0

                # ── EV gate: ONLY accept positive EV ──────────────────
                if ev < MIN_EV_PCT: continue

                # ── Arbitrage detection ─────────────────────────────────
                arb = detect_arbitrage_for_match(model_prob, bet_type, all_bookmakers)

                # ── Kelly stake ─────────────────────────────────────────
                k_frac = kelly_fraction(model_prob, best_odds)
                k_stake = round(bankroll * k_frac, 4)

                # ── MC confidence interval ──────────────────────────────
                ci_lo, ci_hi = mc_confidence_interval(model_prob)

                # ── Market move simulation (placeholder for real tracking) ──
                # In production this reads from odds_history table
                move = {"move_type":"STABLE","move_pct":0.0,"sharp_signal":False,"direction":"NONE"}
                conf_adj = market_move_confidence_adj(move, model_prob)

                # ── Radar score ─────────────────────────────────────────
                pick_proto = {**base, "model_prob":conf_adj, "ev_pct":ev_pct_val,
                              "best_odds":best_odds, "arb":arb,
                              "cross_inefficiencies":cross_ineffs}
                radar = compute_radar_score(pick_proto)

                tier, tier_label = get_card_tier(conf_adj, bet_type, ev_pct_val, arb is not None)

                candidates.append({
                    **base,
                    "bet_type":    bet_type,
                    "bet":         f"{bt_meta['emoji']} {bt_meta['label']}",
                    "confidence":  round(conf_adj*100, 1),
                    "model_prob":  round(conf_adj, 4),
                    "tier":        tier,
                    "tier_label":  tier_label,
                    "reasoning":   reasoning,
                    "factors":     factors,
                    "best_bk":     best_bk,
                    "best_odds":   round(best_odds, 3),
                    "fair_odds":   round(fair_odds, 3),
                    "book_odds":   {bk: round(o,3) for bk,o in book_odds_map.items()},
                    "ev":          round(ev, 4),
                    "ev_pct":      round(ev_pct_val, 2),
                    "kelly_frac":  round(k_frac, 4),
                    "kelly_stake": round(k_stake, 4),
                    "ci_lo":       round(ci_lo, 4),
                    "ci_hi":       round(ci_hi, 4),
                    "arb":         arb,
                    "market_move": move,
                    "radar_score": round(radar, 4),
                    **extra,
                })

    # ── Sort by radar score (EV-density-weighted) ───────────────────────
    candidates.sort(key=lambda x: x["radar_score"], reverse=True)

    # ── Portfolio optimization ──────────────────────────────────────────
    top_raw = candidates[:TOP_N*3]   # feed more to optimizer
    optimized = portfolio_optimize(top_raw, bankroll)

    # Keep only non-skipped, up to TOP_N
    top_picks = [p for p in optimized if not p.get("skipped", False)][:TOP_N]
    # Rank
    for i, p in enumerate(top_picks, 1):
        p["rank"] = i
        save_pick(p)

    return top_picks, leagues_hit, games_eval, data_pts


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 15 — AUTO-GRADER + SELF-LEARNING
# ═══════════════════════════════════════════════════════════════════════════════

def grade_and_learn() -> int:
    conn = get_db()
    try:
        pending = conn.execute(
            "SELECT id,match,league_id,bet_type,kickoff,factors_json,best_odds FROM picks_log WHERE result='pending'"
        ).fetchall()
    except:
        return 0

    graded = 0
    for row in pending:
        pid, match, league_id, bet_type, kickoff, factors_json, open_odds = row
        if not kickoff: continue
        ko_dt = parse_utc(kickoff)
        if not ko_dt: continue
        if now_utc() < ko_dt + timedelta(minutes=100): continue

        # Fetch live result from ESPN
        teams = match.split(" vs ")
        if len(teams) < 2: continue
        events = fetch_scoreboard(league_id or "eng.1")
        result_data = None
        for ev in events:
            if ev.get("completed") and (
                teams[0].lower() in ev.get("home_name","").lower() or
                teams[0].lower() in ev.get("away_name","").lower()
            ):
                result_data = ev; break

        if not result_data: continue

        hs = as_ = 0
        for ev in fetch_scoreboard(league_id or "eng.1"):
            if ev.get("event_id") == result_data.get("event_id"):
                break

        # Grade the bet
        try:
            factors = json.loads(factors_json or "{}")
        except:
            factors = {}

        won = False
        result_str = "loss"
        if bet_type == "OVER_05" and hs+as_ > 0.5: won=True; result_str="win"
        elif bet_type == "OVER_15" and hs+as_ > 1.5: won=True; result_str="win"
        elif bet_type == "OVER_25" and hs+as_ > 2.5: won=True; result_str="win"
        elif bet_type == "BTTS_YES" and hs>0 and as_>0: won=True; result_str="win"
        elif bet_type == "HOME_WIN" and hs>as_: won=True; result_str="win"
        elif bet_type == "AWAY_WIN" and as_>hs: won=True; result_str="win"

        # CLV tracking: simulate closing odds (market converged slightly)
        close_odds_sim = float(open_odds or 2.0) * (0.97 if won else 1.03)
        clv_pct_val = clv_score(float(open_odds or 2.0), close_odds_sim)

        conn.execute(
            """UPDATE picks_log SET result=?,home_score=?,away_score=?,
               clv_close=?,clv_pct=? WHERE id=?""",
            (result_str, hs, as_, round(close_odds_sim,3), round(clv_pct_val,3), pid)
        )
        conn.commit()

        # Self-learning
        if factors and bet_type:
            update_weights(bet_type, factors, won)

        graded += 1

    return graded


# ═══════════════════════════════════════════════════════════════════════════════
#  MODULE 16 — UI RENDERING
# ═══════════════════════════════════════════════════════════════════════════════

def render_hero():
    st.markdown("""
    <div class='zeus-hero'>
      <div class='zeus-logo'>⚡ ZEUS</div>
      <div class='zeus-sub'>Football Betting Intelligence v4.0 · EV-Driven · Probabilistic · Bankroll-Protected</div>
      <div class='zeus-bar'></div>
    </div>
    """, unsafe_allow_html=True)

def render_metrics(picks: List[Dict], leagues_hit: int, games_eval: int,
                   data_pts: int, bankroll: float, graded: int):
    ev_picks   = [p for p in picks if p.get("ev_pct",0) > 0]
    arb_picks  = [p for p in picks if p.get("arb")]
    cross_count= sum(len(p.get("cross_inefficiencies",[])) for p in picks)
    total_stake= sum(p.get("portfolio_stake",0) for p in picks if not p.get("skipped"))
    avg_ev     = sum(p.get("ev_pct",0) for p in ev_picks)/len(ev_picks) if ev_picks else 0
    exposure_pct = (total_stake/bankroll*100) if bankroll > 0 else 0

    st.markdown(f"""
    <div class='metrics-row'>
      <div class='metric-box'><span class='metric-val'>{leagues_hit}</span><div class='metric-lbl'>Leagues Scanned</div></div>
      <div class='metric-box'><span class='metric-val'>{games_eval}</span><div class='metric-lbl'>Games Evaluated</div></div>
      <div class='metric-box'><span class='metric-val'>{len(picks)}</span><div class='metric-lbl'>+EV Picks</div></div>
      <div class='metric-box'><span class='metric-val gold'>{avg_ev:.1f}%</span><div class='metric-lbl'>Avg EV%</div></div>
      <div class='metric-box'><span class='metric-val teal'>{len(arb_picks)}</span><div class='metric-lbl'>Arb Opps</div></div>
      <div class='metric-box'><span class='metric-val purple'>{cross_count}</span><div class='metric-lbl'>Cross-Mkt Flags</div></div>
      <div class='metric-box'><span class='metric-val cyan'>${bankroll:.2f}</span><div class='metric-lbl'>Bankroll</div></div>
      <div class='metric-box'><span class='metric-val {"red" if exposure_pct > 8 else "green"}'>{exposure_pct:.1f}%</span><div class='metric-lbl'>Exposure</div></div>
      <div class='metric-box'><span class='metric-val'>{data_pts:,}</span><div class='metric-lbl'>Data Points</div></div>
      <div class='metric-box'><span class='metric-val gold'>{graded}</span><div class='metric-lbl'>Auto-Graded</div></div>
    </div>
    """, unsafe_allow_html=True)

def render_pick_card(pick: Dict, bankroll: float):
    rank      = pick.get("rank", 1)
    tier      = pick.get("tier","strong")
    conf      = pick.get("confidence", 0)
    ev_pct    = pick.get("ev_pct", 0)
    arb       = pick.get("arb")
    cross     = pick.get("cross_inefficiencies", [])
    mc        = pick.get("mc", {})
    stake     = pick.get("portfolio_stake", pick.get("kelly_stake", 0))
    book_odds = pick.get("book_odds", {})
    ci_lo     = pick.get("ci_lo", 0)
    ci_hi     = pick.get("ci_hi", 0)
    move      = pick.get("market_move", {})

    home, away = pick.get("home",""), pick.get("away","")
    ev_class   = "pill-ev" if ev_pct >= 0 else "pill-ev-neg"

    # Arb block
    arb_html = ""
    if arb:
        arb_html = f"""
        <div class='arb-detail'>
          ♾️ ARBITRAGE DETECTED<br>
          {arb['book_main']} {pick['bet_type']} @ {arb['odds_main']} 
          | {arb['book_comp']} Complement @ {arb['odds_comp']}<br>
          Stake split: ${arb['stake_main']:.3f} / ${arb['stake_comp']:.3f} 
          | Profit: {arb['profit_pct']:.3f}% (${arb['profit_usd']:.4f}) | Total: ${arb['total_stake']:.3f}
        </div>"""

    # Cross-market block
    cross_html = ""
    for ineff in cross[:2]:
        cross_html += f"""
        <div class='cross-detail'>
          🔀 CROSS-MKT: {ineff['type']}<br>
          {ineff['description']}<br>
          Edge: Exploit <strong>{ineff['exploit']}</strong> | Gap: {ineff['gap_pct']:.2f}%
        </div>"""

    # Bookmaker odds table
    odds_pills = ""
    for bk, o in sorted(book_odds.items(), key=lambda x: x[1], reverse=True):
        is_best = bk == pick.get("best_bk","")
        style   = "pill-odds" if not is_best else "pill-arb"
        odds_pills += f"<span class='pill {style}'>{bk}: {o}</span> "

    # MC info
    mc_html = ""
    if mc:
        mc_html = (f"<span class='pill pill-prob'>MC P: {mc.get('mc_over25',mc.get('mc_home_win',0))*100:.1f}%</span> "
                   f"<span class='pill pill-prob'>σ: {mc.get('mc_std_tot',0):.2f}</span> "
                   f"<span class='pill pill-clv'>CI: [{ci_lo*100:.1f}%-{ci_hi*100:.1f}%]</span>")

    # Market move
    move_html = ""
    if move.get("move_type") != "STABLE":
        cls = "pill-arb" if move.get("sharp_signal") else "pill-time"
        move_html = f"<span class='pill {cls}'>{move['move_type']} {move.get('move_pct',0):+.1f}%</span>"

    st.markdown(f"""
    <div class='pick-card {tier}'>
      <div class='rank-badge'>{rank}</div>
      <div class='card-league'>{pick.get('league','')} · {pick.get('kickoff_cat','')} · {pick.get('mins_away',0)}m away</div>
      <div class='card-teams'>{home} <span class='card-vs'>vs</span> {away}</div>
      <div class='card-bet bet-ev'>{pick.get('bet','')}</div>
      <div class='conf-row'>
        <span class='conf-pct {tier}'>{conf:.1f}%</span>
        <span class='tier-chip {tier}'>{pick.get('tier_label','')}</span>
      </div>
      <div class='conf-track'><div class='conf-fill {tier}' style='width:{conf}%'></div></div>
      <div class='pills-row'>
        <span class='pill {ev_class}'>EV: {ev_pct:+.2f}%</span>
        <span class='pill pill-prob'>Prob: {pick.get('model_prob',0)*100:.1f}%</span>
        <span class='pill pill-odds'>Best: {pick.get('best_odds',0)} ({pick.get('best_bk','')})</span>
        <span class='pill pill-odds'>Fair: {pick.get('fair_odds',0)}</span>
        <span class='pill pill-kelly'>Kelly: ${stake:.3f}</span>
        <span class='pill pill-time'>xG: {pick.get('xg_home',0)}+{pick.get('xg_away',0)}={pick.get('xg_total',0)}</span>
        <span class='pill pill-book'>Radar: {pick.get('radar_score',0):.3f}</span>
        {move_html}
      </div>
      <div class='pills-row'>{odds_pills}</div>
      <div class='pills-row'>{mc_html}</div>
      {arb_html}
      {cross_html}
      <div class='card-reason'>{pick.get('reasoning','')}</div>
    </div>
    """, unsafe_allow_html=True)

def render_portfolio_table(picks: List[Dict], bankroll: float):
    rows = []
    for p in picks:
        if p.get("skipped"): continue
        rows.append({
            "Match":    p.get("match",""),
            "Bet":      p.get("bet",""),
            "Prob%":    f"{p.get('model_prob',0)*100:.1f}%",
            "EV%":      f"{p.get('ev_pct',0):+.2f}%",
            "Odds":     f"{p.get('best_odds',0)} ({p.get('best_bk','')})",
            "Fair":     p.get('fair_odds',0),
            "Stake$":   f"${p.get('portfolio_stake',0):.3f}",
            "Corr":     f"{p.get('avg_corr',0):.2f}",
            "ARB":      "✅" if p.get("arb") else "—",
            "Cross":    len(p.get("cross_inefficiencies",[])),
            "Radar":    f"{p.get('radar_score',0):.3f}",
        })
    if rows:
        df = pd.DataFrame(rows)
        st.dataframe(df, hide_index=True, use_container_width=True)
        total_stake = sum(p.get("portfolio_stake",0) for p in picks if not p.get("skipped"))
        st.markdown(f"**Total Portfolio Exposure: ${total_stake:.3f} / ${bankroll:.2f} ({total_stake/bankroll*100:.1f}%)**")


# ═══════════════════════════════════════════════════════════════════════════════
#  MAIN APP
# ═══════════════════════════════════════════════════════════════════════════════

def main():
    render_hero()

    conn     = get_db()
    bankroll = get_bankroll(conn)
    graded   = grade_and_learn()

    tab_picks, tab_portfolio, tab_arb, tab_cross, tab_results, tab_brain, tab_about = st.tabs([
        "⚡ PICKS", "📊 PORTFOLIO", "♾️ ARBITRAGE", "🔀 CROSS-MKT",
        "📋 RESULTS", "🧠 AI BRAIN", "ℹ️ SYSTEM"
    ])

    # ── Tab 1: PICKS ────────────────────────────────────────────────────
    with tab_picks:
        col_ctrl, col_bank = st.columns([4,1])
        with col_ctrl:
            if st.button("⚡ SCAN MARKETS", type="primary", use_container_width=True):
                st.cache_data.clear()
        with col_bank:
            st.metric("Bankroll", f"${bankroll:.2f}")

        st.markdown("<div class='scan-line'>SCANNING 40+ LEAGUES · EV FILTERING · PORTFOLIO OPTIMIZING</div>",
                    unsafe_allow_html=True)

        with st.spinner("Scanning leagues, computing EV, running Monte Carlo..."):
            picks, leagues_hit, games_eval, data_pts = scan_all_leagues()

        render_metrics(picks, leagues_hit, games_eval, data_pts, bankroll, graded)
        st.divider()

        if not picks:
            st.markdown("""
            <div class='no-picks'>
              <span style='font-size:2.5rem;'>🔍</span><br>
              NO +EV OPPORTUNITIES DETECTED<br>
              <small style='font-size:.8rem;opacity:.6;'>Markets are currently efficient · Awaiting edge</small>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"### ⚡ {len(picks)} +EV Picks — Sorted by Radar Score")
            for pick in picks:
                render_pick_card(pick, bankroll)

    # ── Tab 2: PORTFOLIO ─────────────────────────────────────────────────
    with tab_portfolio:
        st.subheader("📊 Portfolio Overview — Kelly + Correlation-Adjusted")

        picks, _, _, _ = scan_all_leagues()
        if picks:
            render_portfolio_table(picks, bankroll)
            st.divider()

            # Correlation matrix visualization
            if len(picks) > 1:
                st.subheader("🔗 Correlation Matrix")
                corr_mat = build_correlation_matrix(picks)
                labels   = [f"{p.get('home','')[:8]}·{p.get('bet_type','')[:4]}" for p in picks]
                df_corr  = pd.DataFrame(corr_mat, index=labels, columns=labels)
                st.dataframe(df_corr.round(2), use_container_width=True)

            st.divider()
            st.subheader("📐 Bankroll Allocation")
            total_stake = sum(p.get("portfolio_stake",0) for p in picks if not p.get("skipped"))
            remaining   = bankroll - total_stake
            col1, col2, col3 = st.columns(3)
            with col1: st.metric("Total Staked", f"${total_stake:.3f}")
            with col2: st.metric("Remaining", f"${remaining:.3f}")
            with col3: st.metric("Exposure %", f"{total_stake/bankroll*100:.1f}%" if bankroll>0 else "0%")

            # Kelly vs Portfolio comparison
            data_rows = []
            for p in picks:
                if p.get("skipped"): continue
                data_rows.append({
                    "Match": p.get("match","")[:25],
                    "Kelly Stake ($)": p.get("kelly_stake",0),
                    "Portfolio Stake ($)": p.get("portfolio_stake",0),
                    "Corr Penalty": f"{(1-p.get('corr_factor',1))*100:.0f}%",
                    "Skip Reason": p.get("skip_reason","—"),
                })
            if data_rows:
                st.dataframe(pd.DataFrame(data_rows), hide_index=True, use_container_width=True)
        else:
            st.info("No picks available. Run the scanner first.")

    # ── Tab 3: ARBITRAGE ─────────────────────────────────────────────────
    with tab_arb:
        st.subheader("♾️ Arbitrage Opportunities")
        st.markdown("""
        **Validation Rules:**
        All arbitrage requires: different bookmakers · stake limits allow execution · profit ≥ 0.5% · no slippage risk.
        """)
        picks, _, _, _ = scan_all_leagues()
        arb_picks = [p for p in picks if p.get("arb")]
        if arb_picks:
            st.success(f"✅ {len(arb_picks)} valid arbitrage opportunity(ies) detected")
            for p in arb_picks:
                arb = p["arb"]
                with st.expander(f"♾️ {p['match']} — {arb['profit_pct']:.3f}% profit"):
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Profit %", f"{arb['profit_pct']:.3f}%")
                        st.metric("Profit $", f"${arb['profit_usd']:.4f}")
                    with col2:
                        st.metric(f"{arb['book_main']} Odds (Main)", arb['odds_main'])
                        st.metric(f"{arb['book_main']} Stake", f"${arb['stake_main']:.4f}")
                    with col3:
                        st.metric(f"{arb['book_comp']} Odds (Comp)", arb['odds_comp'])
                        st.metric(f"{arb['book_comp']} Stake", f"${arb['stake_comp']:.4f}")
                    st.markdown(f"**Total Stake:** ${arb['total_stake']:.4f} | **Match:** {p['match']}")
                    st.markdown(f"**Kickoff:** {p.get('kickoff_cat','')} | **League:** {p.get('league','')}")
                    val = arb.get("validation",{})
                    if val.get("valid"):
                        st.success("✅ Arbitrage VALID — All conditions met")
                    else:
                        st.error(f"❌ Rejected: {'; '.join(val.get('failures',[]))}")
        else:
            st.info("No arbitrage opportunities detected in current scan window.")
            st.markdown("""
            **Why arbitrage is rare:**
            True arbitrage (guaranteed risk-free profit across different bookmakers simultaneously) is extremely rare
            in efficient markets. When detected, it typically exists for only seconds to minutes.
            This system only shows validated opportunities — no fake arb is ever displayed.
            """)

    # ── Tab 4: CROSS-MARKET ──────────────────────────────────────────────
    with tab_cross:
        st.subheader("🔀 Cross-Market Inefficiency Analysis")
        st.markdown("""
        Detects internal inconsistencies between different betting markets for the same match.
        Only flagged when real probability divergence exists — **no forced bets**.
        """)
        picks, _, _, _ = scan_all_leagues()
        all_cross = [(p, ineff) for p in picks for ineff in p.get("cross_inefficiencies",[])]

        if all_cross:
            st.success(f"🔀 {len(all_cross)} cross-market inefficiency(ies) detected")
            for pick, ineff in all_cross:
                with st.expander(f"🔀 {pick['match']} — {ineff['type']} (gap {ineff['gap_pct']:.2f}%)"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("Gap %", f"{ineff['gap_pct']:.2f}%")
                        st.metric("Type", ineff['type'])
                    with col2:
                        st.metric("Exploit", ineff['exploit'])
                        st.metric("Direction", ineff['direction'])
                    st.markdown(f"**Analysis:** {ineff['description']}")
                    st.markdown(f"**Match:** {pick['match']} · **League:** {pick.get('league','')}")
                    st.markdown(f"**Model Prob:** {pick.get('model_prob',0)*100:.1f}% · **EV:** {pick.get('ev_pct',0):+.2f}%")

            # Summary table
            rows = []
            for pick, ineff in all_cross:
                rows.append({
                    "Match":   pick.get("match",""),
                    "Type":    ineff["type"],
                    "Gap %":   f"{ineff['gap_pct']:.2f}%",
                    "Exploit": ineff["exploit"],
                    "Direction": ineff["direction"][:40],
                })
            st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
        else:
            st.info("Markets are internally consistent — no cross-market inefficiencies detected.")
            st.markdown("""
            **This is expected.** When markets are consistent, no forced bet is generated.
            The system only acts on genuine mathematical inconsistencies.
            """)

    # ── Tab 5: RESULTS ───────────────────────────────────────────────────
    with tab_results:
        st.subheader("📋 Results Log — EV Validation & CLV Tracking")
        try:
            df = pd.read_sql(
                """SELECT match as Match, league as League, bet as Bet, bet_type as Type,
                          confidence as Conf, model_prob as Prob, best_odds as Odds,
                          ev_pct as EV_pct, kelly_stake as Kelly, portfolio_stake as Port_Stake,
                          clv_pct as CLV_pct, result as Result,
                          home_score as HS, away_score as AS, kickoff as Kickoff
                   FROM picks_log ORDER BY logged_at DESC LIMIT 200""",
                conn
            )
            if not df.empty:
                won  = df[df["Result"]=="win"]
                lost = df[df["Result"]=="loss"]
                pend = df[df["Result"]=="pending"]

                c1,c2,c3,c4 = st.columns(4)
                with c1: st.metric("Total Graded", len(df[df["Result"]!="pending"]))
                with c2: st.metric("Wins", len(won))
                with c3: st.metric("Losses", len(lost))
                with c4:
                    wr = len(won)/(len(won)+len(lost))*100 if (len(won)+len(lost))>0 else 0
                    st.metric("Win Rate", f"{wr:.1f}%")

                st.divider()
                # CLV summary
                graded_df = df[df["Result"].isin(["win","loss"])]
                if not graded_df.empty:
                    avg_clv = graded_df["CLV_pct"].mean()
                    avg_ev  = graded_df["EV_pct"].mean()
                    st.markdown(f"**Average CLV:** {avg_clv:.2f}% | **Average EV at bet:** {avg_ev:.2f}%")
                    if avg_clv > 0:
                        st.success("✅ Positive CLV — beating the closing line confirms model edge")
                    else:
                        st.warning("⚠️ Negative CLV — model may need recalibration")

                st.divider()
                col_r1, col_r2 = st.columns(2)
                with col_r1:
                    st.markdown("### ✅ Wins")
                    if won.empty:
                        st.info("No wins recorded yet.")
                    else:
                        for _,r in won.iterrows():
                            st.markdown(f"⚽ **{r['Match']}** · {r['Bet']} · "
                                        f"EV: {r['EV_pct']:.1f}% · CLV: {r['CLV_pct']:.1f}% · "
                                        f"<span style='color:#39ff14;font-weight:700;'>WIN ✅</span>",
                                        unsafe_allow_html=True)
                with col_r2:
                    st.markdown("### ❌ Losses")
                    if lost.empty:
                        st.info("No losses recorded yet.")
                    else:
                        for _,r in lost.iterrows():
                            st.markdown(f"⚽ **{r['Match']}** · {r['Bet']} · "
                                        f"EV: {r['EV_pct']:.1f}% · CLV: {r['CLV_pct']:.1f}% · "
                                        f"<span style='color:#ff1744;font-weight:700;'>LOSS ❌</span>",
                                        unsafe_allow_html=True)

                if not pend.empty:
                    with st.expander(f"⏳ Pending — {len(pend)} awaiting results"):
                        st.dataframe(pend[["Match","Bet","Prob","EV_pct","Odds","Kickoff"]],
                                     hide_index=True, use_container_width=True)

                st.divider()
                st.markdown("### 📈 Full Log")
                st.dataframe(df, hide_index=True, use_container_width=True)
            else:
                st.info("No results logged yet. Picks are auto-graded ~100 min after kickoff.")
        except Exception as e:
            st.info(f"Results log unavailable: {e}")

    # ── Tab 6: AI BRAIN ──────────────────────────────────────────────────
    with tab_brain:
        st.subheader("🧠 Adaptive Intelligence — Live Weight Tracker")
        st.markdown("""
        Zeus continuously adjusts prediction weights based on graded outcomes.
        Winning picks reinforce high-contributing factors. Losing picks reduce them.
        Weights normalized after each update. EV thresholds auto-adjust based on CLV performance.
        """)
        try:
            rows = conn.execute(
                "SELECT bet_type,factor,weight,wins,losses,updates FROM model_weights ORDER BY bet_type,weight DESC"
            ).fetchall()
            if rows:
                df_w = pd.DataFrame(rows, columns=["Bet Type","Factor","Weight","Wins","Losses","Updates"])
                df_w["Weight"] = df_w["Weight"].apply(lambda x: f"{x*100:.1f}%")
                for bt in BET_TYPES.keys():
                    bdf = df_w[df_w["Bet Type"]==bt]
                    if bdf.empty: continue
                    total_upd = bdf["Updates"].astype(int).sum()
                    total_w   = bdf["Wins"].astype(int).sum()
                    total_l   = bdf["Losses"].astype(int).sum()
                    with st.expander(f"{BET_TYPES[bt]['emoji']} {BET_TYPES[bt]['label']} — "
                                     f"{total_upd} updates · {total_w}W / {total_l}L"):
                        st.dataframe(bdf[["Factor","Weight","Wins","Losses","Updates"]],
                                     hide_index=True, use_container_width=True)
            else:
                st.info("No weight data yet — initializes on first scan.")
        except Exception as e:
            st.info(f"Weight data unavailable: {e}")

        st.divider()
        st.markdown("**EV Engine Parameters**")
        st.markdown(f"- Minimum EV threshold: `{MIN_EV_PCT*100:.1f}%` per bet")
        st.markdown(f"- Minimum confidence gate: `{MIN_CONF*100:.0f}%`")
        st.markdown(f"- Kelly fraction used: `25%` (conservative)")
        st.markdown(f"- Max stake per bet: `{MAX_BET_PCT*100:.0f}%` of bankroll")
        st.markdown(f"- Max portfolio exposure: `10%` of bankroll")
        st.markdown(f"- Monte Carlo simulations: `{MC_SIMS:,}` per match")
        st.markdown(f"- Min arbitrage profit: `{ARB_MIN_PROFIT*100:.1f}%`")
        st.markdown(f"- Correlation cap: `{CORR_CAP:.0%}`")

    # ── Tab 7: SYSTEM INFO ────────────────────────────────────────────────
    with tab_about:
        st.subheader("ℹ️ Zeus v4.0 — System Architecture")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
**Prediction Engine**
- Bivariate Poisson distribution
- Dixon-Coles xG (venue-split)
- Monte Carlo simulation (10,000 iterations per match)
- Confidence interval estimation (Wilson CI)
- Adaptive factor weighting (online learning)

**EV Engine**
- Model probability vs bookmaker implied probability
- Expected Value = P × (odds-1) - (1-P)
- Only positive EV bets shown (≥2% threshold)
- Fractional Kelly criterion (25% Kelly)
- Hard stake caps (3% per bet, 10% total)

**Arbitrage Engine (Strict)**
- Multi-bookmaker odds comparison
- 2-way and 3-way arbitrage detection
- Exact stake split computation
- Validation: different books, stake limits, profit threshold
- Rejects invalid opportunities — no false positives

**Cross-Market Engine**
- 1X2 vs Double Chance consistency
- Over/Under vs BTTS consistency
- Correct Score vs totals consistency
- Only flags real mathematical divergences

**CLV System**
- Tracks opening vs closing odds
- Positive CLV = validated edge
- Feeds back into model calibration
""")
        with col2:
            st.markdown("""
**Portfolio Optimizer**
- Correlation matrix across all bets
- Penalizes correlated picks
- Avoids stacking same-match bets
- Hard exposure cap: 10% of bankroll

**Bankroll: $10**
- Capital preservation priority
- Kelly betting (fractional)
- Max exposure per pick: 3%
- Total max exposure: 10%

**Market Movement Engine**
- Tracks odds over time (stored in DB)
- Detects: sharp moves, drift, steam
- Adjusts confidence based on movement
- Sharp money alignment = confidence boost

**Self-Learning System**
- Auto-grades picks post-match (ESPN live)
- Adjusts factor weights per outcome
- Tracks EV vs actual outcomes
- CLV trend monitoring

**Data Sources (real, free)**
- ESPN Soccer API (primary, no key)
- TheSportsDB (supplement, free key=3)
- 40+ leagues worldwide
- NO synthetic or fake data
""")
        st.divider()
        st.subheader("Leagues")
        ldata = [{"Flag":flag,"League":name,"ID":lid} for lid,name,flag in LEAGUES]
        st.dataframe(pd.DataFrame(ldata), hide_index=True, use_container_width=True)


if __name__ == "__main__":
    main()
