from app.db import SessionLocal
from app.models import Todo


def get_tasks():
    db = SessionLocal()
    return db.query(Todo).all()


def create_task(task: str):
    db = SessionLocal()
    new_task = Todo(task=task)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

import uuid
from datetime import datetime, timedelta
from app.models import Token
from app.db import SessionLocal


def create_token(user_id: int):
    db = SessionLocal()

    token_str = str(uuid.uuid4())

    new_token = Token(
        user_id=user_id,
        token=token_str,
        expires_at=datetime.utcnow() + timedelta(hours=1)
    )

    db.add(new_token)
    db.commit()
    db.refresh(new_token)

    return token_str

def verify_token(token: str):
    db = SessionLocal()

    token_obj = db.query(Token).filter(Token.token == token).first()

    if not token_obj:
        return False

    if token_obj.expires_at < datetime.utcnow():
        return False

    return True