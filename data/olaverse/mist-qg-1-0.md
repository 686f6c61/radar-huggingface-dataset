# olaverse/MIST-QG-1.0

## Resumen

MIST-QG-1.0 es un modelo de generación de preguntas (question generation) desarrollado por Olaverse, un ajuste fino completo del modelo base Qwen3.5-4B-Base. Su función específica es leer un pasaje de texto y generar las preguntas que ese pasaje responde, con el objetivo de producir pares pregunta-pasaje sintéticos para entrenar modelos de recuperación de información (embedders y rerankers). Forma parte de la familia MIST, junto con MIST-Embed y MIST-Rerank.

El modelo destaca por su cobertura multilingüe: fue entrenado sobre 324 idiomas, con especial énfasis en lenguas de bajos recursos, incluyendo numerosas lenguas africanas como yoruba, igbo, hausa, swahili, zulú o xhosa. Con 4.539.265.536 parámetros totales, ofrece un rendimiento que el autor sitúa a la altura de modelos mucho mayores en su tarea específica, lo que lo hace relevante para pipelines de generación de datos sintéticos a gran escala donde el coste computacional importa.

La relevancia actual del modelo reside en su capacidad para generar consultas multilingües de alta calidad que recuperan su propio pasaje (round-trip R@1 de 0,70 según el autor), lo que lo convierte en una herramienta práctica para construir datasets de entrenamiento de recuperación en idiomas donde escasean los datos anotados. Es un modelo pequeño y rápido que cabe en una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura vision-language Qwen3.5, se usa solo la parte de texto) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso fija max_model_len=4096 en vLLM) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, probablemente bfloat16) |
| Idiomas soportados | 324 idiomas, incluyendo inglés, español, francés, chino, hindi, árabe, yoruba, igbo, hausa, swahili, zulú, xhosa, amárico, somalí, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

MIST-QG-1.0 es un ajuste fino completo (full fine-tune) de Qwen3.5-4B-Base, un modelo con arquitectura transformer decoder-only de la familia Qwen3.5. Aunque Qwen3.5 es una arquitectura vision-language y el modelo se carga con `AutoModelForImageTextToText`, MIST-QG utiliza únicamente la parte textual del modelo. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el entrenamiento cubrió 324 idiomas, con cobertura deliberada de lenguas de bajos recursos, algunas con solo unos cientos de pasajes de entrenamiento.

La innovación principal no está en la arquitectura sino en la especialización: el modelo está entrenado para una tarea concreta (generación de preguntas a partir de pasajes) con un formato de prompt de texto plano sin plantilla de chat, y produce una pregunta por línea precedida de `- `. El modelo admite generación same-language (preguntas en el idioma del pasaje) y cross-lingual (preguntas en inglés o francés sobre pasajes en cualquiera de los 324 idiomas).

## Capacidades

- Generación de preguntas a partir de pasajes de texto, en el mismo idioma del pasaje o en otro distinto.
- Generación cross-lingual: preguntas en inglés o francés sobre pasajes en cualquiera de los 324 idiomas soportados.
- Cobertura multilingüe amplia, con especial fortaleza en lenguas de bajos recursos y lenguas africanas.
- Producción de pares pregunta-pasaje para entrenamiento de modelos de recuperación (embedders y rerankers).
- Generación de preguntas que no copian literalmente el pasaje (reformulación en palabras propias).
- Formato de salida estructurado: una pregunta por línea con prefijo `- `.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento explícito (thinking mode) para esta variante.
- No se documenta uso de visión, pese a la arquitectura base.

## Casos de uso

- Generación de datos sintéticos para entrenar embedders multilingües: el modelo convierte pasajes en pares pregunta-pasaje que sirven como datos de entrenamiento para modelos de recuperación, especialmente en idiomas donde no existen datasets anotados.
- Entrenamiento de rerankers en lenguas de bajos recursos: al generar preguntas en yoruba, igbo o hausa a partir de pasajes en esos idiomas, se pueden construir datasets de pares positivos para ajustar rerankers específicos.
- Generación cross-lingual para recuperación translingüe: generar preguntas en inglés o francés sobre pasajes en otros idiomas permite entrenar sistemas de búsqueda que cruzan barreras lingüísticas, con un 82% de preguntas usables según el autor.
- Aumento de datasets de QA: a partir de corpus de documentos, el modelo genera preguntas candidatas que luego pueden filtrarse y usarse para construir datasets de question answering.
- Construcción de índices de búsqueda con consultas representativas: las preguntas generadas sirven como consultas de prueba para evaluar y ajustar sistemas de búsqueda sobre corpus multilingües.
- Evaluación de sistemas RAG: generar preguntas que un pasaje responde permite crear conjuntos de evaluación para medir la calidad de recuperación de un sistema RAG en múltiples idiomas.
- Generación masiva de datos en pipelines de producción: con 4B parámetros y despliegue en vLLM sobre una sola GPU, es viable procesar millones de pasajes de forma práctica.

