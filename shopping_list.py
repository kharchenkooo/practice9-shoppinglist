class ShoppingList:

    def __init__(self):
        self.items = []

    def add_item(self, item: str, price: float) -> None:
        if price < 0:
            raise ValueError("Цена не может быть отрицательной")

        if not item.strip():
            raise ValueError("Название товара не может быть пустым")

        self.items.append({"item": item, "price": price})

    def calculate_total(self) -> float:
        total = sum(item["price"] for item in self.items)
        return round(total, 2)

    def print_receipt(self) -> str:
        if not self.items:
            receipt = "Список покупок пуст"
            print(receipt)
            return receipt

        receipt_lines = ["Чек покупок:"]
        for i, item in enumerate(self.items, 1):
            receipt_lines.append(f"{i}. {item['item']}: {item['price']} руб.")

        receipt_lines.append(f"Итого: {self.calculate_total()} руб.")
        receipt = "\n".join(receipt_lines)

        print(receipt)
        return receipt

    def clear_list(self) -> None:
        self.items.clear()
        print("Список покупок очищен")