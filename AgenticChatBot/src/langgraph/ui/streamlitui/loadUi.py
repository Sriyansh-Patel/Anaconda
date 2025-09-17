import streamlitui as st
import os

from src.langgraph.ui.uiconfigfile import Config

class LoadStreamLitUi:
    def __init__(self):
        self.config = Config()
        self.user_controls={}

    def load_steamlit_ui(self):
        st.set_page_config(page_title=self.config.get_page_title(), page_icon=":robot_face:") 
