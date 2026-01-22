## Сравнение производительности приложений REST и gRPC

### Для запуска

#### REST

```
python3 -m venv venv
source venv/bin/activate
```

```
pip install -r requirements.txt
```

```
uvicorn rest.app:app
```

```
python -m locust -f locust/rest_client.py --host=http://127.0.0.1:8000
```

```
locust: localhost:8089
```

#### gRPC

```
python3 -m venv venv
source venv/bin/activate
```

```
pip install -r requirements.txt
```

```
python -m grpc_tools.protoc -Igrpc/protobufs --python_out=grpc --grpc_python_out=grpc grpc/protobufs/glossary.proto
```

```
python grpc/server.py
```

```
python -m locust -f locust/grpc_client.py --host=http://127.0.0.1:50051
```

```
locust: localhost:8089
```

#### среда

| Параметр             | Значение                     |
| -------------------- | ---------------------------- |
| Чип                  | Apple M1 Pro                 |
| Загрузочный диск     | Macintosh HD                 |
| Оперативная память   | 16 ГБ                        |
| Операционная система | macOS Tahoe                  |
| Браузер тестирования | Google Chrome 143.0.7499.193 |

### Реализованное приложение

- FastAPI с использованием REST-подхода
- Приложение с использованием подхода RPC и передачи данных по protobuf

#### REST

Лёгкая нагрузка

Конфигурация нагрузки:

- Max users: 10
- Spawn rate: 2 users / sec
- Load duration: 30 sec

гипотеза:

- Равномерный рост RPS, отсутствие просадок производительности, незначительный рост среднего размера запроса.

Полученные значения

<img width="1049" height="535" alt="res1" src="screens/Снимок экрана 2026-01-22 в 17.15.07.png" />

<img width="1049" height="535" alt="res2" src="screens/Снимок экрана 2026-01-22 в 17.16.42.png" />

Рабочая нагрузка

Конфигурация нагрузки:

- Max users: 50
- Spawn rate: 5 users / sec
- Load duration: 60 sec

гипотеза

Равномерный рост RPS, отсутствие просадок, умеренный рост среднего размера запроса.

Полученные значения

<img width="1049" height="535" alt="res1" src="screens/2.png" />

<img width="1049" height="535" alt="res2" src="screens/2.1.png" />

Стресс-тест

Конфигурация нагрузки:

- Max users: 600
- Spawn rate: 5 users/sec
- Load duration: 120 sec

гипотеза

Равномерный рост RPS перейдёт в падение, время ответа значительно увеличится, cредний размер запроса значительно вырастет

Полученные значения

<img width="1049" height="535" alt="res1" src="screens/3.png" />

<img width="1049" height="535" alt="res2" src="screens/3.1.png" />

#### Grps

Лёгкая нагрузка

Конфигурация нагрузки:

- Max users: 10
- Spawn rate: 2 users / sec
- Load duration: 30 sec

гипотеза:

- Равномерный рост RPS, отсутствие просадок производительности, незначительный рост среднего размера запроса.

Полученные значения

<img width="1049" height="535" alt="res1" src="screens/4.png" />

<img width="1049" height="535" alt="res2" src="screens/4.1.png" />

Рабочая нагрузка

Конфигурация нагрузки:

- Max users: 50
- Spawn rate: 5 users / sec
- Load duration: 60 sec

гипотеза

Равномерный рост RPS, отсутствие просадок, умеренный рост среднего размера запроса.

Полученные значения

<img width="1049" height="535" alt="res1" src="screens/5.png" />

<img width="1049" height="535" alt="res2" src="screens/5.1.png" />

Стресс-тест

Конфигурация нагрузки:

- Max users: 600
- Spawn rate: 5 users/sec
- Load duration: 120 sec

гипотеза

Равномерный рост RPS перейдёт в падение, время ответа значительно увеличится, cредний размер запроса значительно вырастет

Полученные значения

<img width="1049" height="535" alt="res1" src="screens/6.png" />

<img width="1049" height="535" alt="res2" src="screens/6.1.png" />

### Выводы по результатам тестирования

Во всех тестах gRPC показывает значительно лучше значения чем REST
Rest приложение не справляется с нагрузкой при 500 пользователях, gRPC при таком количестве пользователей не имеет проблем проблем.
При количестве пользователей чем в стресс тесте (500), при росте нагрузки равномерно увеличивается время отклика и RPS.

### Сравнение

На более высоких значениях gRpc ведет себя лучше и стабильнее,
gRPC показывает более высокие значения RPS при высоких нагрузках,
gRPC занимает меньше памяти

### Выводы о применимости.

- REST - при не высоких нагрузках
- gRPC - при сложной или микросервисной архитектуре, когда есть требования к высоким нагрузкам
