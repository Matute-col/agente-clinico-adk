from agent.agent import agent

def main():
    prompt = "Hola, ¿quién eres?"

    response = agent.run(prompt)

    print("Respuesta del agente:")
    print(response)

if __name__ == "__main__":
    main()