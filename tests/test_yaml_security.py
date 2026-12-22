import pytest
import yaml

from inventory.importer import parse_stock_file


def test_import_rejects_python_object_tags():
    data = b"items:\n  - sku: !!python/object/new:builtins.str [marker]\n    qty: 1\n"

    with pytest.raises(yaml.YAMLError):
        parse_stock_file(data)
