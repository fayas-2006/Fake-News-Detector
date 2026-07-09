# Simple Fake News Detector

fake_keywords = [
    "shocking", "breaking", "miracle", "100% true",
    "click here", "viral", "secret", "unbelievable", "exclusive"
]

print("===================================")
print("      SIMPLE FAKE NEWS DETECTOR")
print("===================================")

news = input("\nEnter the news headline:\n").lower()

count = 0

for word in fake_keywords:
    if word in news:
        count += 1

print("\n----- RESULT -----")

if count >= 3:
    print("Prediction: FAKE NEWS")
elif count >= 1:
    print("Prediction: SUSPICIOUS NEWS")
else:
    print("Prediction: LIKELY REAL NEWS")

print("\nFake Keyword Count:", count)
