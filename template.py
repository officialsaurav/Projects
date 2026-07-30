from pathlib import Path

# ==========================================================
# Project Name
# ==========================================================
PROJECT_NAME = "AI_PLATFORM"

# ==========================================================
# Directories
# ==========================================================
DIRECTORIES = [

    # Configuration
    "config",

    # Source
    "src",

    "src/agents",
    "src/api",
    "src/authentication",
    "src/cloud",
    "src/components",
    "src/configuration",
    "src/constants",
    "src/database",
    "src/entity",
    "src/exception",
    "src/logger",
    "src/llm",
    "src/ml",
    "src/monitoring",
    "src/pipeline",
    "src/prompts",
    "src/rag",
    "src/services",
    "src/utils",
    "src/vector_db",

    # Templates
    "templates",

    # Static
    "static",
    "static/css",
    "static/js",
    "static/images",
    "static/icons",
    "static/uploads",

    # Data
    "data",
    "data/raw",
    "data/processed",
    "data/interim",
    "data/external",
    "data/vector_store",

    # Models
    "models",
    "models/trained_models",
    "models/tokenizer",
    "models/checkpoints",
    "models/embeddings",

    # Artifacts
    "artifacts",
    "artifacts/logs",
    "artifacts/reports",
    "artifacts/metrics",
    "artifacts/predictions",
    "artifacts/experiments",

    # Notebooks
    "notebooks",

    # Tests
    "tests",

    # Deployment
    "deployment",
    "deployment/docker",
    "deployment/github_actions",

]

