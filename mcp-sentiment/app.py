import gradio as gr 
from textblob import TextBlob

def sentiment_analysis(text: str) -> dict:
    """ 
    Analyze the sentiment of a given text

    Args:
        text (str) : the text to analyze

    Returns:
        dict: A dictionary containing the polarity , subjectivity and the assesment
    """

    blob = TextBlob(text)
    sentiment = blob.sentiment
    
    return{
        "polarity": round(sentiment.polarity,2),
        "subjectivity": round(sentiment.subjectivity,2),
        "assesment": "positive" if sentiment.polarity > 0 else "negative" if sentiment.polarity < 0 else "neutral"
    }

demo =  gr.Interface(
    fn =  sentiment_analysis,
    inputs =  gr.Textbox(placeholder = "Enter the Text to analyse its sentiment"),
    outputs=gr.JSON(),
    title="TEXT SENTIMENT ANALYSIS",
    description="Analyse the sentiment of a given text"
)

if __name__ == "__main__":
    demo.launch(mcp_server=True)