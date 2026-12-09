# olaverse/MIST-QG-1.1

## Resumen

MIST-QG-1.1 es un modelo de generación de preguntas (question generation) desarrollado por Olaverse, un fine-tune completo de MIST-QG-1.0, que a su vez parte de Qwen3.5-4B-Base. Su función es leer un pasaje y generar las preguntas que ese pasaje responde, con control sobre el idioma de salida y el número de preguntas. Está pensado como generador de datos sintéticos para entrenar embedders y rerankers (la familia MIST incluye MIST-Embed y MIST-Rerank), produciendo pares consulta-pasaje en 324 idiomas.

El modelo tiene 4.539 millones de parámetros en formato safetensors (aproximadamente 4B) y un repositorio de 9,1 GB. Se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia actual reside en la cobertura multilingüe: entrena y genera en idiomas de bajos recursos, incluidos numerosos idiomas africanos, donde los modelos grandes suelen degradarse.

La versión 1.1 añade control explícito del número de preguntas solicitadas (de 1 a 5) y amplía las direcciones cross-lingual: pasaje en cualquier idioma a preguntas en inglés o francés, pasaje en inglés o francés a preguntas en 30 idiomas mayoritarios, y traducción entre esos 30 idiomas. El prompt es texto plano, sin plantilla de chat, y la salida es una pregunta por línea precedida de `- `.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B-Base, fine-tune completo) |
| Parámetros totales | 4.539.265.536 (4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa `max_model_len=4096` |
| Tipos de cuantización | GGUF disponible en olaverse/MIST-QG-1.1-GGUF; otras cuantizaciones no disponibles |
| Idiomas soportados | 324 idiomas de entrenamiento; lista declarada de más de 150 códigos (en, es, zh, hi, ar, fr, de, pt, ru, ja, ko, sw, yo, ha, am, zu, etc.) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4B parámetros, fine-tune completo de MIST-QG-1.0, que a su vez se construyó sobre Qwen3.5-4B-Base. La model card no detalla la composición exacta del dataset de entrenamiento ni el número de tokens, aunque sí indica que se entrenó sobre 324 idiomas, desde idiomas mayoritarios hasta lenguas con solo unos cientos de pasajes de entrenamiento. No se especifica si hubo RLHF, DPO u otra fase de alineación.

La innovación principal es la formulación de la tarea: el prompt es texto plano sin plantilla de chat, con el idioma escrito en inglés y por extenso (por ejemplo, "Spanish", "Yoruba"), y la salida se restringe a una pregunta por línea con prefijo `- `. El control del número de preguntas se implementa mediante instrucción directa ("3 questions"), y el modelo trata ese número como máximo en generación monolingüe (se detiene si el pasaje no admite más preguntas distintas) y como objetivo exacto en cross-lingual. La decodificación recomendada es vLLM con `temperature=0.3`, `top_p=0.9` y `max_tokens=320`.

## Capacidades

- Generación de preguntas a partir de pasajes, en el idioma solicitado.
- Control del número de preguntas (1 a 5; en cross-lingual genera exactamente N, en monolingüe N es un máximo).
- Generación cross-lingual en varias direcciones: cualquier idioma a inglés o francés; inglés o francés a 30 idiomas mayoritarios; entre esos 30 idiomas.
- Generación de pares consulta-pasaje para entrenamiento de recuperación (embedders y rerankers).
- Cobertura multilingüe amplia: 324 idiomas de entrenamiento, con énfasis declarado en idiomas de bajos recursos y africanos.
- Generación controlable: las preguntas no deben copiarse del pasaje ("in your own words").
- No se declaran capacidades de visión, audio, tool calling ni modo de razonamiento explícito; la etiqueta `image-text-to-text` aparece en los tags de Hugging Face, pero la model card no describe capacidades multimodales.

## Casos de uso

- Generación de datos sintéticos para entrenar embedders: dado un corpus de pasajes en cualquier idioma, el modelo produce pares consulta-pasaje que sirven como ejemplos positivos para ajustar un modelo de recuperación. Su round-trip R@1 de 0,70 indica que las preguntas recuperan bien su propio pasaje.
- Entrenamiento de rerankers: los pares generados permiten construir conjuntos de entrenamiento con etiquetas de relevancia, aprovechando el control del número de preguntas para generar varios candidatos por pasaje.
- Expansión de idiomas de bajos recursos: en lenguas con pocos datos, el modelo genera preguntas usables en un 28% de los casos, suficiente para aumentar la cobertura de un corpus de entrenamiento multilingüe sin depender de traductores.
- Generación de preguntas cross-lingual para recuperación multilingüe: con un pasaje en swahili y preguntas en inglés (77% de usabilidad), se crean pares que alinean espacios de representación entre idiomas.
- Evaluación de sistemas de recuperación: las preguntas generadas actúan como consultas de prueba con pasaje de referencia conocido, permitiendo medir recall y precisión de un buscador.
- Generación de cuestionarios educativos: a partir de material de estudio, el modelo produce preguntas que el texto responde, con control del idioma y del número, útil para plataformas de aprendizaje.
- Procesamiento por lotes a gran escala: al ser un modelo de 4B que cabe en una sola GPU con vLLM, permite generar preguntas para millones de pasajes con coste contenido.

## Benchmarks y rendimiento

La model card reporta la métrica de "usabilidad" de las preguntas (el pasaje las responde, recuperan su propio pasaje, no están copiadas y están en el idioma solicitado). Los datos publicados:

| Benchmark | MIST-QG-1.1 | Qwen3.5-27B | Llama 3.3 70B | Qwen3.5-9B | gpt-oss-20b | Gemma 4 31B |
|---|---|---|---|---|---|---|
| Usabilidad media (238 idiomas) | 46% | 47% | 43% | 42% | 39% | 51% |
| Idiomas de bajos recursos | 28% | 15–25% (rango Qwen/gpt-oss/Llama hasta 70B) | 15–25% | 15–25% | 15–25% | 32% |
| Cross-lingual (preguntas en/fr sobre pasaje en otro idioma) | 77% | 71% | 70% | no disponible | no disponible | 67% |
| Round-trip R@1 | 0,70 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en fp16, unos 9 GB de pesos más overhead de KV cache; con cuantización GGUF de 4 bits, aproximadamente 3 GB.
- GPU recomendadas: una sola GPU con 16 GB o más para fp16 (RTX 4090, A10, L4); A100 o H100 para mayor throughput en lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 y en GPUs de 8 GB con GGUF cuantizado.
- Despliegue: vLLM es la opción recomendada por el autor (`max_model_len=4096`); llama.cpp y Ollama mediante los GGUF de olaverse/MIST-QG-1.1-GGUF; también es compatible con transformers.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica que "corre cómodamente en una sola GPU con vLLM".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Usabilidad media | Cross-lingual | Licencia |
|---|---|---|---|---|---|
| MIST-QG-1.1 | 4B | no disponible (ejemplo a 4096) | 46% | 77% | apache-2.0 |
| Qwen3.5-27B | 27B | no disponible | 47% | 71% | no disponible |
| Llama 3.3 70B | 70B | no disponible | 43% | 70% | no disponible |
| Gemma 4 31B | 31B | no disponible | 51% | 67% | no disponible |
| gpt-oss-20b | 20B | no disponible | 39% | no disponible | no disponible |

La comparativa se limita a la tarea de generación de preguntas evaluada por el autor; no se dispone de datos de benchmarks generales para comparar capacidades fuera de esta tarea.

## Limitaciones y advertencias

- Modelo especializado: está entrenado para generación de preguntas; no es un modelo de propósito general y su rendimiento en otras tareas no está documentado.
- Riesgo de alucinación: aunque la métrica de usabilidad exige que el pasaje responda la pregunta, un 54% de las preguntas no supera todos los controles en la media de 238 idiomas, por lo que se recomienda filtrar la salida en producción.
- Idiomas de bajos recursos: la usabilidad cae al 28% en las lenguas más raras, frente al 46% global; la calidad es desigual según el idioma.
- Longitud del pasaje: el prompt admite pasajes de hasta unos 2.000 caracteres; no se documenta el comportamiento con pasajes más largos.
- Sin plantilla de chat: el prompt debe escribirse en texto plano con los nombres de idioma en inglés y por extenso; usar plantillas de chat puede degradar la salida.
- Capacidades multimodales no confirmadas: la etiqueta `image-text-to-text` aparece en Hugging Face, pero la model card no describe entrada de imágenes; no debe asumirse visión sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la calidad de los datos sintéticos generados ni sobre posibles sesgos heredados del corpus de entrenamiento.
- Sin datos de benchmarks generales: no hay resultados publicados de MMLU, HumanEval u otros, lo que impide evaluar su calidad fuera de la tarea de generación de preguntas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/MIST-QG-1.1
- Modelo base MIST-QG-1.0: https://huggingface.co/olaverse/MIST-QG-1.0
- Modelo base original Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Versiones GGUF: https://huggingface.co/olaverse/MIST-QG-1.1-GGUF
- Colección MIST-QG 1.1: https://huggingface.co/collections/olaverse/mist-qg-11-6af865b795c64cce97c1f0a1
- Consola de desarrollador de Olaverse: https://console.olaverselab.com
- Documentación de la API de preguntas: https://docs.olaverselab.com/api/questions/
