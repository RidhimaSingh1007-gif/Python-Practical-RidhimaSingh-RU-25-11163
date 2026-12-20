
import pandas as pd
import matplotlib.pyplot as plt


data = {
    'Student': ['Amit', 'Riya', 'Rahul', 'Priya', 'Neha'],
    'Marks': [85, 90, 75, 95, 80]
}

df = pd.DataFrame(data)


plt.figure(figsize=(7, 5))
plt.bar(df['Student'], df['Marks'], color='skyblue')
plt.title('Student Marks - Bar Chart')
plt.xlabel('Students')
plt.ylabel('Marks')
plt.savefig('bar_chart.png')
plt.show()


plt.figure(figsize=(7, 5))
plt.pie(df['Marks'], labels=df['Student'], autopct='%1.1f%%')
plt.title('Student Performance - Pie Chart')
plt.savefig('pie_chart.png')
plt.show()


plt.figure(figsize=(7, 5))
plt.hist(df['Marks'], bins=5, color='orange', edgecolor='black')
plt.title('Distribution of Student Marks')
plt.xlabel('Marks')
plt.ylabel('Frequency')
plt.savefig('histogram.png')
plt.show()

print("All three charts generated successfully!")
