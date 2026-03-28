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
