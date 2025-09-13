import os

from api.ask import ask_router
from config import config
from fastapi import FastAPI
from scripts import add_secret_document, build_index, download_and_clean, replace_terms

app = FastAPI()

app.include_router(ask_router)


def init_app():
    if not os.path.exists(config.raw_docs_dir):
        download_and_clean.main()
    if not os.path.exists(config.processed_docs_dir):
        replace_terms.main()
    if not os.path.exists(config.index_dir):
        build_index.main()
        add_secret_document.main()


def main():
    print("=== Initializing application ===")
    init_app()
    print("=== Application initialized ===")
    import uvicorn

    print("=== Starting FastAPI server ===")
    uvicorn.run(app, host="0.0.0.0", port=8000)


if __name__ == "__main__":
    main()
