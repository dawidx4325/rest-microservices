# REST microservices (FastAPI): Products + Warehouse


Dwa niezależne serwisy (FastAPI), które komunikują się po HTTP. Serwis Magazynowy weryfikuje istnienie produktu, wołając Serwis Produktów.


## Wymagania
- Python 3.10+
- (Opcjonalnie) `make`


## Instalacja
```bash
python -m venv .venv
source .venv/bin/activate # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt