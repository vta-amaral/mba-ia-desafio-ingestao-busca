from search import search_prompt

def main():
    chain = search_prompt()

    if not chain:
        print("Não foi possível iniciar o chat. Verifique os erros de inicialização.")
        return

    print("Faça sua pergunta (digite 'sair' para encerrar):")

    while True:
        try:
            question = input("\nPERGUNTA: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nEncerrando o chat.")
            break

        if not question:
            continue
        if question.lower() == "sair":
            print("Encerrando o chat.")
            break

        try:
            answer = chain.invoke(question)
        except Exception as e:
            print(f"Erro ao consultar: {e}")
            continue

        print(f"RESPOSTA: {answer}")

if __name__ == "__main__":
    main()