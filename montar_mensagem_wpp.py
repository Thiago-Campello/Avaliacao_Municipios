def montar_mensagem(df, municipio):
    mensagens = []

    for _, row in df.iterrows():
        texto = f"""📋 *Resumo da Equipe: {row['NOME DA EQUIPE']}*

    🤰 *Pré-Natal (6 consultas)*: {row['Pré-Natal (6 consultas) (%)']}%
    🧪 *Sífilis e HIV no Pré-Natal*: {row['Pré-Natal (Sífilis e HIV) (%)']}%
    🦷 *Gestantes com Saúde Bucal*: {row['Gestantes Saúde Bucal (%)']}%
    👩‍⚕️ *Citopatológico Realizado*: {row['Cobertura Citopatológico (%)']}%
    💉 *Cobertura Vacinal (Polio e Penta)*: {row['Cobertura Polio e Penta (%)']}%
    💓 *Hipertensos com PA aferida*: {row['Hipertensão (PA Aferida) (%)']}%
    🩸 *Diabéticos com Hemoglobina Glicada*: {row['Diabetes (Hemoglobina Glicada) (%)']}%
    📈 *ISFE*: {row['ISFE']}
    🏆 *Desempenho Geral*: {row['DESEMPENHO']}

    ----------------------------------------"""
        mensagens.append(texto)

    mensagem_final_areia = "\n\n".join(mensagens)

    print(f'\n*Resultado dos Indicadores por equipe - {municipio}*\n\n' + mensagem_final_areia)