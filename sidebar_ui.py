import base64
from pathlib import Path
import streamlit as st


def _load_mascot_data_uri() -> str:
    assets_dir = Path(__file__).resolve().parent / "assets"
    for filename, mime in [
        ("caren.png", "image/png"),
        ("caren.jpg", "image/jpeg"),
        ("caren.jpeg", "image/jpeg"),
        ("caren.webp", "image/webp"),
    ]:
        img_path = assets_dir / filename
        if img_path.exists():
            encoded = base64.b64encode(img_path.read_bytes()).decode("utf-8")
            return f"data:{mime};base64,{encoded}"
    return ""


def render_sidebar(mode_awal: str, ambang_default: float, key_prefix: str = "", show_debug: bool = False):
    mascot_uri = _load_mascot_data_uri()

    st.markdown(
        f"""
        <style>
        [data-testid="stSidebarNavSeparator"] {{
            display: none;
        }}
        [data-testid="stSidebarContent"] {{
            display: flex;
            flex-direction: column;
            height: 100%;
        }}
        [data-testid="stSidebarUserContent"] {{
            position: relative;
            flex: 1;
            display: flex;
            flex-direction: column;
            justify-content: flex-end;
            padding-bottom: 0.75rem;
        }}

        /* Tombol Settings (pojok kiri bawah sidebar) */
        [data-testid="stSidebarUserContent"] [data-testid="stPopover"]:has(button [data-testid="stIconMaterial"]) {{
            align-self: flex-start;
            width: fit-content;
            z-index: 20;
        }}
        [data-testid="stSidebarUserContent"] [data-testid="stPopover"]:has(button [data-testid="stIconMaterial"]) button svg:last-child {{
            display: none;
        }}

        /* Maskot Caren mengintip setengah badan di pojok kanan bawah sidebar */
        [data-testid="stSidebarUserContent"] [data-testid="stPopover"]:has(button:not(:has([data-testid="stIconMaterial"]))) {{
            position: absolute;
            bottom: -6px;
            right: 4px;
            width: 112px;
            height: 76px;
            z-index: 30;
            transition: transform 0.2s ease;
        }}
        [data-testid="stSidebarUserContent"] [data-testid="stPopover"]:has(button:not(:has([data-testid="stIconMaterial"]))):hover {{
            transform: translateY(-5px);
        }}
        [data-testid="stSidebarUserContent"] [data-testid="stPopover"]:has(button:not(:has([data-testid="stIconMaterial"]))) button {{
            width: 112px !important;
            height: 76px !important;
            padding: 0 !important;
            border: none !important;
            border-radius: 16px 16px 0 0 !important;
            background-color: transparent !important;
            background-image: url("{mascot_uri}") !important;
            background-size: 122px auto !important;
            background-position: center 6px !important;
            background-repeat: no-repeat !important;
            box-shadow: none !important;
            mix-blend-mode: multiply;
            color: transparent !important;
        }}
        [data-testid="stSidebarUserContent"] [data-testid="stPopover"]:has(button:not(:has([data-testid="stIconMaterial"]))) button:focus,
        [data-testid="stSidebarUserContent"] [data-testid="stPopover"]:has(button:not(:has([data-testid="stIconMaterial"]))) button:active {{
            outline: none !important;
            box-shadow: none !important;
        }}
        [data-testid="stSidebarUserContent"] [data-testid="stPopover"]:has(button:not(:has([data-testid="stIconMaterial"]))) button svg,
        [data-testid="stSidebarUserContent"] [data-testid="stPopover"]:has(button:not(:has([data-testid="stIconMaterial"]))) button p {{
            display: none !important;
        }}

        /* Styling Bubble Chat saat Caren diklik */
        .caren-bubble {{
            background: #FFFDF7;
            border: 1.5px solid #D8CBB8;
            border-radius: 16px 16px 4px 16px;
            padding: 10px 12px;
            font-size: 0.86rem;
            line-height: 1.45;
            color: #1F2937;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.06);
            margin-bottom: 8px;
        }}
        .caren-name {{
            font-weight: 700;
            color: #B91C1C;
            font-size: 0.82rem;
            margin-bottom: 4px;
            display: flex;
            align-items: center;
            gap: 5px;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )

    show_raw = False
    with st.sidebar:
        # 1. Tombol Pengaturan (kiri bawah)
        with st.popover("", icon=":material/settings:", help="Pengaturan model"):
            mode = st.radio(
                "Mode model",
                ["cadangan", "kelas"],
                index=0 if mode_awal == "cadangan" else 1,
                key=f"{key_prefix}mode",
                format_func=lambda m: {
                    "cadangan": "lainnya = cadangan saat ragu",
                    "kelas": "lainnya dilatih sebagai kategori",
                }[m],
            )
            ambang = st.slider(
                "Ambang keyakinan",
                0.1,
                0.9,
                float(ambang_default),
                0.05,
                key=f"{key_prefix}ambang",
            )
            if show_debug:
                show_raw = st.checkbox(
                    "🐞 Debug OCR (teks lengkap)",
                    value=False,
                    key=f"{key_prefix}debug",
                )

        # 2. Maskot Caren (kanan bawah) + Bubble Chat saat diklik
        with st.popover(" ", help="Klik Caren untuk ngobrol!"):
            st.markdown(
                """
                <div class="caren-bubble">
                    <div class="caren-name">🐾 Caren</div>
                    Hai! Aku <b>Caren</b>. Ada yang ingin ditanyakan soal struk belanjamu?
                </div>
                """,
                unsafe_allow_html=True,
            )
            topik = st.radio(
                "Pilih topik bantuan:",
                ["Cara pakai", "Aturan 50/30/20", "Tips foto struk"],
                key=f"{key_prefix}caren_chat",
                label_visibility="collapsed",
            )
            balasan = {
                "Cara pakai": "Upload foto struk atau ketik manual, nanti kubantu pisahkan otomatis ke <b>Kebutuhan</b>, <b>Keinginan</b>, dan <b>Sisa uang</b>!",
                "Aturan 50/30/20": "Ideal pengeluaran bulanan: <b>50%</b> kebutuhan pokok, <b>30%</b> keinginan, dan <b>20%</b> tabungan/investasi.",
                "Tips foto struk": "Foto struk dari atas dengan cahaya terang dan pastikan nama barang serta harga tidak terpotong.",
            }
            st.markdown(
                f'<div class="caren-bubble">{balasan[topik]}</div>',
                unsafe_allow_html=True,
            )

    return mode, ambang, show_raw