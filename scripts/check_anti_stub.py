#!/usr/bin/env python3
"""
Script deterministico Anti-Casca-Oca (Chave 1 Mecanica).
Varre o projeto em busca de stubs, placeholders, controles mortos, z-index arbitrario e pendencias no app-manifest.json.
Retorna exit code 0 se limpo, 1 se encontrar bloqueadores, ou 2 se --root for invalido.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

IGNORED_DIRS = {
    ".git",
    "node_modules",
    ".next",
    ".nuxt",
    ".svelte-kit",
    "dist",
    "build",
    "out",
    "coverage",
    ".turbo",
    ".cache",
    "__pycache__",
    ".venv",
    "venv",
}

SCAN_EXTS = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".vue", ".svelte", ".html", ".css"}

STUB_PATTERNS = [
    ("STUB_MARKER", re.compile(r"(?:(?://|/\*|#|<!--)\s*(?:TODO|FIXME|XXX|HACK)\b|^\s*(?:TODO|FIXME)\s*:)")),
    ("COMING_SOON", re.compile(r"(?:\b(?:coming\s+soon|not\s+implemented|implementar\s+depois|em\s+constru[cç][aã]o)\b|(?:p[aá]gina|recurso|funcionalidade|m[oó]dulo|se[cç][aã]o)\s+em\s+breve\b|>\s*em\s+breve\s*<)", re.IGNORECASE)),
    ("PLACEHOLDER_TEXT", re.compile(r"(?:\blorem\s+ipsum\b|\[(?:TBD|INSERIR[^\]]*|PREENCHER[^\]]*)\])", re.IGNORECASE)),
    ("DEAD_ONCLICK", re.compile(r"(?:on:?Click\s*=\s*\{\s*(?:(?:\([^)]*\)|[A-Za-z_$][\w$]*)\s*=>\s*(?:\{\s*(?:return\s*;?\s*)?\}|null|undefined)|function\s*\([^)]*\)\s*\{\s*(?:return\s*;?\s*)?\})\s*\}|(?:@click|v-on:click|onclick)\s*=\s*[\"']\s*(?:(?:\([^)]*\)|[A-Za-z_$][\w$]*)\s*=>\s*(?:\{\s*(?:return\s*;?\s*)?\}|null|undefined)|(?:return\s+(?:false|;)?|void\s*\(\s*0\s*\))?;?)?\s*[\"'])", re.IGNORECASE)),
    ("DEAD_CONSOLE_HANDLER", re.compile(r"(?:on:?(?:Click|Submit|Change)\s*=\s*\{\s*(?:\([^)]*\)|[A-Za-z_$][\w$]*)\s*=>\s*(?:\{\s*)?(?:console\.log|alert)\s*\(|(?:@(?:click|submit|change)|v-on:(?:click|submit|change)|on(?:click|submit|change))\s*=\s*[\"'][^\"']*(?:console\.log|alert)\s*\()", re.IGNORECASE)),
    ("DEAD_LISTENER", re.compile(r"addEventListener\s*\(\s*[\"'](?:click|submit|change)[\"']\s*,\s*(?:(?:\([^)]*\)|[A-Za-z_$][\w$]*)\s*=>\s*(?:\{\s*(?:return\s*;?\s*)?\}|(?:\{\s*)?(?:console\.log|alert)\s*\(|null|undefined)|function\s*\([^)]*\)\s*\{\s*(?:(?:return\s*;?\s*)|(?:console\.log|alert)\s*\([^)]*\)\s*;?\s*)?\})", re.IGNORECASE)),
    ("DEAD_HREF", re.compile(r'href\s*=\s*["\'](?:#|javascript:void\(0\)|javascript:;)?["\']')),
    ("MAGIC_Z_INDEX", re.compile(r"(?:z-\[\s*(?:9{3,}|[1-9]\d{4,})\s*\]|(?:z-index|zIndex)\s*:\s*(?:9{3,}|[1-9]\d{4,})\b)")),
]


def scan_files(root: Path) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in IGNORED_DIRS for part in path.relative_to(root).parts):
            continue
        if path.suffix.lower() not in SCAN_EXTS:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        rel = str(path.relative_to(root))
        for line_no, line in enumerate(text.splitlines(), start=1):
            for rule, pattern in STUB_PATTERNS:
                if pattern.search(line):
                    findings.append(
                        {
                            "rule": rule,
                            "file": rel,
                            "line": line_no,
                            "snippet": line.strip()[:140],
                        }
                    )
    return findings


def scan_manifest(manifest_path: Path, strict: bool) -> list[dict[str, object]]:
    issues: list[dict[str, object]] = []
    if not manifest_path.exists():
        issues.append({"rule": "MANIFEST_MISSING", "file": str(manifest_path), "detail": "Arquivo de manifesto nao encontrado."})
        return issues
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        issues.append({"rule": "MANIFEST_INVALID", "file": str(manifest_path), "detail": str(exc)})
        return issues

    if not isinstance(data, dict):
        issues.append({"rule": "MANIFEST_INVALID", "file": str(manifest_path), "detail": "Raiz do manifesto deve ser um objeto JSON."})
        return issues

    allowed = {"APROVADO"} if strict else {"APROVADO", "PRONTO_PARA_AUDITORIA"}

    rotas = data.get("rotas", [])
    if not isinstance(rotas, list):
        issues.append({"rule": "MANIFEST_INVALID", "file": str(manifest_path), "detail": "Campo 'rotas' deve ser uma lista."})
        rotas = []
    elif strict and not rotas:
        issues.append({"rule": "MANIFEST_INCOMPLETO", "file": str(manifest_path), "detail": "Campo 'rotas' ausente ou vazio em modo --strict-manifest."})

    for idx, rota in enumerate(rotas, start=1):
        if not isinstance(rota, dict):
            issues.append({"rule": "MANIFEST_INVALID", "file": str(manifest_path), "detail": f"Item {idx} de 'rotas' deve ser um objeto."})
            continue
        status = str(rota.get("status", "PENDENTE")).upper()
        if status not in allowed:
            issues.append(
                {
                    "rule": "ROTA_INCOMPLETA",
                    "file": str(manifest_path),
                    "detail": f"Rota {rota.get('caminho', '?')} com status {status}.",
                }
            )

    fatias = data.get("fatias_verticais", [])
    if not isinstance(fatias, list):
        issues.append({"rule": "MANIFEST_INVALID", "file": str(manifest_path), "detail": "Campo 'fatias_verticais' deve ser uma lista."})
        fatias = []
    elif strict and not fatias:
        issues.append({"rule": "MANIFEST_INCOMPLETO", "file": str(manifest_path), "detail": "Campo 'fatias_verticais' ausente ou vazio em modo --strict-manifest."})

    for idx, fatia in enumerate(fatias, start=1):
        if not isinstance(fatia, dict):
            issues.append({"rule": "MANIFEST_INVALID", "file": str(manifest_path), "detail": f"Item {idx} de 'fatias_verticais' deve ser um objeto."})
            continue
        status = str(fatia.get("status", "PENDENTE")).upper()
        if status not in allowed:
            issues.append(
                {
                    "rule": "FATIA_INCOMPLETA",
                    "file": str(manifest_path),
                    "detail": f"Fatia {fatia.get('id', '?')} ({fatia.get('nome', '')}) com status {status}.",
                }
            )
        if strict:
            ch1 = str(fatia.get("chave_1_mecanica", "PENDENTE")).upper()
            ch2 = str(fatia.get("chave_2_auditor_cego", "PENDENTE")).upper()
            if ch1 != "APROVADO" or ch2 != "APROVADO":
                issues.append(
                    {
                        "rule": "FATIA_CHAVE_NAO_APROVADA",
                        "file": str(manifest_path),
                        "detail": f"Fatia {fatia.get('id', '?')} com chave_1_mecanica={ch1} e chave_2_auditor_cego={ch2}.",
                    }
                )

    if strict:
        auditoria = data.get("auditoria_cega", {})
        if not isinstance(auditoria, dict):
            issues.append({"rule": "MANIFEST_INVALID", "file": str(manifest_path), "detail": "Campo 'auditoria_cega' deve ser um objeto."})
        else:
            veredito = str(auditoria.get("veredito", "PENDENTE")).upper()
            bloqueadores = auditoria.get("bloqueadores_abertos", [])
            if not isinstance(bloqueadores, list):
                issues.append({"rule": "MANIFEST_INVALID", "file": str(manifest_path), "detail": "Campo 'bloqueadores_abertos' deve ser uma lista."})
            elif veredito != "APROVADO" or bloqueadores:
                issues.append(
                    {
                        "rule": "CHAVE_2_NAO_APROVADA",
                        "file": str(manifest_path),
                        "detail": f"Auditoria cega com veredito={veredito} e {len(bloqueadores)} bloqueador(es) aberto(s).",
                    }
                )

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Verifica stubs, placeholders, controles mortos, z-index arbitrario e status do app-manifest.json.")
    parser.add_argument("--root", default=".", help="Diretorio raiz do projeto.")
    parser.add_argument("--manifest", default="", help="Caminho opcional para app-manifest.json.")
    parser.add_argument("--strict-manifest", action="store_true", help="Exige status APROVADO e Chave 2 aprovada.")
    parser.add_argument("--json", action="store_true", help="Imprime saida em JSON.")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not root.exists() or not root.is_dir():
        msg = f"Diretorio --root inexistente ou invalido: {args.root}"
        if args.json:
            print(json.dumps({"ok": False, "error": msg}, ensure_ascii=False, indent=2))
        else:
            print(f"ERROR: {msg}", file=sys.stderr)
        return 2

    code_findings = scan_files(root)
    manifest_issues: list[dict[str, object]] = []
    if args.manifest:
        mpath = Path(args.manifest)
        if not mpath.is_absolute() and not mpath.exists() and (root / mpath).exists():
            mpath = root / mpath
        manifest_issues = scan_manifest(mpath, args.strict_manifest)
    total = len(code_findings) + len(manifest_issues)

    if args.json:
        print(json.dumps({"ok": total == 0, "total": total, "code_findings": code_findings, "manifest_issues": manifest_issues}, ensure_ascii=False, indent=2))
    else:
        if total == 0:
            print("PASS: zero stubs, zero controles mortos e manifesto consistente.")
        else:
            print(f"FAIL: {total} pendencia(s) encontrada(s):")
            for item in code_findings:
                print(f"  - [{item['rule']}] {item['file']}:{item['line']} -> {item['snippet']}")
            for item in manifest_issues:
                print(f"  - [{item['rule']}] {item['file']} -> {item['detail']}")

    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
