from collections import deque

def pl_fc_entails(rules, facts, query):
    """
    Implementación de PL-FC-ENTAILS?(KB, q) de AIMA 4ta ed.
    - rules: lista de tuplas (lista_de_premisas, conclusion)
             Ej: (['A', 'B'], 'L') representa A ∧ B => L
    - facts: lista de hechos conocidos inicialmente (ej: ['A', 'B'])
    - query: símbolo que queremos comprobar (ej: 'Q')
    """
    # 1. count[i]: cuántas premisas le faltan por confirmar a la regla i
    count = [len(premises) for premises, _ in rules]

    # 2. inferred: evita procesar el mismo símbolo dos veces (evita ciclos)
    inferred = set()

    # 3. agenda (queue): cola de símbolos verdaderos por procesar
    agenda = deque(facts)

    print(f"Hechos iniciales: {facts} | Consulta: {query}\n")

    while agenda:
        p = agenda.popleft()
        print(f"Procesando hecho: '{p}'")

        # Si el hecho que sacamos es la consulta, terminamos con éxito
        if p == query:
            print(f"-> ¡Consulta '{query}' demostrada!")
            return True

        if p not in inferred:
            inferred.add(p)

            # Revisamos en qué reglas aparece 'p' como premisa
            for i, (premises, conclusion) in enumerate(rules):
                if p in premises:
                    count[i] -= 1
                    # Si ya se cumplieron todas las premisas de la regla
                    if count[i] == 0:
                        print(f"   Regla activada: {' ∧ '.join(premises)} => {conclusion}")
                        agenda.append(conclusion)

    print(f"-> No se pudo demostrar '{query}'.")
    return False


# --- Caso de prueba: Figura 7.16 (p. 232) ---
reglas_kb = [
    (['P'], 'Q'),       # P => Q
    (['L', 'M'], 'P'),  # L ∧ M => P
    (['B', 'L'], 'M'),  # B ∧ L => M
    (['A', 'P'], 'L'),  # A ∧ P => L
    (['A', 'B'], 'L'),  # A ∧ B => L
]

hechos_iniciales = ["A", "B"]
consulta = 'Q'

resultado = pl_fc_entails(reglas_kb, hechos_iniciales, consulta)
print("\nResultado final:", resultado)