# ==========================================================
# Files
# ==========================================================
FILES = [

    # Root
    "app.py",
    "run.py",
    "wsgi.py",
    "requirements.txt",
    "README.md",
    ".env",
    ".gitignore",
    "Dockerfile",
    "docker-compose.yml",
    "setup.py",
    "pyproject.toml",

    # Config
    "config/config.py",
    "config/database.py",
    "config/logging.py",
    "config/model.yaml",
    "config/schema.yaml",

    # -------------------------
    # Agents
    # -------------------------
    "src/agents/__init__.py",
    "src/agents/planner.py",
    "src/agents/researcher.py",
    "src/agents/supervisor.py",
    "src/agents/tools.py",
    "src/agents/memory.py",
    "src/agents/orchestrator.py",

    # -------------------------
    # API
    # -------------------------
    "src/api/__init__.py",
    "src/api/api.py",
    "src/api/auth_routes.py",
    "src/api/chat_routes.py",
    "src/api/prediction_routes.py",
    "src/api/upload_routes.py",
    "src/api/admin_routes.py",

    # -------------------------
    # Authentication
    # -------------------------
    "src/authentication/__init__.py",
    "src/authentication/login.py",
    "src/authentication/register.py",
    "src/authentication/jwt_handler.py",

    # -------------------------
    # Components
    # -------------------------
    "src/components/__init__.py",
    "src/components/data_ingestion.py",
    "src/components/data_validation.py",
    "src/components/data_transformation.py",
    "src/components/feature_engineering.py",
    "src/components/model_trainer.py",
    "src/components/model_evaluation.py",
    "src/components/model_pusher.py",

    # -------------------------
    # ML
    # -------------------------
    "src/ml/__init__.py",
    "src/ml/preprocessing.py",
    "src/ml/training.py",
    "src/ml/prediction.py",
    "src/ml/inference.py",

    # -------------------------
    # LLM
    # -------------------------
    "src/llm/__init__.py",
    "src/llm/openai.py",
    "src/llm/gemini.py",
    "src/llm/ollama.py",
    "src/llm/huggingface.py",
    "src/llm/factory.py",

    # -------------------------
    # RAG
    # -------------------------
    "src/rag/__init__.py",
    "src/rag/document_loader.py",
    "src/rag/chunking.py",
    "src/rag/embeddings.py",
    "src/rag/retriever.py",
    "src/rag/rag_pipeline.py",

    # -------------------------
    # Vector DB
    # -------------------------
    "src/vector_db/__init__.py",
    "src/vector_db/chroma.py",
    "src/vector_db/faiss.py",
    "src/vector_db/manager.py",

    # -------------------------
    # Database
    # -------------------------
    "src/database/__init__.py",
    "src/database/mysql_connection.py",
    "src/database/models.py",
    "src/database/repository.py",

    # -------------------------
    # Services
    # -------------------------
    "src/services/__init__.py",
    "src/services/chat_service.py",
    "src/services/prediction_service.py",
    "src/services/rag_service.py",
    "src/services/storage_service.py",

    # -------------------------
    # Cloud
    # -------------------------
    "src/cloud/__init__.py",
    "src/cloud/aws_s3.py",

    # -------------------------
    # Prompts
    # -------------------------
    "src/prompts/__init__.py",
    "src/prompts/system.py",
    "src/prompts/rag_prompt.py",

    # -------------------------
    # Pipeline
    # -------------------------
    "src/pipeline/__init__.py",
    "src/pipeline/training_pipeline.py",
    "src/pipeline/prediction_pipeline.py",

    # -------------------------
    # Utilities
    # -------------------------
    "src/utils/__init__.py",
    "src/utils/helpers.py",
    "src/utils/file_utils.py",
    "src/utils/validators.py",

    # -------------------------
    # Configuration
    # -------------------------
    "src/configuration/__init__.py",

    # -------------------------
    # Constants
    # -------------------------
    "src/constants/__init__.py",

    # -------------------------
    # Logger
    # -------------------------
    "src/logger/__init__.py",

    # -------------------------
    # Exception
    # -------------------------
    "src/exception/__init__.py",

    # -------------------------
    # Entity
    # -------------------------
    "src/entity/__init__.py",

    # -------------------------
    # Monitoring
    # -------------------------
    "src/monitoring/__init__.py",
    "src/monitoring/logging.py",

    # -------------------------
    # Templates
    # -------------------------
    "templates/base.html",
    "templates/index.html",
    "templates/login.html",
    "templates/register.html",
    "templates/dashboard.html",
    "templates/chatbot.html",
    "templates/prediction.html",
    "templates/upload.html",
    "templates/profile.html",
    "templates/admin.html",

    # -------------------------
    # CSS
    # -------------------------
    "static/css/input.css",
    "static/css/output.css",
    "static/css/custom.css",

    # -------------------------
    # JavaScript
    # -------------------------
    "static/js/app.js",
    "static/js/chatbot.js",
    "static/js/dashboard.js",
    "static/js/prediction.js",
    "static/js/upload.js",
    "static/js/auth.js",

    # Notebook
    "notebooks/project.ipynb",

    # Tests
    "tests/test_api.py",
    "tests/test_database.py",
    "tests/test_ml.py",
    "tests/test_rag.py",
    "tests/test_agents.py",

    # Deployment
    "deployment/gunicorn.conf.py",
    "deployment/nginx.conf",
]

# ==========================================================
# Utility Functions
# ==========================================================
def create_directories(directory_list):
    print("\nCreating directories...\n")

    for directory in directory_list:
        path = Path(directory)

        try:
            path.mkdir(parents=True, exist_ok=True)
            print(f"[✔] {directory}")

        except Exception as e:
            print(f"[✘] {directory} -> {e}")


def create_files(file_list):
    print("\nCreating files...\n")

    for file in file_list:
        path = Path(file)

        try:
            path.parent.mkdir(parents=True, exist_ok=True)

            if not path.exists():
                path.touch()

            print(f"[✔] {file}")

        except Exception as e:
            print(f"[✘] {file} -> {e}")


# ==========================================================
# Main
# ==========================================================
def main():
    print("=" * 60)
    print(f"Creating {PROJECT_NAME} Structure")
    print("=" * 60)

    create_directories(DIRECTORIES)
    create_files(FILES)

    print("\nProject structure created successfully.")


if __name__ == "__main__":
    main()