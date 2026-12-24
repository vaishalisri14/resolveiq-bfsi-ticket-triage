from main import classify_ticket

def test_fraud_concern():
    assert classify_ticket("A payment I did not make appeared on my statement") == "Fraud concern"


def test_cards():
    assert classify_ticket("My card was declined while travelling abroad") == "Cards"

def test_loans():
    assert classify_ticket("I need to change my loan repayment date") == "Loans"

def test_accounts():
    assert classify_ticket("I cannot log in to my account") == "Accounts"


def test_personal_info():
    assert classify_ticket("How do I update my address?") == "Personal info"


def test_general():
    assert classify_ticket("What are your branch opening hours?") == "General"

def test_fraud_wins_over_card():
    assert classify_ticket("A card payment I did not make appeared on my statement") == "Fraud concern"