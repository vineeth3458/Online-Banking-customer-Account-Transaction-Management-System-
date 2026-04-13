from sqlalchemy.orm import Session
import models
from auth import hash_password


# ---------------- USER ----------------
def create_user(db, user):
    try:
        email = user.email.strip().lower()   # 🔥 FIX

        existing = db.query(models.Customer).filter(models.Customer.email == email).first()
        if existing:
            return None

        db_user = models.Customer(
            name=user.name,
            email=email,
            password=hash_password(user.password)
        )

        db.add(db_user)
        db.commit()
        db.refresh(db_user)

        return db_user

    except Exception as e:
        db.rollback()
        print("ERROR create_user:", e)
        return None


def get_user(db, email):
    email = email.strip().lower()
    return db.query(models.Customer).filter(models.Customer.email == email).first()


# ---------------- STAFF ----------------
def create_staff(db, data):
    try:
        email = data.email.strip().lower()   # 🔥 FIX

        existing = db.query(models.BankStaff).filter(models.BankStaff.email == email).first()
        if existing:
            return "Email already exists"

        staff = models.BankStaff(
            name=data.name,
            role=data.role,
            email=email,
            password=hash_password(data.password)
        )

        db.add(staff)
        db.commit()

        return "Staff created successfully"

    except Exception as e:
        db.rollback()
        print("ERROR create_staff:", e)
        return "Error creating staff"


def get_staff(db, email):
    email = email.strip().lower()
    return db.query(models.BankStaff).filter(models.BankStaff.email == email).first()


# ---------------- ACCOUNT ----------------
def create_account(db, customer_id):
    acc = models.Account(customer_id=customer_id, balance=1000)
    db.add(acc)
    db.commit()
    db.refresh(acc)
    return acc


def get_account_by_customer(db, customer_id):
    acc = db.query(models.Account).filter(models.Account.customer_id == customer_id).first()

    if not acc:
        acc = create_account(db, customer_id)

    return acc


# ---------------- TRANSACTION ----------------
def get_transactions(db, account_id):
    return db.query(models.Transaction).filter(
        (models.Transaction.from_account == account_id) |
        (models.Transaction.to_account == account_id)
    ).all()


def transfer_money(db, data):
    sender = db.query(models.Account).filter_by(account_id=data.from_account).first()
    receiver = db.query(models.Account).filter_by(account_id=data.to_account).first()

    if not sender:
        return "Sender not found"

    if not receiver:
        return "Receiver not found"

    if sender.balance < data.amount:
        return "Insufficient Balance"

    sender.balance -= data.amount
    receiver.balance += data.amount

    tx = models.Transaction(
        from_account=data.from_account,
        to_account=data.to_account,
        amount=data.amount
    )

    db.add(tx)
    db.commit()

    return "Transfer Successful"


# ---------------- SERVICE REQUEST ----------------
def create_request(db, data):
    req = models.ServiceRequest(
        customer_id=data.customer_id,
        type=data.type,
        description=data.description
    )
    db.add(req)
    db.commit()