contacts = {
    "Ali": "03001234567",
    "Ahmad": "03111234567"
}

assert "Ali" in contacts
assert contacts["Ali"] == "03001234567"
assert len(contacts) == 2

print("All tests passed!")