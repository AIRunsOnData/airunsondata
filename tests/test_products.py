from airunsondata import PRODUCTS, installed


def test_every_product_is_installed():
    versions = installed()
    assert set(versions) == set(PRODUCTS)
    assert all(versions.values())
