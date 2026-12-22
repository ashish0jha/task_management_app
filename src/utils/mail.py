from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import EmailStr, BaseModel
from typing import List
from src.utils.settings import settings

class EmailSchema(BaseModel):
    email:EmailStr

conf = ConnectionConfig(
    MAIL_USERNAME = settings.GMAIL,
    MAIL_PASSWORD = settings.MAIL_APP_PASSWORD,
    MAIL_FROM = settings.GMAIL,
    MAIL_PORT = 587,
    MAIL_SERVER = "smtp.gmail.com",
    MAIL_FROM_NAME="AKO's Task Management App",
    MAIL_STARTTLS = True,
    MAIL_SSL_TLS = False,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True
)

async def send_email(emails: List[EmailSchema]) :
    html = """<p>Hi, Thank you for registering on AKO's Task Management App. Our team will connect you soon.</p> """

    message = MessageSchema(
        subject="Registration Confirmation",
        recipients=emails,
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    return "Email sent SuccessFully"