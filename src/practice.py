from sentence_transformers import sentence_transformer  

model = sentence_transformer("all-MiniLm-L6-v2")

sentence = [
     "How do I change file permissions in Linux?",
    "Use chmod to control who can read or write a file.",
    "I like eating mangoes in summer.",
]

vector = model.encode(sentence,normalize_embadding=True)

print(vector.share)
print(vector @ vector[0])