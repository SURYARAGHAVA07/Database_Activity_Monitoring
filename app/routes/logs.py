from typing import Optional
from fastapi import APIRouter
from app.database import SessionLocal
from app.models import AuditLog

router = APIRouter(prefix="/logs", tags=["Audit Logs"])


@router.get("")
def get_logs(limit: int = 25):
    db = SessionLocal()
    logs = (
        db.query(AuditLog)
        .order_by(AuditLog.event_time.desc())
        .limit(limit)
        .all()
    )
    db.close()
    return logs


@router.get("/filter")
def filter_logs(
    severity: Optional[str] = None,
    table: Optional[str] = None,
    db_user: Optional[str] = None
):
    db = SessionLocal()
    query = db.query(AuditLog)

    if severity:
        query = query.filter(AuditLog.severity == severity)

    if table:
        query = query.filter(AuditLog.table_name == table)

    if db_user:
        query = query.filter(AuditLog.db_user == db_user)

    logs = query.order_by(AuditLog.event_time.desc()).all()
    db.close()
    return logs if logs else []


@router.get("/high-risk")
def high_risk_logs():
    db = SessionLocal()
    logs = (
        db.query(AuditLog)
        .filter(AuditLog.severity.in_(["HIGH", "CRITICAL"]))
        .order_by(AuditLog.event_time.desc())
        .all()
    )
    db.close()
    return logs