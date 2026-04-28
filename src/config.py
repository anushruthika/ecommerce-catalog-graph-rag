import os

DATA_FOLDER = "data/samples"
MODEL = 'gemini-2.0-flash'

GRAPH_CONFIG = {
    # =========================
    # 🔹 NODE TYPES
    # =========================
    "allowed_nodes": [
        "Laptop",
        "Accessory",
        "Brand",
        "Category",
        "UseCase",
        "Processor",
        "RAM",
        "Storage",
        "OfferType"
    ],

    # =========================
    # 🔹 RELATIONSHIPS
    # (use structured triples for better graph)
    # =========================
    "allowed_relationships": [
        ("Laptop", "HAS_BRAND", "Brand"),
        ("Laptop", "HAS_CATEGORY", "Category"),
        ("Laptop", "USED_FOR", "UseCase"),
        ("Laptop", "HAS_PROCESSOR", "Processor"),
        ("Laptop", "HAS_RAM", "RAM"),
        ("Laptop", "HAS_STORAGE", "Storage"),

        ("Accessory", "HAS_BRAND", "Brand"),
        ("Accessory", "BELONGS_TO_CATEGORY", "Category"),
        ("Accessory", "HAS_OFFER", "OfferType"),

        # 🔥 most important for your use case
        ("Accessory", "COMPATIBLE_WITH", "Laptop")
    ],

    # =========================
    # 🔹 STRICT MODE
    # =========================
    "strict_mode": True,

    # =========================
    # 🔹 NODE PROPERTIES
    # =========================
    "node_properties": [
        "Product_ID",
        "Accessory_ID",
        "Model",
        "Price_Min_INR",
        "Price_Max_INR",
        "Base_Price_INR",
        "Discount_Percent",
        "Final_Price_INR"
    ],

    # =========================
    # 🔹 RELATIONSHIP PROPERTIES
    # =========================
    "relationship_properties": False,

    # =========================
    # 🔹 OTHER SETTINGS
    # =========================
    "ignore_tool_usage": False,

    # =========================
    # 🔹 INSTRUCTIONS (VERY IMPORTANT)
    # =========================
    "additional_instructions": """
    - Treat each laptop as a Laptop node using Product_ID.
    - Treat each accessory as an Accessory node using Accessory_ID.
    - Use 'COMPATIBLE_WITH' relationship between Accessory and Laptop using Linked_Laptop_IDs.
    - Extract Brand, Category, UseCase as separate nodes.
    - Ensure relationships follow the allowed schema strictly.
    - Do not invent new node types or relationships.
    """
}