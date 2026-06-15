"""
database/models_notifications.py
────────────────────────────────────────────────────────────────────────────
Adds the AppNotification ORM model.

STEP 1 — Add this import to database/models.py:
    from database.models_notifications import AppNotification  # noqa

STEP 2 — Run migration:
    python migrate_notifications.py
"""

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from sqlalchemy.sql import func
from database.db import Base


class AppNotification(Base):
    __tablename__ = "app_notifications"

    id           = Column(Integer, primary_key=True, index=True)
    title        = Column(String(255), nullable=False)
    body         = Column(Text,        default="")
    type         = Column(String(50),  default="general")   # email_reply | event | call | system
    reference_id = Column(String(100), default=None)        # links to reply id, event id, etc.
    is_read      = Column(Boolean,     default=False, nullable=False)
    created_at   = Column(DateTime(timezone=True), server_default=func.now())


# ─────────────────────────────────────────────────────────────────────────────
# migrate_notifications.py  — paste into a standalone file and run once
# ─────────────────────────────────────────────────────────────────────────────
"""
from database.db import engine, Base
from database.models_notifications import AppNotification  # registers model
Base.metadata.create_all(bind=engine)
print("✅ app_notifications table ready.")
"""
