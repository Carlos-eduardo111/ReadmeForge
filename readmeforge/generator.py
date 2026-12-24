"""Interactive README generation with no third-party dependencies."""
from pathlib import Path
import re

TEXT = {
    "en": {
        "install": "Installation", "usage": "Usage", "features": "Features",
        "contributing": "Contributing", "license": "License",
        "install_body": "Add installation instructions here.",
        "usage_body": "Add examples showing how to use your project.",
        "features_body": "- Add your first feature here.",
        "contributing_body": "Contributions are welcome! Open an issue or submit a pull request.",
        "license_body": "Choose a license and add its terms to this repository.",
    },
    "pt": {
        "install": "Instalação", "usage": "Uso", "features": "Recursos",
        "contributing": "Como contribuir", "license": "Licença",
        "install_body": "Adicione aqui as instruções de instalação.",
        "usage_body": "Adicione exemplos de como usar seu projeto.",
        "features_body": "- Adicione aqui seu primeiro recurso.",
        "contributing_body": "Contribuições são bem-vindas! Abra uma issue ou envie um pull request.",
        "license_body": "Escolha uma licença e adicione seus termos a este repositório.",
    },
}


def _clean(value: str) -> str:
    """Trim whitespace and remove control characters that break Markdown."""
    return re.sub(r"[\x00-\x1f\x7f]", "", value).strip()


def generate_readme(
    name: str,
    description: str,
    language: str = "en",
    install: str | None = None,
    usage: str | None = None,
    features: str | None = None,
    contributing: str | None = None,
    license_name: str | None = None,
) -> str:
    """Return a Markdown README using the supplied project information."""
    if language not in TEXT:
        raise ValueError("language must be 'en' or 'pt'")
    name, description = _clean(name), _clean(description)
    if not name:
        raise ValueError("Project name cannot be empty.")
    if not description:
        raise ValueError("Project description cannot be empty.")

    labels = TEXT[language]
    sections = [
        f"# {name}", "", description, "",
        f"## {labels['features']}", "",
        _clean(features or labels["features_body"]), "",
        f"## {labels['install']}", "", "~~~bash",
        _clean(install or labels["install_body"]), "~~~", "",
        f"## {labels['usage']}", "",
        _clean(usage or labels["usage_body"]), "",
        f"## {labels['contributing']}", "",
        _clean(contributing or labels["contributing_body"]), "",
        f"## {labels['license']}", "",
        _clean(license_name or labels["license_body"]), "",
    ]
    return "\n".join(sections)


def _ask(prompt: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    answer = input(f"{prompt}{suffix}: ").strip()
    return answer or default


def run() -> None:
    """Run the interactive terminal wizard."""
    print("\n" + "=" * 42)
    print("  ReadmeForge | README generator")
    print("=" * 42)
    print("Answer the questions below. Press Enter to use a suggested value.\n")

    name = _ask("Project name")
    description = _ask("Short description")
    language = _ask("Output language (en/pt)", "en").lower()
    if language not in TEXT:
        print("Unknown language. Using English.")
        language = "en"

    labels = TEXT[language]
    install = _ask(f"{labels['install']} instructions", labels["install_body"])
    usage = _ask(f"{labels['usage']} instructions", labels["usage_body"])
    features = _ask(labels["features"], labels["features_body"])
    contributing = _ask(labels["contributing"], labels["contributing_body"])
    license_name = _ask(labels["license"], labels["license_body"])

    try:
        content = generate_readme(
            name=name, description=description, language=language,
            install=install, usage=usage, features=features,
            contributing=contributing, license_name=license_name,
        )
    except ValueError as error:
        print(f"\nError: {error}")
        return

    print("\n" + "-" * 42)
    print("PREVIEW")
    print("-" * 42)
    print(content)

    filename = _ask("Save as", "README.md")
    output = Path(filename).expanduser()
    if output.exists():
        overwrite = _ask(f"{output} already exists. Overwrite? (y/N)", "n").lower()
        if overwrite != "y":
            print("Cancelled. No file was changed.")
            return

    output.write_text(content, encoding="utf-8")
    print(f"\nDone! README saved to: {output.resolve()}")


if __name__ == "__main__":
    run()
