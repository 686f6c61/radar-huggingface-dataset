# willyy5/GolemSmash

## Resumen

GolemSmash es una politica de aprendizaje por refuerzo en formato ONNX entrenada para jugar a Clash Royale, un juego de estrategia en tiempo real con informacion imperfecta. Lo publica el usuario `willyy5` en Hugging Face como un artefacto de inferencia autonomo, acompanado de un pequeno modulo `bot.py` y de integraciones con los frameworks `towerbench` y `crforge`. El modelo se especializa en un mazo concreto de ocho cartas (Golem, Hero Mini P.E.K.K.A, Phoenix, Bomber, Fireball, Evo Zap, Evo Elite Barbarians y Night Witch) con la torre Tower Princess, y segun la model card el mismo checkpoint tambien es capaz de jugar los 200 mazos del entorno de evaluacion.

El repositorio recoge tres versiones del agente: la v1 a nivel 11 (`model.onnx`, entorno `16.635.8`), la v2 (`golemsmash_v2.onnx`) y la v3 (`golemsmash_s90.onnx`), ambas a nivel 16 y entrenadas con `crforge 17.456.261210` sobre los cambios de balance de la temporada 90. La relevancia de esta publicacion radica en que expone un agente de juego completo de forma verificable: cada fichero ONNX viene con su hash SHA-256, se puede ejecutar en CPU y se integra mediante un objeto `Evaluator` que enfrenta al bot contra oponentes ONNX durante un numero configurable de partidas.

El tamano del repositorio es de 0,1 GB, la licencia es MIT y el pipeline declarado es `reinforcement-learning`. No se documenta la arquitectura de red ni el numero de parametros, por lo que la evaluacion tecnica debe apoyarse en el formato de despliegue y en las instrucciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de aprendizaje por refuerzo exportada a ONNX; no se detalla la topologia de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entorno de juego en tiempo real; no aplica una ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en ONNX sin cuantizacion documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la interaccion es mediante observaciones y acciones del juego) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, `golemsmash_v2.onnx`, `golemsmash_s90.onnx`) mas modulo Python `bot.py` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo. Se indica unicamente que se trata de una politica de aprendizaje por refuerzo (pipeline `reinforcement-learning`) orientada a entornos de informacion imperfecta (`imperfect-information`) y estrategia en tiempo real (`real-time-strategy`), exportada a ONNX para su ejecucion con el runtime de inferencia sobre CPU (`device="cpu"`). El agente se empaqueta junto a un modulo `bot.py` que expone una factoria `make()` con parametros de `model_path`, `device`, `temperature` (0,25 por defecto), `intra_threads` (1 por defecto) y verificacion de integridad mediante `sha256`.

El entrenamiento se asocia a `crforge 17.456.261210`, un entorno de simulacion de Clash Royale a nivel 16 que incorpora los cambios de balance de la temporada 90, incluidos Barbarian King y Evo Archer Queen. La v2 se describe como especialista en Bomber, Fireball y Evo Zap; la v3 corresponde a la instantanea `golemsmash_s90.onnx` del 23 de diciembre de 2026. La evaluacion se delega en `towerbench`, a traves de `sdk.Evaluator`, con configuracion de mazo, oponentes ONNX y un numero de partidas (60 en el ejemplo de la model card). No hay datos sobre el numero de episodios de entrenamiento, algoritmos concretos (PPO, DQN, AlphaZero-like), mecanismos de recompensa ni tecnicas de exploracion o busqueda.

## Capacidades

- Juego de partidas de Clash Royale en tiempo real: seleccion de cartas, gestion de elixir y colocacion de unidades y hechizos sobre el tablero.
- Especializacion en un mazo de Golem con cartas de apoyo y hechizos (Golem, Hero Mini P.E.K.K.A, Phoenix, Bomber, Fireball, Evo Zap, Evo Elite Barbarians, Night Witch) y torre Tower Princess.
- Generalizacion declarada a los 200 mazos disponibles en el entorno de evaluacion desde el mismo checkpoint.
- Adaptacion a cambios de balance: las versiones v2 y v3 se entrenan sobre la configuracion de temporada 90 a nivel 16.
- Ejecucion integrada en arneses de evaluacion: interfaz `bot:make` compatible con `towerbench`, reproduccion local mediante Gradle (`:desktop:run`) e inferencia sobre CPU.
- Politica estocastica controlable mediante el parametro `temperature` (valor por defecto 0,25).
- No hay capacidades de generacion de texto, vision, audio, tool calling, agentes conversacionales ni multilingueismo.

## Casos de uso

- Evaluacion comparativa de agentes de juego: el modelo se registra en `towerbench` mediante `sdk.Evaluator(deck=..., opponents="onnx", games=60)` y permite medir tasas de victoria frente a otros bots ONNX bajo condiciones controladas y repetibles.
- Referencia base para nuevos entrenamientos: un bot con especializacion clara en un arquetipo de mazo sirve como linea base contra la que comparar politicas experimentales en `crforge 17.456.261210`.
- Investigacion en informacion imperfecta: el entorno y la politica permiten estudiar estrategias en juegos con incertidumbre sobre el mazo del rival y decision en tiempo real, un dominio distinto de los juegos de ajedrez o Go.
- Inferencia local sin GPU: al distribuirse en ONNX y ejecutarse con `device="cpu"`, el agente puede correr en portatiles o en contenedores sin aceleracion hardware para pruebas de integracion y analisis de partidas.
- Analisis de cambios de balance: las dos versiones a nivel 16 (con y sin los ajustes de temporada 90) permiten contrastar el impacto de los parches de balance sobre una misma politica base.
- Verificacion de integridad en despliegues reproducibles: los SHA-256 publicados por fichero permiten validar en CI/CD que el binario ejecutado es exactamente el evaluado, algo relevante en competiciones y benchmarks automatizados.
- Replicacion academica: la combinacion de entorno (`crforge`), arnés de evaluacion (`towerbench`), modulo de carga (`bot.py`) y licencia MIT facilita que terceros reproduzcan los resultados o reutilicen el agente en sus propios experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el modelo como "Strong Golem specialist" y propone un script de evaluacion con 60 partidas, pero no incluye tasas de victoria, puntuaciones ni comparaciones numericas frente a otros agentes.

