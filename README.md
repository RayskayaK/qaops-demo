# qaops-demo

Учебный проект для экзамена QA Ops: калькулятор, автотесты на pytest, Dockerfile
и pipeline в GitHub Actions (`.github/workflows/ci.yml`) и GitLab CI (`.gitlab-ci.yml`).

Запуск тестов в Docker:

    docker build -t qaops-demo .
    docker run --rm qaops-demo
    docker run --rm -e ENV_NAME=qa qaops-demo pytest -v -s
