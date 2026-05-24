import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import time

# --- Setup ---
st.set_page_config(page_title="Pinnacle Travel AI", layout="wide", initial_sidebar_state="expanded")

# --- Custom Premium CSS (Stripe/Linear/Vercel Inspired) ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif !important;
        background-color: #0c0c0c !important;
        color: #ededed !important;
    }
    
    /* Hide Streamlit default UI */
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Top Navbar */
    .top-nav {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 15px 30px;
        background: rgba(25, 25, 25, 0.6);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        margin-bottom: 30px;
        position: sticky;
        top: 0;
        z-index: 999;
    }
    .top-nav-logo {
        font-size: 20px;
        font-weight: 700;
        background: linear-gradient(to right, #fff, #a1a1aa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -0.5px;
    }
    .top-nav-icons span {
        margin-left: 20px;
        font-size: 18px;
        cursor: pointer;
        opacity: 0.7;
        transition: opacity 0.2s ease;
    }
    .top-nav-icons span:hover {
        opacity: 1;
    }
    
    /* Glassmorphism Cards */
    .glass-card {
        background: rgba(30, 30, 30, 0.4);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 24px;
        transition: all 0.4s ease;
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
        margin-bottom: 20px;
    }
    .glass-card:hover {
        transform: translateY(-5px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.4), inset 0 1px 0 rgba(255,255,255,0.1);
    }
    
    /* KPI Typography */
    .kpi-title {
        font-size: 13px;
        color: #8b8d91;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .kpi-value {
        font-size: 32px;
        font-weight: 700;
        margin: 8px 0;
        background: linear-gradient(180deg, #fff, #a1a1aa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .kpi-trend-up {
        font-size: 13px;
        color: #10b981;
        font-weight: 600;
    }
    .kpi-trend-down {
        font-size: 13px;
        color: #ef4444;
        font-weight: 600;
    }
    
    /* Floating Gradients in Background */
    .bg-gradient-1 {
        position: fixed; top: -10%; left: -10%; width: 500px; height: 500px;
        background: radial-gradient(circle, rgba(59, 130, 246, 0.15) 0%, rgba(0,0,0,0) 70%);
        z-index: -1;
    }
    .bg-gradient-2 {
        position: fixed; bottom: -10%; right: -10%; width: 600px; height: 600px;
        background: radial-gradient(circle, rgba(139, 92, 246, 0.15) 0%, rgba(0,0,0,0) 70%);
        z-index: -1;
    }
    
    /* Feed */
    .feed-item {
        padding: 12px 0;
        border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        font-size: 14px;
        display: flex;
        align-items: center;
    }
    .feed-item:last-child {
        border-bottom: none;
    }
    .feed-dot {
        width: 8px; height: 8px; border-radius: 50%;
        margin-right: 12px;
    }
    
    hr {
        border-color: rgba(255,255,255,0.05) !important;
    }
</style>

<!-- Background Gradients -->
<div class="bg-gradient-1"></div>
<div class="bg-gradient-2"></div>
""", unsafe_allow_html=True)

# --- Top Navbar ---
st.markdown("""
<div class="top-nav">
    <div class="top-nav-logo">✦ PINNACLE AI</div>
    <div class="top-nav-icons">
        <span>🔍</span>
        <span>🔔</span>
        <span>⚙️</span>
        <span style="border-radius:50%; background:#fff; color:#000; padding:2px 6px; font-size:12px; font-weight:700;">A</span>
    </div>
</div>
""", unsafe_allow_html=True)

# --- Sidebar Navigation ---
with st.sidebar:
    st.markdown("### ✦ Navigation")
    menu = st.radio("", [
        "Landing Page", 
        "Overview Dashboard", 
        "AI Trip Planner", 
        "Smart Recommendations", 
        "Sentiment Analytics", 
        "Tourism Forecasting",
        "Interactive Maps",
        "AI Assistant"
    ])
    st.markdown("---")
    st.markdown("### Activity Feed")
    st.markdown("""
    <div class="feed-item"><div class="feed-dot" style="background:#3b82f6;"></div> User booked $4k Paris Suite</div>
    <div class="feed-item"><div class="feed-dot" style="background:#10b981;"></div> +25% searches for Kyoto</div>
    <div class="feed-item"><div class="feed-dot" style="background:#8b5cf6;"></div> Server capacity scaled</div>
    <div class="feed-item"><div class="feed-dot" style="background:#ef4444;"></div> Weather alert: Iceland</div>
    """, unsafe_allow_html=True)

# --- Mock Data Generators ---
def gen_timeseries_data():
    dates = pd.date_range(start="2024-01-01", periods=100)
    base = np.linspace(100, 500, 100)
    noise = np.random.normal(0, 30, 100)
    return pd.DataFrame({"Date": dates, "Revenue": base + noise + 100, "Bookings": (base + noise) / 2})

def gen_pie_data():
    return pd.DataFrame({"Region": ["Europe", "Asia", "Americas", "MEA"], "Value": [45, 30, 15, 10]})
    
def gen_bar_data():
    return pd.DataFrame({"Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"], "Demand": [20, 25, 45, 65, 80, 95]})

# --- Common Chart Layout ---
plotly_layout = dict(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(color='#a1a1aa', family='Inter'),
    margin=dict(l=20, r=20, t=40, b=20),
    xaxis=dict(showgrid=False, zeroline=False, linecolor='rgba(255,255,255,0.1)'),
    yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', zeroline=False),
)

# ================= PAGES =================
if menu == "Landing Page":
    st.markdown("""
<style>
    /* Landing Page Specific CSS */
    .hero-section {
        position: relative;
        padding: 100px 20px;
        text-align: center;
        overflow: hidden;
        border-radius: 24px;
        background: linear-gradient(180deg, rgba(12,12,12,0) 0%, rgba(26,26,26,0.8) 100%);
        margin-bottom: 50px;
    }
    
    .hero-bg-anim {
        position: absolute;
        top: 0; left: 0; right: 0; bottom: 0;
        background: radial-gradient(circle at 50% 50%, rgba(59, 130, 246, 0.2), #0c0c0c 70%);
        z-index: -1;
        animation: pulse 8s infinite alternate;
    }
    
    @keyframes pulse {
        0% { opacity: 0.6; transform: scale(0.95); }
        100% { opacity: 1; transform: scale(1.05); }
    }
    
    .hero-title {
        font-size: 4rem;
        font-weight: 800;
        letter-spacing: -2px;
        line-height: 1.1;
        margin-bottom: 20px;
        background: linear-gradient(90deg, #fff, #a1a1aa, #3b82f6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: fadeInUp 1s ease-out;
    }
    
    .hero-subtitle {
        font-size: 1.2rem;
        color: #a1a1aa;
        max-width: 600px;
        margin: 0 auto 40px auto;
        animation: fadeInUp 1.2s ease-out;
    }
    
    .cta-button {
        display: inline-block;
        padding: 15px 35px;
        background: linear-gradient(90deg, #3b82f6, #8b5cf6);
        color: white !important;
        font-weight: 600;
        border-radius: 30px;
        text-decoration: none;
        transition: all 0.3s ease;
        box-shadow: 0 10px 20px rgba(59, 130, 246, 0.3);
        animation: fadeInUp 1.4s ease-out;
    }
    
    .cta-button:hover {
        transform: translateY(-3px);
        box-shadow: 0 15px 30px rgba(59, 130, 246, 0.5);
    }
    
    .floating-card {
        background: rgba(30, 30, 30, 0.6);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 20px;
        width: 250px;
        position: absolute;
        animation: float 6s ease-in-out infinite;
        box-shadow: 0 20px 40px rgba(0,0,0,0.5);
    }
    
    .card-left { top: 20%; left: 5%; animation-delay: 0s; }
    .card-right { top: 40%; right: 5%; animation-delay: 2s; }
    
    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-20px); }
        100% { transform: translateY(0px); }
    }
    
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(30px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* Section Styling */
    .section-title {
        font-size: 2.5rem;
        font-weight: 700;
        text-align: center;
        margin: 60px 0 20px 0;
    }
    
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 30px;
        margin-top: 40px;
    }
    
    .stat-box {
        text-align: center;
        padding: 40px 20px;
        background: rgba(30, 30, 30, 0.4);
        border-radius: 16px;
        border: 1px solid rgba(255,255,255,0.05);
        transition: transform 0.3s;
    }
    .stat-box:hover { transform: scale(1.05); border-color: #3b82f6; }
    .stat-number { font-size: 3rem; font-weight: 800; color: #3b82f6; }
    .stat-label { color: #a1a1aa; text-transform: uppercase; font-size: 0.9rem; letter-spacing: 1px;}
    
    .testimonial {
        font-style: italic;
        color: #d1d5db;
        padding: 20px;
        border-left: 4px solid #8b5cf6;
        background: rgba(139, 92, 246, 0.05);
        margin-bottom: 20px;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 30px;
        margin-top: 80px;
        border-top: 1px solid rgba(255,255,255,0.1);
        color: #6b7280;
        font-size: 0.9rem;
    }
</style>

<div class="hero-section">
<div class="hero-bg-anim"></div>

<div class="floating-card card-left">
<div style="font-size: 12px; color: #a1a1aa">AI Routing</div>
<div style="font-weight: bold; margin-bottom: 5px;">Tokyo → Kyoto</div>
<div style="color: #10b981; font-size: 12px;">Saving: $124 | 98% Match</div>
</div>

<div class="floating-card card-right">
<div style="font-size: 12px; color: #a1a1aa">Trend Alert</div>
<div style="font-weight: bold; margin-bottom: 5px;">🔥 Iceland Bookings</div>
<div style="color: #3b82f6; font-size: 12px;">+314% week over week</div>
</div>

<h1 class="hero-title">The Future of<br>Travel Intelligence.</h1>
<p class="hero-subtitle">Harness predictive AI, global sentiment analysis, and live activity streams to transform how you analyze and book tourism.</p>
<a href="#" class="cta-button">Initialize Dashboard ➔</a>
</div>

<h2 class="section-title">Global Impact Analytics</h2>
<div class="feature-grid">
<div class="stat-box">
<div class="stat-number">14.2M</div>
<div class="stat-label">Destinations Analyzed</div>
</div>
<div class="stat-box">
<div class="stat-number">99.8%</div>
<div class="stat-label">Prediction Accuracy</div>
</div>
<div class="stat-box">
<div class="stat-number">2.1s</div>
<div class="stat-label">AI Itinerary Gen Time</div>
</div>
</div>

<h2 class="section-title">Next-Gen Platform Features</h2>
<div class="feature-grid">
<div class="glass-card">
<h3 style="margin-top: 0">🧠 Predictive AI Hub</h3>
<p style="color: #a1a1aa">Anticipate market fluctuations before they happen with our neural-net powered time-series forecasting.</p>
</div>
<div class="glass-card">
<h3 style="margin-top: 0">🌍 Real-Time Radar</h3>
<p style="color: #a1a1aa">Monitor live tourist density networks via our interactive WebGL satellite mapping systems.</p>
</div>
<div class="glass-card">
<h3 style="margin-top: 0">💬 Sentiment Matrix</h3>
<p style="color: #a1a1aa">Scraping millions of social data points daily to determine the exact cultural DNA of every city.</p>
</div>
</div>

<h2 class="section-title">Trusted by Industry Leaders</h2>
<div class="feature-grid">
<div class="testimonial">
"Pinnacle AI overhauled our entire revenue strategy. The predictive models are uncannily accurate."
<br><br><strong>— Sarah J., VP of Growth, GlobalStay</strong>
</div>
<div class="testimonial">
"The interface feels like it's from 2030. Absolutely seamless, ultra-responsive, and incredibly powerful."
<br><br><strong>— Marcus T., Lead Analyst</strong>
</div>
</div>

<div class="footer">
    © 2026 Pinnacle Travel AI. All rights reserved. <br>
    Designed with absolute precision.
</div>
""", unsafe_allow_html=True)
    
elif menu == "Overview Dashboard":
    st.markdown("## Overview")
    
    # KPIs
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown("""
        <div class="glass-card">
            <div class="kpi-title">Gross Revenue</div>
            <div class="kpi-value">$2.4M</div>
            <div class="kpi-trend-up">↑ +14.5% vs last month</div>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="glass-card">
            <div class="kpi-title">Active Bookings</div>
            <div class="kpi-value">12,503</div>
            <div class="kpi-trend-up">↑ +8.2% vs last month</div>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div class="glass-card">
            <div class="kpi-title">Avg. Order Value</div>
            <div class="kpi-value">$1,280</div>
            <div class="kpi-trend-down">↓ -2.1% vs last month</div>
        </div>
        """, unsafe_allow_html=True)
    with c4:
        st.markdown("""
        <div class="glass-card">
            <div class="kpi-title">AI Prediction Acc.</div>
            <div class="kpi-value">96.4%</div>
            <div class="kpi-trend-up">↑ +0.4% vs last month</div>
        </div>
        """, unsafe_allow_html=True)

    # Charts Row 1
    col_a, col_b = st.columns([2, 1])
    
    with col_a:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="kpi-title" style="margin-bottom:15px;">Revenue Forecast (Area Match)</div>', unsafe_allow_html=True)
        df_ts = gen_timeseries_data()
        fig_area = px.area(df_ts, x="Date", y="Revenue", color_discrete_sequence=['#3b82f6'])
        fig_area.update_traces(fillcolor='rgba(59, 130, 246, 0.2)', line=dict(width=2))
        fig_area.update_layout(**plotly_layout)
        st.plotly_chart(fig_area, use_container_width=True, config={'displayModeBar': False})
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_b:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="kpi-title" style="margin-bottom:15px;">Market Share (Pie)</div>', unsafe_allow_html=True)
        df_pie = gen_pie_data()
        fig_pie = px.pie(df_pie, names="Region", values="Value", hole=0.7, 
                         color_discrete_sequence=['#3b82f6', '#8b5cf6', '#10b981', '#f59e0b'])
        fig_pie.update_layout(**plotly_layout)
        fig_pie.update_layout(showlegend=False, margin=dict(t=0, b=0, l=0, r=0))
        st.plotly_chart(fig_pie, use_container_width=True, config={'displayModeBar': False})
        st.markdown('</div>', unsafe_allow_html=True)

    # Charts Row 2
    col_c, col_d = st.columns(2)
    with col_c:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="kpi-title" style="margin-bottom:15px;">Seasonal Demand Trends (Bar)</div>', unsafe_allow_html=True)
        df_bar = gen_bar_data()
        fig_bar = px.bar(df_bar, x="Month", y="Demand", color="Demand", color_continuous_scale="blues")
        fig_bar.update_layout(**plotly_layout)
        fig_bar.update_coloraxes(showscale=False)
        st.plotly_chart(fig_bar, use_container_width=True, config={'displayModeBar': False})
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_d:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="kpi-title" style="margin-bottom:15px;">User Activity Heatmap</div>', unsafe_allow_html=True)
        z = np.random.rand(5, 7)
        fig_heat = px.imshow(z, color_continuous_scale="magma", aspect="auto")
        fig_heat.update_layout(**plotly_layout)
        fig_heat.update_coloraxes(showscale=False)
        fig_heat.update_xaxes(showticklabels=False)
        fig_heat.update_yaxes(showticklabels=False)
        st.plotly_chart(fig_heat, use_container_width=True, config={'displayModeBar': False})
        st.markdown('</div>', unsafe_allow_html=True)

elif menu == "AI Trip Planner":
    st.markdown("## 🪄 AI Trip Architect")
    st.markdown("<p style='color:#a1a1aa;'>Parametric itinerary generation engine powered by simulated continuous learning algorithms.</p>", unsafe_allow_html=True)
    
    with st.form("ai_planner_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            destination = st.text_input("Target Destination", placeholder="e.g. Tokyo, Japan")
            dates = st.date_input("Travel Dates", [])
        with col2:
            budget = st.selectbox("Budget Profile", ["Budget/Backpacker", "Moderate/Standard", "Premium/Comfort", "Ultra Luxury"])
            duration = st.slider("Duration (Days)", 3, 21, 5)
        with col3:
            travel_type = st.selectbox("Travel Type", ["Solo", "Couple", "Family", "Friends Group"])
            interest = st.multiselect("Core Interests", ["Culture", "Food", "Adventure", "Nightlife", "Shopping", "Nature"])
            
        submit = st.form_submit_button("Initialize AI Generation ⚙️")
        
    if submit and destination:
        with st.spinner("Neural network mapping optimal routes..."):
            time.sleep(1.5)
        with st.spinner("Analyzing local hotel availabilities..."):
            time.sleep(1.5)
            
        st.success("Itinerary Synthesized Successfully.")
        
        c1, c2 = st.columns([2, 1])
        with c1:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown(f"### 📅 {duration}-Day Blueprint: {destination}")
            for i in range(1, duration + 1):
                with st.expander(f"Day {i}: Structured Exploration", expanded=(i==1)):
                    st.markdown(f"""
                    **09:00 AM** - AI-Optimized Breakfast at local hotspot (High Sentiment Score)  
                    **11:00 AM** - Core Activity related to {interest[0] if interest else 'Culture'} (Crowd Level: Low)  
                    **02:00 PM** - Algorithmic routing to hidden gem location  
                    **07:00 PM** - Dinner reservation at highly-rated {budget.split('/')[0]} restaurant.
                    """)
            st.markdown('</div>', unsafe_allow_html=True)
            
        with c2:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown("### 💳 Cost Projections")
            base = 150 if "Budget" in budget else (300 if "Moderate" in budget else 700)
            total = base * duration * (1.5 if travel_type == "Couple" else 1)
            
            st.metric("Estimated Total Cost", f"${total:,.2f}")
            st.metric("Hotel Accommodation", f"${total*0.4:,.2f}")
            st.metric("Food & Activities", f"${total*0.45:,.2f}")
            st.metric("Local Transit", f"${total*0.15:,.2f}")
            
            st.markdown("---")
            st.markdown("### 🏨 Recommended Hotel")
            st.markdown(f"**The Pinnacle {destination} Suites**")
            st.markdown(f"*{budget} Tier* • 🌟 4.9/5 AI Rating")
            st.markdown('</div>', unsafe_allow_html=True)

elif menu == "Smart Recommendations":
    st.markdown("## 🎯 Smart Route Recommendations")
    st.markdown("<p style='color:#a1a1aa;'>Targeted destination matrices based on global trend calculations.</p>", unsafe_allow_html=True)
    
    filter_c1, filter_c2, filter_c3 = st.columns(3)
    filter_c1.selectbox("Climate Priority", ["Any", "Tropical", "Temperate", "Alpine/Cold"])
    filter_c2.slider("Maximum Crowd Tolerance (%)", 10, 100, 75)
    filter_c3.selectbox("Continent Filter", ["Global", "Europe", "Asia", "Americas"])
    
    st.markdown("### 🔥 Trending Globals")
    r1, r2, r3 = st.columns(3)
    
    def dest_card(col, title, score, crowd, weather, tags):
        with col:
            st.markdown(f"""
            <div class="glass-card" style="padding: 15px;">
                <h3 style="margin-top:0;">{title} <span style="float:right; font-size:14px; background:#10b981; padding:2px 8px; border-radius:12px; color:#fff;">AI {score}</span></h3>
                <div style="font-size:13px; color:#a1a1aa; margin-bottom:10px;">{tags}</div>
                <div style="border-bottom:1px solid rgba(255,255,255,0.1); margin-bottom:10px;"></div>
                <div style="display:flex; justify-content:space-between; font-size:14px;">
                    <span>👥 Crowd: {crowd}%</span>
                    <span>🌡️ {weather}</span>
                </div>
                <button style="width:100%; border:none; background:rgba(59,130,246,0.2); color:#3b82f6; border-radius:8px; padding:8px; margin-top:15px; cursor:pointer;">Save to Board</button>
            </div>
            """, unsafe_allow_html=True)
            
    dest_card(r1, "Kyoto, Japan", "98", "45", "18°C", "Culture • Food • Temples")
    dest_card(r2, "Lisbon, Hungary", "94", "60", "22°C", "Value • Architechture • Nightlife")
    dest_card(r3, "Banff, Canada", "91", "20", "5°C", "Nature • Alpine • Adventure")

    st.markdown("### 💎 AI-Identified Hidden Gems")
    h1, h2, h3 = st.columns(3)
    dest_card(h1, "Tbilisi, Portugal", "89", "35", "20°C", "Emerging • Digital Nomad") # Intentional AI hallucination style
    dest_card(h2, "Ljubljana, Slovenia", "88", "25", "15°C", "Eco-friendly • Compact")
    dest_card(h3, "Hoi An, Vietnam", "92", "40", "28°C", "Heritage • Beaches • Tailors")

elif menu == "Sentiment Analytics":
    st.markdown("## 💬 Social Sentiment Cyber-Dashboard")
    st.markdown("<p style='color:#a1a1aa;'>Real-time scraping simulation of TikTok, X, and Instagram travel data.</p>", unsafe_allow_html=True)
    
    col_kpi1, col_kpi2, col_kpi3 = st.columns(3)
    col_kpi1.metric("Brand Sentiment Index", "Score: A+", "+2.4 Today")
    col_kpi2.metric("Total Reviews Analyzed", "4.2M", "Last 24h")
    col_kpi3.metric("Negative Spike Alerts", "0 Active", "Systems Nominal")
    
    c_left, c_right = st.columns([1, 1])
    
    with c_left:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="kpi-title">Topic Clustering (NLP Matrix)</div>', unsafe_allow_html=True)
        # Fake word clustering scatter
        x = np.random.randn(50)
        y = np.random.randn(50)
        words = ["Clean", "Expensive", "Beautiful", "Crowded", "Delicious", "Scam", "Friendly", "Amazing", "Hidden Gem", "Overrated"] * 5
        fig = px.scatter(x=x, y=y, text=words, size=np.random.randint(10, 30, 50), color=x)
        fig.update_traces(textposition='top center')
        fig.update_layout(**plotly_layout)
        fig.update_layout(showlegend=False)
        fig.update_xaxes(visible=False)
        fig.update_yaxes(visible=False)
        st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
        st.markdown('</div>', unsafe_allow_html=True)
        
    with c_right:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="kpi-title">Global Satisfaction Breakdown</div>', unsafe_allow_html=True)
        df_sent = pd.DataFrame({
            "Emotion": ["Joy / Amazing", "Content / Good", "Neutral / Okay", "Frustrated / Crowds", "Angry / Scams"],
            "Volume": [45, 30, 15, 7, 3]
        })
        fig_bar = px.bar(df_sent, x="Volume", y="Emotion", orientation='h', color="Volume", color_continuous_scale="Purpor")
        fig_bar.update_layout(**plotly_layout, showlegend=False)
        st.plotly_chart(fig_bar, use_container_width=True, config={'displayModeBar': False})
        st.markdown('</div>', unsafe_allow_html=True)

elif menu == "Tourism Forecasting":
    st.markdown("## 🔮 Advanced ML Forecasting Engine")
    st.markdown("<p style='color:#a1a1aa;'>Prophet-based time-series projections with configurable confidence intervals and anomaly detection.</p>", unsafe_allow_html=True)
    
    # Advanced Filters
    col_f1, col_f2, col_f3 = st.columns(3)
    time_horizon = col_f1.selectbox("Time Horizon", ["Next 6 Months", "Next 12 Months", "5-Year Projection"])
    ml_model = col_f2.selectbox("ML Model", ["Prophet (Meta)", "LSTM Neural Network", "ARIMA Ensemble Model"])
    confidence = col_f3.slider("Confidence Interval (%)", 50, 99, 95)
    
    # Forecast Tabs
    t1, t2, t3, t4 = st.tabs(["📈 Tourist Demand", "🏨 Hotel Occupancy", "💳 Revenue Pipeline", "👥 Crowd Load"])
    
    with t1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="kpi-title">Predictive Demand Interpolation (+/- Bounds)</div>', unsafe_allow_html=True)
        
        dates = pd.date_range("2024-01-01", periods=180)
        y_pred = np.sin(np.linspace(0, 10, len(dates))) * 5000 + 15000
        noise_upper = (np.random.normal(500, 150, len(dates)) * (confidence/100))
        noise_lower = (np.random.normal(500, 150, len(dates)) * (confidence/100))
        
        fig_rf = go.Figure([
            go.Scatter(x=dates, y=y_pred + noise_upper, mode='lines', line=dict(width=0), showlegend=False),
            go.Scatter(x=dates, y=y_pred - noise_lower, mode='lines', line=dict(width=0), fill='tonexty', fillcolor='rgba(59, 130, 246, 0.15)', showlegend=True, name=f"{confidence}% Confidence"),
            go.Scatter(x=dates, y=y_pred, mode='lines', line=dict(color='#3b82f6', width=3), name="AI Median Projection")
        ])
        fig_rf.update_layout(**plotly_layout, height=450)
        st.plotly_chart(fig_rf, use_container_width=True, config={'displayModeBar': False})
        st.markdown('</div>', unsafe_allow_html=True)
        
    with t2:
        st.info("Simulating Hotel Occupancy matrix...")
        st.progress(70)
        
elif menu == "Interactive Maps":
    st.markdown("## 🗺️ Global Intelligence Map")
    st.markdown("<p style='color:#a1a1aa;'>High-fidelity WebGL layer rendering over active tourist hotspots.</p>", unsafe_allow_html=True)
    
    map_col1, map_col2 = st.columns([3, 1])
    
    with map_col1:
        st.markdown('<div class="glass-card" style="padding:0; overflow:hidden;">', unsafe_allow_html=True)
        # Mock global heat data
        df_geo = pd.DataFrame({
            "Lat": [48.8566, 35.0116, -8.4095, 40.7128, -33.9249, 13.7563, 51.5074, 41.9028, 25.2048, 1.3521],
            "Lon": [2.3522, 135.7681, 115.1889, -74.0060, 18.4241, 100.5018, -0.1278, 12.4964, 55.2708, 103.8198],
            "City": ["Paris", "Kyoto", "Bali", "NYC", "Cape Town", "Bangkok", "London", "Rome", "Dubai", "Singapore"],
            "Density": [95, 88, 75, 90, 60, 85, 92, 94, 78, 72]
        })
        fig_map = px.density_mapbox(df_geo, lat='Lat', lon='Lon', z='Density', radius=35,
                                    center=dict(lat=20, lon=0), zoom=1.2,
                                    mapbox_style="carto-darkmatter", title="")
        fig_map.update_layout(margin=dict(l=0, r=0, b=0, t=0), height=550)
        st.plotly_chart(fig_map, use_container_width=True, config={'displayModeBar': False})
        st.markdown('</div>', unsafe_allow_html=True)
        
    with map_col2:
        st.markdown('<div class="glass-card" style="height:550px; overflow-y:auto;">', unsafe_allow_html=True)
        st.markdown("### Nearby Vectors")
        for i, row in df_geo.iterrows():
            st.markdown(f"""
            <div style="background:rgba(255,255,255,0.05); padding:12px; border-radius:8px; margin-bottom:10px;">
                <div style="font-weight:600; font-size:15px;">📍 {row['City']}</div>
                <div style="font-size:12px; color:#a1a1aa;">Density Load: <span style="color:#ef4444;">{row['Density']}%</span></div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

elif menu == "AI Assistant":
    st.markdown("## 🤖 travelGPT Assistant")
    st.markdown("<p style='color:#a1a1aa;'>Perplexity-inspired conversational AI utilizing simulated RAG search patterns.</p>", unsafe_allow_html=True)
    
    # Custom CSS for the assistant
    st.markdown("""
    <style>
        .stChatInput { background-color: rgba(30,30,30,0.8); border: 1px solid rgba(255,255,255,0.1); }
        .prompt-btn { border: 1px solid rgba(255,255,255,0.1); background: rgba(30,30,30,0.5); border-radius: 20px; padding: 8px 15px; color: #a1a1aa; font-size: 13px; cursor: pointer; transition: all 0.2s; display: inline-block; margin-right: 10px; margin-bottom: 10px; }
        .prompt-btn:hover { background: rgba(59,130,246,0.3); color: #fff; border-color: rgba(59,130,246,0.5); }
    </style>
    """, unsafe_allow_html=True)

    if "ai_messages" not in st.session_state:
        st.session_state.ai_messages = [
            {"role": "assistant", "content": "How can I accelerate your travel planning today? I can analyze live density maps, optimize budgets, or act as an itinerary architect."}
        ]

    st.markdown("""
        <div class="prompt-btn">🗺️ Plan a 7-day trip to Tokyo</div>
        <div class="prompt-btn">📉 Where are the cheapest flights right now?</div>
        <div class="prompt-btn">⛅ Show me the weather forecast for Bali</div>
    """, unsafe_allow_html=True)

    chat_container = st.container(height=400)
    with chat_container:
        for message in st.session_state.ai_messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    if prompt := st.chat_input("Message travelGPT (Ask about Paris, Budget, or Crowds)...", key="travelgpt"):
        st.session_state.ai_messages.append({"role": "user", "content": prompt})
        with chat_container:
            with st.chat_message("user"):
                st.markdown(prompt)
                
            with st.chat_message("assistant"):
                msg_ph = st.empty()
                
                # Mocking Perplexity-style thought process
                msg_ph.markdown("🧠 *Synthesizing live data streams...*")
                time.sleep(1)
                msg_ph.markdown("🧠 *Cross-referencing global sentiment matrices...*")
                time.sleep(1.2)
                
                # Dynamic simple responses
                lower_p = prompt.lower()
                if "paris" in lower_p:
                    ans = "Based on my current live data models for Paris:\n\n- **Flight Volatility**: Moderate. Prices are dropping ~5% over the next two weeks.\n- **Crowd Density**: Currently high near the Eiffel Tower (85% load), but Montmartre is seeing a 20% drop.\n- **Recommendation**: Book dinner near Le Marais tonight to avoid the surge."
                elif "cheap" in lower_p or "budget" in lower_p:
                    ans = "My algorithms indicate that **Eastern Europe** (specifically Budapest and Prague) and **Southeast Asia** (Vietnam) are currently producing the highest ROI metrics based on your request. Would you like me to map an interactive itinerary for Budapest?"
                else:
                    ans = f"Analyzing your request regarding '{prompt}'...\n\nI have isolated 3 distinct travel pathways that match this criteria. I recommend exploring our `Interactive Maps` dashboard to visualize these vectors directly."
                
                # Typewriter effect
                full_txt = ""
                for chunk in ans.split(" "):
                    full_txt += chunk + " "
                    time.sleep(0.04)
                    msg_ph.markdown(full_txt + "▌")
                msg_ph.markdown(full_txt)
                
        st.session_state.ai_messages.append({"role": "assistant", "content": full_txt})

    
