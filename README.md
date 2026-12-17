# AutoWorth

Aplicação web em Python e Streamlit para apoiar a avaliação e comparação de automóveis usados. Os registos são guardados localmente em SQLite.

## Estado do projeto

**Fase atual: MVP inicial.** Já é possível introduzir marca, modelo, ano, quilometragem, combustível, país e preço pedido e comparar com opções da mesma combinação de modelo e país, dentro de margens configuradas para ano e quilometragem. A página apresenta mediana, referências e uma indicação explicada sobre o preço quando há dados suficientes. Também é possível guardar anúncios pessoais e consultar o histórico.

O ficheiro `data/reference_cars.csv` contém apenas dados demonstrativos inventados para mostrar a interface. Não são anúncios reais nem preços verificados. A aplicação não deve ser usada para uma decisão de compra até estes dados serem substituídos por referências reais, datadas e com fonte. Ainda não estão implementados a descodificação de VIN, a consulta de histórico pela carVertical, a importação automática de anúncios, dados de mercado externos nem o AutoWorth Score.

## Ideias e funcionalidades previstas

- **Registo de anúncios:** guardar os dados principais de cada automóvel e o país onde está anunciado.
- **Comparação de negócios:** pesquisar anúncios reais do Standvirtual através da Auto-API por marca, modelo, ano, quilometragem e combustível; comparar preços e mostrar links para os anúncios.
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

No MVP atual, estão disponíveis o registo manual e o histórico local. A integração Auto-API está implementada no código, mas exige credenciais do fornecedor para a pesquisa real. Sem credenciais, a aplicação não apresenta os exemplos demonstrativos como anúncios reais nem avalia o preço com base neles. O VIN e o histórico externo pertencem a fases posteriores.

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

### Configurar Auto-API (Standvirtual)

Obtém junto da [Auto-API](https://auto-api.com/pt/standvirtual) o nome de acesso e a chave da API. Define-os como variáveis de ambiente:

```bash
export AUTO_API_ACCESS_NAME="nome-de-acesso"
export AUTO_API_KEY="chave-da-api"
streamlit run app.py
```

Em alojamento Streamlit, configura `AUTO_API_ACCESS_NAME` e `AUTO_API_KEY` na secção Secrets. Não guardes a chave no código nem a publiques no Git. A API pode ter custos e limites conforme o plano do fornecedor; confirma as condições antes de a utilizar.

## Limites

O AutoWorth é um projeto académico em desenvolvimento. As avaliações futuras serão indicativas e não substituem uma inspeção mecânica, a verificação de documentos ou aconselhamento profissional na compra de um veículo.
