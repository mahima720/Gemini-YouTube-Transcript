# 🎥 YouTube Transcript to Detailed Notes

An AI-powered productivity tool that fetches transcripts from YouTube videos and generates concise, bulleted summaries using Google Gemini. Save time by reading the core insights of a video in seconds without watching the whole thing.

# 🔗 Live Demo
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://gemini-youtube-transcript.streamlit.app/)

![UI](/images/image1.png)

## Features

* **🔗 Link-to-Summary:** Simply paste a YouTube URL to get started.
* **🖼️ Smart Preview:** Automatically displays the video thumbnail for visual confirmation.
* **📜 Transcript Extraction:** Uses the youtube-transcript-api to pull text even from long-form videos.
* **🧠 Intelligent Summarization:** Specifically prompted to provide high-value points within a 250-word limit.
* **⚡ Gemini-Powered:** Built using the cutting-edge Gemini 2.0 Flash (or Preview) for lightning-fast analysis

![Working](/images/image2.png)

## Skills Showcased

* **Python** Core programming language
* **Streamlit**	Frontend framework for the web interface
* **Google GenAI** Accessing the gemini-3-flash-preview model
* **Python-Dotenv** Secure management of API keys
* **Prompt Engineering** Learned the art of System Prompting to guide AI behavior 

## 🚀 Getting Started

Follow these steps to set up the project on your local machine:

**1. Clone the Repository** 

    git clone <your-repository-url>
    cd <your-project-folder>
**2. Install Dependencies**

    pip install -r requirements.txt

**3. Set Up Your API Key**

    Get an API key from Google AI Studio.
    Create a file named .env in your project root.
    Add your key to the file:
    Code snippet
    GOOGLE_API_KEY=your_secret_api_key_here

**4. Run the App**

    streamlit run your_filename.py

## Conclusion

The YouTube Summarizer is a prime example of how Generative AI can be used as a personal assistant for learning and research. By automating the extraction of key information from videos, it enables users to consume more content in less time, demonstrating the power of LLM-based text summarization in real-world applications.