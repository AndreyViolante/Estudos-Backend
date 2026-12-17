# Biblioteca - Django

Sistema de gerenciamento de acervo de biblioteca com filtros avançados.

## Como rodar

```bash
cd biblioteca
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Acesse http://127.0.0.1:8000/livros/.

## Testes

```bash
python manage.py test
```
