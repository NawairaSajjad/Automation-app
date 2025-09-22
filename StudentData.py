import pandas as pd
import streamlit as st
import pywhatkit as kit
import time
import pyautogui

class StudentData :
    def requiredDocs(self,file,message,reminder):
        if file is not None :
            df = pd.read_excel(file)
            st.dataframe(df)
            if st.button("Send message"):
             for index,row in df.iterrows():
               phoneNumber = f"+{row["Phone"]}" 
               msg = f"{message}"  
               remind = f"{reminder}"
               certificateStatus = f"{row["cert-stats"]}"
               if certificateStatus == "no":
                try:
                  kit.sendwhatmsg_instantly(phoneNumber,remind,wait_time=35)
                  time.sleep(10)
                  pyautogui.press("enter")
                  print("sent ")
                  time.sleep(5)
                  pyautogui.press("enter")

                except Exception as e:
                 print(" number not send ")
               else:
                   try:
                    kit.sendwhatmsg_instantly(phoneNumber,msg,wait_time=25)
                    time.sleep(10)
                    pyautogui.press("enter")
                    print("sent ")
                    time.sleep(5)
                    pyautogui.press("enter")

                   except Exception as e:
                    print(" number not send ")

obj = StudentData()

        
st.title("Student's Data Evaluation ")
upload = st.file_uploader("upload csv",type=["xlsx"])
sendToAll = st.text_input("Kindly upload your documents as soon as possible")
selected = st.text_input("Reminder")
if upload is not None:
    st.success("file has uploaded!!")
obj.requiredDocs(upload,sendToAll,selected)