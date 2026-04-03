import os
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = int(os.getenv("SMTP_PORT"))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")
EMAIL_FROM = os.getenv("EMAIL_FROM")
OTP_EXPIRE_MINUTES = os.getenv("OTP_EXPIRE_MINUTES", 5)


def send_otp_email(email: str, otp: str):
    html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>System Verification</title>
</head>

<body style="
  margin:0;
  padding:0;
  background:#050505;
  font-family:Consolas,Menlo,Monaco,monospace;
  color:#e5e7eb;
">

<table width="100%" height="100%" cellpadding="0" cellspacing="0">
<tr>
<td align="center" valign="middle">

<table width="680" cellpadding="0" cellspacing="0"
style="
  background:#000000;
  border:1px solid #111827;
  box-shadow:0 0 120px rgba(34,211,238,0.15);
">

<tr>
<td style="padding:28px">

<!-- Fake terminal header -->
<div style="
  display:flex;
  align-items:center;
  margin-bottom:22px;
">
  <span style="height:10px;width:10px;border-radius:50%;background:#ef4444;margin-right:8px"></span>
  <span style="height:10px;width:10px;border-radius:50%;background:#f59e0b;margin-right:8px"></span>
  <span style="height:10px;width:10px;border-radius:50%;background:#22c55e"></span>
</div>

<!-- Terminal text -->
<p style="margin:0 0 14px 0;color:#22d3ee">
$ system.verify --user={email}
</p>

<p style="margin:0 0 14px 0;color:#9ca3af">
Initializing secure identity check...
</p>

<p style="margin:0 0 22px 0;color:#9ca3af">
Verification code generated:
</p>

<!-- OTP -->
<div style="
  font-size:42px;
  font-weight:700;
  letter-spacing:10px;
  color:#ffffff;
  margin-bottom:26px;
">
{otp}
</div>

<p style="margin:0 0 10px 0;color:#22c55e">
✔ Code valid for {OTP_EXPIRE_MINUTES} minutes
</p>

<p style="margin:0;color:#6b7280">
If this action was not initiated by you, abort immediately.
</p>

<p style="margin-top:26px;color:#22d3ee">
$ awaiting input...
</p>

</td>
</tr>

</table>

</td>
</tr>
</table>

</body>
</html>
"""


    msg = MIMEText(html, "html")
    msg["Subject"] = "Verify your account - OTP"
    msg["From"] = EMAIL_FROM
    msg["To"] = email

    server = smtplib.SMTP(SMTP_HOST, SMTP_PORT)
    server.starttls()
    server.login(SMTP_USER, SMTP_PASS)
    server.sendmail(EMAIL_FROM, email, msg.as_string())
    server.quit()
