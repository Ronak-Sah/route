from database import Base
from sqlalchemy import(
    String,
    Integer,
    Boolean,
    DateTime,
    ForeignKey,
    Table,
    Column,
    event,
    JSON
)
from sqlalchemy.ext.mutable import MutableList
from typing_extensions import List
from sqlalchemy.orm import Mapped,relationship,mapped_column
import uuid
from datetime import datetime,timezone

import qrcode
import os
from pathlib import Path

QR_DIR = Path(os.path.join(os.getcwd(),"media/qr"))
QR_DIR.mkdir(parents=True, exist_ok=True)



def generate_qr(consignment_id: str):
    qr = qrcode.make(consignment_id)

    file_path = QR_DIR / f"{consignment_id}{str(datetime.utcnow())}.png"
    qr.save(file_path)

    return str(file_path)

user_consignment = Table(
    "user_consignments",
    Base.metadata,
    Column("user_id", ForeignKey("Users.user_id"), primary_key=True),
    Column("consignment_id", ForeignKey("Consignments.consignment_id"), primary_key=True)
)

class User(Base):
    __tablename__ = "Users"

    user_id:Mapped[str]  = mapped_column(String,unique=True,nullable=False,primary_key=True,default=lambda: str(uuid.uuid4()))
    username:Mapped[str] = mapped_column(String(50),unique=True,nullable=False)
    password:Mapped[str] = mapped_column(String,nullable=False)
    created_at:Mapped[datetime] = mapped_column(DateTime(timezone=True),nullable=False,default=lambda: datetime.now(timezone.utc))
    email:Mapped[str] = mapped_column(String(100),nullable=True,unique=True)
    profile:Mapped["Profile"] = relationship(back_populates="user")
    consignments:Mapped[List["Consignment"]] = relationship(
        secondary=user_consignment,
        back_populates="users"
    )
    logs:Mapped[List["Log"]] = relationship(back_populates="user")

class Profile(Base):
    __tablename__ = "Profiles"

    id:Mapped[int] = mapped_column(Integer,index=True,unique=True,nullable=False,primary_key=True)
    firstname:Mapped[str] = mapped_column(String,nullable=True,unique=False)
    lastname:Mapped[str] = mapped_column(String,nullable=True,unique=False)
    address:Mapped[str] = mapped_column(String,nullable=True)
    role:Mapped[str] = mapped_column(String,nullable=False,unique=False)
    user:Mapped["User"] = relationship(back_populates='profile')
    user_id:Mapped[str] = mapped_column(ForeignKey("Users.user_id"),nullable=False,unique=True)

class Consignment(Base):
    __tablename__ = "Consignments"

    consignment_id:Mapped[str] = mapped_column(String,unique=True,index=True,nullable=False,primary_key=True,default=lambda: str(uuid.uuid4()))
    qr_code:Mapped[str] = mapped_column(String,nullable=False,unique=True)
    image:Mapped[str] = mapped_column(String,nullable=False,unique=True)
    consignment_name:Mapped[str] = mapped_column(String(200),nullable=True,unique=False)
    tracker:Mapped[List[str]] = mapped_column(MutableList.as_mutable(JSON),nullable=True,unique=False,default=list)
    dispatched_from:Mapped[str] = mapped_column(String,nullable=True,unique=False)
    destination:Mapped[str] = mapped_column(String,nullable=True,unique=False)
    tracking_ip:Mapped[str] = mapped_column(String,nullable=True,unique=False)
    users:Mapped[List["User"]] = relationship(
        secondary=user_consignment,
        back_populates="consignments",
    )

class Log(Base):
    __tablename__ = "Logs"

    id:Mapped[int] = mapped_column(Integer,unique=True,primary_key=True,index=True,nullable=False)
    status:Mapped[str] = mapped_column(String,unique=False,nullable=False,default="Logged in")
    user_agent:Mapped[str] = mapped_column(String,unique=False,nullable=False)
    created_at:Mapped[datetime] = mapped_column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc))
    user:Mapped["User"] = relationship(back_populates="logs")
    user_id:Mapped[str] = mapped_column(ForeignKey("Users.user_id"),nullable=False)
