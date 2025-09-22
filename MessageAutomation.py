import pyautogui
import pandas as pd
import streamlit as st
import time
import pywhatkit as kit

class MessageAutomation:
  
  def sendMessage(self, file,messageTitle,messageDetail):
      if file is not None:
          df = pd.read_excel(file)
          st.write("Contacts have uploaded!!")
          st.dataframe(df)
          if st.button("Send message"):
            for  index,row in df.iterrows():
             phoneNumber=f"+{row["Phone"]}"
             message =f"{messageTitle} {messageDetail}"
             try:
                kit.sendwhatmsg_instantly(phoneNumber,message,wait_time=35)
                time.sleep(10)
                pyautogui.press("enter")
                print("sent ")
                time.sleep(5)
                pyautogui.press("enter")

             except Exception as e:
                print(" number not send ")


st.set_page_config("Message Automation ",page_icon= "📜")  
st.title("Message automtion")
st.write("Upload your excel file")

upload=st.file_uploader("Upload Excel File ", type=["xlsx"])
if upload is not None:
    st.success("file has uploaded!!")
messageTitle = st.text_input("Enter your meaasage title ")
messageDetails = st.text_area("provide details")

obj = MessageAutomation()
obj.sendMessage(upload, messageTitle,messageDetails)