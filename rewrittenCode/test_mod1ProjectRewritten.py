'''

This code is the unit testing code for mod1ProjectRewritten.py.

'''

import unittest
from unittest.mock import patch
import mod1ProjectRewritten

# ==================================================================


class testInputMethods(unittest.TestCase):

    # TEST GETITEMNAME FUNCTION NORMAL
    @patch("builtins.input", return_value="Case of Pop")
    def test_getItemName(self, mock_input):

        itemName = mod1ProjectRewritten.getItemName()
        self.assertEqual(itemName, "Case of Pop")

    # TEST GETITEMNAME FUNCTION OVER LENGTH
    @patch("builtins.input", side_effect=["a"*51, "Case of Pop"])
    def test_getItemNameLong(self, mock_input):

        mod1ProjectRewritten.getItemName()
        self.assertEqual(mock_input.call_count, 2)

    # TEST GETITEMNAME FUNCTION UNDER LENGTH
    @patch("builtins.input", side_effect=["", "Case of Pop"])
    def test_getItemNameShort(self, mock_input):

        mod1ProjectRewritten.getItemName()
        self.assertEqual(mock_input.call_count, 2)

# ==================================================================

    # TEST GETITEMPRICE FUNCTION NORMAL
    @patch("builtins.input", return_value="5.98")
    def test_getItemPrice(self, mock_input):

        itemPrice = mod1ProjectRewritten.getItemPrice()
        self.assertEqual(itemPrice, 5.98)

    # TEST GETITEMPRICE FUNCTION OVER MAX
    @patch("builtins.input", side_effect=["10000.50", "9999.99"])
    def test_getItemPriceMax(self, mock_input):

        mod1ProjectRewritten.getItemPrice()
        self.assertEqual(mock_input.call_count, 2)

    # TEST GETITEMPRICE FUNCTION NEGATIVE
    @patch("builtins.input", side_effect=["-999.99", "0", "1.50"])
    def test_getItemPriceNegative(self, mock_input):

        mod1ProjectRewritten.getItemPrice()
        self.assertEqual(mock_input.call_count, 3)

    # TEST GETITEMPRICE FUNCTION STRING
    @patch("builtins.input", side_effect=["A string", "1.50"])
    def test_getItemPriceString(self, mock_input):

        mod1ProjectRewritten.getItemPrice()
        self.assertEqual(mock_input.call_count, 2)

# ==================================================================

    # TEST GETITEMQUANTITY FUNCTION NORMAL
    @patch("builtins.input", return_value="2")
    def test_getItemQuantity(self, mock_input):

        itemQuantity = mod1ProjectRewritten.getItemQuantity()
        self.assertEqual(itemQuantity, 2)

    # TEST GETITEMQUANTITY FUNCTION OVER MAX
    @patch("builtins.input", side_effect=["10001", "9999"])
    def test_getItemQuantityMax(self, mock_input):

        mod1ProjectRewritten.getItemQuantity()
        self.assertEqual(mock_input.call_count, 2)

    # TEST GETITEMQUANTITY FUNCTION NEGATIVE
    @patch("builtins.input", side_effect=["-2", "0", "2"])
    def test_getItemQuantityNegative(self, mock_input):

        mod1ProjectRewritten.getItemQuantity()
        self.assertEqual(mock_input.call_count, 3)

    # TEST GETITEMQUANTITY FUNCTION STRING
    @patch("builtins.input", side_effect=["A string", "2"])
    def test_getItemQuantityString(self, mock_input):

        mod1ProjectRewritten.getItemQuantity()
        self.assertEqual(mock_input.call_count, 2)

# ==================================================================

    # TEST GETCUSTOMERNAME FUNCTION NORMAL
    @patch("builtins.input", return_value="Bobby Bearcat")
    def test_getCustomerName(self, mock_input):

        customerName = mod1ProjectRewritten.getCustomerName()
        self.assertEqual(customerName, "Bobby Bearcat")

    # TEST GETCUSTOMERNAME FUNCTION OVER MAX
    @patch("builtins.input", side_effect=["Bobby Bearcat"*10, "Bobby Bearcat"])
    def test_getCustomerNameMax(self, mock_input):

        mod1ProjectRewritten.getCustomerName()
        self.assertEqual(mock_input.call_count, 2)

    # TEST GETCUSTOMERNAME FUNCTION 0
    @patch("builtins.input", side_effect=["", "Bobby Bearcat"])
    def test_getCustomerNameMin(self, mock_input):

        mod1ProjectRewritten.getCustomerName()
        self.assertEqual(mock_input.call_count, 2)

# ==================================================================

    # TEST GETCUSTOMERADDRESS FUNCTION NORMAL
    @patch("builtins.input", return_value="514 University Dr. Maryville MO 64468")
    def test_getCustomerAddress(self, mock_input):

        customerAddress = mod1ProjectRewritten.getCustomerAddress()
        self.assertEqual(customerAddress, "514 University Dr. Maryville MO 64468")

    # TEST GETCUSTOMERADDRESS FUNCTION OVER MAX
    @patch("builtins.input", side_effect=["514 University Dr. Maryville MO 64468"*10, "514 University Dr. Maryville MO 64468"])
    def test_getCustomerAddressMax(self, mock_input):

        mod1ProjectRewritten.getCustomerAddress()
        self.assertEqual(mock_input.call_count, 2)

    # TEST GETCUSTOMERADDRESS FUNCTION 0
    @patch("builtins.input", side_effect=["", "514 University Dr. Maryville MO 64468"])
    def test_getCustomerAddressMin(self, mock_input):

        mod1ProjectRewritten.getCustomerAddress()
        self.assertEqual(mock_input.call_count, 2)

# ==================================================================

    # TEST THE GETTOTAL FUNCTION
    def test_getTotal(self):

        total = mod1ProjectRewritten.getTotal(5.00, 2)
        self.assertEqual(total, 10.52)

# ==================================================================

    # TEST MAIN FUNCTION NO SUPER SHOPPER
    @patch("builtins.input", side_effect=["Case of Pop", "5.98", "2", "Bobby Bearcat", "514 University Dr. Maryville MO 64468", ""])
    def test_main(self, mock_input):

        mod1ProjectRewritten.main()
        self.assertEqual(mock_input.call_count, 6)

    # TEST MAIN FUNCTION YES SUPER SHOPPER
        @patch("builtins.input", side_effect=["Case of Pop", "5.98", "250", "Bobby Bearcat", "514 University Dr. Maryville MO 64468", ""])
        def test_mainSuperShopper(self, mock_input):
    
            mod1ProjectRewritten.main()
            self.assertEqual(mock_input.call_count, 6)

# ==================================================================


if __name__ == "__main__":
    unittest.main()
