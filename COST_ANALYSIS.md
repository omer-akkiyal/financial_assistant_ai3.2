# AI 3.2 Modülü: LLM API Maliyet Raporu (Cost Analysis)

Bu rapor, Belge Sınıflandırma ve Entity Extraction işlemlerinin Kural-Tabanlı (Rule-Based) sistem yerine Büyük Dil Modeli (LLM) kullanılarak yapılmasının finansal ve operasyonel maliyetlerini analiz etmektedir.

## 1. Neden LLM Seçildi? (Fayda / Operasyonel Maliyet Oranı)
- **Kural Tabanlı (Regex) Yaklaşımın Gizli Maliyeti:** Fiş, fatura, İngilizce fatura, dekont gibi her farklı bankanın ve marketin formatı farklıdır. Sadece tarih ve tutar ayıklamak için bile onlarca Regex yazmak, bakımını yapmak ve edge-case'leri (istisnai durumları) yönetmek **büyük bir yazılımcı/adam-saat maliyeti** yaratır. 
- **LLM Avantajı:** Model tüm varyasyonları anlar, yapılandırılmış Pydantic/JSON formatında döner. Geliştirme süresini haftalardan günlere indirir.

## 2. Token Maliyet Tahminleri

Şu anki varsayılan model **OpenAI `gpt-4o-mini`** (Alternatif: Gemini 1.5 Flash). `gpt-4o-mini` hem çok ucuz hem de JSON/Structured Output konularında oldukça başarılıdır.

### Ortalama Bir İstek (Request) Boyutu:
- **System Prompt:** ~150 token
- **Kullanıcı Metni (OCR Çıktısı):** Bir fiş veya fatura ortalama 100-300 kelime aralığındadır. Ortalama 200 token.
- **Toplam Girdi (Input) Token:** ~350 token
- **Çıktı (Output - JSON Response):** ~70 token

### Model Fiyatlandırması (gpt-4o-mini):
- **Input:** 0.150$ / 1 Milyon token
- **Output:** 0.600$ / 1 Milyon token

### Tek Bir Belge İşlemenin Maliyeti:
- Input Maliyeti: (350 / 1,000,000) * 0.150 = **$0.0000525**
- Output Maliyeti: (70 / 1,000,000) * 0.600 = **$0.0000420**
- **Toplam Tek İstek:** **$0.0000945** (Yani kabaca belge başına on binde 1 dolar).

## 3. Ölçekleme Senaryoları (Aylık)

| Aylık Belge Sayısı | Toplam Maliyet | Yorum |
| :--- | :--- | :--- |
| **1,000 Belge** | ~$0.09 | Yok denecek kadar az. |
| **10,000 Belge** | ~$0.95 | Bir kahve parası bile değil. |
| **100,000 Belge** | ~$9.45 | Oldukça karlı bir operasyon. |
| **1,000,000 Belge** | ~$94.50 | 1 milyon analiz için 100 dolar altı maliyet çok büyük bir ROI (Yatırım Getirisi) sağlar. |

*(Not: Alternatif olarak kullanılan **Gemini 1.5 Flash** modelinin maliyeti de gpt-4o-mini ile hemen hemen aynı seviyelerdedir, hatta bazı Google Cloud limitleri altında ücretsiz kota (Free Tier) dahi mevcuttur.)*

## 4. Sonuç ve Karar
LLM kullanmanın token maliyeti, bu işi kural tabanlı yapacak bir yazılım ekibinin ayıracağı saatlik ücretten (ve bakım maliyetinden) **yüzlerce kat daha ucuzdur.** Modül, operasyonel olarak sürdürülebilir, finansal olarak ise mikroskobik ölçekte maliyetlidir.
