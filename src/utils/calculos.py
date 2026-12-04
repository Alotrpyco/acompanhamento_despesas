def percentual(valor, total):

    if total == 0:
        return 0
    return (valor / total) * 100

def calcular_orcamento(renda, despesas):

    total_fixas = sum(despesas["fixas"].values())

    total_essenciais = sum(
        despesas["essenciais"].values()
    )

    total_objetivos = sum(
        despesas["objetivos"].values()
    )

    total_despesas = (
        total_fixas 
        + total_essenciais
        + total_objetivos
    )
    saldo = renda - total_despesas

    comprometimento = percentual(
        total_despesas, 
        renda)

    return {
        "total_fixas": total_fixas,
        "total_essenciais": total_essenciais,
        "total_objetivos": total_objetivos,
        "total_despesas": total_despesas,
        "saldo": saldo,
        "comprometimento": comprometimento
    }