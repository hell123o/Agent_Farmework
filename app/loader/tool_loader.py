import pkgutil
import importlib

from app.registry.tool_registry import ToolRegistry

import tools


class ToolLoader:

    @staticmethod
    def load():

        for _, module_name, _ in pkgutil.iter_modules(tools.__path__):

            module = importlib.import_module(
                f"tools.{module_name}"
            )

            if hasattr(module, "TOOL"):

                ToolRegistry.register(module.TOOL)