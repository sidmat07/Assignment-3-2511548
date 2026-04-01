essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# Strip leading and trailing whitespace from essay. Store this as clean_essay
clean_essay = essay.strip()

# Convert clean_essay to Title Case and print it.
print(clean_essay.title())

# Count how many times the word "python" appears in clean_essay
print(clean_essay.count("python"))

# Replace every occurrence of "python" in clean_essay with "Python 🐍"
print(clean_essay.replace("python", "Python 🐍"))

# Split clean_essay into individual sentences by splitting on ". "
essay_split_sentences = clean_essay.split(". ")
print(essay_split_sentences)

# Separate sentences
for i in range(len(essay_split_sentences)):
    sentence = essay_split_sentences[i].strip()

    if sentence:
        if not sentence.endswith("."):
            sentence += "."

        print(f"{i+1}. {sentence}")