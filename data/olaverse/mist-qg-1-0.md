# olaverse/MIST-QG-1.0

## Resumen

MIST-QG-1.0 es un modelo de generacion de preguntas (question generation) desarrollado por Olaverse, un fine-tune completo del modelo base Qwen3.5-4B-Base. Su proposito es leer un pasaje de texto y generar las preguntas que ese pasaje responde, en el mismo idioma del pasaje o en ingles o frances. Esto lo convierte en una herramienta especializada para construir datos de entrenamiento de recuperacion (query-passage pairs) para embedders y rerankers. Con 4.539 millones de parametros, esta disenado para generar preguntas a gran escala de forma economica.

El modelo forma parte de la familia MIST de Olaverse, junto con MIST-Embed y MIST-Rerank, y esta entrenado sobre 324 idiomas, con especial enfasis en lenguas de bajos recursos, incluidas muchas africanas. Destaca por ofrecer calidad comparable a modelos mucho mayores en su tarea especifica: segun la model card, un 47% de sus preguntas son utilizables de media en 238 idiomas, frente al 43% de Llama 3.3 70B, el 39% de gpt-oss-20b y el 42% de Qwen3.5-9B.

Su relevancia actual radica en que permite generar datos de entrenamiento multilingues de recuperacion a bajo coste y en una sola GPU, algo critico para lenguas con pocos recursos donde no existen datasets de preguntas. Es un modelo de proposito especifico, no un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura vision-lenguaje Qwen3.5, uso solo de la parte de texto) |
| Parametros totales | 4.539.265.536 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card recomienda pasajes de hasta ~2.000 caracteres y max_model_len=4096 en vLLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 324 idiomas, con cobertura reforzada de lenguas de bajos recursos y africanas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

MIST-QG-1.0 es un fine-tune completo del modelo Qwen3.5-4B-Base. Dado que Qwen3.5 es una arquitectura vision-lenguaje, el modelo se carga con `AutoModelForImageTextToText`, aunque MIST-QG utiliza unicamente su rama de texto. Se trata de un transformer decoder-only de 4.539 millones de parametros.

El entrenamiento se realizo sobre 324 idiomas, con cobertura deliberada de lenguas de bajos recursos, incluidas muchas africanas con solo unos cientos de pasajes de entrenamiento. El modelo se entreno para producir preguntas en el idioma del pasaje o en ingles/frances (cross-lingual). La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion principal es la especializacion en generacion de preguntas utilizables (que el pasaje responda, que la pregunta recupere su propio pasaje, que no este copiada del pasaje y que este en el idioma solicitado).

## Capacidades

- Generacion de preguntas a partir de pasajes de texto, en el mismo idioma del pasaje o en ingles/frances.
- Generacion de query-passage pairs para entrenamiento de embedders y rerankers.
- Capacidad cross-lingual: generar preguntas en ingles o frances sobre pasajes en cualquiera de los 324 idiomas.
- Cobertura multilingue amplia, con rendimiento destacado en lenguas de bajos recursos y africanas.
- Generacion de preguntas "en tus propias palabras" (no copiadas literalmente del pasaje).
- Formato de salida estructurado: una pregunta por linea, cada una comenzando con `- `.
- No es un modelo conversacional ni de chat: el prompt es texto plano, sin plantilla de chat.
- No se documentan capacidades de tool calling, function calling, agentes ni modo de razonamiento (thinking).

## Casos de uso

- Generacion de datos de entrenamiento para recuperacion multilingue: el modelo convierte corpus de pasajes en pares query-passage para entrenar embedders y rerankers, cubriendo idiomas sin datasets previos.
- Ampliacion de cobertura para lenguas de bajos recursos: genera preguntas en idiomas africanos o minoritarios con solo cientos de pasajes disponibles, donde otros modelos fallan.
- Creacion de datasets cross-lingual: genera preguntas en ingles o frances sobre pasajes en otros idiomas para entrenar recuperacion cross-lingual.
- Evaluacion de sistemas RAG: genera preguntas de referencia a partir de documentos para medir la calidad de recuperacion de un pipeline.
- Generacion de FAQs y material de estudio: a partir de documentacion tecnica o articulos, produce preguntas que el texto responde.
- Sintesis de datos a gran escala: al ser un modelo de 4B que corre en una sola GPU con vLLM, permite procesar millones de pasajes de forma economica.
- Aumento de datasets de QA: crea pares pregunta-respuesta potenciales a partir de corpus no anotados para tareas de question answering.

