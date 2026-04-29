from core.pipeline import run_pipeline

if __name__ == "__main__":
    topic = input("Enter topic: ")
    content, review = run_pipeline(topic)
    print("\n=== FINAL CONTENT ===\n")
    print(content)
    print("\n=== REVIEW ===\n")
    print(review)
