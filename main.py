import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import config


def load_template(template_path: str) -> str:
    """Reads the HTML email template from a file."""
    with open(template_path, "r", encoding="utf-8") as f:
        return f.read()


def create_email_message(sender: str, subject: str, plain_text: str, html_body: str, recipients: list) -> MIMEMultipart:
    """Creates an email message object with plain text + HTML fallback."""
    msg = MIMEMultipart("alternative")
    msg["From"] = sender
    msg["To"] = ", ".join(recipients)
    msg["Subject"] = subject

    # Attaching plain text (fallback)
    msg.attach(MIMEText(plain_text, "plain"))

    # Attaching HTML body
    msg.attach(MIMEText(html_body, "html"))

    return msg


def send_email():
    """Connects to the SMTP server and sends the email."""
    try:
        print("Connecting to the email server...")

        # Connect to Gmail’s SMTP

        server = smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT)
        server.starttls()  # Secure connection
        server.login(config.SENDER_EMAIL, config.SENDER_PASSWORD)

        print("Login successful.")

        # Loads HTML template

        html_body = load_template("email_template.html")

        # Simple plain-text version

        plain_text = (
            "Hello,\n\n"
            "Hope you're doing great!\n\n"
            "This is a test email sent from an automated Python script.\n"
            "This message is part of my internship project on email automation.\n\n"
            "Best wishes,\nQasim Asghar\nPython Developer Intern"
        )

        # Creating email message

        email_msg = create_email_message(
            config.SENDER_EMAIL,
            " Internship Project Update",
            plain_text,
            html_body,
            config.RECIPIENTS
        )

        # Sending email

        server.sendmail(config.SENDER_EMAIL, config.RECIPIENTS, email_msg.as_string())
        print(f" Email sent successfully to {len(config.RECIPIENTS)} recipients!")

    except Exception as e:
        print(f" An error occurred: {e}")
    finally:
        if "server" in locals():
            server.quit()
            print("Connection closed.")


if __name__ == "__main__":
    send_email()
