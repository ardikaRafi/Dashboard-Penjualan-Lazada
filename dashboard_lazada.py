import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
import os
import base64

# =========================
# DARK + NEON BLUE THEME
# =========================
NEON_BLUE = "#1E90FF"
NEON_BLUE_SOFT = "#60A5FA"
DARK_BG = "#05070D"
DARK_BG_2 = "#0A0F1E"
CARD_BG = "#0B1220"
BORDER = "#14213D"
TEXT_SOFT = "#C7D2FE"

ACCENT_SEQ = [NEON_BLUE, "#2563EB", "#38BDF8", "#0EA5E9", "#1D4ED8", "#3B82F6"]

# =========================
# KONFIGURASI HALAMAN
# =========================
st.set_page_config(
    page_title="Dashboard Lazada",
    page_icon="🛒",
    layout="wide"
)

px.defaults.template = "plotly_dark"

# =========================
# CUSTOM CSS - BLACK + DARK NEON BLUE
# + NEON GLOW UNTUK FILTER SIDEBAR
# =========================
st.markdown(f"""
<style>
/* Background utama */
.stApp {{
    background: radial-gradient(circle at 10% 10%, {NEON_BLUE}15 0%, transparent 35%),
                radial-gradient(circle at 90% 20%, {NEON_BLUE}12 0%, transparent 40%),
                linear-gradient(135deg, {DARK_BG} 0%, {DARK_BG_2} 60%, {DARK_BG} 100%);
    color: #ffffff;
}}

/* Container padding (CARA 2: tambah jarak atas) */
.block-container {{
    padding-top: 2.6rem;
    padding-bottom: 2rem;
    padding-left: 2rem;
    padding-right: 2rem;
}}

/* Sidebar */
section[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, {DARK_BG_2} 0%, {DARK_BG} 100%);
    border-right: 1px solid {BORDER};
}}
section[data-testid="stSidebar"] * {{
    color: #E5E7EB !important;
}}
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {{
    color: #ffffff !important;
}}

/* KPI card */
[data-testid="metric-container"] {{
    background: linear-gradient(135deg, {CARD_BG} 0%, #0A1024 100%);
    padding: 1.1rem 1.5rem;
    border-radius: 1rem;
    border: 1px solid {BORDER};
    box-shadow:
        0 0 0 1px rgba(30,144,255,0.08),
        0 10px 24px rgba(0,0,0,0.45);
}}
[data-testid="stMetricValue"] {{
    color: {NEON_BLUE} !important;
    font-weight: 800 !important;
}}
[data-testid="stMetricLabel"] {{
    color: #E5E7EB !important;
    font-weight: 600 !important;
}}

/* Headings */
h1, h2, h3 {{
    font-weight: 800 !important;
}}
h1 {{
    background: linear-gradient(90deg, #ffffff, {NEON_BLUE_SOFT}, {NEON_BLUE});
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}}
.stCaption {{
    color: {TEXT_SOFT} !important;
}}

/* Divider */
hr {{
    margin-top: 0.8rem;
    margin-bottom: 1.2rem;
    border-color: {BORDER};
}}

/* Tabs */
button[data-baseweb="tab"] {{
    font-weight: 700 !important;
    color: #CBD5E1 !important;
}}
button[data-baseweb="tab"][aria-selected="true"] {{
    color: #ffffff !important;
    border-bottom: 3px solid {NEON_BLUE} !important;
}}

/* Expander */
div[data-testid="stExpander"] {{
    background: {CARD_BG};
    border: 1px solid {BORDER};
    border-radius: 0.8rem;
}}

/* Dataframe container */
.stDataFrame {{
    border-radius: 0.8rem;
    overflow: hidden;
    border: 1px solid {BORDER};
    box-shadow: 0 6px 14px rgba(0,0,0,0.35);
}}

/* =========================
   NEON EFFECT UNTUK FILTER SIDEBAR (SELECTBOX)
   ========================= */
section[data-testid="stSidebar"] div[data-testid="stSelectbox"] {{
    padding: 6px 2px;
    border-radius: 12px;
}}

section[data-testid="stSidebar"] div[data-testid="stSelectbox"] div[data-baseweb="select"] {{
    background: linear-gradient(135deg, #0B1220 0%, #0A1024 100%);
    border-radius: 12px !important;
    border: 1px solid {BORDER} !important;
    box-shadow:
        0 0 0 1px rgba(30,144,255,0.10),
        0 0 14px rgba(30,144,255,0.22);
    transition: all 0.2s ease-in-out;
}}

section[data-testid="stSidebar"] div[data-testid="stSelectbox"] div[data-baseweb="select"]:hover {{
    border: 1px solid {NEON_BLUE} !important;
    box-shadow:
        0 0 0 1px rgba(30,144,255,0.25),
        0 0 18px rgba(30,144,255,0.45),
        0 0 28px rgba(30,144,255,0.25);
}}

section[data-testid="stSidebar"] div[data-testid="stSelectbox"]:focus-within div[data-baseweb="select"] {{
    border: 1px solid {NEON_BLUE} !important;
    box-shadow:
        0 0 0 2px rgba(30,144,255,0.35),
        0 0 22px rgba(30,144,255,0.60),
        0 0 36px rgba(30,144,255,0.30);
}}

section[data-testid="stSidebar"] div[data-testid="stSelectbox"] label {{
    color: #EAF2FF !important;
    font-weight: 700 !important;
    text-shadow: 0 0 10px rgba(30,144,255,0.35);
}}

section[data-testid="stSidebar"] div[data-baseweb="select"] * {{
    color: #E5E7EB !important;
}}
</style>
""", unsafe_allow_html=True)

