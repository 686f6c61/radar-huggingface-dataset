# orz99/Dexter-1-0.8B

## Resumen

Dexter-1 0.8B es un modelo Vision-Language-Action (VLA) especializado en computer use, desarrollado por Steelman Labs. Su funcion es traducir una instruccion corta en lenguaje natural (por ejemplo, "Click the Apply button") en acciones concretas de raton: clics, arrastres, scroll y movimientos de cursor sobre la pantalla. Se posiciona como un "manipulador" de bajo nivel pensado para ser orquestado por un LLM planificador, aunque tambien puede usarse de forma autonoma.

El modelo parte de Hcompany/Holo-3.1-0.8B, que a su vez se construye sobre Qwen 3.5 0.8B, y se distribuye con licencia Apache 2.0. Con solo 0.8B parametros, el objetivo es ofrecer control de interfaz grafica de baja latencia y bajo coste, ejecutable en hardware de consumo, delegando el razonamiento de alto nivel a un planner externo.

La relevancia actual radica en su enfoque de "computer use" como problema de control motor: en lugar de generar texto con coordenadas, el modelo consume video de pantalla, estado del raton y un crop ampliado alrededor del cursor, y emite directamente la siguiente accion del puntero. El repositorio ocupa 4.4 GB en safetensors y el modelo se publico el 10 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM backbone (Holo-3.1-0.8B, basado en Qwen 3.5 0.8B) con cabezas de clasificacion de estado y prediccion de accion |
| Parametros totales | 0.8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Dexter-1 emplea un backbone VLM que procesa en un unico forward pass una secuencia multimodal compuesta por: la instruccion en texto, el frame de pantalla mas reciente y otro de 200 ms antes, un recorte ampliado de la pantalla alrededor del cursor, los ultimos 2 segundos de estados del raton y 4 tokens aprendidos. Sobre esa representacion, un clasificador determina el estado de la tarea (en progreso, completada o imposible) y dos cabezas predicen la siguiente accion del cursor: una para la posicion objetivo y otra para el tipo de gesto (move, hold, click, doble clic, clic derecho, scroll arriba y scroll abajo).

El servidor convierte cada prediccion en 4 estados de raton separados 33 ms, con una nueva prediccion aproximadamente cada 133 ms, limitada por la red y la GPU. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el diseno como controlador de bajo nivel con entrada de video y estado temporal del raton, en lugar de un modelo generativo de texto con coordenadas.

## Capacidades

- Percepcion de pantalla como video, incluyendo frame actual y frame de 200 ms antes.
- Control directo del cursor: movimiento, mantener pulsado, clic, doble clic, clic derecho, scroll arriba y scroll abajo.
- Clasificacion del estado de la tarea: en progreso, completada o imposible.
- Ejecucion de instrucciones cortas en lenguaje natural orientadas a acciones de interfaz.
- Uso como manipulador de bajo nivel para un LLM planificador (patron planner + executor).
- Uso autonomo sin planner externo, segun la model card.
- Integracion mediante servidor WebSocket y MCP a traves del repositorio de Steelman Labs.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, audio ni tool calling generico.

## Casos de uso

- Automatizacion de tareas de escritorio repetitivas: el modelo recibe una instruccion corta y ejecuta clics y scroll sobre la interfaz, adecuado por su latencia de prediccion de unos 133 ms y su control directo del cursor.
- Agente de navegacion web guiado por un planner: un LLM de alto nivel descompone la tarea y Dexter-1 ejecuta las acciones de raton, como demuestra el harness de Steelman Labs en HardBench y ComponentBench.
- Testing de interfaces graficas: un pipeline puede lanzar instrucciones como "pulsa el boton de enviar" y verificar el estado de la tarea mediante la clasificacion done/impossible, util para pruebas de regresion de UI.
- Asistencia a usuarios con movilidad reducida: traduccion de ordenes verbales o de texto en acciones de puntero precisas sobre la pantalla.
- RPA ligero en entornos sin API: cuando una aplicacion no expone interfaz programatica, el modelo opera a traves de la GUI como si fuera un usuario.
- Investigacion en agentes VLA: base de 0.8B con licencia Apache 2.0 para experimentar con arquitecturas de control de raton, video de pantalla y estado temporal.
- Orquestacion via MCP: integracion en flujos de agentes que ya usan el protocolo, conectando el cliente al servidor WebSocket en ws://<host>:8765/ws.

