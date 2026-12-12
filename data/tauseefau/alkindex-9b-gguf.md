# tauseefau/alkindex-9b-GGUF

## Resumen

Alkindex 9B es un ajuste fino (QLoRA) del modelo base Qwen3.5-9B, desarrollado por el usuario tauseefau, especializado en la generación de planes de página para informes de Power BI a partir de peticiones en lenguaje natural. Dado un modelo de datos con sus tablas, columnas y medidas, el modelo produce un plan en JSON (visuales, medidas, granularidad, filtros, top N) que la aplicación Alkindex valida y ejecuta sobre los datos del usuario antes de construir nada. También genera consultas DAX.

El modelo resuelve un problema muy concreto del ecosistema de analítica empresarial: traducir una intención expresada en inglés a una estructura de informe ejecutable y verificable, reduciendo el trabajo manual de diseño y validación. Se distribuye en formato GGUF cuantizado para su uso local con Ollama y está pensado para integrarse en un flujo con comprobador, no como generador autónomo.

Con 8.953.803.264 parámetros y una licencia Apache 2.0, es relevante para equipos que trabajan con Microsoft Fabric y Power BI y quieren un modelo local, sin dependencia de API, para asistir en la creación de informes. El autor mantiene además un hermano menor de 4B y publica el código de entrenamiento y evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, ajuste LoRA) |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con secuencias de hasta 8.192 tokens) |
| Tipos de cuantización | GGUF, con Q4_K_M como referencia publicada (aproximadamente 5,7 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destinado a Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y se ajusta mediante LoRA con rango 16 y alpha 32, durante 2 épocas, con secuencias de hasta 8.192 tokens y en una única GPU alquilada. El conjunto de datos de la versión v8 contiene 5.555 ejemplos. Los planes de página se generaron con un modelo profesor (DeepSeek v4.1 flash) sobre 21 conjuntos de datos abiertos y se conservaron solo cuando validaban y se ejecutaban correctamente en DuckDB y un juez consideraba que respondían a la petición. Las respuestas DAX se ejecutaron sobre un modelo semántico de demostración y también se evaluaron con un juez; el conjunto se completa con filas previas de uso de herramientas de Fabric, T-SQL y DAX.

La innovación principal no está en la arquitectura, sino en el pipeline de datos y en la evaluación orientada a la ejecutabilidad: el modelo aprende a producir salidas que cumplen un esquema y que pueden ejecutarse sobre datos reales. El autor advierte que el modelo planifica pero no comprueba, por lo que debe usarse junto a un validador externo (la propia aplicación Alkindex ejecuta cada visual sobre los datos del usuario).

## Capacidades

- Generación de planes de página de Power BI en JSON: visuales, medidas, granularidad, filtros y top N.
- Generación de consultas DAX.
- Uso de herramientas de Microsoft Fabric (tool use) en tareas de documentación y comandos.
- Generación de T-SQL (incluido en los datos de entrenamiento).
- Razonamiento multi-paso orientado a la planificación de informes.
- Modo de razonamiento (etiquetas think) desactivable mediante `"think": false` en la API de Ollama o `"reasoning_effort": "none"` en el endpoint compatible con OpenAI.
- Capacidad conversacional en inglés.
- No dispone de capacidades de visión ni de audio según la información disponible.

## Casos de uso

- Asistencia al diseño de informes en Power BI: el modelo recibe el esquema del modelo semántico y una petición en inglés y devuelve un plan JSON que la aplicación valida y ejecuta sobre los datos antes de construir el informe, lo que reduce el tiempo de iteración del analista.
- Generación de DAX en producción: produce medidas y consultas DAX que se ejecutan sobre un modelo semántico de demostración; útil para acelerar la creación de medidas en equipos de analítica, siempre con revisión humana.
- Automatización de tareas en Microsoft Fabric: el modelo usa herramientas y responde con comandos (`fab`/`az`) en tareas de documentación, lo que permite integrarlo en asistentes internos de operaciones.
- Validación previa de consultas: al generar planes que se ejecutan en DuckDB antes de aplicarse, sirve para prototipar informes sobre conjuntos de datos abiertos sin tocar el entorno de producción.
- Asistente local para equipos de BI: al ejecutarse con Ollama en una GPU de 8 GB o más, permite desplegar un asistente de planificación sin enviar esquemas de datos a servicios externos.
- Generación de T-SQL en flujos de datos: el modelo incorpora ejemplos de T-SQL y puede asistir en la redacción de consultas dentro de pipelines de datos.
- Evaluación de calidad de planes: el pipeline del autor (plan → validación → ejecución en DuckDB → juicio) puede reutilizarse como banco de pruebas para medir la fiabilidad de asistentes de BI.

## Benchmarks y rendimiento

Resultados publicados por el autor (v8), con Q4_K_M en Ollama, temperatura 0 y razonamiento desactivado. Los planes se puntúan con el comprobador de Alkindex: deben parsear, validar contra el esquema y ejecutar todas las consultas de los visuales sobre los datos.

| Conjunto de prueba | Casos | 9B v8 | 9B v7 | 4B v8 |
|---|---|---|---|---|
| Retenido: conjuntos de Ofcom, nunca vistos en entrenamiento | 99 | 96,0% | 80,8%* | 69,7% |
| Difícil: las peticiones más complejas | 264 | 82,6% | 73,9% | 70,1% |
| Evaluación | 350 | 94,9% | 93,1%* | 92,0% |
| Nuevos: tres conjuntos sintéticos de negocio | 90 | 100% | 100%* | 100% |

\* medido con la versión anterior del comprobador; el resto con la actual.

Uso de herramientas de Fabric (30 tareas retenidas, sin inicio de sesión en Fabric, por lo que las respuestas debían provenir de la documentación; razonamiento desactivado):

| Modelo | Respondió | Usó herramienta | Fundamentado | Fundamentado con comandos |
|---|---|---|---|---|
| 9B v8 | 87% | 100% | 83% | 8/9 |
| 4B v8 | 97% | 100% | 83% | 6/10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,7 GB para la cuantización Q4_K_M.
- GPU recomendada: cualquier GPU con 8 GB o más de VRAM; en tarjetas menores funciona con offload a CPU, con menor velocidad.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 8 GB o más.
- Opciones de despliegue: Ollama (`ollama pull hf.co/tauseefau/alkindex-9b-GGUF:Q4_K_M`), con endpoints `/api/chat` y compatibilidad con la API de OpenAI en `/v1/chat/completions`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alkindex 9B (este) | 8.953.803.264 | No disponible | Planes de Power BI y DAX | Apache 2.0 | GGUF en Hugging Face |
| Alkindex 4B | No disponible | No disponible | Mismo enfoque, menor tamaño | Apache 2.0 (según el modelo hermano) | GGUF en Hugging Face |
| Qwen3.5-9B (base) | 9B (aproximado) | No disponible | Modelo generalista | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar con modelos generalistas de tamaño similar; la comparación publicada se limita a las versiones 9B v7, 9B v8 y 4B v8 del propio autor.

## Limitaciones y advertencias

- El modelo planifica pero no comprueba: un plan que pasa la validación puede responder a una pregunta ligeramente distinta de la formulada; es necesario un comprobador o revisión humana.
- El DAX para inteligencia temporal, ranking y totales acumulados fue el área más débil en la última prueba de DAX del autor (v6).
- El modelo solo soporta inglés según la model card.
- El razonamiento debe desactivarse explícitamente; de lo contrario, la respuesta puede quedar en el campo de razonamiento y el contenido quedar vacío.
- La aplicación Alkindex no está publicada todavía; el uso del modelo fuera de ese flujo requiere implementar la validación y ejecución por cuenta propia.
- Riesgo de alucinación en la generación de planes y DAX no verificado; no se han documentado sesgos específicos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tauseefau/alkindex-9b-GGUF
- Modelo hermano de 4B: https://huggingface.co/tauseefau/alkindex-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de entrenamiento y evaluación: https://github.com/tauseefau/alkindex
