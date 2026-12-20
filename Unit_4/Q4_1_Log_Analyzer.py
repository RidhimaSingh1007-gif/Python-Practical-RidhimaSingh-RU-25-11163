import re
from collections import Counter
from datetime import datetime


log_data = [
    "2026-12-20 09:00:00 INFO Server started successfully",
    "2026-12-20 09:05:00 INFO User login successful",
    "2026-12-20 09:10:00 WARNING High memory usage detected",
    "2026-12-20 09:15:00 ERROR Database connection failed",
    "2026-12-20 09:20:00 INFO Database connection restored",
    "2026-12-20 09:25:00 INFO User logout successful",
    "2026-12-20 09:30:00 WARNING CPU usage is high",
    "2026-12-20 09:35:00 ERROR File not found",
    "2026-12-20 09:40:00 INFO Backup completed successfully",
    "2026-12-20 09:45:00 INFO Server running normally",
    "2026-12-20 09:50:00 WARNING Disk space is low",
    "2026-12-20 09:55:00 ERROR Network connection lost",
    "2026-12-20 10:00:00 INFO Network connection restored",
    "2026-12-20 10:05:00 INFO New user registered",
    "2026-12-20 10:10:00 WARNING Slow response detected",
    "2026-12-20 10:15:00 ERROR Authentication failed",
    "2026-12-20 10:20:00 INFO System update completed",
    "2026-12-20 10:25:00 INFO Server running normally",
    "2026-12-20 10:30:00 WARNING High memory usage detected",
    "2026-12-20 10:35:00 ERROR Database connection failed"
]

with open("server.log", "w") as file:
    for line in log_data:
        file.write(line + "\n")


with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()

total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)


severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for severity in severity_count:
        if severity in line:
            severity_count[severity] += 1


words = re.findall(r"\b[a-zA-Z]+\b", content.lower())

word_frequency = Counter(words)
top_words = word_frequency.most_common(5)


with open("report.txt", "w") as file:
    file.write("===== SERVER LOG ANALYSIS REPORT =====\n\n")
    file.write(f"Total Lines      : {total_lines}\n")
    file.write(f"Total Words      : {total_words}\n")
    file.write(f"Total Characters : {total_characters}\n\n")

    file.write("Severity Count:\n")
    for severity, count in severity_count.items():
        file.write(f"{severity}: {count}\n")

    file.write("\nTop 5 Most Frequent Words:\n")
    for word, count in top_words:
        file.write(f"{word}: {count}\n")

    file.write("\nReport generated successfully.\n")


with open("audit.txt", "a") as file:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file.write(f"Program executed at: {timestamp}\n")

print("Log analysis completed successfully!")
print("server.log, report.txt and audit.txt generated.")
print("\nSeverity Count:", severity_count)
print("Top 5 Words:", top_words)
