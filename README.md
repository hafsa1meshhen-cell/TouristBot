# Tourism Bot 🌍✈️

A Streamlit-based Tourism Bot powered by Mistral AI that provides comprehensive tourism information about countries worldwide.

## Features

- 🌍 Get detailed tourism information about any country
- 🏛️ Top tourist attractions and landmarks
- 🍽️ Local cuisine and must-try dishes
- 🎭 Cultural highlights and traditions
- 🌤️ Best time to visit and weather information
- 💰 Currency and budget information
- 🗣️ Language information
- ✈️ Travel tips and recommendations

## Installation

1. Clone this repository or download the files
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1  # On Windows
   ```

3. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the Streamlit app:
```bash
streamlit run tourism_bot.py
```

The app will open in your default web browser. Simply type the name of any country to get comprehensive tourism information!

## Technologies Used

- **Streamlit**: For the web interface
- **Mistral AI**: For generating tourism information
- **Python-dotenv**: For managing environment variables

## Quick Start Examples

Try asking about:
- France
- Japan
- Italy
- Spain
- Thailand
- Egypt
- Greece

Or any other country you're interested in!

## Project Structure

```
StremlitTourismBot/
├── tourism_bot.py       # Main Streamlit application
├── requirements.txt     # Python dependencies
├── .env                # Environment variables (API key)
└── README.md           # This file
```

## Note

The Mistral API key is stored in the `.env` file for security purposes.
