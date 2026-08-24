import pandas as pd 
import re

from nltk.corpus import stopwords
from collections import Counter

dataset = "vacancies_indeed.csv"


try :
    df = pd.read_csv(dataset)
    print()
    print("File CSV ditemukan. Data dengan nama",dataset, "berhasil dimuat.")
except FileNotFoundError:
    print("File CSV tidak ditemukan.")


print("Jobdesc")
jobdesc = df['Job Description'].dropna() 
print() 
print("Jumlah baris = ",len(jobdesc))
print("Missing Value = ", jobdesc.isnull().sum())
print() 

text = " ".join(jobdesc)
text = text.lower()
text = re.sub(r"[^a-zA-Z\s]", "", text)
words = text.split()

stop_words = set(stopwords.words("english"))

words = [word for word in words 
         if word not in stop_words]

words = Counter(words)

for word, count in words.most_common(30):
    print(f"{word}: {count}")




