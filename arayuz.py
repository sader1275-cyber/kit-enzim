import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from hesaplama import uyum_skoru, pda_skoru, nanopartikul_skoru, tip_kontrol_ve_ceza, basitleştirilmiş_yorum
from yardimci import proteinleri_yukle

# Sayfa Yapılandırması
st.set_page_config(page_title="NanoVita Professional Analysis", layout="wide")
st.title("🧪 NanoVita | Enzim–Nano-Kit Uyumluluk Analiz Paneli")
st.markdown("---")

# Veri Yükleme
proteinler = proteinleri_yukle("protein_veritabani.fasta")

# --- GİRDİ PANELİ ---
col_sol, col_sag = st.columns(2)
with col_sol:
    mod = st.radio("İşlem Modu", ["Hazır Veritabanından Seç", "Partner Enzim (FASTA Girişi)"])
    if mod == "Hazır Veritabanından Seç":
        isim = st.selectbox("Analiz Edilecek Enzim", list(proteinler.keys()))
        data = proteinler[isim]
        fasta, opt_t, opt_p, tip = data['sekans'], data['sicaklik'], data['ph'], data['tip']
        # Hazır veritabanı için ±2 C ve ±0.5 pH tolerans aralığı
        min_t, max_t = opt_t - 2, opt_t + 2
        min_p, max_p = opt_p - 0.5, opt_p + 0.5
    else:
        fasta = st.text_area("Enzim FASTA Dizisi", height=150, placeholder=">Enzim_Adi\nMLK...")
        tip = st.selectbox("Enzim Türü", ["PETase", "Cutinase", "Lipase", "Other"])
        
        c1, c2 = st.columns(2)
        min_t = c1.number_input("İdeal Sıcaklık Min (°C)", 0, 100, 50)
        max_t = c2.number_input("İdeal Sıcaklık Max (°C)", 0, 100, 70)
        
        c3, c4 = st.columns(2)
        min_p = c3.number_input("İdeal pH Min", 0.0, 14.0, 7.5)
        max_p = c4.number_input("İdeal pH Max", 0.0, 14.0, 8.5)

with col_sag:
    st.subheader("⚙️ Reaktör Koşulları")
    sicaklik = st.slider("NanoVita Reaktör Sıcaklığı (°C)", 0, 100, 37)
    ph = st.slider("NanoVita Reaktör pH Değeri", 0.0, 14.0, 7.0)
    st.markdown("---")
    analiz_btn = st.button("🚀 Detaylı Analizi Başlat", type="primary")

# --- ANALİZ VE RAPORLAMA ---
if analiz_btn:
    if not fasta:
        st.error("Lütfen FASTA dizisi giriniz veya bir enzim seçiniz.")
    else:
        # Puanlama (Aralık Bazlı)
        t_skor = uyum_skoru(sicaklik, min_t, max_t, sigma=8) * 0.25
        p_skor = uyum_skoru(ph, min_p, max_p, sigma=2) * 0.15
        
        pda_skor, pda_y = pda_skoru(fasta)
        nano_skor, nano_y = nanopartikul_skoru(fasta)
        
        genel_skor = t_skor + p_skor + pda_skor + nano_skor
        genel_skor, mesaj = tip_kontrol_ve_ceza(genel_skor, tip)
        
        # 1. METRİKLER
        st.subheader("🎯 Skor Kırılımı ve Puanlama")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Sıcaklık Uyumu", f"{t_skor:.1f}/25")
        m2.metric("pH Uyumu", f"{p_skor:.1f}/15")
        m3.metric("PDA Bağlanma", f"{pda_skor}/40")
        m4.metric("Nanopartikül", f"{nano_skor:.1f}/20")
        
        # 2. GRAFİK
        st.divider()
        fig, ax = plt.subplots(figsize=(10, 3))
        ax.barh(['Sıcaklık', 'pH', 'PDA-Bağlanma', 'Nano-Uyum'], [t_skor, p_skor, pda_skor, nano_skor], color='#2E86C1')
        ax.set_xlim(0, 40)
        st.pyplot(fig)
        
        # 3. DETAYLI RAPOR
        st.subheader("📜 Uzman Değerlendirme Raporu")
        st.markdown(f"### Genel Uygunluk Puanı: **{genel_skor:.1f} / 100**")
        
        st.info(f"🧬 **Biyolojik Analiz:** {pda_y}")
        st.info(f"🏗️ **Yapısal Analiz:** {nano_y}")
        
        if "UYARI" in mesaj:
            st.error(f"⚠️ **Operasyonel Analiz:** {mesaj}")
        else:
            st.success(f"✅ **Operasyonel Analiz:** {mesaj}")
        
        st.warning(f"### 💡 Özet Yorum: \n {basitleştirilmiş_yorum(genel_skor, mesaj)}")
        
        st.caption("*NanoVita Teknik Ekibi tarafından üretilen bu rapor, tamamen teorik ön değerlendirme amacı taşımaktadır.*")
        
        # 4. TABLO
        with st.expander("📊 Analiz Parametreleri Detaylı Tablo"):
            df_rapor = pd.DataFrame({
                "Kriter": ["Sıcaklık Uyum Derecesi", "pH Uyum Derecesi", "Yüzey Etkileşim Potansiyeli", "Sistem Dayanıklılığı"],
                "Puan": [t_skor, p_skor, pda_skor, nano_skor],
                "Max Puan": [25, 15, 40, 20]
            })
            st.table(df_rapor)