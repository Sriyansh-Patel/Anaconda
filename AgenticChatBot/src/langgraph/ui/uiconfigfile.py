from configparser import ConfigParser

class Config:
    def __init__(self,config_file="./src/langgraph/ui/uiconfigfile.ini"):
        self.config = ConfigParser()
        self.config.read(config_file)

        def get_llm_options(self):
            return self.config.get('DEFAULT', 'LLM_OPTIONS', fallback='GROQ').split(',')
        def get_page_title(self):
            return self.config.get('DEFAULT', 'PAGE_TITLE', fallback='Agentic Chat Bot')
        def get_usecase_options(self):
            return self.config.get('DEFAULT', 'USECASE_OPTIONS', fallback='ChatBOT,Chatbot with tools, Blog generator , Al news').split(',')
        def get_groq_model_options(self):
            return self.config.get('DEFAULT', 'GROQ_MODEL_OPTIONS', fallback='groq-llama-3.1-70b-instruct,groq-llama-3.1-8b-instruct,groq-llama-3.1-70b-chat,groq-llama-3.1-8b-chat').split(',')