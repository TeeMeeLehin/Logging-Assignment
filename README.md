# ChatBot Logging Application By Timilehin Olamijulo

This is a Python-based chatbot application that uses OpenAI's API to provide conversational capabilities. The application logs user inputs and chatbot responses to a JSON file (`chat_logs.json`) in a valid JSON array format.

## Prerequisites

Before running the application, ensure you have the following installed:

1. Python 3.8 or higher
2. `pip` (Python package manager)

## Setup Instructions

Follow these steps to set up and run the application:

### 1. Download and Unzip the Repository

Unzip the folder

### 2. Create a Virtual Environment

It is recommended to use a virtual environment to manage dependencies. Run the following commands to create and activate a virtual environment:

On **Windows**:
```bash
python -m venv venv
venv\Scripts\activate
```

On **Mac/Linux**:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

Install the required Python packages using `pip`:

```bash
pip install -r requirements.txt
```

### 4. Set Up the `.env` File

Create a `.env` file in the root directory of the project. This file will store your OpenAI API key. Add the following line to the `.env` file:

```
OPENAI_api_key=your_openai_api_key_here
```


### 5. Run the Application

Run the chatbot application using the following command:

```bash
python mest_chat_logging.py
```

### 6. Interact with the ChatBot

Once the application starts, you will be prompted to select a model type. For this demo, the OpenAI `gpt-4o-mini` model will be used regardless of your selection.

You can then start chatting with the chatbot. Type your messages and press `Enter` to receive a response. To exit the chat, type `exit`.

### 7. Logs

All user inputs and chatbot responses are logged in a file named `chat_logs.json` in the root directory. The log file is stored as a valid JSON array, making it easy to parse and analyze.

### 8. Deactivating the Virtual Environment

After you are done using the application, deactivate the virtual environment by running:

On **Windows**:
```bash
venv\Scripts\deactivate
```

On **Mac/Linux**:
```bash
deactivate
```

## Dependencies

The following Python packages are required to run the application:

- `openai`
- `python-dotenv`
- `logging`

These dependencies are listed in the `requirements.txt` file and will be installed automatically when you run the `pip install` command.

## Notes

- Ensure you have a valid OpenAI API key before running the application.
- If you encounter any issues, check the `chat_logs.json` file for error logs.

## License

This project is licensed under the MIT License. Feel free to use and modify it as needed.