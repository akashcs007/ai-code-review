
import ast
from typing import Dict, Any

class ASTAnalyzer:
    def analyze(self, code: str) -> Dict[str, Any]:
        tree = ast.parse(code)

        functions = []
        classes = []
        imports = []

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                functions.append({
                    "name": node.name,
                    "args": [a.arg for a in node.args.args],
                    "lineno": node.lineno
                })

            if isinstance(node, ast.ClassDef):
                classes.append(node.name)

            if isinstance(node, ast.Import):
                for n in node.names:
                    imports.append(n.name)

        complexity = self._cyclomatic(tree)

        return {
            "functions": functions,
            "classes": classes,
            "imports": imports,
            "complexity": complexity
        }

    def _cyclomatic(self, tree):
        score = 1
        for node in ast.walk(tree):
            if isinstance(node, (ast.If, ast.For, ast.While, ast.And, ast.Or)):
                score += 1
        return score
