from fastapi_mail import FastMail, ConnectionConfig, MessageSchema, MessageType
from pydantic import EmailStr
from dotenv import load_dotenv
import os

load_dotenv()

conf = ConnectionConfig(
    MAIL_USERNAME=os.getenv("MAIL_USERNAME"),
    MAIL_PASSWORD=os.getenv("MAIL_PASSWORD"),
    MAIL_FROM=os.getenv("MAIL_FROM"),
    MAIL_PORT=int(os.getenv("MAIL_PORT")),
    MAIL_SERVER=os.getenv("MAIL_SERVER"),
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True
)


async def send_reset_email(email: EmailStr, reset_link: str):

    message = MessageSchema(
        subject="Password Reset Request",
        recipients=[email],
        body=f"""
        Hello,

        We received a request to reset your password.

        Click the link below to reset your password:

        {reset_link}

        This link is valid for 15 minutes.

        If you did not request this, please ignore this email.

        Regards,
        Employee Management System
        """,
        subtype=MessageType.plain
    )

    fm = FastMail(conf)
    await fm.send_message(message)