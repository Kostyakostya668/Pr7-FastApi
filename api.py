from fastapi import FastAPI, HTTPException
from sqlalchemy import select
from config import SessionLocal
from models import User as DBUser, Role as DBRole
from response_models import User, UserCreate

app = FastAPI(
    title="FastAPI ORM Example",
    description="API для работы с пользователями и ролями пр по FastApi, Выполнилн Хомяков ПР-23.102",
    version="1.0.0"
)


@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    with SessionLocal() as db:
        stmt = select(DBUser).where(DBUser.id == user_id)
        user = db.execute(stmt).scalar_one_or_none()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user


@app.post("/users/", response_model=User)
def create_user(user_data: UserCreate):
    with SessionLocal() as db:
        stmt = select(DBRole).where(DBRole.name == user_data.role_name)
        role = db.execute(stmt).scalar_one_or_none()
        if not role:
            raise HTTPException(status_code=400, detail=f"Role '{user_data.role_name}' not found")

        db_user = DBUser(username=user_data.username, role_id=role.id)
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user


@app.put("/users/{user_id}", response_model=User)
def update_user(user_id: int, user_update: UserCreate):
    with SessionLocal() as db:
        stmt = select(DBUser).where(DBUser.id == user_id)
        db_user = db.execute(stmt).scalar_one_or_none()
        if not db_user:
            raise HTTPException(status_code=404, detail="User not found")

        stmt_role = select(DBRole).where(DBRole.name == user_update.role_name)
        role = db.execute(stmt_role).scalar_one_or_none()
        if not role:
            raise HTTPException(status_code=400, detail=f"Role '{user_update.role_name}' not found")

        db_user.username = user_update.username
        db_user.role_id = role.id
        db.commit()
        db.refresh(db_user)
        return db_user


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    with SessionLocal() as db:
        stmt = select(DBUser).where(DBUser.id == user_id)
        db_user = db.execute(stmt).scalar_one_or_none()
        if not db_user:
            raise HTTPException(status_code=404, detail="User not found")

        db.delete(db_user)
        db.commit()
        return {"message": f"User {user_id} deleted"}