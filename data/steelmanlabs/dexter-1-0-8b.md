# SteelmanLabs/Dexter-1-0.8B

## Resumen

Dexter-1 0.8B es un modelo visión-lenguaje-acción (VLA) especializado en computer use, desarrollado por Steelman Labs. A diferencia de los agentes de navegador convencionales que generan texto estructurado (por ejemplo, coordenadas o JSON) que luego un orquestador debe interpretar, Dexter-1 controla directamente el cursor: recibe una instrucción corta como «Click the "Apply" button» y emite las acciones de ratón (mover, mantener, clic, doble clic, clic derecho, scroll) que un servidor traduce a estados de ratón reales. Está pensado como manipulador de bajo nivel para un planificador LLM, aunque puede usarse de forma autónoma.

El modelo parte de Hcompany/Holo-3.1-0.8B, que a su vez se construye sobre Qwen 3.5 0.8B, y se distribuye con licencia Apache 2.0. Con solo 0.8B parámetros, su propuesta de valor es la latencia y el coste: una predicción cada ~133 ms y un coste marginal de GPU muy inferior al de un LLM grande ejecutando el bucle de control del ratón.

Es relevante porque demuestra un patrón de descomposición de agentes: un LLM planificador caro (por ejemplo, gpt-6.2-sol) más un VLA pequeño y barato que ejecuta la interacción física con la GUI. Los resultados publicados por el autor en HardBench y ComponentBench sitúan esta combinación en cabeza de ambas clasificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM backbone (Qwen 3.5 0.8B vía Holo-3.1-0.8B) con clasificador de estado y dos cabezas de acción (posición objetivo y tipo de gesto) |
| Parametros totales | 0.8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un backbone VLM que procesa en un único forward pass una secuencia compuesta por: la instrucción textual, el fotograma de pantalla más reciente junto con uno de 200 ms antes, un recorte ampliado de la pantalla alrededor del cursor, los últimos 2 segundos de estados de ratón y 4 tokens aprendidos. Sobre esa representación, un clasificador predice el estado de la tarea (en progreso, completada o imposible) y dos cabezas predicen la siguiente acción: una la posición objetivo del cursor y otra el tipo de gesto (mover, mantener, clic, doble clic, clic derecho, scroll arriba y scroll abajo).

El servidor convierte cada predicción en 4 estados de ratón separados 33 ms, con una nueva predicción aproximadamente cada 133 ms (o tan rápido como permitan la red y la GPU). El modelo base es Holo-3.1-0.8B, un fine-tune de Qwen 3.5 0.8B; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO durante el ajuste.

## Capacidades

- Percepción de la pantalla como vídeo: procesa fotogramas consecutivos y un recorte ampliado alrededor del cursor.
- Control directo del cursor: genera posiciones objetivo y gestos de ratón (mover, mantener, clic, doble clic, clic derecho, scroll arriba/abajo).
- Clasificación del estado de la tarea: en progreso, completada o imposible.
- Ejecución de instrucciones cortas de un solo paso, diseñado como manipulador para un planificador LLM.
- Integración mediante servidor WebSocket y un MCP incluido en el repositorio de código.
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de visión general, audio, tool calling de texto ni modo de razonamiento extendido.

## Casos de uso

- Automatización de tareas de escritorio repetitivas: el modelo ejecuta clics y desplazamientos sobre aplicaciones nativas o web a partir de instrucciones cortas, liberando al LLM planificador de la parte de interacción física.
- Agentes de navegador de dos niveles: un LLM grande decide el plan y Dexter-1 ejecuta la manipulación de la GUI, reduciendo el coste por tarea al reservar el modelo caro solo para la planificación.
- Pruebas de interfaz automatizadas: ComponentBench muestra un 98.9% de tasa de éxito en tareas de componentes con un tiempo medio de 9.1 s, adecuado para pipelines de QA sobre UIs.
- Rellenado de formularios y flujos administrativos: instrucciones del tipo «Click the "Apply" button» encajan con tareas de un solo paso sobre pantallas conocidas.
- Robótica y control de interfaces: la etiqueta robotics y el pipeline asociado permiten integrarlo en sistemas que traducen decisiones de alto nivel en acciones de puntero.
- Asistencia a usuarios con movilidad reducida: control del cursor por instrucción en lenguaje natural sobre un escritorio.
- Investigación en agentes VLA: modelo pequeño y de licencia permisiva para experimentar con descomposición planificador-ejecutor y latencias de bucle cerrado.

