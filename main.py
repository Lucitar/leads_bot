import argparse
from scraper import collect_leads, save_csv


def main():
    parser = argparse.ArgumentParser(description="Bot de coleta de leads no Google Maps")
    parser.add_argument("--category", required=True, help="Ex: restaurante, academia, dentista")
    parser.add_argument("--city", required=True, help="Ex: Fortaleza, São Paulo")
    parser.add_argument("--max", type=int, default=20, help="Máximo de leads (padrão: 20)")
    parser.add_argument("--output", default="leads.csv", help="Nome do arquivo CSV")
    args = parser.parse_args()

    print(f"🔍 Buscando {args.max} leads de '{args.category}' em '{args.city}'...")
    leads = collect_leads(args.category, args.city, args.max)
    save_csv(leads, args.output)


if __name__ == "__main__":
    main()