import math

# 1. Aralık Bazlı Uyum Skoru (Altın Nokta Merkezi + Gaussian Düşüş)
def uyum_skoru(kullanici, opt_min, opt_max, sigma=5):
    merkez = (opt_min + opt_max) / 2
    tolerans = (opt_max - opt_min) / 2
    fark = abs(kullanici - merkez)
    
    # Eğer ideal aralık içindeyse: Merkezden uzaklaştıkça puanı hafif düşür (100 -> 95)
    if fark <= tolerans:
        return round(100 - (fark * 0.5), 2)
    
    # Aralık dışındaysa: Gaussian sert düşüş
    fark_dis = fark - tolerans
    if fark_dis > 15: 
        return 0
        
    return round(90 * math.exp(-(fark_dis ** 2) / (2 * sigma ** 2)), 2)

# 2. PDA Etkileşim Skoru (40 Puan Üzerinden)
def pda_skoru(sekans):
    etkili = ["K", "H", "Y", "C"]
    if not sekans: return 0, "Dizilim verisi eksik."
    oran = (sum(1 for aa in sekans if aa in etkili) / len(sekans)) * 100
    
    aciklama = f"Enzim dizilimi içerisinde, NanoVita manyetik yüzeyine tutunmayı sağlayan (K, H, Y, C) amino asitlerinin oranı %{oran:.2f}. "
    aciklama += "Bu oran, enzimin yüzeye ne kadar sıkı 'kenetleneceğini' belirler."
    
    if oran >= 8: skor = 40
    elif oran >= 5: skor = 30
    elif oran >= 3: skor = 20
    else: skor = 10
    return skor, aciklama

# 3. Nanopartikül Uyumu/Hidrofobik Skoru (20 Puan Üzerinden - KADEMELİ)
def nanopartikul_skoru(sekans):
    hidro = ["A", "V", "L", "I", "M", "F", "W"]
    if not sekans: return 0, "Dizilim verisi eksik."
    oran = (sum(1 for aa in sekans if aa in hidro) / len(sekans)) * 100
    
    # Kademeli puanlama: Oran arttıkça 20'ye yaklaşır
    skor = min(20, (oran / 40) * 20)
    
    aciklama = f"Enzimin hidrofobik bölgelerinin oranı %{oran:.1f}. "
    aciklama += "Bu yapısal oran, yüzeye tutunma kararlılığını doğrudan etkiler."
    return round(skor, 1), aciklama

# 4. Operasyonel Tip Kontrolü ve Ceza
def tip_kontrol_ve_ceza(skor, enzim_tipi):
    if enzim_tipi not in ["PETase", "Cutinase", "Lipase"]:
        return max(0, skor - 25), "OPERASYONEL UYARI: Enzim türü PET parçalama için optimize edilmemiş. Sistem verimliliği teorik olarak düşüktür."
    return skor, "OPERASYONEL DURUM: Enzim, PET parçalama standartlarına uygun doğrulanmıştır."

# 5. Profesyonel Yorum Motoru
def basitleştirilmiş_yorum(skor, tip_mesajı):
    # KRİTİK EŞİK KONTROLÜ (Kırmızı Çizgi)
    if skor < 50:
        return "🛑 **KRİTİK UYARI:** Enzim, NanoVita sistemi için gereken temel bağlanma ve aktivite kriterlerini karşılamıyor. Laboratuvar ortamında test edilmesi önerilmez, yeni bir varyant seçilmelidir."

    if "UYARI" in tip_mesajı:
        return "❌ **SİSTEM KISITLANDI:** Seçilen enzim türü, NanoVita'nın polimer geri dönüşüm süreci için temel gereksinimleri karşılamıyor. PETase veya Cutinase gibi uygun bir enzim tipi seçilmelidir."
    
    if skor >= 95:
        return "✅ **TAM UYUM:** Enzim, NanoVita platformu için ideal yapısal ve biyolojik özelliklere sahip. Maksimum verimlilik beklenmektedir; hemen pilot üretime geçilebilir."
    elif skor >= 90:
        return "🚀 **YÜKSEK UYUM:** Enzim sistemle mükemmel düzeyde etkileşime girmektedir. Yüksek geri dönüşüm kapasitesi sağlar, endüstriyel kullanıma oldukça uygundur."
    elif skor >= 85:
        return "✅ **YETERLİ/İDEAL:** Enzim sistemle uyumludur, endüstriyel standartları karşılar. Gönül rahatlığıyla kullanılabilir."
    elif skor >= 80:
        return "⚠️ **GELİŞTİRİLEBİLİR:** Enzim iyi performans sergiler ancak ideal standartlarımızın biraz altında. Reaktör koşullarında (pH/Sıcaklık) ufak optimizasyonlar ile verim %95 seviyesine çekilebilir."
    elif skor >= 60:
        return "📉 **DÜŞÜK PERFORMANS:** Enzim çalışacaktır ancak NanoVita'nın beklenen yüksek geri dönüşüm hızını yakalamakta zorlanabilir. Daha yüksek afiniteye sahip bir enzim varyantı denenmesi önerilir."
    else:
        return "❌ **UYUMSUZ:** Bu enzim, NanoVita manyetik geri kazanım süreci için biyolojik olarak uygun değildir. Bağlanma kapasitesi, hedeflenen endüstriyel geri dönüşüm süreci için yetersizdir."