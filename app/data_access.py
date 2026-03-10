import json

from app.data import REGIONS, PRODUCTS
from app.schemas import ProductSchema


class Data_Access:

    def run(self):
        region = self.choice_region()
        product, product_list = self.choice_product(region)
        answer = self.ask_for_application(product)

        if answer == 'n':
            product = self.low_price_product(product, product_list)
            answer = self.ask_for_application(product)

        if answer == 'y':
            self.make_application(product)

    def output_print(self, data: list) -> str:
        output_string = ''
        i = 0
        for item in data:
            st = f'{i} - {item} \n'
            output_string += st
            i += 1
        return output_string

    def choice_region(self,) -> str:
        output_string = self.output_print(REGIONS)
        print(
            'Выберите регион:\n',
            output_string
        )
        region_id = int(input())
        region = REGIONS[region_id]
        return region

    def choice_product(
            self, region: str
    ) -> tuple[ProductSchema, list[ProductSchema]]:

        products_list = []
        for product in PRODUCTS:
            products_list.append(
                ProductSchema(
                    name=product['name'],
                    category=product['category'],
                    price=product['region-price'][region]
                )
            )
        output_string = self.output_print(products_list)
        print(
            'Выберите продукт:\n'
            f'{output_string}'
        )
        product_id = int(input())
        return products_list[product_id], products_list

    def low_price_product(self, product: ProductSchema,
                          products_list: list) -> ProductSchema:
        low_price_product = product
        for prd in products_list:

            if prd.category == product.category:
                if low_price_product.price > prd.price:
                    low_price_product = prd

        if low_price_product == product:
            low_price_product.price = low_price_product.price * 0.95
        return low_price_product

    def make_application(self, product: ProductSchema) -> None:
        with open('application.json', 'w', encoding='utf-8') as file:
            js_product = product.model_dump()
            json.dump(js_product, file, indent=2, ensure_ascii=False)

    def ask_for_application(self, product: ProductSchema) -> str:
        print(
            f'{product}\n'
            'Оформляем заявку? (y/n)'
        )
        answer = input()
        return answer
