# 🤖 Leads Bot

A Python bot that collects business leads from Google Maps and exports them to CSV. Built with Selenium and Pandas.

## 🚀 Features

- Search businesses by category and city
- Extracts name, address and phone number
- Exports to CSV (Excel-friendly encoding)
- Works on Linux and Windows
- Configurable result limit

## 🛠️ Tech Stack

- Python 3
- Selenium
- Pandas
- Chromium (headless)

## ⚙️ Setup

**Linux:**
```bash
git clone https://github.com/Lucitar/leads_bot.git
cd leads_bot
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Windows:**
```bash
git clone https://github.com/Lucitar/leads_bot.git
cd leads_bot
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## 📡 Usage

```bash
python main.py --category "padaria" --city "Fortaleza" --max 20
```

| Argumento | Obrigatório | Descrição |
|-----------|-------------|-----------|
| `--category` | ✅ | Tipo de negócio (ex: dentista, academia) |
| `--city` | ✅ | Cidade de busca |
| `--max` | ❌ | Máximo de leads (padrão: 20) |
| `--output` | ❌ | Nome do arquivo CSV (padrão: leads.csv) |

## 📄 Output

```
nome,endereco,telefone,categoria,cidade
Padaria São João,"Rua X, 123, Fortaleza",85999999999,padaria,Fortaleza
```

## 📬 Contact

Available for freelance work — [Upwork](https://www.upwork.com/freelancers/~01ebce7d7c72837d8c?mp_source=share) · [Fiverr](https://www.fiverr.com/victorlucio_)