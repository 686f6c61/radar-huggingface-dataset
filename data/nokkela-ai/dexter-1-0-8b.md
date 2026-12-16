# nokkela-ai/Dexter-1-0.8B

## Resumen

Dexter-1 0.8B es un modelo Vision-Language-Action (VLA) para computer use y browser use, desarrollado originalmente por Steelman Labs y redistribuido como fork independiente por nokkela-ai. A partir de una instruccion corta en lenguaje natural (por ejemplo, `Click the "Apply" button`), el modelo percibe la pantalla como video y ejecuta acciones directas de raton: clics, arrastres, scroll y movimientos de cursor. Su proposito principal es actuar como "manipulador" de bajo nivel controlado por un LLM planificador, aunque puede usarse de forma autonoma.

El modelo tiene 0,8B de parametros y deriva de Hcompany/Holo-3.1-0.8B, que a su vez se construye sobre Qwen 3.5 0.8B. La innovacion clave es la formulacion de la tarea como prediccion de estado de tarea (in progress, done, impossible) mas dos cabezas de accion: una que predice la posicion objetivo del cursor y otra que clasifica el tipo de gesto. El servidor convierte cada prediccion en 4 estados de raton separados 33 ms, con una prediccion nueva aproximadamente cada 133 ms.

Es relevante ahora porque demuestra que un modelo de menos de mil millones de parametros puede competir con harnesses basados en modelos frontera en tareas de automatizacion de navegador, reduciendo el coste por tarea y el tiempo medio de ejecucion cuando se combina con un planificador externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM backbone (Holo-3.1-0.8B, sobre Qwen 3.5 0.8B) con clasificador de estado y dos cabezas de accion |
| Parametros totales | 0,8B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 4,4 GB |
| Pipeline | robotics |
| Modelo base | Hcompany/Holo-3.1-0.8B, SteelmanLabs/Dexter-1-0.8B |
| Region | eu |

## Arquitectura y entrenamiento

La arquitectura es un backbone VLM que lee en un unico forward pass una secuencia compuesta por: la instruccion, el frame mas reciente de pantalla y un frame de 200 ms antes, un recorte ampliado de la pantalla alrededor del cursor, los ultimos 2 segundos de estados de raton y 4 tokens aprendidos. Sobre esa representacion, un clasificador predice el estado de la tarea (in progress, done o impossible) y dos cabezas predicen la siguiente accion del cursor: una la posicion objetivo y otra el tipo de gesto entre move, hold, click, double click, right click, scroll up y scroll down.

El modelo se presenta como un finetune de Hcompany/Holo-3.1-0.8B y como fork de SteelmanLabs/Dexter-1-0.8B. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la formulacion VLA especifica para control de cursor, con prediccion de estado de tarea integrada y salida de acciones a nivel de gesto, que el servidor traduce a estados de raton discretos a 33 ms de separacion.

## Capacidades

- Percepcion visual de pantalla como video, con contexto temporal de 200 ms entre frames.
- Interpretacion de instrucciones cortas en lenguaje natural en ingles para ejecutar acciones de raton.
- Generacion de acciones de cursor: move, hold, click, double click, right click, scroll up y scroll down.
- Clasificacion del estado de la tarea: in progress, done e impossible.
- Uso de recorte ampliado alrededor del cursor para precision en objetivos pequenos.
- Integracion con LLM planificadores externos como manipulador de bajo nivel.
- Uso autonomo sin planificador, aunque disenado para operar como componente.
- Servidor, cliente y MCP disponibles en el repositorio de codigo para despliegue en tiempo real.
- Soporte unicamente en ingles; no se documentan capacidades multilingues.

## Casos de uso

- Automatizacion de tareas de navegador web: el modelo ejecuta clics y scroll sobre paginas reales a partir de instrucciones del planificador, con precision en botones y controles pequenos gracias al recorte ampliado alrededor del cursor.
- Testing end-to-end de interfaces: integrado en pipelines de CI/CD, un planificador genera instrucciones y Dexter-1 ejecuta las interacciones de raton necesarias para validar flujos de usuario.
- RPA de escritorio: sustitucion de scripts fragiles por un agente visual que interpreta la pantalla y ejecuta gestos de raton, adaptandose a cambios de layout sin selectores.
- Asistencia a usuarios en tareas repetitivas: un LLM traduce peticiones del usuario en instrucciones atomicas que Dexter-1 ejecuta sobre la pantalla, con clasificacion de estado para detectar tareas completadas o imposibles.
- Automatizacion de formularios y flujos administrativos: el modelo gestiona clicks, dobles clics y scroll para rellenar y enviar formularios en aplicaciones web o de escritorio.
- Evaluacion comparativa de agentes de navegador: por su bajo coste y tamano, sirve como componente de manipulador en harnesses de evaluacion tipo HardBench o ComponentBench, donde se mide precision y tiempo por tarea.
- Investigacion en VLA y computer use: como modelo abierto Apache 2.0 de 0,8B, permite experimentar con arquitecturas de accion de cursor y entrenamiento de cabezas de prediccion sin requerir grandes recursos.

