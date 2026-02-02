from fastapi import APIRouter
from sqlalchemy import func, case
from app.database import SessionLocal
from app.models import AuditLog

router = APIRouter(prefix="/stats", tags=["Statistics"])

@router.get("/summary")
def summary():
    db = SessionLocal()

    total = db.query(func.count(AuditLog.log_id)).scalar()

    critical = db.query(
        func.sum(
            case((AuditLog.severity == "CRITICAL", 1), else_=0)
        )
    ).scalar()

    high_risk = db.query(
        func.sum(
            case((AuditLog.severity.in_(["HIGH", "CRITICAL"]), 1), else_=0)
        )
    ).scalar()

    db.close()

    return {
        "total_events": int(total or 0),
        "critical_events": int(critical or 0),
        "high_risk_events": int(high_risk or 0)
    }