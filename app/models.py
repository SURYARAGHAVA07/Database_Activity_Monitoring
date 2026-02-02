from sqlalchemy import Column, Integer, String, Enum, JSON, TIMESTAMP
from app.database import Base

class AuditLog(Base):
    __tablename__ = "audit_log"

    log_id = Column(Integer, primary_key=True, index=True)
    event_time = Column(TIMESTAMP)

    db_user = Column(String(100))
    action_type = Column(Enum("INSERT", "UPDATE", "DELETE"))
    query_type = Column(String(20))

    table_name = Column(String(50))
    record_id = Column(String(50))

    old_data = Column(JSON)
    new_data = Column(JSON)

    affected_columns = Column(JSON)
    source = Column(String(50))
    ip_address = Column(String(45))

    status = Column(String(20))
    severity = Column(Enum("LOW", "MEDIUM", "HIGH", "CRITICAL"))