from python_hub.cli.app import main


def test_version_command(capsys) -> None:
    exit_code = main(["--version"])
    output = capsys.readouterr().out
    assert exit_code == 0
    assert "python-hub" in output


def test_catalog_json_command(capsys) -> None:
    exit_code = main(["catalog", "list", "--json"])
    output = capsys.readouterr().out
    assert exit_code == 0
    assert '"code-development"' in output
    assert '"documentation"' in output


def test_catalog_search_json_command(capsys) -> None:
    exit_code = main(["catalog", "search", "deep learning", "--json"])
    output = capsys.readouterr().out
    assert exit_code == 0
    assert '"artificial-intelligence"' in output
    assert '"code-quality"' not in output


def test_catalog_search_empty_result(capsys) -> None:
    exit_code = main(["catalog", "search", "no-such-domain"])
    output = capsys.readouterr().out
    assert exit_code == 0
    assert "No catalog categories matched" in output


def test_locales_command(capsys) -> None:
    exit_code = main(["locales"])
    output = capsys.readouterr().out
    assert exit_code == 0
    assert "English" in output
    assert "Persian" in output


def test_help_is_returned_without_a_command(capsys) -> None:
    exit_code = main([])
    output = capsys.readouterr().out
    assert exit_code == 0
    assert "usage:" in output


def test_catalog_show_returns_category_details(capsys) -> None:
    exit_code = main(["catalog", "show", "code-quality", "--json"])
    output = capsys.readouterr().out
    assert exit_code == 0
    assert '"id": "code-quality"' in output
    assert "maintainability" in output


def test_catalog_show_unknown_category_returns_error(capsys) -> None:
    exit_code = main(["catalog", "show", "not-real"])
    captured = capsys.readouterr()
    assert exit_code == 2
    assert "Unknown catalog category" in captured.err
