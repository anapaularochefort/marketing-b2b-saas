"""
Unit economics calculator for B2B SaaS.

Use este script para CAC / LTV / payback / magic number / burn multiple
em vez de fazer aritmética na mão — evita erros e padroniza definições.

Uso interativo:
    python unit-economics.py

Uso programático:
    from unit_economics import diagnose_health, calculate_cac, calculate_ltv
    cac = calculate_cac(sm_spend=500_000, new_customers=50)
"""

from typing import Optional


def calculate_cac(sm_spend: float, new_customers: int) -> float:
    """
    CAC = Sales & Marketing spend / new customers acquired.

    Inclua TODOS os custos de S&M (salários de marketing/vendas, ads, ferramentas,
    conteúdo, eventos), não só ad spend. CAC só com ad spend subestima.
    """
    if new_customers <= 0:
        raise ValueError("new_customers deve ser > 0")
    if sm_spend < 0:
        raise ValueError("sm_spend não pode ser negativo")
    return sm_spend / new_customers


def calculate_ltv(arpa_monthly: float, gross_margin: float, monthly_churn_rate: float) -> float:
    """
    LTV = (ARPA mensal × gross margin) / churn mensal

    Args:
        arpa_monthly: receita média por conta, mensal
        gross_margin: 0.0–1.0 (ex: 0.75 para 75%)
        monthly_churn_rate: 0.0–1.0 (ex: 0.02 para 2% mensal)

    Returns:
        LTV na mesma unidade monetária do ARPA

    NOTA: LTV calculado sobre RECEITA (sem aplicar margem) infla LTV:CAC artificialmente.
    Sempre aplique gross margin.
    """
    if monthly_churn_rate <= 0:
        raise ValueError("monthly_churn_rate deve ser > 0 (e <= 1)")
    if monthly_churn_rate > 1:
        raise ValueError("monthly_churn_rate deve ser fração (0–1), não %")
    if not 0 < gross_margin <= 1:
        raise ValueError("gross_margin deve ser fração entre 0 e 1")
    return (arpa_monthly * gross_margin) / monthly_churn_rate


def calculate_payback_months(cac: float, arpa_monthly: float, gross_margin: float) -> float:
    """
    Payback (meses) = CAC / (ARPA mensal × gross margin)

    Mede quantos meses leva pra recuperar o CAC com a margem que o cliente gera.
    """
    if arpa_monthly <= 0 or gross_margin <= 0:
        raise ValueError("arpa_monthly e gross_margin devem ser > 0")
    return cac / (arpa_monthly * gross_margin)


def calculate_ltv_cac_ratio(ltv: float, cac: float) -> float:
    """LTV:CAC. Saudável: 3:1+. <1:1 = queimando dinheiro."""
    if cac <= 0:
        raise ValueError("cac deve ser > 0")
    return ltv / cac


def calculate_magic_number(new_arr_quarter: float, sm_spend_prior_quarter: float) -> float:
    """
    Magic Number = (novo ARR no trimestre × 4) / S&M spend do trimestre ANTERIOR.

    >1 = invista mais agressivamente
    0.75–1 = saudável
    0.5–0.75 = atenção
    <0.5 = algo está quebrado
    """
    if sm_spend_prior_quarter <= 0:
        raise ValueError("sm_spend_prior_quarter deve ser > 0")
    return (new_arr_quarter * 4) / sm_spend_prior_quarter


def calculate_burn_multiple(net_burn: float, new_arr: float) -> float:
    """
    Burn Multiple = net burn / novo ARR adicionado.

    <1 = excelente
    1–2 = OK pra startup early-stage
    >2 = ineficiente
    """
    if new_arr <= 0:
        raise ValueError("new_arr deve ser > 0")
    return net_burn / new_arr


