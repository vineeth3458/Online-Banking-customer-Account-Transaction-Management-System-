from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, SessionLocal
from auth import verify_password

app = FastAPI()

models.Base.metadata.create_all(bind=engine)


# ---------- DB ----------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------- HOME ----------
@app.get("/")
def home():
    return {"message": "Bank API running"}


# ---------- REGISTER USER ----------
@app.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    new_user = crud.create_user(db, user)

    if not new_user:
        return {"error": "User already exists"}

    # ✅ auto create account
    crud.create_account(db, new_user.customer_id)

    return {"message": "User registered successfully"}


# ---------- REGISTER ADMIN ----------
@app.post("/register-admin")
def register_admin(data: schemas.StaffCreate, db: Session = Depends(get_db)):
    result = crud.create_staff(db, data)

    if "Error" in str(result):
        return {"error": result}

    return {"message": result}


# ---------- ✅ CREATE STAFF (ADMIN PANEL FIX) ----------
@app.post("/create-staff")
def create_staff(data: schemas.StaffCreate, db: Session = Depends(get_db)):
    result = crud.create_staff(db, data)

    if "Error" in str(result):
        return {"error": result}

    return {"message": result}


# ---------- LOGIN ----------
@app.post("/login")
def login(data: schemas.Login, db: Session = Depends(get_db)):
    user = crud.get_user(db, data.email)
    staff = crud.get_staff(db, data.email)

    # ✅ USER LOGIN
    if user and verify_password(data.password[:72], user.password):
        return {
            "role": "user",
            "user_id": user.customer_id
        }

    # ✅ ADMIN LOGIN
    if staff and verify_password(data.password[:72], staff.password):
        return {
            "role": "admin",
            "staff_id": staff.staff_id
        }

    return {"error": "Invalid credentials"}


# ---------- BALANCE ----------
@app.get("/balance/{customer_id}")
def get_balance(customer_id: int, db: Session = Depends(get_db)):
    acc = crud.get_account_by_customer(db, customer_id)

    return {
        "balance": float(acc.balance),
        "account_id": int(acc.account_id)
    }


# ---------- TRANSFER ----------
@app.post("/transfer")
def transfer(data: schemas.Transfer, db: Session = Depends(get_db)):
    result = crud.transfer_money(db, data)

    if "not found" in str(result).lower():
        return {"error": result}

    if "insufficient" in str(result).lower():
        return {"error": result}

    return {"message": result}


# ---------- TRANSACTIONS ----------
@app.get("/transactions/{account_id}")
def transactions(account_id: int, db: Session = Depends(get_db)):
    txs = crud.get_transactions(db, account_id)

    # ✅ clean response (no decimals issue)
    return [
        {
            "id": tx.id,
            "from": int(tx.from_account),
            "to": int(tx.to_account),
            "amount": float(tx.amount)
        }
        for tx in txs
    ]


# ---------- REQUEST ----------
@app.post("/request")
def request_service(data: schemas.ServiceRequestCreate, db: Session = Depends(get_db)):
    crud.create_request(db, data)
    return {"message": "Request created successfully"}

