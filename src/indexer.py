records = []
docs = collect()

for path, text in docs:
    for piece in chunk(text):
        records.append({"source": path, "text": piece})

print("Documents :", len(docs))
print("Chunks :", len(records))  
   
   
        