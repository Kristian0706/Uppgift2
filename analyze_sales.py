from collections import Counter
import csv
import os
import locale

def load_sales(filename):
    products = {}
    list_products = []

    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            product = row['Product']
            sales = float(row['Sales'])
            
            list_products.append(product)
            
            if product in products:
                products[product] += sales
            else:
                products[product] = sales
                
    return list_products, products
                

def analyze_sales_data(list_products, products):    
    # Mest sålda produkt (antal gånger den sålts)
    most_common_product = Counter(list_products).most_common(1)[0]
    
    # Mest lukrativa produkt (störst total försäljning)
    most_lucrative_product = max(products, key=products.get)
    
    print(f"Mest sålda produkt: {most_common_product[0]}, Antal: {most_common_product[1]}")
    print(f"Mest lukrativa produkt: \"{most_lucrative_product}\" med försäljning på {locale.currency(products[most_lucrative_product], grouping=True)}")


# Sätt språkinställning till svenska (Sverige) används för att skriva ut formaterad valuta
locale.setlocale(locale.LC_ALL, 'sv_SE.UTF-8')  

os.system('cls')
list_products, products = load_sales('sales_data.csv')
analyze_sales_data(list_products, products)