## Benchmarks y rendimiento

Resultados publicados en HardBench, frente al leaderboard de Stagehand del 18 de noviembre de 2026:

| Rank | Harness | Modelo | Precision | Coste por tarea | Tiempo medio por tarea |
|---|---|---|---|---|---|
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 92,1% | $0,80 | 120 s |
| 2 | Claude Code | claude-fable-5-2 | 92,0% | $1,24 | 378 s |
| 7 | Codex | gpt-6.2-sol | 87,0% | $0,39 | 267 s |
| 14 | Codex | gpt-6.1-terra | 79,0% | $0,12 | 312 s |

El coste indicado corresponde a tokens de modelo a precio de lista; no incluye el tiempo de GPU de Dexter-1.

Resultados publicados en ComponentBench, frente a los resultados de ComponentBench:

| Rank | Harness | Modelo | Tasa de exito | Tiempo medio por tarea |
|---|---|---|---|---|
| - | Baseline humana | - | 100% | 4,8 s |
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 98,9% | 9,1 s |
| 2 | Browser-Use | gemini-3-flash | 95,2% | 46,2 s |

Ambos resultados se obtuvieron con el harness de Steelman Labs, donde gpt-6.2-sol en modo high actua como planificador y Dexter-1 ejecuta el trabajo de raton.

## Requisitos de hardware

- En GPU clase 4090 el servidor se ejecuta con `--device cuda:0`; el despliegue documentado recomienda explicitamente una GPU de clase 4090.
- En Mac con Apple silicon es posible la inferencia local, pero cada paso tarda 700 ms o mas, con degradacion de calidad y fallos en algunos gestos.
- El tamano del repo es de 4,4 GB, lo que orienta los requisitos de almacenamiento y memoria para pesos en safetensors.
- No se especifican cifras de VRAM exactas por cuantizacion ni formatos GGUF o cuantizados en la informacion disponible.
- Opciones de despliegue documentadas: servidor propio de Steelman Labs (`dexter-server serve`), con cliente que se conecta por WebSocket a `ws://<host>:8765/ws`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: prediccion nueva aproximadamente cada 133 ms, o tan rapido como permitan la red y la GPU; cada prediccion se traduce en 4 estados de raton separados 33 ms.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexter-1 0.8B (nokkela-ai) | 0,8B | no disponible | VLA para computer use | Apache 2.0 | Hugging Face |
| SteelmanLabs/Dexter-1-0.8B | 0,8B | no disponible | VLA para computer use (original) | Apache 2.0 | Hugging Face |
| Hcompany/Holo-3.1-0.8B | 0,8B | no disponible | Modelo base VLM sobre Qwen 3.5 0.8B | no disponible | Hugging Face |
| claude-fable-5-2 (harness Claude Code) | no disponible | no disponible | Agente de navegador | propietaria | API |
| gpt-6.2-sol (harness Codex) | no disponible | no disponible | Agente de navegador | propietaria | API |

En HardBench, Dexter-1 0.8B combinado con gpt-6.2-sol obtiene 92,1% frente al 92,0% de claude-fable-5-2 y el 87,0% de gpt-6.2-sol en solitario, con un tiempo medio de 120 s frente a 378 s del primero. En ComponentBench obtiene 98,9% frente al 95,2% de gemini-3-flash con Browser-Use.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan otros idiomas.
- En Mac con Apple silicon la calidad se degrada y algunos gestos fallan por latencia (700 ms o mas por paso).
- El coste publicado en benchmarks no incluye el tiempo de GPU de Dexter-1, por lo que la comparacion economica con APIs propietarias debe ajustarse.
- Es un fork independiente de SteelmanLabs/Dexter-1-0.8B; conviene verificar que los pesos y la documentacion coinciden con el original antes de usarlo en produccion.
- El modelo esta disenado como manipulador de un planificador LLM; su uso autonomo puede degradar la precision en tareas complejas.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni comportamiento fuera de distribucion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte del autor del fork.
- No se documentan formatos cuantizados ni integraciones con frameworks estandar de inferencia (vLLM, llama.cpp, Ollama, TGI), lo que limita su despliegue fuera del servidor propio.

## Enlaces

- Hugging Face (fork): https://huggingface.co/nokkela-ai/Dexter-1-0.8B
- Hugging Face (original): https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Repositorio de codigo (servidor, cliente y MCP): https://github.com/Steelman-Labs/dexter
- Blog de lanzamiento: https://steelmanlabs.com/blog/dexter-1-08b
- Leaderboard HardBench (Stagehand): https://www.stagehand.dev/evals
- Resultados ComponentBench: https://componentbench.com/results