## Benchmarks y rendimiento

Segun la model card, la metrica es el porcentaje de preguntas "utilizables" (el pasaje las responde, recuperan su propio pasaje, no estan copiadas y estan en el idioma solicitado). Mayor es mejor.

| Modelo | Preguntas utilizables (media 238 idiomas) | Lenguas raras | Cross-lingual |
|---|---|---|---|
| MIST-QG-1.0 (4B) | 47% | 31% | 82% |
| Qwen3.5-27B | 47% | 15-25% (rango de modelos hasta 70B) | 71% |
| Qwen3.5-9B | 42% | no disponible | no disponible |
| Llama 3.3 70B | 43% | 15-25% (rango) | 70% |
| gpt-oss-20b | 39% | 15-25% (rango) | no disponible |
| Gemma 4 31B | 51% | no disponible | 68% |

Datos adicionales de la model card: round-trip R@1 de 0,70 (las preguntas recuperan su propio pasaje mas a menudo que cualquier otro modelo). No se detallan resultados de MMLU, HumanEval ni GSM8K, ya que no son la tarea del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 9 GB solo para pesos; con overhead de activaciones y KV cache, en torno a 12-16 GB.
- GPU recomendadas: una sola GPU con al menos 16-24 GB. A100, H100 o L40S para produccion a gran escala; RTX 4090 (24 GB) suficiente para bfloat16.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantizacion (no documentada oficialmente).
- Opciones de despliegue: vLLM (recomendado por el autor, con `max_model_len=4096`), transformers. No se documentan GGUF, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; el autor indica que al ser 4B corre comodamente en una sola GPU con vLLM, lo que hace practica la generacion para millones de pasajes.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Preguntas utilizables | Cross-lingual | Licencia |
|---|---|---|---|---|---|
| MIST-QG-1.0 | 4B | Generacion de preguntas | 47% | 82% | Apache 2.0 |
| Qwen3.5-9B | 9B | Generacion general | 42% | no disponible | no disponible |
| Qwen3.5-27B | 27B | Generacion general | 47% | 71% | no disponible |
| Llama 3.3 70B | 70B | Generacion general | 43% | 70% | Llama license |
| Gemma 4 31B | 31B | Generacion general | 51% | 68% | no disponible |

MIST-QG-1.0 iguala o supera en su tarea especifica a modelos de 9B, 27B y 70B, y solo Gemma 4 31B obtiene una media global superior (51%), aunque MIST-QG lidera en lenguas raras y en cross-lingual. La comparacion con modelos especificos de generacion de preguntas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito especifico: no es un asistente conversacional; el prompt debe seguir el formato exacto sin plantilla de chat.
- Riesgo de alucinacion: aunque el objetivo es que el pasaje responda la pregunta, pueden generarse preguntas no cubiertas por el texto.
- Limite de longitud: la model card recomienda pasajes de hasta ~2.000 caracteres; no se documenta la longitud de contexto real.
- Idiomas no latinos y de bajos recursos: aunque entrenado en 324 idiomas, la calidad varia y en lenguas muy raras el porcentaje de preguntas utilizables baja al 31%.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B-Base.
- Existe una version mas reciente (MIST-QG-1.1) que permite elegir el numero de preguntas y anade mas direcciones cross-lingual; para nuevos proyectos conviene evaluar 1.1.
- No se documentan sesgos especificos ni resultados de benchmarks generales (MMLU, HumanEval, GSM8K), por lo que no debe evaluarse como modelo de razonamiento general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/MIST-QG-1.0
- Version mas reciente: https://huggingface.co/olaverse/MIST-QG-1.1
- Coleccion MIST-QG 1.1: https://huggingface.co/collections/olaverse/mist-qg-11-6af865b795c64cce97c1f0a1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
