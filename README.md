# AutoWorth

Aplicação inicial em Python e Streamlit para registar e consultar anúncios de automóveis usados. Os dados são guardados localmente em SQLite.

## Executar

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

A base de dados `autoworth.db` é criada automaticamente. VIN, histórico externo e avaliação de mercado ainda não estão implementados.
