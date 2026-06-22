from datetime import datetime
from sqlalchemy import DateTime, String, Text, func,ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from src.utils.database import Base

class TodoDB(Base):

    __tablename__ = "todos"

    id: Mapped[int] = mapped_column(primary_key=True,index=True)
    title: Mapped[str] = mapped_column(String(220))
    description: Mapped[str | None] = mapped_column(Text,default=None)
    completed: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(),server_default=func.now())
    user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id",ondelete="CASCADE"))