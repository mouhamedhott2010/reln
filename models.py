from __future__ import annotations
from datetime import datetime, timedelta
from enum import Enum
from typing import Optional, List
from pydantic import BaseModel, Field, field_validator

# ─── Enums ─────────────────────────────────────────────────
class InvoiceStatus(str, Enum):
    PENDING = "pending"
    OVERDUE = "overdue"
    PAID = "paid"
    DISPUTE = "dispute"
    WRITTEN_OFF = "written_off"

class TemplateTone(str, Enum):
    FRIENDLY = "friendly"
    FIRM = "firm"
    FINAL = "final"

class ClientTier(str, Enum):
    NEW = "new"
    CASUAL = "casual"
    REGULAR = "regular"
    VIP = "vip"

# ─── Data Models ───────────────────────────────────────────
class Client(BaseModel):
    id: int
    name: str
    email: str
    tier: ClientTier = ClientTier.REGular
    avg_payment_days: float = 0.0
    total_paid: float = 0.0
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Invoice(BaseModel):
    id: int
    client_id: int
    client: Optional[Client] = None
    amount: float
    currency: str = "EUR"
    description: str = ""
    status: InvoiceStatus = InvoiceStatus.PENDING
    issued_at: datetime
    due_date: datetime
    paid_at: Optional[datetime] = None
    days_overdue: int = 0
    recovery_sequence: TemplateTone = TemplateTone.FRIENDLY
    emails_sent: int = 0
    amount_recovered: float = 0.0
    
    @field_validator("days_overdue", mode="before")
    @classmethod
    def compute_days(cls, v, info):
        if isinstance(v, int) and v > 0:
            return v
        if "due_date" in info.data:
            dd = info.data["due_date"]
            if dd and dd < datetime.utcnow():
                return (datetime.utcnow() - dd).days
        return 0

class RecoveryAction(BaseModel):
    id: int
    invoice_id: int
    template: TemplateTone
    sent_at: datetime = Field(default_factory=datetime.utcnow)
    email_body: str = ""
    open_rate: Optional[float] = None

class CashflowMetrics(BaseModel):
    total_outstanding: float
    total_overdue: float
    total_recovered: float
    recovery_rate: float
    avg_days_to_pay: float
    active_sequences: int
    invoices_count: int

class DashboardPulse(BaseModel):
    pulse_score: int = Field(..., ge=0, le=100)
    cashflow: CashflowMetrics
    active_recovery: List[RecoveryAction]
    recent_invoices: List[Invoice]
   
    # Emotions-UX: Invisible unless needed
    suggested_action: Optional[str] = None
    stress_level: str = "low"