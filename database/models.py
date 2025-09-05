# coding: utf-8
from sqlalchemy import DECIMAL, DateTime  # API Logic Server GenAI assist
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

########################################################################################################################
# Classes describing database for SqlAlchemy ORM, initially created by schema introspection.
#
# Alter this file per your database maintenance policy
#    See https://apilogicserver.github.io/Docs/Project-Rebuild/#rebuilding
#
# Created:  September 05, 2025 00:32:16
# Database: sqlite:////tmp/tmp.DTzW2WMPdq-01K4BMJ0ECGS8G4MDEYB72NN3Q/ActivityManagementSystem/database/db.sqlite
# Dialect:  sqlite
#
# mypy: ignore-errors
########################################################################################################################
 
from database.system.SAFRSBaseX import SAFRSBaseX, TestBase
from flask_login import UserMixin
import safrs, flask_sqlalchemy, os
from safrs import jsonapi_attr
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped
from sqlalchemy.sql.sqltypes import NullType
from typing import List

db = SQLAlchemy() 
Base = declarative_base()  # type: flask_sqlalchemy.model.DefaultMeta
metadata = Base.metadata

#NullType = db.String  # datatype fixup
#TIMESTAMP= db.TIMESTAMP

from sqlalchemy.dialects.sqlite import *

if os.getenv('APILOGICPROJECT_NO_FLASK') is None or os.getenv('APILOGICPROJECT_NO_FLASK') == 'None':
    Base = SAFRSBaseX   # enables rules to be used outside of Flask, e.g., test data loading
else:
    Base = TestBase     # ensure proper types, so rules work for data loading
    print('*** Models.py Using TestBase ***')



class ActivityType(Base):  # type: ignore
    """
    description: Describes different types of activities.
    """
    __tablename__ = 'activity_type'
    _s_collection_name = 'ActivityType'  # type: ignore

    id = Column(Integer, primary_key=True)
    name = Column(String)

    # parent relationships (access parent)

    # child relationships (access children)
    ActivityLogList : Mapped[List["ActivityLog"]] = relationship(back_populates="activity_type")



class ActivityLog(Base):  # type: ignore
    """
    description: Logs the activities performed.
    """
    __tablename__ = 'activity_log'
    _s_collection_name = 'ActivityLog'  # type: ignore

    id = Column(Integer, primary_key=True)
    activity_type_id = Column(ForeignKey('activity_type.id', ondelete='CASCADE'))
    timestamp = Column(DateTime)
    details = Column(String)

    # parent relationships (access parent)
    activity_type : Mapped["ActivityType"] = relationship(back_populates=("ActivityLogList"))

    # child relationships (access children)
