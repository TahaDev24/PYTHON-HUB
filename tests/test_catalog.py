from python_hub.catalog.categories import get_categories, get_category, search_categories


def test_category_ids_are_unique_and_stable() -> None:
    categories = get_categories()
    ids = [item.id for item in categories]

    assert len(categories) >= 15
    assert len(ids) == len(set(ids))
    assert all(item.id == item.id.lower() for item in categories)


def test_category_lookup_normalizes_input() -> None:
    category = get_category("  CODE-QUALITY ")

    assert category is not None
    assert category.name == "Code Quality"


def test_unknown_category_returns_none() -> None:
    assert get_category("not-a-real-category") is None


def test_search_matches_identifier_name_and_description() -> None:
    assert [item.id for item in search_categories("CODE QUALITY")] == ["code-quality"]
    assert [item.id for item in search_categories("right-to-left")] == []
    assert [item.id for item in search_categories("deep learning")] == [
        "artificial-intelligence"
    ]


def test_search_requires_all_terms_and_preserves_catalog_order() -> None:
    results = search_categories("python tools")
    assert results == ()


def test_empty_search_returns_entire_catalog() -> None:
    assert search_categories("   ") == get_categories()
