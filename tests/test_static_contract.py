from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "app.R"


def test_shiny_app_declares_expected_sections_and_entrypoint():
    text = APP.read_text(encoding="utf-8")
    for token in (
        "library(shiny)",
        "experimental_datasets <- list",
        "ui <- page_sidebar",
        "server <- function(input, output, session)",
        "shinyApp(ui = ui, server = server)",
    ):
        assert token in text


def test_pacemaker_model_has_core_current_parameters():
    text = APP.read_text(encoding="utf-8")
    for token in ("I_f", "I_CaL", "I_Kr", "I_NCX", "I_NaK"):
        assert token in text


def test_no_hardcoded_local_paths():
    text = APP.read_text(encoding="utf-8")
    forbidden = ("C" + ":/", "C" + ":\\", "D" + ":/", "D" + ":\\", "/Users/", "/home/")
    assert not any(marker in text for marker in forbidden)
