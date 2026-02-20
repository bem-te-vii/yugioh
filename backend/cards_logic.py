def calcular_resultado_duelo(atacante, defensor):
    """
    Logica de duelo Yu-Gi-Oh!
    atacante: dict com {'nome', 'atk', 'def'}
    defensor: dict com {'nome', 'atk', 'def', 'posicao'} # posicao: 'ataque' ou 'defesa'
    """
    # Inicializamos o resultado
    resultado = {
        "vencedor": None,
        "perdedor": None,
        "dano_lp_atacante": 0,
        "dano_lp_defensor": 0,
        "destruir_carta": None, # ID ou nome da carta que sai do campo
        "mensagem": ""
    }

    atk_val = atacante['atk']
    
    # CASO 1: Defensor em modo de ATAQUE
    if defensor['posicao'] == 'ataque':
        def_val = defensor['atk']
        diferenca = atk_val - def_val

        if diferenca > 0: # Atacante mais forte
            resultado["vencedor"] = "atacante"
            resultado["perdedor"] = "defensor"
            resultado["dano_lp_defensor"] = diferenca
            resultado["destruir_carta"] = "defensor"
            resultado["mensagem"] = f"{atacante['nome']} destruiu {defensor['nome']}! Causou {diferenca} de dano."
        
        elif diferenca < 0: # Defensor mais forte (Contra-ataque)
            resultado["vencedor"] = "defensor"
            resultado["perdedor"] = "atacante"
            resultado["dano_lp_atacante"] = abs(diferenca)
            resultado["destruir_carta"] = "atacante"
            resultado["mensagem"] = f"{defensor['nome']} é mais forte! {atacante['nome']} foi destruído."
        
        else: # Empate técnico
            resultado["destruir_carta"] = "ambos"
            resultado["mensagem"] = "Empate! Ambas as cartas foram destruídas."

    # CASO 2: Defensor em modo de DEFESA
    elif defensor['posicao'] == 'defesa':
        def_val = defensor['def']
        diferenca = atk_val - def_val

        if diferenca > 0: # Atacante fura a defesa
            resultado["vencedor"] = "atacante"
            resultado["destruir_carta"] = "defensor"
            resultado["mensagem"] = f"{atacante['nome']} destruiu a defesa de {defensor['nome']}!"
            # Nota: Em defesa, o jogador defensor NÃO perde LP se a carta for destruída.
        
        elif diferenca < 0: # Defesa maior que o ataque
            resultado["vencedor"] = "defensor"
            resultado["dano_lp_atacante"] = abs(diferenca)
            resultado["mensagem"] = f"A defesa de {defensor['nome']} é impenetrável! Você recebeu {abs(diferenca)} de dano."
            # Nota: A carta atacante NÃO é destruída se bater em uma defesa maior, apenas leva dano.

    return resultado