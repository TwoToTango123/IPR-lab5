# Lab 5 - Kubernetes Advanced Configuration

## Быстрый старт (одна команда)

```bash
# Развернуть все ресурсы
kubectl apply -f .

# Проверить статус pods пока все Ready
kubectl get pods -n lab5 --watch
```

## Доступ к сервисам (запустить 3 команды в разных терминалах)

```bash
# Terminal 1: Grafana (admin/admin)
kubectl port-forward -n lab5 svc/grafana 3000:3000
# http://localhost:3000

# Terminal 2: Prometheus
kubectl port-forward -n lab5 svc/prometheus 9090:9090
# http://localhost:9090

# Terminal 3: Backend
kubectl port-forward -n lab5 svc/backend-service 8080:80
# http://localhost:8080
```

## Тестирование HPA (автомасштабирование)

```bash
# Terminal: генератор нагрузки
kubectl run -i --tty load-gen --rm --image=busybox -n lab5 -- /bin/sh

# Внутри контейнера:
while true; do wget -q -O- http://backend-service > /dev/null; done

# Terminal 2: смотреть масштабирование
kubectl get hpa -n lab5 --watch
```

## Cleanup

```bash
kubectl delete namespace lab5
```

---

## Реализованные задачи

1. **ConfigMap & Secret** - конфигурация приложения и чувствительные данные
2. **Ingress** - маршрутизация HTTP трафика
3. **Monitoring** - Prometheus + Grafana для метрик
4. **HPA** - автоматическое масштабирование (2-10 реплик, CPU/Memory)

## Сборка образов из папки лабораторной №4

Если у вас есть исходники в "C:\Users\1\OneDrive\Desktop\1 semestr\ipr lab4", выполните из PowerShell (локально с Docker Desktop):

```powershell
# Перейти в папку с lab4
cd "C:\Users\1\OneDrive\Desktop\1 semestr\ipr lab4"

# Собрать образ для backend (по Dockerfile в корне)
docker build -t ipr-lab4:latest .

# (Опционально) собрать frontend, если есть отдельный Dockerfile
# cd admin_panel && docker build -t ipr-lab4-frontend:latest .

# Затем в каталоге ipr_lab5 применить манифесты
cd "C:\Users\1\OneDrive\Desktop\ipr_lab5"
kubectl apply -f k8s/ --recursive
kubectl apply -f .
```

Примечания:
- В k8s-манифестах образ указан как `ipr-lab4:latest`. Если вы используете другой тег — обновите `image` в файлах `k8s/*.yaml`.
- Для среды Docker Desktop Kubernetes локальные образы доступны по имени (без push). Для внешнего кластера — запушьте образ в registry и поменяйте `image`.

