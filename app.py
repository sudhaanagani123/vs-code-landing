import os
import streamlit as st
from pathlib import Path
from urllib.parse import quote

BASE_DIR = Path(__file__).parent
IMAGE_DIR = BASE_DIR / "images"

st.set_page_config(
    page_title="Vision Forge AI | AI Automation & Agentic AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---- Brand settings: update these values before publishing ----
BUSINESS_NAME = "Vision Forge AI"
CONTACT_EMAIL = os.getenv("CONTACT_EMAIL", "sudhaanagani@gmail.com")
INSTAGRAM_URL = os.getenv("INSTAGRAM_URL", "https://www.instagram.com/sudharani89/")
WHATSAPP_NUMBER = os.getenv("WHATSAPP_NUMBER", "917993770156")  # India country code +91 (digits only)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');
:root { --navy:#071426; --blue:#2787ff; --gold:#e8bd69; --muted:#aab8ca; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { background: radial-gradient(circle at 85% 8%, #102b50 0, transparent 30%), linear-gradient(145deg,#06101f 0%,#091a30 55%,#071426 100%); color:#f6f8fc; }
.block-container { max-width: 1180px; padding-top: 1.2rem; padding-bottom: 4rem; }
h1,h2,h3 { font-family:'Space Grotesk',sans-serif !important; color:#f7f9ff !important; }
p, li { color:#c6d1df; }
a { color:#72b1ff !important; }
.eyebrow { color:#75b6ff; text-transform:uppercase; letter-spacing:2.5px; font-size:.78rem; font-weight:700; }
.hero { padding:3.5rem 0 2.5rem 0; }
.hero h1 { font-size: clamp(2.7rem,6vw,5.2rem); line-height:1.03; margin:.5rem 0 1rem 0; }
.gradient { background:linear-gradient(90deg,#66b4ff,#e8bd69); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }
.sub { font-size:1.15rem; line-height:1.8; color:#b9c8da; max-width:680px; }
.pill { display:inline-block; border:1px solid #2d5c8d; background:#102b49; color:#b8d9ff; border-radius:99px; padding:7px 13px; margin:4px 5px 4px 0; font-size:.82rem; }
.card { background:linear-gradient(145deg,rgba(19,43,70,.92),rgba(10,27,47,.92)); border:1px solid rgba(107,164,220,.22); border-radius:18px; padding:22px; height:100%; box-shadow:0 12px 35px rgba(0,0,0,.14); }
.card h3 { font-size:1.15rem; margin:.4rem 0 .55rem 0; }
.card p { font-size:.94rem; line-height:1.65; margin-bottom:0; }
.icon { font-size:1.8rem; }
.section { padding:2.4rem 0 1rem 0; }
.section-kicker { color:#e8bd69; text-transform:uppercase; letter-spacing:2px; font-size:.75rem; font-weight:700; }
.section-copy { color:#aebed0; max-width:720px; line-height:1.7; }
hr { border-color:rgba(130,170,210,.18) !important; }
div.stButton > button, div.stFormSubmitButton > button { background:linear-gradient(90deg,#247cff,#4da7ff); color:white; border:0; border-radius:10px; padding:.72rem 1.2rem; font-weight:700; }
div.stButton > button:hover, div.stFormSubmitButton > button:hover { border:0; color:white; filter:brightness(1.1); }
[data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea { background:#0b2038; color:#f4f7fb; border:1px solid #315477; border-radius:9px; }
label { color:#d8e3ef !important; }
.footer { color:#8fa2b8; text-align:center; padding:2rem 0 0 0; font-size:.85rem; }
.small-note { color:#91a6bd; font-size:.82rem; }
</style>
""", unsafe_allow_html=True)

def section_heading(kicker, title, description=""):
    st.markdown(f'<div class="section"><div class="section-kicker">{kicker}</div><h2>{title}</h2><p class="section-copy">{description}</p></div>', unsafe_allow_html=True)

def card(icon, title, description, tag=None):
    tag_html = f'<div class="pill">{tag}</div>' if tag else ''
    st.markdown(f'<div class="card"><div class="icon">{icon}</div><h3>{title}</h3><p>{description}</p>{tag_html}</div>', unsafe_allow_html=True)

# Navigation
nav1, nav2, nav3, nav4, nav5 = st.columns([2.4, 1, 1, 1, 1])
with nav1:
    st.markdown("## ⚡ VISION FORGE <span class='gradient'>AI</span>", unsafe_allow_html=True)
with nav2:
    st.markdown("[About](#about)")
with nav3:
    st.markdown("[Agents](#agentic-ai)")
with nav4:
    st.markdown("[Services](#services)")
with nav5:
    st.markdown("[Contact](#contact)")
st.divider()

# Hero
left, right = st.columns([1.25, .75], gap="large")
with left:
    st.markdown("""
    <div class="hero">
      <div class="eyebrow">AI Automation • Agentic AI • Digital Innovation</div>
      <h1>Build smarter.<br><span class="gradient">Grow faster.</span></h1>
      <p class="sub">We help businesses simplify everyday work with intelligent AI agents, practical automation and creative digital solutions.</p>
      <span class="pill">AI-powered business solutions</span>
      <span class="pill">Custom AI agents</span>
      <span class="pill">Creative digital services</span>
    </div>
    """, unsafe_allow_html=True)
    cta1, cta2 = st.columns([1, 1])
    with cta1:
        if st.button("Explore our AI solutions", use_container_width=True):
            st.markdown('<meta http-equiv="refresh" content="0; url=#agentic-ai">', unsafe_allow_html=True)
    with cta2:
        if st.button("Discuss your project", use_container_width=True):
            st.session_state["show_contact"] = True
with right:
    hero_path = IMAGE_DIR / "hero_network.png"
    if hero_path.exists():
        st.image(str(hero_path), use_container_width=True)
    else:
        st.markdown('<div class="card"><div class="icon">✦</div><h2>Intelligence in action</h2><p>Connected workflows. Helpful agents. More time for meaningful work.</p></div>', unsafe_allow_html=True)

st.markdown("---")
# Proof / value strip
v1, v2, v3 = st.columns(3)
with v1: st.markdown("### 🤖 Intelligent agents\n<p class='small-note'>Purpose-built assistants for business workflows.</p>", unsafe_allow_html=True)
with v2: st.markdown("### 🔁 Smart automation\n<p class='small-note'>Reduce repetitive work and improve consistency.</p>", unsafe_allow_html=True)
with v3: st.markdown("### 🎨 Digital creativity\n<p class='small-note'>Content and digital experiences that support growth.</p>", unsafe_allow_html=True)

# About
section_heading("Who we are", "Technology that works for your business", "Vision Forge AI combines practical AI tools, automation and creative services to help businesses serve customers better and work more efficiently.")
st.markdown('<div id="about"></div>', unsafe_allow_html=True)
a1, a2 = st.columns([1.15, .85], gap="large")
with a1:
    st.markdown("""
    We believe AI should be useful, accessible and focused on real business outcomes.

    From handling customer enquiries to organizing leads and supporting social media workflows, we design solutions around the way your business operates.

    **Our approach:** understand the problem, design the workflow, build the solution and help you improve it.
    """)
with a2:
    card("🎯", "Our mission", "Make intelligent technology practical for startups, local businesses and growing teams.")

# Agentic AI
st.markdown('<div id="agentic-ai"></div>', unsafe_allow_html=True)
section_heading("Agentic AI solutions", "Meet your AI-powered business assistants", "Explore the agent workflows developed by Vision Forge AI. Each can be tailored to a business process and connected to the tools you use.")
agents = [
    ("🍽️", "Restaurant Table Booking Agent", "Helps customers enquire about availability and request table reservations, making the booking journey smoother.", "Hospitality", "restaurant_agent.png"),
    ("🧲", "Lead Generation Agent", "Captures prospect details from enquiry channels and organizes leads so your team can respond efficiently.", "Sales", "lead_generation_agent.png"),
    ("📩", "Lead Follow-up Agent", "Supports timely follow-up messages and lead nurturing workflows, helping reduce missed opportunities.", "CRM", "lead_followup_agent.png"),
    ("💬", "Customer Enquiry Agent", "Responds to common questions, collects customer requirements and routes enquiries to the right person.", "Customer support", "customer_enquiry_agent.png"),
    ("📱", "Social Media Agent", "Assists with content ideas, captions, planning and repeatable social media tasks.", "Marketing", "social_media_agent.png"),
]
for start in range(0, len(agents), 3):
    cols = st.columns(3, gap="medium")
    for col, item in zip(cols, agents[start:start+3]):
        icon, title, description, tag, image_name = item
        with col:
            image_path = IMAGE_DIR / image_name
            if image_path.exists():
                st.image(str(image_path), use_container_width=True)
            card(icon, title, description, tag)

# Services
st.markdown('<div id="services"></div>', unsafe_allow_html=True)
section_heading("What we do", "Complete digital solutions under one roof", "Combine creative production with automation to build a stronger digital presence and smoother customer journeys.")
services = [
    ("🎬", "AI Video & Image Creation", "Promotional videos, reels, image generation, photo enhancement and creative visual content."),
    ("📣", "Business Advertising", "Digital advertisements, posters, banners, thumbnails and campaign creatives."),
    ("🌐", "Website & Landing Pages", "Modern websites and conversion-focused landing pages for products and services."),
    ("⚙️", "Business Automation", "Workflow automation for enquiries, lead management, follow-ups and routine operations."),
    ("🧠", "Agentic AI Development", "AI assistants designed to handle defined tasks, connect workflows and support business teams."),
    ("🎓", "AI Training & Guidance", "Practical beginner-friendly guidance on generative AI, AI tools and automation workflows."),
]
for start in range(0, len(services), 3):
    cols = st.columns(3, gap="medium")
    for col, item in zip(cols, services[start:start+3]):
        with col:
            card(*item)

# Industries
section_heading("Who we help", "Solutions for ambitious businesses", "We work with businesses that want to improve customer communication, lead handling and digital visibility.")
industries = [
    ("🏡", "Real Estate", "Lead capture, property enquiries and follow-up workflows."),
    ("☀️", "Solar & Home Services", "Enquiry collection, qualification and customer communication."),
    ("🍴", "Restaurants", "Table booking enquiries and customer engagement."),
    ("🛍️", "Small Businesses", "Digital promotions, websites and everyday workflow automation."),
]
cols = st.columns(4, gap="medium")
for col, item in zip(cols, industries):
    with col:
        card(*item)

# Process
section_heading("Our process", "From idea to intelligent workflow", "A clear, collaborative process keeps your solution focused on the result you need.")
steps = [
    ("01", "Discover", "We understand your business, goals and current challenges."),
    ("02", "Design", "We map the customer journey and plan the right AI solution."),
    ("03", "Build", "We create and connect the agent, automation or digital asset."),
    ("04", "Improve", "We test the workflow and refine it based on feedback."),
]
cols = st.columns(4, gap="medium")
for col, item in zip(cols, steps):
    with col:
        card(item[0], item[1], item[2])

# Contact
st.markdown('<div id="contact"></div>', unsafe_allow_html=True)
section_heading("Let's build something intelligent", "Tell us what your business needs", "Share a little about your project. We’ll use your details to understand the requirement and discuss the next step.")
if st.session_state.get("show_contact"):
    st.info("Great! Complete the enquiry form below and tell us what you would like to build.")

with st.form("contact_form", clear_on_submit=False):
    c1, c2 = st.columns(2)
    with c1:
        name = st.text_input("Your name *", placeholder="Enter your name")
        email = st.text_input("Email address *", placeholder="you@example.com")
    with c2:
        phone = st.text_input("Phone / WhatsApp", placeholder="Your contact number")
        interest = st.selectbox("I'm interested in", [
            "Agentic AI development", "Business automation", "Lead generation & follow-up",
            "Website / landing page", "AI video & creative services", "AI training", "Other"
        ])
    message = st.text_area("Tell us about your requirement *", placeholder="What would you like Vision Forge AI to help you with?")
    submitted = st.form_submit_button("Submit enquiry", use_container_width=True)
    if submitted:
        if not name.strip() or not email.strip() or not message.strip():
            st.error("Please complete your name, email address and requirement.")
        else:
            subject = quote(f"Vision Forge AI enquiry - {interest}")
            body = quote(f"Name: {name}\nEmail: {email}\nPhone: {phone}\nInterested in: {interest}\n\nRequirement:\n{message}")
            st.success("Your enquiry is ready. Choose an option below to send it to Vision Forge AI.")
            st.markdown(f"[Send enquiry by email](mailto:{CONTACT_EMAIL}?subject={subject}&body={body})")
            if WHATSAPP_NUMBER:
                wa_text = quote(f"Hello Vision Forge AI, I'm {name}. I'm interested in {interest}. My requirement: {message}. My email: {email}. Phone: {phone}")
                st.markdown(f"[Send enquiry on WhatsApp](https://wa.me/{WHATSAPP_NUMBER}?text={wa_text})")
            else:
                st.caption("WhatsApp contact: +91 79937 70156")

contact1, contact2 = st.columns(2)
with contact1:
    st.markdown(f"**Email:** [{CONTACT_EMAIL}](mailto:{CONTACT_EMAIL})")
    st.markdown(f"**Instagram:** [@sudharani89]({INSTAGRAM_URL})")
with contact2:
    if WHATSAPP_NUMBER:
        st.markdown(f"**WhatsApp:** [Chat with us](https://wa.me/{WHATSAPP_NUMBER})")
    else:
        st.markdown("**WhatsApp:** +91 79937 70156")

st.markdown("---")
st.markdown('<div class="footer">© 2026 Vision Forge AI · AI Automation · Agentic AI · Digital Creativity<br>Built to help businesses move forward with intelligent technology.</div>', unsafe_allow_html=True)
