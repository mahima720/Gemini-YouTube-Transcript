import streamlit as st
import os
from dotenv import load_dotenv
from google import genai
from youtube_transcript_api import YouTubeTranscriptApi

# Load environment variables
load_dotenv()

# Initialize GenAI Client
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

prompt_template = """You are a YouTube video summarizer. Take the transcript text 
and provide a concise summary in points within 250 words."""

def extract_transcript_details(youtube_video_url):
    try:
        # Robust Video ID extraction
        if "v=" in youtube_video_url:
            video_id = youtube_video_url.split("v=")[1].split("&")[0]
        elif "youtu.be/" in youtube_video_url:
            video_id = youtube_video_url.split("youtu.be/")[1].split("?")[0]
        else:
            video_id = youtube_video_url
        
        # Create API Instance
        ytt_api = YouTubeTranscriptApi()
        
        # fetch() returns a FetchedTranscript object which is iterable
        transcript_obj = ytt_api.fetch(video_id, languages=['en', 'en-US'])
        
        # FetchedTranscript contains snippets which are FetchedTranscriptSnippet objects
        transcript = " ".join([snippet.text for snippet in transcript_obj])
        
        return transcript, video_id

    except Exception as e:
        st.error(f"Error: {str(e)}")
        return None, None

def generate_gemini_content(transcript_text, prompt):
    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=[prompt, transcript_text]
        )
        return response.text
    except Exception as e:
        return f"AI Error: {str(e)}"

# --- UI Setup ---
st.set_page_config(page_title="YT Summarizer 2026", page_icon="🎥")
st.title("YouTube Transcript to Detailed Notes 🎥")

youtube_link = st.text_input("Enter YouTube Video Link:")

if youtube_link:
    _, video_id_preview = extract_transcript_details(youtube_link)
    if video_id_preview:
        st.image(f"http://img.youtube.com/vi/{video_id_preview}/0.jpg", width="stretch")

if st.button("Get Detailed Notes"):
    if not youtube_link:
        st.warning("Please enter a link.")
    else:
        with st.spinner("Analyzing transcript..."):
            transcript_text, _ = extract_transcript_details(youtube_link)

            if transcript_text:
                summary = generate_gemini_content(transcript_text, prompt_template)
                st.markdown("## Detailed Summary:")
                st.write(summary)
            else:
                st.error("Could not retrieve transcript.")