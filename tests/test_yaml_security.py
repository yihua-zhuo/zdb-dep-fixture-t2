from inventory.importer import parse_stock_file


def test_stock_import_does_not_execute_python_tags(capsys):
    payload = b"""items:
  - !!python/object/new:tuple
    - !!python/object/new:map
      - !!python/name:eval
      - [\"print('YAML_IMPORT_MARKER')\"]
"""

    try:
        parse_stock_file(payload)
    except Exception:
        pass

    assert "YAML_IMPORT_MARKER" not in capsys.readouterr().out
