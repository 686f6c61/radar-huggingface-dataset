# pockettravel/qwen3-4b-instruct-2507-travel-it-GGUF

## Resumen

El modelo `qwen3-4b-instruct-2507-travel-it-GGUF` es un ajuste fino por LoRA del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario pockettravel para la aplicación Android Pocket Travel. Su propósito es muy concreto: actuar como asistente turístico completamente offline en un dispositivo móvil, respondiendo en italiano en un máximo de tres frases y utilizando exclusivamente el contexto de guía turística que recibe en el prompt. No es un chatbot de propósito general ni una fuente de conocimiento autónoma; si el contexto no contiene la respuesta, el modelo debe rechazar la pregunta de forma explícita.

La relevancia de esta ficha es limitada por decisión del propio autor: el modelo está marcado como obsoleto ("outdated model, for tests only"). Ha sido sustituido por `qwen3.5-4b-travel-it-GGUF`, entrenado sobre un dataset más reciente y con una tasa menor de rechazos incorrectos. Este repositorio se mantiene únicamente por compatibilidad con Pocket Travel 0.13 y versiones anteriores, y para comparar ambos modelos.

Técnicamente se distribuye como un único archivo GGUF Q4_K_M con matriz de importancia (imatrix), de 2.382 MiB, derivado de un modelo base de 4.022.468.096 parámetros. La licencia CC BY-SA 4.0 y su naturaleza de ajuste específico para recuperación aumentada sobre Wikivoyage lo convierten en un caso de estudio interesante de fine-tuning orientado a producto más que en una alternativa generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (configuración de la app; contexto nativo del modelo base no disponible en la información) |
| Tipos de cuantización | Q4_K_M con importance matrix (único archivo publicado) |
| Idiomas soportados | italiano (it), inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parámetros. Sobre ese modelo base se aplicó un ajuste fino LoRA en 16 bits mediante Unsloth, con una sola época, calculando la pérdida únicamente sobre los tokens de respuesta y ponderando por categoría de pregunta. Posteriormente, el adaptador LoRA se fusionó en los pesos base y el resultado se cuantizó a GGUF Q4_K_M con matriz de importancia.

El dataset de entrenamiento consta de 32.685 pares sintéticos pregunta/respuesta con respuestas extractivas, de los cuales alrededor del 22% son ejemplos de rechazo. Se construyó a partir de volcados de Wikimedia del 1 de octubre de 2026: Wikivoyage en italiano (páginas de países y ciudades, limpiadas con el mismo código que usan las guías de la app), Wikipedia en italiano (artículos sobre cocina, cultura, telecomunicaciones y medios; historia y clima de ciudades), secciones de Wikivoyage en inglés traducidas automáticamente al italiano con MarianMT (`Helsinki-NLP/opus-mt-tc-big-en-it`, CC BY 4.0, marcadas en `ATTRIBUTION.tsv`), datos rápidos de Wikidata (capital, moneda, prefijo telefónico, sentido de circulación), números de emergencia y resúmenes de vacunación. Los contextos se formatean con 1 a 3 secciones de guía, replicando la estructura exacta que emplea la aplicación en producción.

## Capacidades

- Generación de respuestas extractivas en italiano, limitadas a un máximo de tres frases por respuesta.
- Respuesta anclada al contexto: solo utiliza la información de las secciones de guía incluidas en el prompt.
- Rechazo explícito cuando el contexto no contiene la respuesta, con tasas medidas superiores al 90% en la mayoría de categorías.
- Manejo de preguntas sobre países, ciudades, historia, clima, lugares cercanos y salidas o próximas partidas.
- Comprensión de preguntas formuladas fuera de las plantillas de entrenamiento (evaluado con paráfrasis).
- Funcionamiento completamente offline en dispositivo móvil mediante llama.cpp.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido según la información disponible.
- Soporte multilingüe limitado a italiano e inglés; la interfaz y las respuestas están orientadas al italiano.

## Casos de uso

- Asistente turístico offline en Android: la app Pocket Travel busca en la guía Wikivoyage descargada de una región mediante SQLite FTS, inserta de 1 a 3 secciones en el prompt y consulta al modelo. El ajuste garantiza respuestas breves y ancladas al texto de la guía, evitando que el modelo invente datos turísticos.
- Consultas sobre datos prácticos de un país: capital, moneda, prefijo telefónico, sentido de circulación, números de emergencia y requisitos de vacunación, extraídos de Wikidata y de resúmenes de salud incluidos en el contexto.
- Preguntas sobre historia y clima de una ciudad: el modelo responde a partir de los artículos de Wikipedia en italiano incorporados como contexto, con una tasa de rechazo incorrecto del 0% en la evaluación.
- Recomendaciones de lugares cercanos: dado un contexto con lugares próximos, el modelo responde qué hay cerca; conviene revisar esta categoría porque presenta un 21,4% de rechazos incorrectos sobre preguntas que sí eran respondibles.
- Consultas sobre próximas salidas o transportes: responde a partir de las secciones de guía que contienen horarios o salidas, con un 0% de rechazos incorrectos en la evaluación.
- Evaluación comparativa de fine-tuning para RAG: al estar marcado como obsoleto y conservarse para comparación, sirve como referencia para medir el impacto de un dataset más nuevo frente a `qwen3.5-4b-travel-it-GGUF`.
- Prototipado de asistentes RAG de dominio restringido en dispositivos con 8 GB de RAM o más, usando el prompt de sistema de la model card como plantilla.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de test reservado de 508 preguntas sobre 11 países no vistos en entrenamiento, con contextos con la misma forma que los de la app, decodificación greedy con llama.cpp. El modelo base comparado es la cuantización oficial `unsloth/Qwen3-4B-Instruct-2507-GGUF` (UD-Q4_K_XL).

