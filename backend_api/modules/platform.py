#!/usr/bin/env python3
"""

"""
import uuid

from modules.base import Base, DB_base
from sqlalchemy import Column, String, Text, Integer
import json


class Platform(Base, DB_base):
    """

    """

    __tablename__ = "platforms"
    name = Column(String(200), unique=True, nullable=False)
    platform_id = Column(String(200), default=uuid.uuid4(), unique=True, nullable=False)
    api_token = Column(Text, nullable=False)
    api_type = Column(Integer, nullable=False)
    api_url = Column(Text, nullable=False)
