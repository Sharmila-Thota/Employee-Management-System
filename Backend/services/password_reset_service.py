
from sqlalchemy.orm import Session
from datetime import datetime, timedelta, timezone
import secrets
import hashlib

from models.user import User
from models.password_reset import PasswordResetToken
from utils.security import hash_password
from utils.email import send_reset_email


# Request Password Reset
async def request_password_reset(db: Session, email: str):

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:
        return False

    # Generate secure random token
    reset_token = secrets.token_urlsafe(32)

    # Store only hashed token in database
    hashed_token = hashlib.sha256(
        reset_token.encode()
    ).hexdigest()

    # Expire after 15 minutes
    now = datetime.now(timezone.utc)
    expires_at = now + timedelta(minutes=15)

    # Invalidate previous unused reset tokens
    old_tokens = db.query(PasswordResetToken).filter(
        PasswordResetToken.user_id == user.id,
        PasswordResetToken.is_used == False
    ).all()

    for old_token in old_tokens:
        old_token.is_used = True

    new_token = PasswordResetToken(
        user_id=user.id,
        token=hashed_token,
        expires_at=expires_at
    )

    db.add(new_token)
    db.commit()

    # Create reset link
    # reset_link = (
    #     f"http://127.0.0.1:5500/reset_password.html"
    #     f"?token={reset_token}"
    # )

    reset_link = (
    f"http://127.0.0.1:5500/Frontend/reset_password.html"
    f"?token={reset_token}"
    )

    # Send email
    try:
        await send_reset_email(user.email, reset_link)
    except Exception:
        db.delete(new_token)
        db.commit()
        raise

    return True


# Confirm Password Reset
def confirm_password_reset(
    db: Session,
    token: str,
    new_password: str
):

    hashed_token = hashlib.sha256(
        token.encode()
    ).hexdigest()

    reset_record = db.query(PasswordResetToken).filter(
        PasswordResetToken.token == hashed_token,
        PasswordResetToken.is_used == False
    ).first()

    if not reset_record:
        return False

    # Check token expiry
    expiry = reset_record.expires_at

    if expiry.tzinfo is None:
        expiry = expiry.replace(tzinfo=timezone.utc)

    if datetime.now(timezone.utc) > expiry:
        return False

    user = db.query(User).filter(
        User.id == reset_record.user_id
    ).first()

    if not user:
        return False

    # Update password
    user.password = hash_password(new_password)

    # Mark token as used
    reset_record.is_used = True

    db.commit()
    db.refresh(user)

    return True
