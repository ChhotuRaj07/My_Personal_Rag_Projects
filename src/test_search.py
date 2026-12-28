from retriever import retrieve

question = input("Ask a question: ")

for number, chunk in enumerate(retrieve(question), start=1):
    print(f"\n--- Result {number} from {chunk['source']} ---")
    print(chunk["text"][:300])
