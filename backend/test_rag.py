from rag_service import get_answer

while True:

    question = input(
        "\nAsk a question: "
    )

    if question.lower() == "exit":
        break

    answer = get_answer(question)

    print("\nAnswer:\n")
    print(answer)