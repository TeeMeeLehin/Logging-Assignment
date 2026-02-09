from openai import OpenAI
from dotenv import load_dotenv
import os
import json
import uuid
import logging
from datetime import datetime

load_dotenv()

class JSONFileHandler(logging.FileHandler):
    """
    Custom logging handler to ensure logs are stored as a valid JSON array.
    """
    def emit(self, record):
        log_entry = self.format(record)
        try:
            # Read existing logs from the file
            if os.path.exists(self.baseFilename):
                with open(self.baseFilename, 'r', encoding='utf-8') as f:
                    try:
                        logs = json.load(f)
                    except json.JSONDecodeError:
                        logs = []
            else:
                logs = []

            # Append the new log entry
            logs.append(json.loads(log_entry))

            # Write the updated logs back to the file
            with open(self.baseFilename, 'w', encoding='utf-8') as f:
                json.dump(logs, f, indent=4)

        except Exception:
            self.handleError(record)

def setup_logging():
    """
    Setup logging to log both INFO and ERROR levels to a JSON file and console.
    """
    logger = logging.getLogger('ChatBot')
    logger.setLevel(logging.INFO)

    file_handler = JSONFileHandler('chat_logs.json')
    formatter = logging.Formatter('%(message)s')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
    logger.addHandler(console_handler)

    return logger

def initialize_client():
    """
    Initialize the OpenAI client
    """
    print(f"Initializing OpenAI client")
    client = OpenAI(api_key=os.getenv("OPENAI_api_key"))
    return client

class ChatBot:
    
    def __init__(self):
        self.client = initialize_client()
        self.logger = setup_logging()
        self.user_id = str(uuid.uuid4())
        self.session_id = str(uuid.uuid4())
        self.model_name = "gpt-4o-mini"
        
        #self.logger.info(f"ChatBot initialized with session ID: {self.session_id} and model: {self.model_name}")
        
        #initialize chat conversation with a system message
        self.messages = [
            {"role": "system",
             "content": "You are a helpful assistant that can answer questions and help with tasks."}
        ]
        
    def chat(self, user_input):
        """
        Handle a chat message from the user
        """
        try:
            # Log the conversation to a JSON file
            log_entry = {
                "timestamp": datetime.now().isoformat(),
                "level": "INFO",
                "type": "user_input",
                "metadata": {
                    "user_id": self.user_id,
                    "session_id": self.session_id,
                    "model": self.model_name
                }
            }
            self.logger.info(json.dumps(log_entry))

            self.messages.append({"role": "user", "content": user_input})

            start_time = datetime.now()

            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=self.messages
            )

            end_time = datetime.now()

            response_time = (end_time - start_time).total_seconds()

            assistant_message = response.choices[0].message.content

            # Log the response data
            log_entry = {
                "timestamp": end_time.isoformat(),
                "level": "INFO",
                "type": "model_response",
                "model_response": assistant_message,
                "metadata": {
                    "session_id": self.session_id,
                    "model": self.model_name,
                    "response_time_seconds": response_time,
                    "tokens_used": (
                        response.usage.total_tokens if hasattr(response, 'usage') and hasattr(response.usage, 'total_tokens') else None
                    )
                }
            }
            self.logger.info(json.dumps(log_entry))

            self.messages.append({"role": "assistant", "content": assistant_message})
            return assistant_message

        except Exception as e:
            error_log_entry = {
                "timestamp": datetime.now().isoformat(),
                "level": "ERROR",
                "type": "exception",
                "error_message": str(e),
                "metadata": {
                    "user_id": self.user_id,
                    "session_id": self.session_id,
                    "model": self.model_name
                }
            }
            self.logger.error(json.dumps(error_log_entry))
            return "An error occurred while processing your request. Please try again later."

def main():
    
    print("\n Selecet Model Type: \n 1. OpenAI gpt-4o-mini \n 2. Ollama (Local) \n")
    
    while True:
        choice = input("Enter your choice (1 or 2): ").strip()
        if choice in ['1', '2']:
            break
        print("Invalid choice. Please enter 1 or 2.")
    
    print(f"You selected option: {choice}. Doesn't matter though, Using OpenAI gpt-4o-mini for this demo.\n")
    chatbot = ChatBot()
    print("ChatBot initialized. You can start chatting now! Type 'exit' to quit.\n")
    print(f"Session ID: {chatbot.session_id}\n")
    
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == 'exit':
            print("Exiting chat. Goodbye!")
            break
        
        if not user_input:
            print("Please enter a message.")
            continue
        
        response = chatbot.chat(user_input)
        print(f"ChatBot: {response}\n")

if __name__ == "__main__":
    logger = setup_logging()
    logger.info(json.dumps({"test": "This is a test info log"}))
    logger.error(json.dumps({"test": "This is a test error log"}))
    main()