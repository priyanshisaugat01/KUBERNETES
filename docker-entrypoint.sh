#!/bin/bash
set -e

echo "🍜 Kimchi & Co. - Starting Docker Container..."
echo "🔄 Running database migrations..."
python manage.py migrate --noinput
echo "📦 Collecting static files..."
python manage.py collectstatic --noinput
echo "🌱 Seeding database with initial data..."
python manage.py seed_dishes || true
echo "✅ Container ready!"
exec "$@"