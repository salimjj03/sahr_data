#!/usr/bin/env python3
"""
User module
"""

from modules.base import Base, DB_base
from sqlalchemy import Column, String, Float


class Analysis(Base, DB_base):
    """
    user class which inherite from Base and db_base
    """
    __tablename__ = "analysis"

    platform = Column(String(255), unique=True, nullable=False)
    mtn = Column(Float, default=0)
    airtel = Column(Float, default=0)
    glo = Column(Float, default=0)
    mobile = Column(Float, default=0)
    