# AutoWorth

Aplicação web em Python e Streamlit para apoiar a avaliação e comparação de automóveis usados. Os registos são guardados localmente em SQLite.

## Estado do projeto

**Fase atual: MVP inicial.** Já é possível registar anúncios com marca, modelo, ano, quilometragem, combustível, preço, país e notas opcionais, consultar a lista de veículos guardados e ver o histórico. A comparação encontra registos do próprio utilizador com a mesma marca, modelo e país, dentro de uma margem de ano e quilometragem, e apresenta a mediana dos preços. A aplicação avisa quando a amostra é pequena.

Ainda não estão implementados a descodificação de VIN, a consulta de histórico pela carVertical, a importação automática de anúncios, dados de mercado externos nem o AutoWorth Score. A comparação atual usa apenas os anúncios guardados pelo utilizador; não equivale a uma base de dados de mercado e não permite, por si só, afirmar que um preço é justo.

## Ideias e funcionalidades previstas

- **Registo de anúncios:** guardar os dados principais de cada automóvel e o país onde está anunciado.
- **Comparação de negócios:** comparar veículos semelhantes usando uma base de referência identificada por país, marca, modelo, ano e quilometragem.
- **AutoWorth Score:** estudar e comparar um método baseado em regras com outro de pontuação ponderada, explicando os fatores que influenciam o resultado.
- **VIN Decoder:** preencher dados técnicos e equipamento de fábrica quando uma fonte acessível devolver esses dados.
- **Histórico do veículo:** disponibilizar uma ligação para consulta externa na carVertical; uma integração direta depende de acesso à respetiva API.
- **Histórico e relatórios:** acompanhar avaliações anteriores e apresentar os dados usados em cada análise.

Estas são ideias de evolução, não funcionalidades já disponíveis. Dados incompletos ou poucas referências devem resultar numa indicação clara de incerteza, sem produzir estimativas apresentadas como fiáveis.

## Percurso previsto do utilizador

1. Abre o AutoWorth e escolhe **Registar automóvel**.
2. Introduz os dados do anúncio ou, numa versão futura, começa pelo VIN.
3. Confirma os dados identificados e completa a informação em falta.
4. Consulta anúncios comparáveis do mesmo mercado nacional e revê as referências usadas.
5. Analisa a avaliação explicada, os fatores de risco e os limites dos dados disponíveis.
6. Se precisar de um relatório de histórico, segue para um serviço externo, como a carVertical.
7. Guarda a análise e regressa ao histórico para comparar opções.

No MVP atual, os passos disponíveis são o registo manual, a comparação dos anúncios próprios e o histórico local. A consulta de mercado, o VIN e o histórico externo pertencem a fases posteriores.

## Tecnologias

- Python
- Streamlit
- SQLite
- Pandas e Plotly (para funcionalidades de análise e visualização futuras)

## Executar localmente

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

A base de dados `autoworth.db` é criada automaticamente na pasta do projeto. Está excluída do Git por ser um ficheiro local.

## Limites

O AutoWorth é um projeto académico em desenvolvimento. As avaliações futuras serão indicativas e não substituem uma inspeção mecânica, a verificação de documentos ou aconselhamento profissional na compra de um veículo.
