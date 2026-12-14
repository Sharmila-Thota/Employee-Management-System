
from sqlalchemy.orm import Session

from models.user import User
from schemas.user_schema import UserRegister
from utils.security import hash_password, verify_password


# User Registration
def register_user(db: Session, user_data: UserRegister):

    existing_user = db.query(User).filter(
        (User.username == user_data.username) |
        (User.email == user_data.email)
    ).first()

    if existing_user:
        return None

    hashed_password = hash_password(user_data.password)

    new_user = User(
        username=user_data.username,
        email=user_data.email,
        password=hashed_password,
        role="admin"
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# User Login
def authenticate_user(db: Session, username: str, password: str):

    user = db.query(User).filter(
        User.username == username
    ).first()

    if not user:
        return None

    if not verify_password(password, user.password):
        return None

    return user


# Reset Password
def reset_user_password(db: Session, email: str, new_password: str):

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:
        return False

    user.password = hash_password(new_password)

    db.commit()
    db.refresh(user)

    return True
