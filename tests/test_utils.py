import logging
import os

from src.database_models import Coin, CoinCompletion, User
from src.utils import coin_to_dict, get_completion_status

if os.getenv("DB_LOGGING") == "on":
    logging.getLogger("peewee").addHandler(logging.StreamHandler())
    logging.getLogger("peewee").setLevel(logging.DEBUG)


def test_get_completion_status_returns_false_when_no_record_exists(full_database):
    testuser = User.get(User.username == "testuser")
    assemble = Coin.get(Coin.coin_name == "Assemble")

    assert get_completion_status(testuser, assemble) is False


def test_get_completion_status_returns_true_when_marked_complete(full_database):
    joe = User.get(User.username == "joe")
    assemble = Coin.get(Coin.coin_name == "Assemble")
    CoinCompletion.create(user=joe, coin=assemble, is_complete=True)

    assert get_completion_status(joe, assemble) is True


def test_get_completion_status_returns_true_for_a_non_joe_user_when_marked_complete(full_database):
    testuser = User.get(User.username == "testuser")
    assemble = Coin.get(Coin.coin_name == "Assemble")
    CoinCompletion.create(user=testuser, coin=assemble, is_complete=True)

    assert get_completion_status(testuser, assemble) is True


def test_get_completion_status_is_independent_per_user(full_database):
    joe = User.get(User.username == "joe")
    testuser = User.get(User.username == "testuser")
    assemble = Coin.get(Coin.coin_name == "Assemble")
    CoinCompletion.create(user=joe, coin=assemble, is_complete=True)

    assert get_completion_status(testuser, assemble) is False


def test_coin_to_dict_reflects_user_specific_completion_status(full_database):
    joe = User.get(User.username == "joe")
    testuser = User.get(User.username == "testuser")
    assemble = Coin.get(Coin.coin_name == "Assemble")
    CoinCompletion.create(user=joe, coin=assemble, is_complete=True)

    assert coin_to_dict(assemble, user=joe)["isComplete"] is True
    assert coin_to_dict(assemble, user=testuser)["isComplete"] is False


def test_coin_to_dict_returns_none_when_no_user_given(full_database):
    assemble = Coin.get(Coin.coin_name == "Assemble")

    assert coin_to_dict(assemble)["isComplete"] is None
