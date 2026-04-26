# AI 3.2 - Document Classification & Entity Extraction Modülü

Bu modül, finansal asistan uygulamasının **"Anlama (Classification)"** katmanıdır. 
Mobil uygulamadan yüklenen bir belge, OCR'dan (AI 3.1) geçtikten sonra ham metin (`clean_text`) olarak bu modüle gelir. Bu modül; metnin bir fatura mı, fiş mi yoksa dekont mu olduğunu anlar ve içindeki önemli finansal varlıkları (tutar, tarih, işyeri vb.) yapılandırılmış (JSON) bir formata çevirir.

## 🚀 Nasıl Çalışıyor? (Nasıl Çalışır?)

Sistem, kırılgan ve bakımı zor olan "Regex (Düzenli İfadeler)" yerine, gücünü **Büyük Dil Modellerinden (LLM)** alır. 

1. **Girdi Alınır:** Sistem, `document_id` ve OCR'dan çıkmış `clean_text` alır.
2. **LLM İstemcisi (LLM Client):** Bu metin, çok net kurallarla çerçevelenmiş bir Pydantic/JSON şeması ile LLM'e (GPT-4o-mini veya Gemini) gönderilir. 
3. **Structured Output (Yapılandırılmış Çıktı):** LLM, metni okuyarak bunun ne tip bir belge olduğunu ve finansal değerlerini çıkarır. Sadece valid (geçerli) bir JSON döner.
4. **Fallback (Güvenlik Ağı):** Eğer LLM tarafında bir API çökmesi veya parse hatası olursa, sistem asla çökmez (crash olmaz). Kendi içindeki `_fallback_classification` metodunu çalıştırarak varsayılan `unknown` değerlerle güvenli bir dönüş yapar.

## 📁 Proje Yapısı

```
.
├── .env                        # API key'lerin bulunduğu konfigürasyon dosyası
├── test_pipeline.py            # Sistemi denemek için kapsamlı test script'i
└── ai-services/
    └── app/
        ├── pipelines/
        │   └── classification/
        │       ├── classification_pipeline.py  # Ana orkestratör
        │       ├── classifier.py               # Fallback ve validasyon katmanı
        │       └── llm_client.py               # OpenAI/Gemini bağlantısı ve Mock yapısı
        └── schemas/
            └── classification_schema.py        # Pydantic JSON şemaları
```

## ⚙️ Kurulum ve Çalıştırma

**1. Gereksinimleri Yükleyin**
Projede Pydantic ve Dotenv kullanılmıştır. API'lere bağlanmak için `openai` veya `google-generativeai` paketleri gereklidir.
```bash
python -m venv venv
venv\Scripts\Activate
pip install pydantic python-dotenv openai google-generativeai
```

**2. API Key Tanımlayın**
Kök dizindeki `.env` dosyasını açıp kendi OpenAI veya Gemini key'inizi yazın.
```env
OPENAI_API_KEY="sk-proj-..."
# veya
GEMINI_API_KEY="AIza..."
```
*(Not: Key koymazsanız sistem çökmez, "Mock Mode" dediğimiz sahte veri üretme modunda çalışır ve testleri yine de geçersiniz.)*

**3. Test Scriptini Çalıştırın**
Fatura, fiş, kira dekontu gibi farklı senaryoları simüle eden test dosyasını çalıştırın:
```bash
python test_pipeline.py
```

## 🤝 Entegrasyon (Backend Ekibi İçin)

Backend ekibi 2.3 numaralı modülü kodlarken, AI 3.2 modülünü şu şekilde çağıracaktır:

```python
from app.pipelines.classification.classification_pipeline import ClassificationPipeline

pipeline = ClassificationPipeline()

input_data = {
    "document_id": "uuid-1234",
    "clean_text": "Burger King yemek 120 TL..."
}

result_json_dict = pipeline.run(input_data)
# result_json_dict doğrudan DB'ye yazılmaya veya Mobile dönülmeye hazır bir formattadır.
```
