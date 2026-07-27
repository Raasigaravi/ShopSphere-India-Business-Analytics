from customers import generate_customers
from products import generate_products
from sellers import generate_sellers

print("Generating customers...")
customers = generate_customers()
customers.to_csv("../dataset/customers.csv", index=False)

print("Generating products...")
products = generate_products()
products.to_csv("../dataset/products.csv", index=False)

print("Generating sellers...")
sellers = generate_sellers()
sellers.to_csv("../dataset/sellers.csv", index=False)

print("\nAll datasets created successfully!\n")

print(f"Customers : {len(customers)}")
print(f"Products  : {len(products)}")
print(f"Sellers   : {len(sellers)}")