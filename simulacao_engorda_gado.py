#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simulação de Engorda de Gado
Sistema para calcular custos, receita e lucro da engorda de bovinos
"""

def obter_entrada_numerica(mensagem, tipo=float):
    """Obtém entrada numérica do usuário com validação"""
    while True:
        try:
            valor = tipo(input(mensagem))
            if valor <= 0:
                print("Por favor, insira um valor positivo.")
                continue
            return valor
        except ValueError:
            print("Por favor, insira um número válido.")

def formatar_moeda(valor):
    """Formata valor como moeda brasileira"""
    return f"R$ {valor:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')

def formatar_peso(valor):
    """Formata peso em kg"""
    return f"{valor:,.2f} kg".replace(',', 'X').replace('.', ',').replace('X', '.')

def main():
    print("="*60)
    print("           SIMULAÇÃO DE ENGORDA DE GADO")
    print("="*60)
    print()
    
    # Entrada de dados
    print("📊 DADOS DE ENTRADA:")
    print("-" * 30)
    
    quantidade_animais = int(obter_entrada_numerica("Quantidade de animais: ", int))
    peso_medio_inicial = obter_entrada_numerica("Peso médio inicial por animal (kg): ")
    periodo_dias = int(obter_entrada_numerica("Período de engorda (dias): ", int))
    preco_racao_kg = obter_entrada_numerica("Preço do kg da ração (R$): ")
    preco_carne_kg = obter_entrada_numerica("Preço de venda do kg da carne (R$): ")
    
    print("\n" + "="*60)
    print("           RESULTADOS DOS CÁLCULOS")
    print("="*60)
    
    # 1. Peso total inicial dos animais
    peso_total_inicial = quantidade_animais * peso_medio_inicial
    print(f"\n🐄 PESO TOTAL INICIAL:")
    print(f"   {quantidade_animais} animais × {formatar_peso(peso_medio_inicial)} = {formatar_peso(peso_total_inicial)}")
    
    # 2. Consumo total de ração (2,5% do peso vivo total por dia)
    consumo_diario_racao = peso_total_inicial * 0.025  # 2.5%
    consumo_total_racao = consumo_diario_racao * periodo_dias
    print(f"\n🌾 CONSUMO DE RAÇÃO:")
    print(f"   Consumo diário: {formatar_peso(consumo_diario_racao)} (2,5% do peso vivo)")
    print(f"   Consumo total em {periodo_dias} dias: {formatar_peso(consumo_total_racao)}")
    
    # 3. Custo total da ração
    custo_total_racao = consumo_total_racao * preco_racao_kg
    print(f"\n💰 CUSTO DA RAÇÃO:")
    print(f"   {formatar_peso(consumo_total_racao)} × {formatar_moeda(preco_racao_kg)}/kg = {formatar_moeda(custo_total_racao)}")
    
    # 4. Receita bruta (usando peso total inicial como referência)
    # Nota: Na prática, haveria ganho de peso durante a engorda
    receita_bruta = peso_total_inicial * preco_carne_kg
    print(f"\n📈 RECEITA BRUTA:")
    print(f"   {formatar_peso(peso_total_inicial)} × {formatar_moeda(preco_carne_kg)}/kg = {formatar_moeda(receita_bruta)}")
    
    # 5. Lucro estimado
    lucro_estimado = receita_bruta - custo_total_racao
    print(f"\n💵 LUCRO ESTIMADO:")
    print(f"   Receita Bruta - Custo da Ração = {formatar_moeda(lucro_estimado)}")
    
    # Resumo final
    print("\n" + "="*60)
    print("               RESUMO FINANCEIRO")
    print("="*60)
    print(f"Receita Bruta:     {formatar_moeda(receita_bruta)}")
    print(f"Custo da Ração:   {formatar_moeda(custo_total_racao)}")
    print(f"Lucro Estimado:   {formatar_moeda(lucro_estimado)}")
    
    if lucro_estimado > 0:
        margem_lucro = (lucro_estimado / receita_bruta) * 100
        print(f"Margem de Lucro:   {margem_lucro:.1f}%")
    else:
        prejuizo = abs(lucro_estimado)
        print(f"⚠️  ATENÇÃO: Prejuízo estimado de {formatar_moeda(prejuizo)}")
    
    print("="*60)

if __name__ == "__main__":
    main()