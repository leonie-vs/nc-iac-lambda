from src.save_monster import lambda_handler

# Test 1
def test_returns_monster_specified_in_event():
    event = {
        "monster": "giant-badger"
    }
    result = lambda_handler(event, {})
    assert result['index'] == 'giant-badger'
    assert type(result) == dict

