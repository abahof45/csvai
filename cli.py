from ai_models import MemoryAI

ai = MemoryAI()

print("🤖 Memory AI Ready! Type 'quit' to exit.")
while True:
    q = input("\nYou: ")
    if q.lower() in ["quit", "exit"]:
        break

    ans = ai.ask(q)
    if ans:
        print("AI:", ans)
    else:
        print("AI: I don’t know. Please teach me.")
        new_ans = input("Enter the correct answer: ")
        ai.learn(q, new_ans)
        print("✅ Learned!")