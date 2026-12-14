
from app.services.part_import_service import (
    CSVImportError,
    DEFAULT_CSV_PATH,
    import_parts_from_csv,
)


def main():
    print("\nK'NEX AI Builder - CSV Import")
    print("--------------------------------")

    print(f"Bestand: {DEFAULT_CSV_PATH}")
    print()

    try:
        result = import_parts_from_csv()

        print(f"{result['total']} rijen verwerkt.")
        print(f"{result['inserted']} nieuwe onderdelen toegevoegd.")
        print(f"{result['updated']} bestaande onderdelen bijgewerkt.")

        print("\nImport succesvol voltooid!")

    except CSVImportError as error:
        print("\nImport mislukt!")
        print(error)


if __name__ == "__main__":
    main()
