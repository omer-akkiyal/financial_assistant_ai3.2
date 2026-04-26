import logging
from typing import Dict, Any
from app.schemas.classification_schema import ClassificationOutputSchema, EntitySchema
from app.pipelines.classification.llm_client import LLMClient

logger = logging.getLogger(__name__)

class Classifier:
    def __init__(self):
        self.llm_client = LLMClient()

    def classify(self, document_id: str, clean_text: str) -> ClassificationOutputSchema:
        """
        Classifies the text using LLM and returns the structured output schema.
        Includes a fallback mechanism in case of LLM failure.
        """
        try:
            # Try to get analysis from LLM
            llm_result = self.llm_client.analyze_document(clean_text)
            
            # Map LLM result to our Schema to ensure structure
            entities_dict = llm_result.get("entities", {})
            entities = EntitySchema(
                amount=entities_dict.get("amount"),
                currency=entities_dict.get("currency"),
                date=entities_dict.get("date"),
                merchant=entities_dict.get("merchant")
            )
            
            output = ClassificationOutputSchema(
                document_id=document_id,
                type=llm_result.get("type", "unknown"),
                category=llm_result.get("category", "unknown"),
                entities=entities,
                confidence=float(llm_result.get("confidence", 0.5))
            )
            return output
            
        except Exception as e:
            logger.error(f"Classification failed for document {document_id}: {str(e)}")
            # Fallback mechanism
            return self._fallback_classification(document_id, clean_text)

    def _fallback_classification(self, document_id: str, clean_text: str) -> ClassificationOutputSchema:
        """
        A safe fallback if the LLM fails, ensuring the system never crashes.
        """
        logger.warning(f"Using fallback classification for document {document_id}")
        return ClassificationOutputSchema(
            document_id=document_id,
            type="unknown",
            category="unknown",
            entities=EntitySchema(),
            confidence=0.1
        )
