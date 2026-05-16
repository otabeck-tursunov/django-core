#!/bin/sh
echo "PostgreSQL kutilmoqda..."
while ! python -c "
import psycopg2, os
psycopg2.connect(host='db',port=5432,user=os.environ.get('DB_USER'),password=os.environ.get('DB_PASSWORD'),dbname=os.environ.get('DB_NAME'))
" 2>/dev/null; do
  sleep 2
done
echo "PostgreSQL tayyor!"
python manage.py migrate
python manage.py runserver 0.0.0.0:8000