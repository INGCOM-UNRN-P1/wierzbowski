"""Construcción del grafo de dependencias de inclusión y detección de ciclos."""

import re
from pathlib import Path
from typing import Dict, List, Set
from wierzbowski.core.masking import enmascarar_bloques_inactivos
from wierzbowski.core.models import HeaderNode, CircularDependency

INCLUDE_PATTERN = re.compile(r'^\s*#\s*include\s+(["<])([^">]+)[">]', re.MULTILINE)


def extract_includes(file_content: str, incluir_sistema: bool = True) -> List[str]:
    """Extrae los archivos incluidos en un fuente C o H usando `yutani.ts_queries`.

    Ignora `#include` dentro de comentarios o de un bloque `#if 0`. Con
    `incluir_sistema=False` se omiten también `#include <...>`.
    """
    try:
        from yutani.ts_queries import ejecutar_consulta, texto_nodo

        matches = ejecutar_consulta(file_content, "(preproc_include path: (_) @path)", filtrar_if0=True)
        resultado: List[str] = []
        for match in matches:
            for nodo in match.get("path", []):
                crudo = texto_nodo(nodo).strip()
                if crudo.startswith('"') and crudo.endswith('"') and len(crudo) >= 2:
                    resultado.append(crudo[1:-1])
                elif incluir_sistema and crudo.startswith("<") and crudo.endswith(">") and len(crudo) >= 2:
                    resultado.append(crudo[1:-1])
        return resultado
    except ImportError:
        encontrados = INCLUDE_PATTERN.findall(enmascarar_bloques_inactivos(file_content))
        return [nombre for delim, nombre in encontrados if incluir_sistema or delim == '"']


def build_dependency_graph(directory: Path) -> Dict[str, HeaderNode]:
    """Construye el grafo de inclusión de cabeceras y fuentes del proyecto."""
    nodes: Dict[str, HeaderNode] = {}
    files = list(directory.glob("**/*.h")) + list(directory.glob("**/*.c"))

    for f in files:
        content = f.read_text(encoding="utf-8", errors="replace")
        includes = extract_includes(content, incluir_sistema=False)
        normalized_includes = []
        for inc in includes:
            if "/" not in inc and not inc.endswith((".h", ".hpp")):
                continue
            normalized_includes.append(Path(inc).name)

        nodes[f.name] = HeaderNode(
            file_path=str(f),
            file_name=f.name,
            includes=normalized_includes
        )

    return nodes


def detect_cycles(nodes: Dict[str, HeaderNode]) -> List[CircularDependency]:
    """Detecta ciclos en el grafo de dependencias utilizando DFS."""
    cycles: List[CircularDependency] = []
    visited: Set[str] = set()
    rec_stack: List[str] = []

    def dfs(node_name: str):
        visited.add(node_name)
        rec_stack.append(node_name)

        node = nodes.get(node_name)
        if node:
            for neighbor in node.includes:
                if neighbor in rec_stack:
                    # Ciclo encontrado
                    cycle_start = rec_stack.index(neighbor)
                    cycle_path = rec_stack[cycle_start:] + [neighbor]
                    desc = " ➔ ".join(cycle_path)
                    cycles.append(CircularDependency(cycle=cycle_path, description=desc))
                elif neighbor not in visited and neighbor in nodes:
                    dfs(neighbor)

        rec_stack.pop()

    for n in list(nodes.keys()):
        if n not in visited:
            dfs(n)

    return cycles
