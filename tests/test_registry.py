import pytest

from python_hub.core.errors import DuplicateToolError, ToolNotFoundError
from python_hub.plugins.contracts import ToolMetadata, ToolResult
from python_hub.plugins.registry import ToolRegistry


class ExampleTool:
    metadata = ToolMetadata(
        id="example.echo",
        name="Example Echo",
        description="A test adapter.",
        category_id="automation",
        permissions=("filesystem.read",),
    )

    def execute(self, context, parameters):
        return ToolResult(success=True, message="ok")


def test_register_and_get_tool() -> None:
    registry = ToolRegistry()
    tool = ExampleTool()
    registry.register(tool)
    assert registry.get("example.echo") is tool
    assert registry.ids() == ("example.echo",)


def test_duplicate_tool_is_rejected() -> None:
    registry = ToolRegistry()
    registry.register(ExampleTool())
    with pytest.raises(DuplicateToolError):
        registry.register(ExampleTool())


def test_missing_tool_raises_domain_error() -> None:
    with pytest.raises(ToolNotFoundError):
        ToolRegistry().get("missing.tool")


def test_register_many_is_atomic() -> None:
    registry = ToolRegistry()
    registry.register(ExampleTool())

    class AnotherTool(ExampleTool):
        metadata = ToolMetadata(
            id="example.another",
            name="Another",
            description="Another test adapter.",
            category_id="automation",
        )

    with pytest.raises(DuplicateToolError):
        registry.register_many([AnotherTool(), ExampleTool()])
    assert registry.ids() == ("example.echo",)


def test_list_can_filter_by_category_and_permission() -> None:
    registry = ToolRegistry()

    class StorageTool(ExampleTool):
        metadata = ToolMetadata(
            id="example.storage",
            name="Storage",
            description="A storage adapter.",
            category_id="storage",
            permissions=("filesystem.read", "filesystem.write"),
        )

    registry.register(ExampleTool())
    registry.register(StorageTool())

    assert registry.list(category_id="storage") == (registry.get("example.storage"),)
    assert registry.list(permission="filesystem.write") == (registry.get("example.storage"),)
    assert registry.list(category_id="automation", permission="filesystem.read") == (
        registry.get("example.echo"),
    )


def test_unregister_returns_tool_and_updates_registry() -> None:
    registry = ToolRegistry()
    tool = ExampleTool()
    registry.register(tool)

    assert registry.has("example.echo")
    assert registry.unregister("example.echo") is tool
    assert not registry.has("example.echo")
    assert registry.ids() == ()


def test_unregister_unknown_tool_raises_domain_error() -> None:
    with pytest.raises(ToolNotFoundError):
        ToolRegistry().unregister("missing.tool")


def test_has_returns_false_for_unknown_tool() -> None:
    assert not ToolRegistry().has("missing.tool")
