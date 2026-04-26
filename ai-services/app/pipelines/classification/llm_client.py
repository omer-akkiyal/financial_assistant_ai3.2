import os
import json
import logging
from typing import Dict, Any
from dotenv import load_dotenv

load_dotenv(override=True)

logger = logging.getLogger(__name__)

class LLMClient:
    """
    A lightweight client to interact with LLMs.
    In a real MVP, this could use 'openai' or 'google-generativeai' python packages.
    We are implementing a generic structure that forces JSON output.
    """
    def __init__(self):
        self.api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("GEMINI_API_KEY")
        self.provider = "openai" if os.environ.get("OPENAI_API_KEY") else "gemini"
        
        # If no API key is provided, we will fallback to mock mode for testing
        self.mock_mode = not bool(self.api_key)
        if self.mock_mode:
            logger.warning("No API key found (OPENAI_API_KEY or GEMINI_API_KEY). LLMClient will run in MOCK mode.")

    def analyze_document(self, text: str) -> Dict[str, Any]:
        """
        Analyzes the document text using an LLM and returns a structured JSON dictionary.
        """
        if self.mock_mode:
            return self._mock_response(text)
            
        system_prompt = """
        Sen uzman bir finansal veri analisti ve sınıflandırma asistanısın. 
        Sana OCR sisteminden geçmiş, fatura, fiş (expense receipt) veya banka dekontu (bank receipt) olabilecek metinler verilecek.
        Görevin bu metni analiz edip belirtilen JSON şemasına harfiyen uygun bir şekilde yanıt dönmektir.
        
        Kurallar:
        1. Belge tipini (type) şu değerlerden biri olarak seç: bank_receipt, invoice, expense_receipt, unknown
        2. Finansal kategoriyi (category) şu değerlerden biri olarak seç: income, expense, transfer, payment, unknown
        3. Tutar (amount), para birimi (currency, örn: TRY, USD, EUR), tarih (date, YYYY-MM-DD formatında) ve işyeri adını (merchant) çıkar.
        4. Sadece geçerli JSON formatında yanıt ver, markdown (```json) kullanma.

        İstenen JSON formatı:
        {
          "type": "invoice",
          "category": "expense",
          "entities": {
            "amount": 1500.50,
            "currency": "TRY",
            "date": "2024-01-01",
            "merchant": "MIGROS TICARET A.S."
          },
          "confidence": 0.90
        }
        """

        try:
            if self.provider == "openai":
                return self._call_openai(system_prompt, text, "gpt-4o-mini", None)
            else:
                return self._call_gemini(system_prompt, text)
        except Exception as e:
            logger.error(f"LLM call failed: {str(e)}")
            raise e

    def _call_openai(self, system_prompt: str, user_prompt: str, model_name: str, base_url: str) -> Dict[str, Any]:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=self.api_key, base_url=base_url)
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Metin:\n{user_prompt}"}
                ],
                response_format={ "type": "json_object" }
            )
            content = response.choices[0].message.content
            return json.loads(content)
        except ImportError:
            logger.error("openai package is not installed. Falling back to mock.")
            return self._mock_response(user_prompt)

    def _call_gemini(self, system_prompt: str, user_prompt: str) -> Dict[str, Any]:
        try:
            from google import genai
            from google.genai import types
            
            client = genai.Client(api_key=self.api_key)
            full_prompt = f"{system_prompt}\n\nKullanıcı Metni:\n{user_prompt}"
            
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=full_prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                )
            )
            return json.loads(response.text)
        except ImportError:
            logger.error("google-genai package is not installed. Falling back to mock.")
            return self._mock_response(user_prompt)

    def _mock_response(self, text: str) -> Dict[str, Any]:
        """
        Mock response for testing purposes when API is not available.
        """
        text_lower = text.lower()
        doc_type = "unknown"
        category = "unknown"
        
        if "fatura" in text_lower or "vergi" in text_lower:
            doc_type = "invoice"
            category = "expense"
        elif "iban" in text_lower or "transfer" in text_lower or "dekont" in text_lower:
            doc_type = "bank_receipt"
            category = "transfer"
        elif "fiş" in text_lower or "fis" in text_lower:
            doc_type = "expense_receipt"
            category = "expense"

        return {
            "type": doc_type,
            "category": category,
            "entities": {
                "amount": 100.0,
                "currency": "TRY",
                "date": "2024-01-01",
                "merchant": "Mock Merchant"
            },
            "confidence": 0.8
        }
