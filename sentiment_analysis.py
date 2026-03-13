from textblob import TextBlob

print("Twitter Sentiment Analysis")
print("---------------------------")

from textblob import TextBlob

while True:
    tweet = input("Enter tweet (or type 'exit' to quit): ")

    if tweet.lower() == "exit":
        print("Exiting program...")
        break

    analysis = TextBlob(tweet)

    if analysis.sentiment.polarity > 0:
        sentiment = "Positive 😊"
    elif analysis.sentiment.polarity < 0:
        sentiment = "Negative 😠"
    else:
        sentiment = "Neutral 😐"

    print("Sentiment:", sentiment)
    print()


#pip install textblob pandas nltk