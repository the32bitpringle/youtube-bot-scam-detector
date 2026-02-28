# YouTube Bot and Scam Channel Detector

This tool searches for and classifies suspicious YouTube channels using the YouTube Data API and Gemini AI. It targets UTTP bots, adult content, and financial scams.

## Setup

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Keys:**
   Copy `.env.example` to `.env` and fill in your API keys:
   - `YOUTUBE_API_KEY`: Obtain from [Google Cloud Console](https://console.cloud.google.com/).
   - `GEMINI_API_KEY`: Obtain from [Google AI Studio](https://aistudio.google.com/).

3. **Initialize the Database:**
   The database will be automatically created when you run the bot for the first time.

## Usage

### Run the Detection Bot
This will search for channels based on keywords defined in `config.py`, classify them using AI, and save suspicious ones to the database.
```bash
python bot.py
```

### Generate a Report
To view the list of detected channels and their classifications:
```bash
python report.py
```

## How It Works
1. **Search:** Uses the YouTube Search API to find channels matching specific keywords.
2. **Metadata Gathering:** Fetches the channel's description and its 5 most recent video titles.
3. **AI Classification:** Sends this data to Gemini with a structured prompt to categorize it as UTTP, Adult Content, Financial Scam, or Other.
4. **Verification:** Only channels with a category other than "Other" and a confidence score above the threshold (default 0.7) are saved.
5. **Manual Review:** All detections are stored locally for manual review and reporting, ensuring compliance with YouTube TOS.

## Legal Disclaimer
This tool is for data collection and detection only. Automated reporting is prohibited by YouTube's Terms of Service. Please report identified channels manually via the YouTube interface.
