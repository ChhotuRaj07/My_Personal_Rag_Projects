#File No 2 
def chunk (text: str, size=150,overlap=30):
    words = text.split()
    step =  max(1, size - overlap)
    for i in range (0, len(words),step):
        yield " ".join(words[i:i+size])
        