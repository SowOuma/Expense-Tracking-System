from Backend import db_helper
import os
import pytest
import sys

import logging


#create a custom logger
logger  = logging.getLogger('my_logger')

#configure the custom logger

logging.setLevel(logging.DEBUG)

file_handler= logging.FileHandler('my_app.log')
formatter= logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)


def test_fetch_expenses_for_date_aug_15():
    expenses = db_helper.fetch_expenses_for_date("2024-08-15")
    assert len(expenses) == 1
    assert expenses[0]['amount'] == 10.0
    assert expenses[0]['category'] == 'Shopping'
    assert expenses[0]['notes'] == 'Bought potatoes '
    
    
def test_fetch_expenses_for_invalid_date():
    expenses = db_helper.fetch_expenses_for_date("2024-13-40")
    assert len(expenses) == 0
    

def test_fetch_expense_summary_invalalid_range():
    summary = db_helper.fetch_expense_summary("2024-08-32", "2024-08-40")
    assert len(summary) == 0