# =========================
# LOAD DATA
# =========================
@st.cache_data
def load_data():
    df = pd.read_excel("Hasil_Cleaning_Lazada_FINAL_NoKoma.xlsx")
    df["order_date"] = pd.to_datetime(df["order_date"], dayfirst=True, errors="coerce")
    return df

df = load_data()

# =========================
# SIDEBAR LOGO (PALING ATAS) - FIX
# =========================
logo_path = "lazada_logo.png"

if os.path.exists(logo_path):
    st.sidebar.image(logo_path, use_container_width=True)
else:
    st.sidebar.markdown(
        "<div style='font-weight:800; font-size:18px; color:white; text-align:center;'>LAZADA</div>",
        unsafe_allow_html=True
    )

st.sidebar.markdown("---")

# =========================
# SIDEBAR FILTER
# =========================
st.sidebar.header("🔎 Filter Data")

metode = st.sidebar.selectbox(
    "Metode Pembayaran",
    ["Semua"] + sorted(df["payment_method"].dropna().unique())
)

kategori = st.sidebar.selectbox(
    "Kategori Produk",
    ["Semua"] + sorted(df["category"].dropna().unique())
)

filtered = df.copy()
if metode != "Semua":
    filtered = filtered[filtered["payment_method"] == metode]
if kategori != "Semua":
    filtered = filtered[filtered["category"] == kategori]

# =========================
# HEADER (MAIN)
# =========================
col_title, col_badge = st.columns([5, 1.2])

with col_title:
    st.title("📊 Dashboard Penjualan Produk Lazada")
    st.caption("Analisis penjualan berdasarkan data transaksi e-commerce Lazada")