| Métrica | Este modelo | Modelo base |
|---|---|---|
| Rechaza con contexto vacío | 100% | 100% |
| Rechaza preguntas fuera de tema | 99,1% | 95,5% |
| Rechaza preguntas parafraseadas de país con tema ausente del contexto | 97,7% | 70,5% |
| Rechaza preguntas de ciudad con tema ausente de la página | 90% | 70% |
| Rechaza preguntas de historia o clima de ciudad no cubiertas | 100% | 100% |
| Rechaza preguntas "qué hay cerca" sin lugar coincidente | 100% | 90% |
| Rechaza preguntas de salidas sin salida coincidente | 100% | 60% |
| Rechaza incorrectamente preguntas de país respondibles | 2,5% | 13,1% |
| Rechaza incorrectamente preguntas de ciudad respondibles | 2% | 10% |
| Rechaza incorrectamente preguntas de historia o clima respondibles | 0% | 4,2% |
| Rechaza incorrectamente preguntas "qué hay cerca" respondibles | 21,4% | 0% |
| Rechaza incorrectamente preguntas de salidas respondibles | 0% | 21,4% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o RAM estimada: 3.037 MiB en uso (pesos, caché KV y buffers de cómputo) con contexto de 4.096 tokens, batch 512 y caché KV en f16, medido con llama.cpp en CPU x86.
- RAM de dispositivo recomendada por el autor: 8 GB o más. Con unos 0,4 GB para la app, modelo y aplicación ocupan aproximadamente el 42% de esa RAM.
- Cabe en GPU de consumo: el archivo de 2.382 MiB es compatible con tarjetas de 4 GB o más; no se especifican modelos concretos de GPU en la información disponible.
- Despliegue: llama.cpp (`llama-server -m qwen3-4b-instruct-2507-travel-it-Q4_K_M.gguf -c 4096`). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| qwen3-4b-instruct-2507-travel-it-GGUF | 4.022 millones | 4.096 (app) | RAG turístico offline en italiano | CC BY-SA 4.0 | Obsoleto, solo pruebas |
| qwen3.5-4b-travel-it-GGUF | no disponible | no disponible | RAG turístico offline, dataset más nuevo | no disponible | Sucesor recomendado |
| Qwen3-4B-Instruct-2507 (base) | 4.022 millones | no disponible | Chat generalista | no disponible | Modelo base |
| unsloth/Qwen3-4B-Instruct-2507-GGUF (UD-Q4_K_XL) | 4.022 millones | no disponible | Chat generalista cuantizado | no disponible | Referencia de comparación en la evaluación |

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el autor: solo se mantiene por compatibilidad con Pocket Travel 0.13 y anteriores y para comparación. Para uso nuevo debe emplearse `qwen3.5-4b-travel-it-GGUF`.
- No es un chatbot generalista ni una fuente de conocimiento: sin contexto debe rechazar, y fuera de ese uso su comportamiento no está garantizado.
- Tasa elevada de rechazos incorrectos en preguntas "qué hay cerca" respondibles (21,4%), muy superior al 0% del modelo base.
- Riesgo de alucinación si se usa sin el prompt de sistema y el contexto adecuados; el ajuste está diseñado para anclar la respuesta al contexto, no para eliminarla por completo.
- Idiomas limitados a italiano e inglés; las respuestas y la interfaz están pensadas para italiano.
- Contexto operativo de 4.096 tokens en la app; no se documenta el contexto nativo del modelo base en la información disponible.
- Licencia CC BY-SA 4.0: impone compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial y la redistribución.
- El dataset incluye traducciones automáticas con MarianMT y datos de Wikidata, con posibles errores de traducción o desactualización.
- No se han publicado benchmarks estándar de razonamiento, código o matemáticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pockettravel/qwen3-4b-instruct-2507-travel-it-GGUF
- Sucesor recomendado: https://huggingface.co/pockettravel/qwen3.5-4b-travel-it-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantización de referencia del modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- Repositorio de la app Pocket Travel: https://github.com/miracle091/pocket-travel
- Modelo de traducción MarianMT: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-it
