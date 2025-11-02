from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import schemas, models, auth
from ..auth import get_db

router = APIRouter(prefix="/api/sweets", tags=["sweets"])

@router.get("", response_model=List[schemas.SweetOut])
def list_sweets(db: Session = Depends(get_db)):
    return db.query(models.Sweet).all()

@router.get("/search", response_model=List[schemas.SweetOut])
def search_sweets(name: str = None, category: str = None, min_price: float = None, max_price: float = None, db: Session = Depends(get_db)):
    q = db.query(models.Sweet)
    if name:
        q = q.filter(models.Sweet.name.ilike(f"%{name}%"))
    if category:
        q = q.filter(models.Sweet.category.ilike(f"%{category}%"))
    if min_price is not None:
        q = q.filter(models.Sweet.price >= min_price)
    if max_price is not None:
        q = q.filter(models.Sweet.price <= max_price)
    return q.all()

@router.post("", response_model=schemas.SweetOut)
def create_sweet(sweet: schemas.SweetCreate, user: models.User = Depends(auth.require_admin), db: Session = Depends(get_db)):
    if db.query(models.Sweet).filter(models.Sweet.name == sweet.name).first():
        raise HTTPException(status_code=400, detail="Sweet with this name already exists")
    s = models.Sweet(**sweet.dict())
    db.add(s)
    db.commit()
    db.refresh(s)
    return s

@router.put("/{sweet_id}", response_model=schemas.SweetOut)
def update_sweet(sweet_id: int, sweet: schemas.SweetCreate, user: models.User = Depends(auth.require_admin), db: Session = Depends(get_db)):
    s = db.query(models.Sweet).filter(models.Sweet.id == sweet_id).first()
    if not s:
        raise HTTPException(status_code=404, detail="Sweet not found")
    for k, v in sweet.dict().items():
        setattr(s, k, v)
    db.commit()
    db.refresh(s)
    return s

@router.delete("/{sweet_id}")
def delete_sweet(sweet_id: int, user: models.User = Depends(auth.require_admin), db: Session = Depends(get_db)):
    s = db.query(models.Sweet).filter(models.Sweet.id == sweet_id).first()
    if not s:
        raise HTTPException(status_code=404, detail="Sweet not found")
    db.delete(s)
    db.commit()
    return {"detail": "Deleted"}

@router.post("/{sweet_id}/purchase")
def purchase_sweet(sweet_id: int, req: schemas.PurchaseRequest, user: models.User = Depends(auth.get_current_user), db: Session = Depends(get_db)):
    s = db.query(models.Sweet).filter(models.Sweet.id == sweet_id).with_for_update().first()
    if not s:
        raise HTTPException(status_code=404, detail="Sweet not found")
    if req.amount <= 0:
        raise HTTPException(status_code=400, detail="Invalid purchase amount")
    if s.quantity < req.amount:
        raise HTTPException(status_code=400, detail="Not enough quantity")
    s.quantity -= req.amount
    db.commit()
    db.refresh(s)
    return s

@router.post("/{sweet_id}/restock")
def restock_sweet(sweet_id: int, req: schemas.PurchaseRequest, user: models.User = Depends(auth.require_admin), db: Session = Depends(get_db)):
    s = db.query(models.Sweet).filter(models.Sweet.id == sweet_id).first()
    if not s:
        raise HTTPException(status_code=404, detail="Sweet not found")
    if req.amount <= 0:
        raise HTTPException(status_code=400, detail="Invalid restock amount")
    s.quantity += req.amount
    db.commit()
    db.refresh(s)
    return s
