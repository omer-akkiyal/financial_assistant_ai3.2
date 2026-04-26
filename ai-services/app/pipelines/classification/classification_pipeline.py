import logging
from typing import Dict, Any

from app.schemas.classification_schema import ClassificationInputSchema, ClassificationOutputSchema
from app.pipelines.classification.classifier import Classifier

logger = logging.getLogger(__name__)

class ClassificationPipeline:
    """
    Main orchestrator for the AI 3.2 Classification Module.
    Takes input, runs it through the LLM classifier, and ensures output structure.
    """
    def __init__(self):
        self.classifier = Classifier()

    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Runs the classification pipeline.
        
        Args:
            input_data: Dictionary containing 'document_id' and 'clean_text'
            
        Returns:
            Dictionary representing the ClassificationOutputSchema
        """
        # Validate Input
        try:
            validated_input = ClassificationInputSchema(**input_data)
        except Exception as e:
            logger.error(f"Invalid input data: {str(e)}")
            # If we don't even have a valid document_id, there is not much we can do
            # But let's try to return a graceful unknown with document_id if available
            doc_id = input_data.get("document_id", "missing_id")
            return self.classifier._fallback_classification(doc_id, "").model_dump()

        document_id = validated_input.document_id
        clean_text = validated_input.clean_text

        # Validate business rules
        if not clean_text or len(clean_text.strip()) < 5:
            logger.warning(f"Text too short for document {document_id}")
            return self.classifier._fallback_classification(document_id, clean_text).model_dump()

        # Run classification
        logger.info(f"Running classification for document {document_id}")
        output_schema = self.classifier.classify(document_id, clean_text)
        
        # Return as dict
        return output_schema.model_dump()

