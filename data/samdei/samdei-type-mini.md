# samdei/samdei-type-mini

## Resumen

Samdei Type Mini es un modelo de traducción carácter a carácter desarrollado por Samdei Labs que convierte khmer romanizado —tal y como se escribe en chats y mensajes informales— en escritura khmer nativa. El modelo resuelve un problema muy concreto del sudeste asiático: la falta de un teclado khmer accesible hace que millones de hablantes escriban en alfabeto latino, generando texto que no es directamente legible ni procesable por herramientas en khmer. Samdei Type Mini actúa como capa de conversión en tiempo real sobre ese texto romanizado.

Arquitectura Blenderbot (encoder-decoder transformer) de solo 7,5 millones de parámetros, diseñada para ejecutarse en dispositivos móviles. La versión int8 ONNX ocupa 7 MiB, lo que la hace viable como componente de un teclado predictivo en un teléfono. El modelo se entrenó específicamente para la tarea de transliteración/romanización, no para traducción general, y opera a nivel de carácter con piezas de hasta 8 palabras.

La relevancia actual del modelo radica en su enfoque de eficiencia extrema: demuestra que tareas de conversión lingüística especializada pueden resolverse con modelos de un solo dígito de millones de parámetros, sin necesidad de LLMs masivos, y desplegarse en hardware de consumo. La versión v4.0 incorpora reranking con un modelo de lenguaje de palabras (bigram) que reduce el CER de 0,052 a 0,045.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Blenderbot (encoder-decoder transformer, carácter a carácter) |
| Parámetros totales | 7.519.761 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa piezas de hasta 8 palabras) |
| Tipos de cuantización | int8 (ONNX), fp32 (safetensors) |
| Idiomas soportados | km (khmer); entrada en khmer romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 28,7 MiB), ONNX int8 (encoder 5,0 MiB + decoder 2,0 MiB) |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder transformer de tipo Blenderbot con tokenización a nivel de carácter, entrenado específicamente para la conversión de khmer romanizado a escritura khmer. La arquitectura está optimizada para latencia: el encoder se ejecuta una vez por entrada y el decoder opera token a token con caché KV, con el eje de batch alojando todos los haces de búsqueda. El modelo base es `samdei/samdei-type-mini-pretrained`, sobre el que se realizó un fine-tuning con datasets propios (`samdei/samdei-type-pretraining-data` y `samdei/samdei-type-finetuning-data`).

El pipeline de decodificación combina búsqueda por haz (beam search, k=5) con un reranking posterior mediante un modelo de lenguaje de bigramas de palabras (`lm/wordfull_nowiki_p25.json.gz`, 1,2 MiB). La segmentación en piezas de máximo 8 palabras, con corte tras puntuación, es crítica: el modelo está entrenado para operar sobre estas piezas y su rendimiento se degrada significativamente en entradas completas largas (CER 0,197 en beam-only sobre entradas enteras frente a 0,052 con piezas). No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF/DPO.

## Capacidades

- Conversión de khmer romanizado a escritura khmer (dirección principal).
- Conversión inversa de escritura khmer a romanización (soportada vía `reverse=True` en el pipeline).
- Procesamiento a nivel de carácter, lo que permite manejar variantes ortográficas informales del romanizado.
- Segmentación automática en piezas de hasta 8 palabras con corte por puntuación.
- Reranking con modelo de lenguaje de palabras para mejorar la precisión.
- Ejecución en dispositivo (on-device) mediante grafos ONNX int8 de 7 MiB.
- Referencia de implementación en numpy puro para portar a otros runtimes.
- No soporta tool calling, agentes, visión ni audio.
- Capacidad multilingüe limitada al par khmer romanizado / khmer.

## Casos de uso

- Teclado móvil para khmer: el modelo se integra como componente de conversión en tiempo real en un teclado de teléfono, convirtiendo lo que el usuario escribe en alfabeto latino a escritura khmer mientras teclea. Los 7 MiB en int8 y los 5,7 ms por pulsación (en CPU Apple M5 Pro) lo hacen viable para esta función.
- Normalización de textos informales en khmer: plataformas de mensajería o redes sociales pueden convertir automáticamente mensajes romanizados a khmer nativo para hacerlos indexables, buscables o procesables por herramientas de NLP en khmer.
- Preprocesamiento para pipelines de NLP en khmer: los sistemas de análisis de sentimiento, clasificación o traducción que operan sobre khmer necesitan texto en escritura nativa; este modelo actúa como paso previo de normalización.
- Accesibilidad para hablantes no nativos o en aprendizaje: estudiantes de khmer que aún no dominan el teclado khmer pueden escribir en romanizado y obtener la forma correcta en escritura khmer como referencia.
- Moderação de contenido en comunidades khmer: los sistemas de moderación que solo cubren escritura khmer pueden complementarse con esta conversión para detectar contenido escrito en romanizado.
- Aplicaciones de diccionario y búsqueda: conversión de consultas de búsqueda en romanizado a khmer para ampliar la cobertura de motores de búsqueda internos o diccionarios digitales.
- Generación de datos de entrenamiento: el modelo puede usarse para crear pares romanizado-khmer a partir de corpus en khmer, alimentando el entrenamiento de modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card, sobre Samdei Type Bench (2.094 ítems sin solapamiento con datos de entrenamiento):

