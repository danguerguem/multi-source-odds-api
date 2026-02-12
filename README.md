# Odds Aggregator API (Template)

Estrutura baseada em camadas (ingestão -> processamento -> storage -> serviço -> API), pronta para evoluir para scraping real.

## Como rodar (Windows/PowerShell)
```powershell
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
uvicorn app.main:app --reload
```

## Endpoints
- `GET /health`
- `GET /jogos`

## Testes
```powershell
pytest
```

Gerado em 2026-02-11.
