# ==================================================
# PROJETO AUTO FÁCIL - AGENTE DE INTELIGÊNCIA ARTIFICIAL
# SCTEC - Aperfeiçoar em Agentes de IA
# ==================================================

import ollama


# 1. Ferramenta simulada de consulta de horários
def ver_horarios_livres():
    return ["08h", "10h", "14h", "16h"]


# 2. Identificação do horário utilizando IA
def identificar_horario(mensagem):

    prompt = (
        "Você é um assistente de uma oficina mecânica. "
        "Identifique o horário solicitado pelo cliente. "
        "Responda somente no formato HHh, por exemplo 14h ou 08h. "
        "Se não houver um horário exato, responda INVALIDO. "
        f"Mensagem do cliente: {mensagem}"
    )

    resposta = ollama.chat(
        model="qwen2.5:1.5b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        options={"temperature": 0}
    )

    return resposta["message"]["content"].strip()


# 3. Registro do agendamento confirmado
def salvar_agendamento(mensagem, horario):

    with open(
        "agendamentos.txt", "a", encoding="utf-8"
    ) as arquivo:
        arquivo.write(
            f"Solicitação: {mensagem} | "
            f"Horário: {horario}\n"
        )


# 4. Fluxo principal do atendimento
def atendimento():

    print("=" * 45)
    print("AUTO FÁCIL - ASSISTENTE DE AGENDAMENTOS")
    print("=" * 45)
    print("Olá! Seja bem-vindo à oficina Auto Fácil.")

    max_tentativas = 3

    # Controle do limite de tentativas
    for tentativa in range(1, max_tentativas + 1):

        print(f"\nTentativa {tentativa} de {max_tentativas}")

        mensagem = input("Como podemos ajudar você? ")

        # Interpretação da mensagem pela IA
        try:
            horario = identificar_horario(mensagem)

        except Exception:
            print("Não foi possível consultar a IA.")
            print("Verifique se o Ollama está funcionando.")
            return

        print("Horário identificado:", horario)

        # Consulta à ferramenta de horários
        horarios_livres = ver_horarios_livres()

        # Validação da disponibilidade
        if horario not in horarios_livres:

            print("Horário indisponível ou não identificado.")
            print(
                "Horários disponíveis:",
                ", ".join(horarios_livres)
            )

            continue

        print("O horário solicitado está disponível!")

        # Resumo antes da confirmação humana
        print("\n--- RESUMO DO AGENDAMENTO ---")
        print("Oficina: Auto Fácil")
        print("Solicitação:", mensagem)
        print("Horário:", horario)

        # Confirmação humana - Human in the Loop
        confirmacao = input(
            "Confirmar agendamento? (S/N): "
        ).strip().upper()

        if confirmacao == "S":

            try:
                salvar_agendamento(mensagem, horario)
            except OSError:
                print("Não foi possível salvar o agendamento.")
                return

            print("\nAgendamento realizado com sucesso!")
            print("Obrigado por escolher a Auto Fácil!")
            return

        elif confirmacao == "N":

            print("\nAgendamento cancelado pelo cliente.")
            print("Nenhum agendamento foi registrado.")
            return

        else:

            print("Confirmação inválida.")
            print("Nenhum agendamento foi registrado.")
            return

    # Encerramento após três tentativas sem sucesso
    print("\nLimite de tentativas atingido.")
    print("Não foi possível realizar seu agendamento.")
    print("Agradecemos o contato. Até breve!")


# 5. Inicialização do programa
if __name__ == "__main__":
    atendimento()