with col_badge:
    # CARA 3: turunkan badge sedikit
    st.markdown(
        f"""
        <div style="
            margin-top: 10px;
            background: linear-gradient(90deg, {DARK_BG_2}, {CARD_BG});
            border: 1px solid {BORDER};
            color: white;
            padding: 10px 12px;
            border-radius: 14px;
            text-align: center;
            font-weight: 800;
            box-shadow: 0 0 18px rgba(30,144,255,0.18);
        ">
            DARK<br/>ANALYTICS
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("---")

st.caption("Filter yang dipilih di sidebar akan mempengaruhi KPI & semua visualisasi di bawah 👇")

# =========================
# KPI (MENGIKUTI FILTER)
# =========================
st.markdown("### 🔢 Ringkasan Kinerja (Sesuai Filter)")

tot_rev = filtered["revenue"].sum()
tot_qty = filtered["quantity"].sum()
avg_rating = filtered["rating"].mean() if "rating" in filtered.columns else np.nan

kpi1, kpi2, kpi3 = st.columns(3)
kpi1.metric("Total Revenue", f"Rp {tot_rev:,.0f}")
kpi2.metric("Total Quantity Sold", f"{tot_qty:,.0f} produk")
kpi3.metric("Rata-rata Rating", "-" if pd.isna(avg_rating) else f"{avg_rating:.2f} ⭐")

st.markdown("---")

# =========================
# DATA DETAIL
# =========================
with st.expander("📄 Lihat Data Detail (Setelah Filter)", expanded=False):
    st.dataframe(
        filtered.style.format({
            "unit_price": "{:,.0f}",
            "quantity": "{:,.0f}",
            "revenue": "{:,.0f}",
        }),
        use_container_width=True
    )

st.markdown("---")

# =========================
# TABS
# =========================
tab1, tab2, tab3 = st.tabs([
    "📦 Kategori & Pembayaran",
    "📈 Tren & Hubungan",
    "🧠 Ringkasan Insight"
])

# ============ TAB 1 ============
with tab1:
    st.subheader("1️⃣ Bar Chart - Revenue per Kategori")
    st.caption("Melihat kategori produk mana yang paling berkontribusi terhadap revenue.")

    bar = filtered.groupby("category", as_index=False)["revenue"].sum()

    fig_bar = px.bar(
        bar,
        x="category",
        y="revenue",
        text="revenue",
        color="category",
        color_discrete_sequence=ACCENT_SEQ,
        labels={"category": "Kategori Produk", "revenue": "Total Revenue"},
    )
    fig_bar.update_traces(textposition="outside")
    fig_bar.update_layout(
        margin=dict(t=30, l=10, r=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig_bar, use_container_width=True)

    if not bar.empty:
        topcat = bar.sort_values(by="revenue", ascending=False).iloc[0]
        st.success(
            f"📌 *Kategori dengan revenue tertinggi adalah* **{topcat['category']}** "
            f"*dengan total sekitar* **Rp {topcat['revenue']:,.0f}**."
        )
    else:
        st.warning("Tidak ada data untuk kategori pada filter ini.")

    st.markdown("---")

    st.subheader("2️⃣ Pie Chart - Revenue per Metode Pembayaran")
    st.caption("Komposisi revenue berdasarkan metode pembayaran yang digunakan pelanggan.")

    pie = filtered.groupby("payment_method", as_index=False)["revenue"].sum()

    fig_pie = px.pie(
        pie,
        names="payment_method",
        values="revenue",
        hole=0.45,
        color="payment_method",
        color_discrete_sequence=ACCENT_SEQ
    )
    fig_pie.update_layout(
        margin=dict(t=20, l=10, r=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig_pie, use_container_width=True)

    if not pie.empty:
        dom = pie.sort_values(by="revenue", ascending=False).iloc[0]
        st.info(
            f"🧾 *Metode pembayaran yang paling banyak menghasilkan revenue adalah* "
            f"**{dom['payment_method']}**."
        )
    else:
        st.warning("Tidak ada data untuk metode pembayaran pada filter ini.")

# ============ TAB 2 ============
with tab2:
    st.subheader("3️⃣ Line Chart - Tren Revenue Harian")
    st.caption("Memantau pergerakan revenue dari waktu ke waktu.")

    line = filtered.groupby("order_date", as_index=False)["revenue"].sum().sort_values("order_date")

    fig_line = px.line(
        line,
        x="order_date",
        y="revenue",
        markers=True,
        labels={"order_date": "Tanggal", "revenue": "Total Revenue Harian"},
        color_discrete_sequence=[NEON_BLUE]
    )
    fig_line.update_layout(
        margin=dict(t=30, l=10, r=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig_line, use_container_width=True)

    if len(line) > 2:
        if line["revenue"].iloc[-1] > line["revenue"].mean():
            st.success("📈 *Revenue di akhir periode di atas rata-rata → trend penjualan positif.*")
        else:
            st.warning("📉 *Revenue di akhir periode di bawah rata-rata → perlu dorongan promosi.*")
    else:
        st.info("Data tren belum cukup panjang untuk membaca pola yang jelas.")

    st.markdown("---")

    st.subheader("4️⃣ Scatter Plot - Hubungan Harga Satuan vs Revenue")
    st.caption("Melihat dampak kombinasi harga dan kuantitas terhadap revenue.")

    fig_scatter = px.scatter(
        filtered,
        x="unit_price",
        y="revenue",
        color="category",
        size="quantity",
        hover_data=["product_name"],
        color_discrete_sequence=ACCENT_SEQ,
        labels={
            "unit_price": "Harga Satuan",
            "revenue": "Revenue",
            "category": "Kategori"
        }
    )
    fig_scatter.update_layout(
        margin=dict(t=30, l=10, r=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

    st.caption(
        "💡 Titik yang **semakin tinggi** dan **semakin besar** menandakan produk dengan harga "
        "cukup tinggi dan terjual banyak → kontributor utama revenue."
    )

    st.markdown("---")

    st.subheader("5️⃣ Heatmap - Korelasi Variabel Numerik")
    st.caption("Mengukur kuat-lemahnya hubungan antar variabel numerik.")

    cols_num = [c for c in ["unit_price", "quantity", "revenue", "rating"] if c in filtered.columns]
    num = filtered[cols_num].dropna()

    if len(cols_num) >= 2 and not num.empty:
        corr = num.corr(numeric_only=True)

        fig_heat = px.imshow(
            corr,
            text_auto=True,
            aspect="auto",
            color_continuous_scale=[DARK_BG_2, "#0B1B3B", NEON_BLUE]
        )
        fig_heat.update_layout(
            margin=dict(t=30, l=10, r=10, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
        )
        st.plotly_chart(fig_heat, use_container_width=True)

        st.caption("🔎 Semakin mendekati +1 → hubungan antar variabel semakin kuat (positif).")
    else:
        st.warning("Data numerik tidak cukup untuk dibuat korelasi pada filter ini.")

# ============ TAB 3 ============
with tab3:
    st.subheader("🧠 Ringkasan Insight Utama")
    st.write("""
    - Beberapa kategori produk menghasilkan **revenue jauh lebih besar** daripada kategori lain → bisa jadi fokus utama strategi promosi.
    - Tren revenue harian menunjukkan pola yang bisa dimanfaatkan untuk menentukan **waktu promo terbaik**.
    - Metode pembayaran tertentu muncul sebagai **kontributor revenue terbesar**.
    - Produk dengan harga tinggi tidak selalu laris → perlu kombinasi **strategi harga + promo**.
    - Revenue sangat dipengaruhi oleh **kombinasi harga, kuantitas, dan metode pembayaran**.
    """)
    st.markdown("---")
    st.caption("Gunakan filter di sidebar untuk mengeksplor insight lebih spesifik per kategori atau metode pembayaran.")