## Benchmarks y rendimiento

Resultados publicados en la model card con el harness de Steelman Labs, donde gpt-6.2-sol actua como planner y Dexter-1 como ejecutor de raton.

HardBench (leaderboard Stagehand de 2026-11-18):

| Rank | Harness | Modelo | Precision | Coste por tarea | Tiempo medio por tarea |
|---|---|---|---|---|---|
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 92.1% | $0.80 | 120 s |
| 2 | Claude Code | claude-fable-5-2 | 92.0% | $1.24 | 378 s |
| 7 | Codex | gpt-6.2-sol | 87.0% | $0.39 | 267 s |
| 14 | Codex | gpt-6.1-terra | 79.0% | $0.12 | 312 s |

ComponentBench:

| Rank | Harness | Modelo | Tasa de exito | Tiempo medio por tarea |
|---|---|---|---|---|
| - | Baseline humana | - | 100% | 4.8 s |
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 98.9% | 9.1 s |
| 2 | Browser-Use | gemini-3-flash | 95.2% | 46.2 s |

Nota: el coste indicado corresponde a tokens del planner a precio de lista y excluye el tiempo de GPU de Dexter-1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0.8B parametros en safetensors (repo de 4.4 GB) cabe en GPUs de consumo, aunque la cuantizacion concreta no se documenta.
- GPU recomendadas: una GPU clase RTX 4090 es el ejemplo de despliegue de la model card; en Mac con Apple silicon funciona con inferencia local pero cada paso tarda 700 ms o mas, con perdida de calidad y fallos en algunos gestos.
- Cabe en GPU de consumo: si, segun el ejemplo de la model card con GPU clase 4090.
- Opciones de despliegue: servidor propio de Steelman Labs (`dexter-server serve --host 0.0.0.0 --port 8765 --device cuda:0`), con cliente conectado por WebSocket a `ws://<host>:8765/ws`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: una nueva prediccion aproximadamente cada 133 ms; cada prediccion se traduce en 4 estados de raton separados 33 ms. En Mac con Apple silicon, 700 ms o mas por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexter-1 0.8B | 0.8B | VLA para control de raton (computer use) | no disponible | Apache 2.0 | Hugging Face + GitHub |
| Holo-3.1-0.8B | 0.8B | VLM base (Qwen 3.5 0.8B) | no disponible | no disponible | Hugging Face |
| claude-fable-5-2 | no disponible | Agente computer use de proposito general | no disponible | propietaria | API |
| gemini-3-flash | no disponible | Agente computer use de proposito general | no disponible | propietaria | API |

Dexter-1 se diferencia de los agentes propietarios en que es un componente pequeno y especializado que se combina con un planner, no un agente completo. Frente a su modelo base Holo-3.1-0.8B, anade cabezas de accion y estado y el pipeline de control de raton.

## Limitaciones y advertencias

- Solo soporta ingles; las instrucciones en otros idiomas no estan cubiertas por la model card.
- En Mac con Apple silicon la latencia supera los 700 ms por paso y algunos gestos fallan, lo que degrada la calidad.
- El rendimiento depende de la red y de la GPU; la cadencia de prediccion de 133 ms es un limite superior condicionado por el entorno.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento fuera de distribucion; al ser un modelo de accion, los errores se manifiestan como clics o gestos incorrectos sobre la interfaz.
- No se detallan volumen ni composicion del dataset de entrenamiento, lo que limita la evaluacion de robustez.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base Holo-3.1-0.8B y de Qwen 3.5 0.8B antes de desplegar en produccion.
- Requiere el servidor y el cliente del repositorio de Steelman Labs; no se ofrece un formato de despliegue estandar alternativo.
- El coste reportado en benchmarks excluye el tiempo de GPU de Dexter-1, por lo que el coste real de operacion es mayor que el indicado.

## Enlaces

- Hugging Face: https://huggingface.co/orz99/Dexter-1-0.8B
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Codigo (servidor, cliente y MCP): https://github.com/Steelman-Labs/dexter
- Blog de lanzamiento: https://steelmanlabs.com/blog/dexter-1-08b
- Web de Steelman Labs: https://steelmanlabs.com
- Leaderboard Stagehand: https://www.stagehand.dev/evals
- Resultados ComponentBench: https://componentbench.com/results
- Citacion del modelo: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