def classify(value: float, thresholds: dict, higher_is_better: bool = True) -> str:
    """Classifica um valor em healthy / warning / critical."""
    if higher_is_better:
        if value >= thresholds["healthy"]:
            return "✅ healthy"
        if value >= thresholds["warning"]:
            return "⚠️ warning"
        return "🔴 critical"
    else:
        if value <= thresholds["healthy"]:
            return "✅ healthy"
        if value <= thresholds["warning"]:
            return "⚠️ warning"
        return "🔴 critical"


def diagnose_health(
    cac: float,
    ltv: float,
    payback_months: float,
    magic_number: Optional[float] = None,
    burn_multiple: Optional[float] = None,
) -> dict:
    """
    Retorna diagnóstico estruturado de cada métrica.
    """
    ltv_cac = calculate_ltv_cac_ratio(ltv, cac)

    diagnosis = {
        "ltv_cac_ratio": {
            "value": round(ltv_cac, 2),
            "status": classify(ltv_cac, {"healthy": 3, "warning": 1.5}, higher_is_better=True),
            "benchmark": "saudável: 3:1+; atenção: 1,5–3:1; crítico: <1:1",
        },
        "payback_months": {
            "value": round(payback_months, 1),
            "status": classify(payback_months, {"healthy": 18, "warning": 24}, higher_is_better=False),
            "benchmark": "saudável: <18m; atenção: 18–24m; crítico: >24m",
        },
    }

    if magic_number is not None:
        diagnosis["magic_number"] = {
            "value": round(magic_number, 2),
            "status": classify(magic_number, {"healthy": 0.75, "warning": 0.5}, higher_is_better=True),
            "benchmark": "saudável: >0,75; atenção: 0,5–0,75; crítico: <0,5",
        }

    if burn_multiple is not None:
        diagnosis["burn_multiple"] = {
            "value": round(burn_multiple, 2),
            "status": classify(burn_multiple, {"healthy": 1, "warning": 2}, higher_is_better=False),
            "benchmark": "saudável: <1; atenção: 1–2; crítico: >2",
        }

    return diagnosis


def _interactive():
    """Modo interativo via terminal."""
    print("=== Unit Economics Calculator (B2B SaaS) ===\n")

    sm_spend = float(input("S&M spend no período (total, USD): "))
    new_customers = int(input("Novos clientes adquiridos no período: "))
    arpa_monthly = float(input("ARPA mensal (USD): "))
    gross_margin_pct = float(input("Gross margin em % (ex: 75 para 75%): "))
    monthly_churn_pct = float(input("Churn mensal em % (ex: 2 para 2%): "))

    gross_margin = gross_margin_pct / 100
    monthly_churn = monthly_churn_pct / 100

    cac = calculate_cac(sm_spend, new_customers)
    ltv = calculate_ltv(arpa_monthly, gross_margin, monthly_churn)
    payback = calculate_payback_months(cac, arpa_monthly, gross_margin)

    print(f"\n--- Resultados ---")
    print(f"CAC: ${cac:,.2f}")
    print(f"LTV: ${ltv:,.2f}")
    print(f"LTV:CAC: {calculate_ltv_cac_ratio(ltv, cac):.2f}:1")
    print(f"Payback: {payback:.1f} meses")

    # Magic number opcional
    has_magic = input("\nCalcular Magic Number? (s/N): ").strip().lower() == "s"
    magic_number = None
    if has_magic:
        new_arr = float(input("Novo ARR no trimestre: "))
        sm_prior = float(input("S&M spend no trimestre ANTERIOR: "))
        magic_number = calculate_magic_number(new_arr, sm_prior)
        print(f"Magic Number: {magic_number:.2f}")

    # Diagnóstico
    print(f"\n--- Diagnóstico ---")
    diag = diagnose_health(cac, ltv, payback, magic_number=magic_number)
    for metric, info in diag.items():
        print(f"{metric}: {info['value']}  [{info['status']}]")
        print(f"  └── {info['benchmark']}")


if __name__ == "__main__":
    _interactive()
