import os, json, pathlib
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SERVICE_KEY = os.getenv("SUPABASE_SERVICE_ROLE_KEY")

if not (SUPABASE_URL and SERVICE_KEY):
    raise SystemExit("Please set SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY in .env")

sb = create_client(SUPABASE_URL, SERVICE_KEY)

def run_sql_file(path):
    with open(path, "r", encoding="utf-8") as f:
        sql = f.read()
    # Run in SQL editor or via RPC; here we assume using pgsql connection is not available,
    # so we execute DDL pieces that PostgREST supports via /rest/v1/rpc isn't ideal.
    # As a workaround, print instructions and proceed to seed data.
    print(">>> Please paste sql/ddl_rls.sql into Supabase SQL editor and run it once.")
    return

def seed_products():
    sample = [
    {
        "id": "EIS-35743-10840",
        "name": "EIGER VISAYAS MEN SANDALS",
        "brand": "Eiger",
        "category": "Sandal Pria",
        "images": [
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/MTA-162043533/eiger_eiger_visayas_men_sandals_full03_uoprd9qx.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/91/MTA-162043533/eiger_eiger-visayas-men-sandals_full01.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/91/MTA-162043533/eiger_eiger-visayas-men-sandals_full06.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/91/MTA-162043533/eiger_eiger-visayas-men-sandals_full04.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/91/MTA-162043533/eiger_eiger-visayas-men-sandals_full03.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/91/MTA-162043533/eiger_eiger-visayas-men-sandals_full02.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/MTA-162043533/eiger_eiger_visayas_men_sandals_full01_8fj16tk.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/MTA-162043533/eiger_eiger_visayas_men_sandals_full02_jm8qebr4.jpg"
        ],
        "price": 160550.0,
        "discount": 5,
        "rating": 5.0,
        "review_count": 9,
        "sold_count": 22
    },
    {
        "id": "EIS-35743-10398",
        "name": "EIGER SATTLER SUNGLASSES",
        "brand": "Eiger",
        "category": "Kacamata Pria",
        "images": [
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/MTA-158982031/eiger_eiger_sattler_sunglasses_full01_qa4j7yho.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/101/MTA-158982031/eiger_eiger-sattler-sunglasses_full01.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/101/MTA-158982031/eiger_eiger-sattler-sunglasses_full02.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/101/MTA-158982031/eiger_eiger-sattler-sunglasses_full03.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/101/MTA-158982031/eiger_eiger-sattler-sunglasses_full04.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/101/MTA-158982031/eiger_eiger-sattler-sunglasses_full05.jpg"
        ],
        "price": 265050.0,
        "discount": 5,
        "rating": 5.0,
        "review_count": 2,
        "sold_count": 9
    },
    {
        "id": "EIS-35743-13121",
        "name": "EIGER RIVULET POUCH BAG 1A",
        "brand": "Eiger",
        "category": "Tas Selempang Pria",
        "images": [
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/105/MTA-182462397/eiger_eiger_rivulet_pouch_bag_1a_full02_i486k6lz.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/105/MTA-182462397/eiger_eiger_rivulet_pouch_bag_1a_full01_s1q70ccg.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/105/MTA-182462397/eiger_eiger_rivulet_pouch_bag_1a_full03_mjh7yza6.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/105/MTA-182462397/eiger_eiger_rivulet_pouch_bag_1a_full04_iewox3qf.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/105/MTA-182462397/eiger_eiger_rivulet_pouch_bag_1a_full05_ljpz8q1i.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/105/MTA-182462397/eiger_eiger_rivulet_pouch_bag_1a_full06_lvvjtvli.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/105/MTA-182462397/eiger_eiger_rivulet_pouch_bag_1a_full07_brqrt7s9.jpg",
        "https://www.static-src.com/wcsstore/Indraprastha/images/catalog/medium/catalog-image/105/MTA-182462397/eiger_eiger_rivulet_pouch_bag_1a_full08_upzy33yy.jpg"
        ],
        "price": 209000.0,
        "discount": 0,
        "rating": 0.0,
        "review_count": 0,
        "sold_count": 0
    }
    ]
    sb.table("products").upsert(sample).execute()
    print("Seeded products:", len(sample))

def create_admin(email: str, password: str):
    # Create or get user
    try:
        resp = sb.auth.admin.create_user({
            "email": email,
            "password": password,
            "email_confirm": True,
            "user_metadata": {},
            "app_metadata": {"role":"admin"}
        })
        user = resp.user
    except Exception as e:
        print("admin create_user error (maybe exists):", e)
        # Try to find user by email
        user = None
        try:
            users = sb.auth.admin.list_users()
            for u in users.data:
                if u.email == email:
                    user = u
                    break
        except Exception as e2:
            print("list_users error:", e2)
    if user:
        try:
            sb.auth.admin.update_user_by_id(user.id, {"app_metadata": {"role":"admin"}})
            print("Admin ensured with role=admin:", user.id)
        except Exception as e:
            print("update_user_by_id error:", e)

if __name__ == "__main__":
    print("== Seeding ==")
    run_sql_file(str(pathlib.Path(__file__).resolve().parents[1] / "sql" / "ddl_rls.sql"))
    # seed_products()
    # Change these credentials
    create_admin("kelompok8ecommerce@gmailot.com", "Ecommerce321#")
    print("Done")
