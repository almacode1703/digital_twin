EXAMPLES = [
    "Tell me about your background and experience.",
    "What AI projects have you built recently?",
    "How can I contact you?",
]

CSS = """
.gradio-container {
    max-width: 850px !important;
    margin: 0 auto !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}
h1 {
    text-align: center;
    font-weight: 700;
}
.message.user {
    border-radius: 16px 16px 4px 16px !important;
}
.message.bot {
    border-radius: 16px 16px 16px 4px !important;
}
footer {
    display: none !important;
}
"""

JS = """
function() {
    console.log("Digital Twin UI loaded");
}
"""
