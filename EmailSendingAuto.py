import pandas as pd
import smtplib

def Welcome_Email(Name, Email):
    return f"""
Subject: Welcome

Hello {Name},

Welcome to our course.

We are happy to have you here.

Regards:
Muhammad Muzammil Hussain
"""

# Sender information
sender_email = "yourgmail@gmail.com"
app_password = "your_app_password"

df = pd.read_csv("students.csv")

# Connect to Gmail SMTP server
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()

# Login
server.login(sender_email, app_password)

for index, row in df.iterrows():

    receiver_email = row["Email"]

    message = Welcome_Email(
        row["Name"],
        row["Email"]
    )

    server.sendmail(
        sender_email,
        receiver_email,
        message
    )

    print(f"Email sent to {row['Name']}")

# Close connection
server.quit()

print("All emails sent successfully!")