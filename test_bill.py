import unittest
from unittest.mock import patch
from shopping_list import ShoppingList

class TestShoppingList(unittest.TestCase):

    def test_add_item_valid(self):
        cart = ShoppingList()
        cart.add_item("Хлеб", 50.0)
        self.assertEqual(len(cart.items), 1)
        self.assertEqual(cart.items[0]["item"], "Хлеб")
        self.assertEqual(cart.items[0]["price"], 50.0)

    def test_add_item_negative_price(self):
        cart = ShoppingList()
        with self.assertRaises(ValueError) as context:
            cart.add_item("Молоко", -30.0)
        self.assertEqual(str(context.exception), "Цена не может быть отрицательной")

    def test_calculate_total(self):
        cart = ShoppingList()
        cart.add_item("Хлеб", 50.0)
        cart.add_item("Молоко", 80.0)
        cart.add_item("Сыр", 200.0)
        self.assertEqual(cart.calculate_total(), 330.0)

    @patch('builtins.print')
    def test_print_receipt(self, mock_print):
        cart = ShoppingList()
        cart.add_item("Хлеб", 50.0)
        cart.add_item("Молоко", 80.0)
        receipt = cart.print_receipt()
        self.assertIn("Хлеб", receipt)
        self.assertIn("Молоко", receipt)
        self.assertIn("130.0", receipt)
        mock_print.assert_called_once_with(receipt)

    @patch('builtins.print')
    def test_print_empty_receipt(self, mock_print):
        cart = ShoppingList()
        receipt = cart.print_receipt()
        self.assertEqual(receipt, "Список покупок пуст")
        mock_print.assert_called_once_with("Список покупок пуст")

if __name__ == '__main__':
    unittest.main()