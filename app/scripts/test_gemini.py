from app.services.sumarizer import generate_summary

text = """
Artificial Intelligence is transforming industries by automating repetitive
tasks, improving decision-making, and enabling new applications.
"""

summary = generate_summary(text)

print(summary)