## Benchmarks y rendimiento

El autor publica resultados de su propia evaluación, basada en la proporción de preguntas "usables" (el pasaje las responde, encuentran su propio pasaje en búsqueda, no están copiadas del pasaje y están en el idioma solicitado). No se trata de benchmarks estándar como MMLU o HumanEval.

| Modelo | Preguntas usables (media 238 idiomas) | Lenguas raras | Cross-lingual |
|---|---|---|---|
| MIST-QG-1.0 (4B) | 47% | 31% | 82% |
| Qwen3.5-27B | 47% | 15-25% | 71% |
| Llama 3.3 70B | 43% | 15-25% | 70% |
| gpt-oss-20b | 39% | 15-25% | No disponible |
| Qwen3.5-9B | 42% | 15-25% | No disponible |
| Gemma 4 31B | 51% | No disponible | 68% |

El autor reporta además un round-trip R@1 de 0,70 (las preguntas recuperan su propio pasaje). No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en bfloat16 (4.539 millones de parámetros a 2 bytes por parámetro), más overhead de KV cache según longitud de contexto.
- GPU recomendadas: una sola GPU con al menos 16 GB de VRAM; A100, H100, L40S o RTX 4090 son adecuadas.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 3090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización.
- Opciones de despliegue: vLLM (recomendado por el autor, con `max_model_len=4096`), Transformers con `AutoModelForImageTextToText`. No se documenta soporte explícito de llama.cpp, Ollama o TGI, aunque al ser safetensors estándar es convertible.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que "corre cómodamente en una sola GPU con vLLM" y que generar preguntas para millones de pasajes es práctico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (preguntas usables) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIST-QG-1.0 | 4,5B | No disponible | 47% media, 31% lenguas raras, 82% cross-lingual | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B | No disponible | 42% media | No disponible | Hugging Face |
| Qwen3.5-27B | 27B | No disponible | 47% media, 71% cross-lingual | No disponible | Hugging Face |
| Llama 3.3 70B | 70B | No disponible | 43% media, 70% cross-lingual | Llama license | Hugging Face |
| Gemma 4 31B | 31B | No disponible | 51% media, 68% cross-lingual | Gemma license | Hugging Face |

La comparativa se basa en la evaluación propia del autor sobre la tarea de generación de preguntas; no son benchmarks estándar y deben interpretarse con cautela.

## Limitaciones y advertencias

- Los resultados de rendimiento provienen de la evaluación del propio autor, no de benchmarks independientes; pueden estar sesgados hacia la tarea y métricas que el modelo fue diseñado para optimizar.
- Riesgo de alucinación: las preguntas generadas pueden no estar respondidas por el pasaje; el propio autor mide la "usabilidad" precisamente porque no todas las preguntas son válidas.
- El modelo está especializado en generación de preguntas; no es un modelo generalista y su rendimiento en otras tareas (código, matemáticas, razonamiento general) no está documentado.
- El prompt debe escribirse en texto plano sin plantilla de chat, con nombres de idioma completos en inglés; un formato incorrecto puede degradar la salida.
- La longitud de contexto no está documentada; el ejemplo de uso limita a 4096 tokens y el prompt indica pasajes de hasta ~2.000 caracteres.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base Qwen3.5-4B-Base puede tener sus propias condiciones que conviene verificar.
- El autor indica que existe una versión más reciente (MIST-QG-1.1) que permite elegir el número de preguntas y añade más direcciones cross-linguales; para nuevos proyectos conviene evaluar esa versión.
- La cobertura de 324 idiomas es declarada por el autor; la calidad real puede variar mucho entre idiomas, especialmente en los de muy bajos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/MIST-QG-1.0
- Versión más reciente MIST-QG-1.1: https://huggingface.co/olaverse/MIST-QG-1.1
- Colección MIST-QG 1.1: https://huggingface.co/collections/olaverse/mist-qg-11-6af865b795c64cce97c1f0a1
- Modelo base Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
