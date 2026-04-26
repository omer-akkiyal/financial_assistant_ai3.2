from pydantic import BaseModel, Field
from typing import Optional, Any

class EntitySchema(BaseModel):
    amount: Optional[float] = Field(default=None, description="The total amount extracted from the document.")
    currency: Optional[str] = Field(default=None, description="The currency of the amount (e.g., TRY, USD, EUR).")
    date: Optional[str] = Field(default=None, description="The date of the document in YYYY-MM-DD format.")
    merchant: Optional[str] = Field(default=None, description="The name of the merchant, store, or counterparty.")

class ClassificationOutputSchema(BaseModel):
    document_id: str = Field(description="The unique identifier of the document.")
    type: str = Field(description="The type of the document (e.g., bank_receipt, invoice, expense_receipt, unknown).")
    category: str = Field(description="The financial category (e.g., income, expense, transfer, payment, unknown).")
    entities: EntitySchema = Field(description="Extracted entities from the document.")
    confidence: float = Field(description="Confidence score of the classification, between 0.0 and 1.0.")

class ClassificationInputSchema(BaseModel):
    document_id: str = Field(description="The unique identifier of the document.")
    clean_text: str = Field(description="The extracted text from the document.")