## Benchmarks y rendimiento

HardBench (leaderboard de Stagehand del 2026-11-18), con gpt-6.2-sol como planificador y Dexter-1 para el ratón:

| Rank | Harness | Modelo | Precision | Coste por tarea | Tiempo medio por tarea |
|---|---|---|---|---|---|
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 92.1% | $0.80 | 120 s |
| 2 | Claude Code | claude-fable-5-2 | 92.0% | $1.24 | 378 s |
| 7 | Codex | gpt-6.2-sol | 87.0% | $0.39 | 267 s |
| 14 | Codex | gpt-6.1-terra | 79.0% | $0.12 | 312 s |

ComponentBench:

| Rank | Harness | Modelo | Tasa de exito | Tiempo medio por tarea |
|---|---|---|---|---|
| - | Baseline humano | - | 100% | 4.8 s |
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 98.9% | 9.1 s |
| 2 | Browser-Use | gemini-3-flash | 95.2% | 46.2 s |

El coste indicado corresponde a tokens a precio de lista; el autor aclara que no incluye el tiempo de GPU de Dexter-1. No se publican resultados de benchmarks aislados del modelo sin planificador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0.8B parámetros y pesos safetensors (repo de 4.4 GB) cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor cita una GPU de clase 4090 para ejecución en vivo; en Mac con Apple Silicon funciona la inferencia local, pero cada paso tarda 700 ms o más, lo que degrada la calidad y provoca fallos en algunos gestos.
- Cabe en GPU de consumo: sí, según la referencia a la RTX 4090 y a Apple Silicon.
- Opciones de despliegue: servidor propio del repositorio (uv run dexter-server serve con --device cuda:0) y cliente WebSocket en ws://<host>:8765/ws; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: una predicción cada ~133 ms en condiciones normales; en Apple Silicon, 700 ms o más por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexter-1 0.8B | 0.8B | VLA de control de cursor | no disponible | Apache 2.0 | Hugging Face + GitHub |
| claude-fable-5-2 (Claude Code) | no disponible | Agente de navegador de propósito general | no disponible | propietaria | API |
| gpt-6.2-sol (Codex) | no disponible | Agente de navegador de propósito general | no disponible | propietaria | API |
| gemini-3-flash (Browser-Use) | no disponible | Agente de navegador de propósito general | no disponible | propietaria | API |

La comparación es asimétrica: Dexter-1 es un ejecutor de bajo nivel que necesita un planificador, mientras que los modelos citados son agentes completos. En las tablas del autor, la combinación planificador + Dexter-1 supera en precisión y tiempo a los agentes monolíticos, aunque con mayor coste por tarea en HardBench que gpt-6.1-terra.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de funcionamiento en otros idiomas.
- Diseñado para instrucciones cortas de un solo paso; no es un planificador y requiere un LLM externo para tareas multi-paso.
- En Apple Silicon la latencia (700 ms o más por paso) degrada la calidad y provoca fallos en algunos gestos.
- Los resultados de benchmarks se obtuvieron con el harness propietario de Steelman Labs y un planificador concreto (gpt-6.2-sol high), por lo que no son directamente extrapolables a otros orquestadores.
- El coste por tarea reportado excluye el tiempo de GPU de Dexter-1, lo que infravalora el coste real de la solución.
- Riesgo de alucinación en la clasificación de estado (marcar como completada una tarea no finalizada) y en la selección de posición objetivo sobre pantallas no vistas.
- No se documentan sesgos conocidos, límites de contexto ni comportamiento ante resoluciones o escalados de pantalla distintos de los de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base Holo-3.1-0.8B.

## Enlaces

- Hugging Face: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Código (servidor, cliente y MCP): https://github.com/Steelman-Labs/dexter
- Blog de lanzamiento: https://steelmanlabs.com/blog/dexter-1-08b
- Web de Steelman Labs: https://steelmanlabs.com
- Leaderboard HardBench (Stagehand): https://www.stagehand.dev/evals
- Resultados ComponentBench: https://componentbench.com/results
