from twilio.rest import Client
from datetime import datetime,timedelta
import time

# ṭwilio credentials

account_sid="-----CREDENTIAL ----"
auth_token="------CREDENTIAL-------"

client=Client(account_sid,auth_token)

# message part
def send_whatsapp_message(recipient_number,message_body):
    try:
        message=client.messages.create(
            from_='whatsapp:+YOUR TWILIO NUMBER',
            body=message_body,
            to=f"whatsapp:{recipient_number}"
            )
        print(f"message sent successfully! message SID (message.sid)")

    except Exception as e:
        # print("An error occured")
        print(f"An error occurred: {e}")


# user input

name=input("enter name :")
recipient_number=input("enter number: ")
message_body=input("enter your message :")


# date 
date_str=input("date(YYYY-MM-DD):")
time_str=input("enter time: (HH:MM)")

schedule_datetime=datetime.strptime(f"{date_str} {time_str}","%Y-%m-%d %H:%M")
current_datetime=datetime.now()

time_diff=schedule_datetime-current_datetime
delay_seconds=time_diff.total_seconds()


if delay_seconds<=0:
    print("enter future time")

else:
    print(f"message_schedule to be sent to {name} at {schedule_datetime}. ")


    time.sleep(delay_seconds)

send_whatsapp_message(recipient_number,message_body)