| Sistema | CER | Exact match |
|---|---|---|
| Samdei Type Mini v4.0, con reranking | 0,045 | 34% |
| Samdei Type Mini v4.0, beam search solo | 0,052 | 27% |
| Samdei Type Mini v1, con reranking | 0,049 | 29% |
| Samdei Type Base v4.0, con reranking | 0,036 | 42% |
| Akkhara-mini, piezas de 6 palabras | 0,061 | 26% |
| AkaraAlpha | 0,280 | <1% |

Con los grafos ONNX int8 que usa el paquete `Converter`, el CER es 0,044. En entradas completas (sin segmentar en piezas), el CER con beam-only es 0,197. Sobre los 2.155 ítems completos del benchmark, las cifras de CER varían como máximo 0,0001 y el exact match sube entre 1 y 1,5 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32; aproximadamente 7 MiB en int8 ONNX (solo los grafos del modelo, más el LM de reranking de 1,2 MiB).
- GPU recomendadas: no requiere GPU; está diseñado para CPU y ejecución en dispositivo.
- Cabe en cualquier GPU de consumo, e incluso en microcontroladores y teléfonos móviles.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (int8), paquete `samdei-type` con pipeline `Converter`, CLI `samdei-type`. Referencia numpy en `samdei_type/onnx_infer.py` para portar a otros runtimes.
- Latencia: 4,9 ms por entrada con beam 5 en un hilo de CPU Apple M5 Pro (p50); 5,7 ms por pulsación con reranking. No se ha medido en teléfono.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Samdei Type Mini v4.0 | 7,5 M | piezas de 8 palabras | 0,045 (reranked) | Apache 2.0 | Hugging Face |
| Samdei Type Base v4.0 | no disponible | no disponible | 0,036 (reranked) | no disponible | Hugging Face |
| Akkhara-mini | no disponible | piezas de 6 palabras | 0,061 | no disponible | no disponible |
| AkaraAlpha | no disponible | no disponible | 0,280 | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado para operar sobre piezas de máximo 8 palabras; en entradas completas largas su rendimiento se degrada notablemente (CER 0,197 frente a 0,052) y puede repetir palabras.
- La versión v4.0 es peor que v1 en mensajes completos sin segmentar (CER 0,197 frente a 0,157), aunque mejor con piezas.
- El exact match es bajo (34% con reranking), lo que implica que aproximadamente dos de cada tres conversiones contienen algún error a nivel de carácter.
- El modelo solo cubre el par khmer romanizado / khmer; no es un modelo de traducción general ni multilingüe.
- No se han publicado análisis de sesgos ni evaluaciones de robustez frente a entradas adversariales.
- Riesgo de alucinación: al ser un modelo carácter a carácter, puede generar secuencias khmer válidas pero incorrectas para entradas ambiguas o fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de los datos de entrenamiento.
- No se ha medido el rendimiento en teléfonos reales; las latencias reportadas son en CPU de escritorio.
- El reranking requiere el modelo de lenguaje de palabras incluido en el repositorio; sin él, el CER sube a 0,052.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samdei/samdei-type-mini
- Modelo base preentrenado: https://huggingface.co/samdei/samdei-type-mini-pretrained
- Modelo Base (mayor): https://huggingface.co/samdei/samdei-type-base
- Dataset de preentrenamiento: https://huggingface.co/datasets/samdei/samdei-type-pretraining-data
- Dataset de fine-tuning: https://huggingface.co/datasets/samdei/samdei-type-finetuning-data
- Benchmark: https://huggingface.co/datasets/samdei/samdei-type-bench
- Repositorio de código: https://github.com/Samdei-Labs/samdei-type
- Informe técnico (PDF): https://github.com/Samdei-Labs/samdei-type/blob/main/paper/samdei-type.pdf
- Artículo de lanzamiento: https://huggingface.co/blog/mengsay/samdei-type
- Revisión v1: https://huggingface.co/samdei/samdei-type-mini/tree/v1
- Revisión v0.1: https://huggingface.co/samdei/samdei-type-mini/tree/v0.1
