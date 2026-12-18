# olaverse/MIST-QG-1.1

## Resumen

MIST-QG-1.1 es un modelo de generacion de preguntas y consultas desarrollado por Olaverse, un fine-tune completo de MIST-QG-1.0 (a su vez basado en Qwen3.5-4B-Base). Su proposito es leer un pasaje y generar las preguntas que ese pasaje responde, en el idioma que el usuario elija, para construir pares consulta-pasaje destinados al entrenamiento de modelos de recuperacion (embedders y rerankers).

Con 4.539 millones de parametros, el modelo destaca por su cobertura multilingue: fue entrenado sobre 324 idiomas, incluidos idiomas africanos y de bajos recursos con apenas unos cientos de pasajes de entrenamiento. La version 1.1 anade control sobre el numero de preguntas solicitadas y amplia las direcciones cross-linguales (pasaje en cualquier idioma a preguntas en ingles o frances, y pasaje en ingles o frances a preguntas en 30 idiomas ampliamente hablados).

Su relevancia actual radica en que ofrece calidad de modelos mucho mayores (comparable a Qwen3.5-27B o Llama 3.3 70B en su metrica de preguntas usables) con un coste de inferencia de 4B, lo que lo hace practico para generar datos sinteticos de recuperacion a escala de millones de pasajes en una sola GPU. Se distribuye bajo licencia Apache 2.0 y cuenta con versiones GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B-Base, familia qwen3_5) |
| Parametros totales | 4.539.265.536 (~4,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa max_model_len=4096 |
| Tipos de cuantizacion | no especificados en la model card; existen versiones GGUF en el repositorio olaverse/MIST-QG-1.1-GGUF |
| Idiomas soportados | 324 idiomas (multilingue), incluyendo espanol, ingles, chino, hindi, arabe, y multitud de idiomas africanos y de bajos recursos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

MIST-QG-1.1 es un fine-tune completo de MIST-QG-1.0, que a su vez parte de Qwen3.5-4B-Base. La arquitectura subyacente es un transformer de la familia Qwen3.5 con 4.539 millones de parametros. El modelo esta especializado en una tarea concreta: dada una entrada de texto (pasaje) y una instruccion en texto plano, generar preguntas que el pasaje responde, una por linea, con el prefijo `- `.

El entrenamiento se realizo sobre 324 idiomas, con enfasis en idiomas de bajos recursos (especialmente africanos). No se detallan en la model card el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal de la version 1.1 respecto a 1.0 es el control explicito del numero de preguntas (el usuario puede pedir "3 questions in Spanish" y el modelo genera hasta tres) y la ampliacion de direcciones cross-linguales. El prompt es texto plano sin plantilla de chat, y el modelo se detiene tras generar la lista de preguntas.

## Capacidades

- Generacion de preguntas a partir de pasajes, en el idioma solicitado por el usuario.
- Generacion de consultas (query generation) para recuperacion de informacion.
- Control del numero de preguntas: el usuario puede solicitar N preguntas (probado de 1 a 5 en cross-lingual, con cumplimiento exacto) o dejar que el modelo decida.
- Generacion cross-lingual: pasaje en cualquier idioma a preguntas en ingles o frances; pasaje en ingles o frances a preguntas en 30 idiomas ampliamente hablados; pasaje en uno de esos 30 idiomas a preguntas en otro de ellos.
- Cobertura multilingue de 324 idiomas, con rendimiento destacado en idiomas de bajos recursos.
- Generacion de datos sinteticos para entrenamiento de embedders y rerankers.
- Capacidad conversacional y de generacion de texto generica (segun los tags del Hub), aunque la especializacion principal es la generacion de preguntas.
- No se documentan capacidades de tool calling, agentes, vision o audio en la informacion disponible.

## Casos de uso

- Generacion de datos sinteticos para entrenar embedders y rerankers: el modelo convierte millones de pasajes en pares consulta-pasaje; su round-trip R@1 de 0,70 indica que las preguntas generadas recuperan su propio pasaje con alta frecuencia, lo que produce pares de entrenamiento de calidad.
- Construccion de datasets de recuperacion multilingue: al cubrir 324 idiomas, permite generar datos de entrenamiento para sistemas de busqueda en idiomas con pocos recursos donde no existen datasets anotados.
- Generacion de preguntas cross-lingual para evaluacion: un pasaje en un idioma minoritario puede convertirse en preguntas en ingles o frances para evaluar sistemas de recuperacion cross-lingual.
- Aumento de datos para QA (question answering): a partir de corpus documentales se generan preguntas que el pasaje responde, utiles para entrenar o evaluar modelos de QA extractivo.
- Generacion de consultas de busqueda realistas: el modelo produce consultas en lenguaje natural que un usuario haria sobre un documento, utiles para simular trafico de busqueda o entrenar rerankers.
- Procesamiento por lotes a gran escala: con 4B de parametros y soporte de vLLM, es viable generar preguntas para millones de pasajes en una sola GPU, integrándose en pipelines de preparacion de datos.
- Adaptacion a idiomas de bajos recursos: para proyectos que necesitan datos de entrenamiento en idiomas africanos o minoritarios, el modelo mantiene un 28% de preguntas usables en los idiomas mas raros, frente al 15-25% de modelos de hasta 70B.
- Control de volumen en generacion: en escenarios donde se requiere un numero fijo de preguntas por pasaje (por ejemplo, 3 preguntas por documento para un dataset balanceado), el modelo cumple exactamente con N en prompts cross-lingual.

## Benchmarks y rendimiento

La model card reporta una metrica propia: el porcentaje de preguntas "usables" (una pregunta es usable cuando el pasaje la responde, encuentra su propio pasaje en busqueda, no esta copiada del pasaje y esta en el idioma solicitado).

| Metrica | MIST-QG-1.1 | Qwen3.5-27B | Llama 3.3 70B | Qwen3.5-9B | gpt-oss-20b | Gemma 4 31B |
|---|---|---|---|---|---|---|
| Preguntas usables (media 238 idiomas) | 46% | 47% | 43% | 42% | 39% | 51% |
| Preguntas usables en idiomas mas raros | 28% | 15-25% (rango Qwen/gpt-oss/Llama hasta 70B) | 15-25% | 15-25% | 15-25% | 32% |
| Cross-lingual (preguntas EN/FR sobre pasaje en otro idioma) | 77% | 71% | 70% | no disponible | no disponible | 67% |
| Round-trip R@1 | 0,70 | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los valores de Qwen, gpt-oss y Llama en idiomas raros se reportan como rango agregado en la model card, no por modelo individual. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Con 4,539B de parametros, en FP16 se requieren aproximadamente 9-10 GB de VRAM; en cuantizacion de 8 bits, unos 5 GB; en 4 bits, unos 3 GB (estimaciones basadas en el tamano del modelo, no confirmadas por el autor).
- GPU recomendadas: el autor indica que "funciona comodamente en una sola GPU con vLLM", sin especificar modelos concretos.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas de VRAM en cuantizacion (no confirmado por el autor). El repositorio GGUF (olaverse/MIST-QG-1.1-GGUF) permite ejecucion en llama.cpp.
- Opciones de despliegue: vLLM (recomendado por el autor), llama.cpp (via GGUF), transformers; tambien disponible como API gestionada en Olaverse (endpoint `POST /v1/questions/generate`, modelo `mist-qg-1.1`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Preguntas usables (media) | Idiomas raros | Cross-lingual | Licencia |
|---|---|---|---|---|---|---|
| MIST-QG-1.1 | 4,5B | no disponible | 46% | 28% | 77% | Apache 2.0 |
| Qwen3.5-27B | 27B | no disponible | 47% | 15-25% | 71% | no disponible |
| Llama 3.3 70B | 70B | no disponible | 43% | 15-25% | 70% | no disponible |
| Gemma 4 31B | 31B | no disponible | 51% | 32% | 67% | no disponible |

MIST-QG-1.1 logra un rendimiento en generacion de preguntas comparable a modelos entre 6 y 15 veces mas grandes, con ventaja en cross-lingual y en idiomas de bajos recursos. No se dispone de datos de contexto ni de licencias de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la model card.
- Riesgo de alucinacion: no se detalla; la metrica de "preguntas usables" sugiere que el modelo puede generar preguntas que el pasaje no responde, por lo que se recomienda filtrar la salida en produccion.
- Limitaciones de contexto: no se especifica la longitud maxima de contexto; el ejemplo de vLLM usa max_model_len=4096 y la model card recomienda pasajes de hasta ~2.000 caracteres.
- El modelo espera prompts en texto plano sin plantilla de chat, con los nombres de idioma escritos completos en ingles (por ejemplo, "Spanish", "Japanese"); el incumplimiento de este formato puede degradar la salida.
- En generacion en el mismo idioma, el numero N solicitado se trata como maximo: el modelo puede generar menos preguntas si el pasaje no contiene suficientes preguntas distintas, lo que puede desbalancear datasets si se espera un numero fijo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales de los modelos base (Qwen3.5-4B-Base) en la informacion disponible.
- El modelo esta especializado en generacion de preguntas; su uso como modelo generico de chat o razonamiento no esta evaluado en la informacion proporcionada.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan compararlo en tareas generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/MIST-QG-1.1
- Modelo base (MIST-QG-1.0): https://huggingface.co/olaverse/MIST-QG-1.0
- Modelo base original (Qwen3.5-4B-Base): https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Versiones GGUF: https://huggingface.co/olaverse/MIST-QG-1.1-GGUF
- Coleccion MIST-QG 1.1: https://huggingface.co/collections/olaverse/mist-qg-11-6af865b795c64cce97c1f0a1
- Consola de desarrollador de Olaverse: https://console.olaverselab.com
- Documentacion de la API de preguntas: https://docs.olaverselab.com/api/questions/
