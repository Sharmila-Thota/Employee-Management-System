
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr, Field

from database import get_db

from schemas.user_schema import (
    UserRegister,
    UserLogin,
    UserResponse
)

from schemas.token_schema import Token

from services.auth_service import (
    register_user,
    authenticate_user
)

from services.password_reset_service import (
    request_password_reset,
    confirm_password_reset
)

from utils.security import (
    create_access_token,
    get_current_user
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# Forgot Password Schema
class ForgotPasswordRequest(BaseModel):
    email: EmailStr


# Confirm Password Reset Schema
class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(min_length=8)


# User Registration
@router.post("/register", response_model=UserResponse)
def register(
    user_data: UserRegister,
    db: Session = Depends(get_db)
):

    user = register_user(db, user_data)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username or email already exists"
        )

    return user


# User Login
@router.post("/login", response_model=Token)
def login(
    user_data: UserLogin,
    db: Session = Depends(get_db)
):

    user = authenticate_user(
        db,
        user_data.username,
        user_data.password
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    access_token = create_access_token(
        data={"sub": user.username}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# Forgot Password - Send Email Link
@router.post("/forgot-password")
async def forgot_password(
    reset_data: ForgotPasswordRequest,
    db: Session = Depends(get_db)
):

    await request_password_reset(
        db,
        reset_data.email
    )

    return {
        "message": "If the email is registered, a password reset link will be sent."
    }


# Reset Password - Verify Token and Update Password
@router.post("/reset-password")
def reset_password(
    reset_data: ResetPasswordRequest,
    db: Session = Depends(get_db)
):

    success = confirm_password_reset(
        db,
        reset_data.token,
        reset_data.new_password
    )

    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or expired reset link."
        )

    return {
        "message": "Password reset successful!"
    }


# Get Current Logged-in User
@router.get("/me", response_model=UserResponse)
def get_me(
    current_user=Depends(get_current_user)
):

    return current_user



# from fastapi import APIRouter, Depends, HTTPException, status
# from sqlalchemy.orm import Session
# from pydantic import BaseModel, EmailStr

# from database import get_db

# from schemas.user_schema import (
#     UserRegister,
#     UserLogin,
#     UserResponse
# )

# from schemas.token_schema import Token

# from services.auth_service import (
#     register_user,
#     authenticate_user,
#     reset_user_password
# )

# from utils.security import (
#     create_access_token,
#     get_current_user
# )


# router = APIRouter(
#     prefix="/auth",
#     tags=["Authentication"]
# )


# # Reset Password Request Schema
# class ResetPasswordRequest(BaseModel):
#     email: EmailStr
#     new_password: str


# # User Registration
# @router.post("/register", response_model=UserResponse)
# def register(
#     user_data: UserRegister,
#     db: Session = Depends(get_db)
# ):

#     user = register_user(db, user_data)

#     if not user:
#         raise HTTPException(
#             status_code=status.HTTP_400_BAD_REQUEST,
#             detail="Username or email already exists"
#         )

#     return user


# # User Login
# @router.post("/login", response_model=Token)
# def login(
#     user_data: UserLogin,
#     db: Session = Depends(get_db)
# ):

#     user = authenticate_user(
#         db,
#         user_data.username,
#         user_data.password
#     )

#     if not user:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Invalid username or password"
#         )

#     access_token = create_access_token(
#         data={"sub": user.username}
#     )

#     return {
#         "access_token": access_token,
#         "token_type": "bearer"
#     }


# # Reset Password
# @router.post("/reset-password")
# def reset_password(
#     reset_data: ResetPasswordRequest,
#     db: Session = Depends(get_db)
# ):

#     success = reset_user_password(
#         db,
#         reset_data.email,
#         reset_data.new_password
#     )

#     if not success:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Email is not registered."
#         )

#     return {
#         "message": "Password reset successful!"
#     }


# # Get Current Logged-in User
# @router.get("/me", response_model=UserResponse)
# def get_me(
#     current_user=Depends(get_current_user)
# ):

#     return current_user
