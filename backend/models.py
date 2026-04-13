from sqlalchemy import Column, Integer, String, Float, ForeignKey
from database import Base


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True)
    password = Column(String)


class Account(Base):
    __tablename__ = "accounts"

    account_id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customers.customer_id"))
    balance = Column(Float, default=1000)


class Transaction(Base):
    __tablename__ = "transactions"

    transaction_id = Column(Integer, primary_key=True)
    from_account = Column(Integer)
    to_account = Column(Integer)
    amount = Column(Float)


class ServiceRequest(Base):
    __tablename__ = "service_requests"

    request_id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customers.customer_id"))
    type = Column(String)
    description = Column(String)
    status = Column(String, default="pending")


class BankStaff(Base):
    __tablename__ = "bank_staff"

    staff_id = Column(Integer, primary_key=True)
    name = Column(String)
    role = Column(String)
    email = Column(String, unique=True)
    password = Column(String)