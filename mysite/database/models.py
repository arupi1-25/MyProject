from .db import Base
from sqlalchemy import Integer, String, Enum, Float, Text, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from enum import Enum as PyEnum
from typing import Optional, List
from datetime import datetime
import bcrypt



class StatusChoices(str, PyEnum):
    RichMan = "RichMan"
    applicant = "applicant"
    moderator = "moderator"


class CampaignStatus(str, PyEnum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"
    completed = "completed"


class UserProfile(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))
    email: Mapped[str] = mapped_column(String, unique=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String, nullable=False)
    status: Mapped[StatusChoices] = mapped_column(Enum(StatusChoices), default=StatusChoices.RichMan)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    campaigns: Mapped[List['Campaign']] = relationship(back_populates='owner',
                                                       cascade='all, delete-orphan')
    donations: Mapped[List['RichMan']] = relationship(back_populates='donor',
                                                       cascade='all, delete-orphan')
    user_token: Mapped[List['RefreshToken']] = relationship(back_populates='token_user',
                                                            cascade='all, delete-orphan')

    def set_password(self, password: str):
        self.password = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    def __repr__(self):
        return f'{self.first_name} {self.last_name}'


class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    token_user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_token')
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Campaign(Base):
    __tablename__ = 'campaign'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(Text)
    photo: Mapped[Optional[str]] = mapped_column(String)
    target_amount: Mapped[float] = mapped_column(Float)
    collected_amount: Mapped[float] = mapped_column(Float, default=0.0)
    status: Mapped[CampaignStatus] = mapped_column(Enum(CampaignStatus), default=CampaignStatus.pending)
    rejection_reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    owner: Mapped[UserProfile] = relationship(UserProfile, back_populates='campaigns')
    donations: Mapped[List['RichMan']] = relationship(back_populates='campaign',
                                                       cascade='all, delete-orphan')

    def __repr__(self):
        return f'{self.title} — {self.collected_amount}/{self.target_amount}'


class RichMan(Base):
    __tablename__ = 'donation'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    amount: Mapped[float] = mapped_column(Float)
    message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    donor_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    campaign_id: Mapped[int] = mapped_column(ForeignKey('campaign.id'))
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    donor: Mapped[UserProfile] = relationship(UserProfile, back_populates='donations')
    campaign: Mapped[Campaign] = relationship(Campaign, back_populates='donations')

    def __repr__(self):
        return f'{self.donor} — {self.amount} сом'