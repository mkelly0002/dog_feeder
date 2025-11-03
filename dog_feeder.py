from datetime import datetime

feed_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open("feed_log.csv", "a") as file: file.write(f"{feed_time}\n")

print (f"Feeding logged at {feed_time}")

