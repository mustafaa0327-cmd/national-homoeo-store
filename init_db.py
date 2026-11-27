"""
Database initialization script for National Homoeo Store, Raichur.
Creates tables and seeds sample approved placeholder medicines.
"""

from database import init_database, get_db_connection

def seed_sample_medicines():
    """
    Seeds initial placeholder catalogue entries.
    Adheres strictly to clinical neutrality:
    - NO treatment claims
    - NO dosage instructions
    - NO claims of curing conditions
    - Only botanical/chemical names, categories, forms, and stock status
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    # Check if medicines table already has records
    cursor.execute("SELECT COUNT(*) AS count FROM medicines")
    count = cursor.fetchone()['count']

    if count == 0:
        placeholder_medicines = [
            (
                "Arnica Montana",
                "Dilutions & Mother Tinctures",
                "30C, 200C, 1M, Mother Tincture (Q)",
                "₹ [Price on Inquiry]",
                "In Stock",
                "Authentic homoeopathic single remedy preparation sourced from licensed manufacturers."
            ),
            (
                "Calendula Officinalis",
                "Mother Tinctures",
                "Mother Tincture (Q) / External Dressing",
                "₹ [Price on Inquiry]",
                "In Stock",
                "Pure homoeopathic herbal mother tincture prepared to pharmacopoeia standards."
            ),
            (
                "Nux Vomica",
                "Dilutions",
                "30C, 200C, 1M",
                "₹ [Price on Inquiry]",
                "In Stock",
                "Standard homoeopathic dilution. Available in liquid dilutions and medicated globules."
            ),
            (
                "Calcarea Phosphorica",
                "Biochemic Salts",
                "3X, 6X, 12X Tablets",
                "₹ [Price on Inquiry]",
                "In Stock",
                "Schuessler Biochemic tissue salt tablet preparation."
            ),
            (
                "Ferrum Phosphoricum",
                "Biochemic Salts",
                "3X, 6X, 12X Tablets",
                "₹ [Price on Inquiry]",
                "In Stock",
                "Essential biochemic tissue salt preparation."
            ),
            (
                "Rhus Toxicodendron",
                "Dilutions",
                "30C, 200C",
                "₹ [Price on Inquiry]",
                "In Stock",
                "Standard homoeopathic dilution available in sealed vials."
            ),
            (
                "Bio-Combination No. 1 - 28",
                "Bio-Combinations",
                "Tablets",
                "₹ [Price on Inquiry]",
                "Available on Order",
                "Recognized biochemic combination formulations. Specific numbers available upon inquiry."
            ),
            (
                "Berberis Aquifolium",
                "Mother Tinctures",
                "Mother Tincture (Q)",
                "₹ [Price on Inquiry]",
                "In Stock",
                "Standard herbal mother tincture."
            ),
            (
                "Chamomilla",
                "Dilutions",
                "30C, 200C",
                "₹ [Price on Inquiry]",
                "In Stock",
                "Traditional homoeopathic preparation."
            ),
            (
                "Aconitum Napellus",
                "Dilutions",
                "30C, 200C",
                "₹ [Price on Inquiry]",
                "In Stock",
                "Standard homoeopathic preparation."
            )
        ]

        cursor.executemany("""
            INSERT INTO medicines (name, category, potency_form, price, availability, description)
            VALUES (?, ?, ?, ?, ?, ?)
        """, placeholder_medicines)

        conn.commit()
        print(f"Successfully seeded {len(placeholder_medicines)} placeholder medicines into the catalogue.")
    else:
        print(f"Medicines table already contains {count} items. Skipping seed.")

    conn.close()

if __name__ == '__main__':
    print("Initializing SQLite database for National Homoeo Store, Raichur...")
    init_database()
    print("Database tables created successfully.")
    seed_sample_medicines()
    print("Database setup complete!")