## Requisitos de hardware

- VRAM: no aplica para el modo documentado, que usa CPU (`device="cpu"`). El repositorio completo ocupa 0,1 GB, por lo que los pesos ONNX son pequenos y caben con holgura en memoria, pero no se indica el tamano exacto de cada fichero ni el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible. El material no menciona aceleracion por GPU ni ejecucion con CUDA u otros backends.
- Cabida en GPU de consumo: no confirmable con los datos disponibles; el despliegue sugerido es en CPU con un hilo intra-operacion (`intra_threads=1`).
- Opciones de despliegue: runtime de ONNX a traves del modulo `bot.py` (factoría `make()`), evaluacion con `towerbench` (`sdk.Evaluator`) y ejecucion local mediante Gradle (`./gradlew :desktop:run --args="--model /path/to/golemsmash_v2.onnx --level 16"`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponible. La unica pista de rendimiento es la configuracion por defecto de un unico hilo intra-operacion y la recomendacion de ejecutar en CPU, coherente con inferencias de baja latencia por decision.

## Comparativa con modelos similares

| Modelo | Tipo | Nivel / mazo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GolemSmash v3 (`golemsmash_s90.onnx`) | Politica RL en ONNX para Clash Royale | Nivel 16, temporada 90, especialista en Golem | No aplica | MIT | Repo de 0,1 GB en Hugging Face |
| GolemSmash v2 (`golemsmash_v2.onnx`) | Politica RL en ONNX para Clash Royale | Nivel 16, temporada 90, especialista en Bomber/Fireball/Evo Zap | No aplica | MIT | Mismo repositorio |
| GolemSmash v1 (`model.onnx`) | Politica RL en ONNX para Clash Royale | Nivel 11, entorno 16.635.8, especialista en Golem | No aplica | MIT | Mismo repositorio |
| Otros agentes de `towerbench` | Politicas ONNX evaluadas contra GolemSmash | No disponible | No aplica | No disponible | Oponentes referenciados como `opponents="onnx"`, sin listado publico en la informacion disponible |

La comparativa se limita a las tres versiones publicadas por el propio autor. No se dispone de datos de rendimiento ni de enlaces a modelos equivalentes de otros autores para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Al ser un agente entrenado en un entorno simulado (`crforge`), su comportamiento puede sobreajustarse a la dinamica del simulador y a los cambios de balance de la temporada 90.
- Especializacion estrecha: el modelo esta entrenado especificamente para un arquetipo de mazo de Golem; aunque se afirma que juega los 200 mazos, no se aportan tasas de victoria fuera de su mazo principal.
- Riesgo de alucinacion: no aplica en el sentido habitual (no genera texto), pero si existe el riesgo de estrategias que exploten las limitaciones del simulador y no transfieran al juego real.
- Ausencia de documentacion tecnica: no se describen arquitectura, numero de parametros, algoritmo de entrenamiento, hiperparametros, datos ni proceso de evaluacion detallado, lo que dificulta la reproducibilidad cientifica y el analisis de fallos.
- Ausencia de benchmarks publicados: sin cifras de rendimiento no es posible justificar la etiqueta de "especialista fuerte" de forma verificable.
- Idiomas: no aplica; no es un modelo de lenguaje.
- Restricciones de licencia: la licencia MIT es permisiva y permite uso comercial, pero el material no aclara las condiciones de uso frente a los terminos de servicio de Clash Royale ni el estado legal de los entornos simulados empleados.
- Entorno de ejecucion: la factoria `bot` y las herramientas `towerbench` y `crforge` no forman parte del repositorio de este modelo; el codigo de ejemplo importa modulos externos (`from bot import make`, `from towerbench import sdk`) cuya disponibilidad y version no se detallan.
- Verificacion obligatoria: los ejemplos exigen comprobar el hash SHA-256 del ONNX, lo que implica que el uso indebido de ficheros modificados puede invalidar los resultados; los hashes de v1, v2 y v3 son distintos entre si.
- Mantenimiento: el repositorio se reescribe con frecuencia (ultima actualizacion el 23 de diciembre de 2026, creacion el 9 de diciembre de 2026) y tiene 0 descargas, por lo que la estabilidad de las versiones y el soporte a largo plazo no estan garantizados.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/willyy5/GolemSmash
- Ficheros referenciados en la model card: `golemsmash_s90.onnx`, `golemsmash_v2.onnx`, `model.onnx` y `bot.py` (incluidos en el mismo repositorio)
- Dependencias externas mencionadas: `towerbench` (`sdk.Evaluator`) y `crforge 17.456.261210`; no se facilitan URL en la informacion disponible
