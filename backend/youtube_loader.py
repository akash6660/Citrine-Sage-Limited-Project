from youtube_transcript_api import YouTubeTranscriptApi

def get_transcript(video_id):
    try:
        transcripts = YouTubeTranscriptApi.list_transcripts(video_id)

        transcript = transcripts.find_transcript(["en"])
        data = transcript.fetch()

        return " ".join(item["text"] for item in data)

    except Exception as e:
        print("YouTube transcript error:", e)
        return ""
