
## Развертывание локально (runserver)

### 1. Обновить пакетов и установка зависимостей
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3 python3-pip python3-venv git
```

### 2. Перехйти в папку проекта 
```bash
cd tknn13
```

### 3. Создать виртуального окружения
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Установить зависимостей проекта
```bash
pip install -r requirements.txt
```

### 5. Поднять PostgreSQL (Препологается, что база данных изначально не развернута)
#### Вариант А: docker 
```bash
# Установить Docker (если не установлен)
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER
newgrp docker

# Запустить PostgreSQL
docker run -d \
  --name flask-postgres \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=flask_test \
  -p 5432:5432 \
  -v postgres_/var/lib/postgresql/data \
  postgres:15-alpine
```

#### Вариант Б: локально
```bash
sudo apt install -y postgresql postgresql-contrib
sudo -u postgres psql -c "CREATE DATABASE flask_test;"
sudo -u postgres psql -c "ALTER USER postgres PASSWORD 'postgres';"
```

### 6. Настроить переменные окружения
```bach
cat > .env << EOF
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/flask_test
SECRET_KEY=dev-secret-key-change-in-prod
EOF
```

### 7. Примененить миграции
```bash
flask db upgrade
```

### 8. Запустить сервер
```bash
python run.py
```


## Развёртывание в Docker

### 1. Обновить пакеты и установить зависимости
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y git curl
```

### 2. Установить Docker
```bash 
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER
newgrp docker
```

### 3. Установить Docker Compose
```bash
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

### 4. Проверить установку
```bash
docker --version
docker-compose --version
```

### 5. Перейти в папку проекты
```bash
cd tknn13
```


### 6. Запустить сервисы
```bash
docker-compose up -d --build
```

### 7. Проверить статус
```bash
docker-compose ps
```