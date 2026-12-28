#simple python code to send an email with out any subject and attachement
import smtplib
sender_id = "yaragorlasneha@gmail.com"
receiver_id="pavimadrasu@gmail.com"
password = 'amdoejxkfbduxbyu'
msg = '''Hello, pavithra how are you?
Thank & Regrds,
Snehalatha Yaragorla
'''
server = smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(sender_id,password)
server.sendmail(sender_id,receiver_id,msg)
server.quit()
print("Email sent successfully")

#email with subject and attachment
import smtplib
from email.message import EmailMessage

# Server configuration
smtp_server = "smtp.gmail.com"
smtp_port = 587
sender_email = "tharuny.begumpet@gmail.com"
passkey = "pimtqgxaxtlulcjp"

# Create a file containing prime numbers from 2 to 100
with open("prime_numbers.txt", "w") as file:
    for num in range(2, 101):
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            file.write(str(num) + "\n")


def singleEmailSend(to_email, subject, body):

    # Create email
    msg = EmailMessage()
    msg["From"] = sender_email
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.set_content(body)

    # Attach the file
    with open("prime_numbers.txt", "rb") as file:
        file_data = file.read()

    msg.add_attachment(
        file_data,
        maintype="text",
        subtype="plain",
        filename="prime_numbers.txt"
    )

    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, passkey)

        server.send_message(msg)

        server.quit()

        return f"Successfully sent email to {to_email}"

    except Exception as e:
        return f"Failed to send email because: {e}"


# Driver Code
to_email = input("Enter receiver email: ")
subject = input("Enter email subject: ")
body = input("Enter email body: ")

print(singleEmailSend(to_email, subject, body))