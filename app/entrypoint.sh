#!/bin/sh

if [ "$POSTGRES_DB" = "test" ]
then
    echo "Ждем postgres..."

    while ! nc -z "db" $POSTGRES_PORT; do
      sleep 1
    done

    echo "PostgreSQL запущен"
fi

python manage.py makemigrations
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py load_initial_data

echo "Устанавливаем суперпользователя в БД default..."
python manage.py shell <<EOF
import os
from django.contrib.auth import get_user_model

User = get_user_model()

username = os.getenv('DJANGO_SUPERUSER_USERNAME', 'super')
email = os.getenv('DJANGO_SUPERUSER_EMAIL', 'super@puper.super.su')
password = os.getenv('DJANGO_SUPERUSER_PASSWORD', 'puper')

if not User.objects.using('default').filter(username=username).exists():
    User.objects.db_manager('default').create_superuser(username, email, password)
    print("Суперпользователь установлен в БД default")
else:
    print("Суперпользователь уже есть в БД default")
EOF

exec "$@"