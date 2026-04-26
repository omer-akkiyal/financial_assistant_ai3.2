import sys
import os
import json
import time

# Add the 'ai-services' directory to sys.path so we can import 'app'
current_dir = os.path.dirname(os.path.abspath(__file__))
ai_services_dir = os.path.join(current_dir, "ai-services")
sys.path.append(ai_services_dir)

from app.pipelines.classification.classification_pipeline import ClassificationPipeline

def main():
    print("--- AI 3.2 Kapsamli Test Senaryolari Basliyor ---")
    
    pipeline = ClassificationPipeline()
    
    # Kapsamli test verileri: Fatura, Fiş, Dekont, Ingilizce Fatura, Hatali/Eksik Metinler
    test_cases = [
        {
            "document_id": "TEST_001_STANDART_FATURA",
            "clean_text": "KDV dahil toplam tutar 1500.50 TRY. Fatura no: A123. Tarih: 2024-05-10. Merchant: Migros Ticaret A.S. Tesekkur ederiz."
        },
        {
            "document_id": "TEST_002_YEMEK_FISI",
            "clean_text": "Yemek fisi. Burger King Istinye. Toplam: 120 TL. KDV %8. Tarih: 12-04-2024. Saat: 14:30. Kredi Karti ile odendi."
        },
        {
            "document_id": "TEST_003_KIRA_DEKONTU",
            "clean_text": "Transfer isleminiz gerceklesmistir. Gonderilen IBAN: TR123456789... Tutar: 15000 TRY. Aciklama: Nisan Ayi Kira bedeli. Alici: Ahmet Yilmaz."
        },
        {
            "document_id": "TEST_004_INGILIZCE_FATURA",
            "clean_text": "INVOICE #9982. Amazon Web Services. Total amount due: $145.20 USD. Date: 2024-03-01. Thank you for your business."
        },
        {
            "document_id": "TEST_005_MAAS_GELIRI",
            "clean_text": "Gelen Havale/EFT. Gonderen: X Yazilim A.S. Tutar: +85000 TRY. Aciklama: Mart 2024 Maas Odemesi. Tarih: 01.04.2024"
        },
        {
            "document_id": "TEST_006_MARKET_FISI_KARMASIK",
            "clean_text": "A101 YENI MAGAZACILIK. Süt 20 TL, Ekmek 10 TL, Su 5 TL. TOPKDV 3.5 TL. GENEL TOPLAM *35,00 TL*. TARIH: 20-05-2024."
        },
        {
            "document_id": "TEST_007_HATALI_KISA_METIN",
            "clean_text": "ok"
        },
        {
            "document_id": "TEST_008_ANLAMSIZ_OCR",
            "clean_text": "asdk1231 asda@!! toplam xxx"
        }
    ]

    for i, test_data in enumerate(test_cases, 1):
        print(f"\n[{i}/{len(test_cases)}] Belge ID: {test_data['document_id']}")
        print(f"OCR Metni: {test_data['clean_text']}")
        
        result = pipeline.run(test_data)
        
        print("LLM / Sistem Ciktisi:")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        print("-" * 50)
        
        # Google Free Tier (15 RPM / 5 sn'de bir limit) engeline takılmamak için bekleme süresi:
        if i < len(test_cases):
            time.sleep(4)
        
    print("\n--- Testler Tamamlandi ---")
    print("Eger sonuclarda hep '100 TRY' ve 'Mock Merchant' goruyorsaniz, .env dosyasinda API key tanimli degildir.")

if __name__ == "__main__":
    main()
