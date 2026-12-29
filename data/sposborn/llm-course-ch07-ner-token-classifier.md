# Sposborn/llm-course-ch07-ner-token-classifier

## Resumen

El modelo `Sposborn/llm-course-ch07-ner-token-classifier` es un clasificador de entidades nombradas (NER) basado en DistilBERT (`distilbert/distilbert-base-cased`) y afinado sobre el subconjunto en inglés del corpus `unimelb-nlp/wikiann`. Lo publica el usuario Sposborn como artefacto didáctico del capítulo 7 de un curso sobre LLM en Hugging Face, no como un sistema de producción.

Resuelve la tarea de etiquetado a nivel de token: asignar a cada token una etiqueta BIO de entidad (persona, organización, localización, etc.). Su relevancia es formativa: documenta un flujo completo de fine-tuning para token classification con `transformers`, incluyendo la alineación de etiquetas de subpalabras con `-100` y el uso de `DataCollatorForTokenClassification`.

El modelo tiene 65.196.295 parámetros (DistilBERT base, 6 capas), se distribuye en formato `safetensors` con un repositorio de 0,3 GB, está etiquetado solo para inglés y se publica bajo licencia Apache 2.0. No dispone de descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (destilación de BERT), 6 capas |
| Parametros totales | 65.196.295 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-cased`, un encoder transformer de 6 capas y 65,2 M de parámetros obtenido por destilación de BERT base. Se le añade una cabeza de clasificación de tokens (`token-classification`) para emitir una etiqueta por token. El entrenamiento se realiza por fine-tuning supervisado sobre el split en inglés de `unimelb-nlp/wikiann`, con alineación de etiquetas a nivel de subpalabra (los tokens de continuación se marcan con `-100` para excluirlos de la pérdida) y `DataCollatorForTokenClassification` para el empaquetado dinámico de secuencias.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de WikiANN en inglés, ni si se aplicó RLHF, DPO u otra etapa de alineación. Tampoco se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.); el artefacto es un fine-tuning estándar de un encoder pequeño.

## Capacidades

- Clasificación de tokens para reconocimiento de entidades nombradas (NER) en inglés, con esquema de etiquetas BIO propio de WikiANN.
- Generación de etiquetas por token con la pipeline `token-classification` de `transformers`.
- Compatible con endpoints de inferencia de Hugging Face (etiqueta `endpoints_compatible`).
- Sin soporte documentado de tool calling, function calling ni agentes.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Uso multilingüe no soportado: solo inglés.
- Tamaño pequeño (65 M de parámetros), adecuado para inferencia en CPU.

## Casos de uso

- Extracción de entidades en artículos de Wikipedia o corpus enciclopédicos en inglés: el modelo está entrenado exactamente sobre WikiANN, por lo que el dominio de evaluación coincide con el de entrenamiento.
- Etiquetado previo en pipelines de extracción de información: sirve como primer paso para poblar bases de conocimiento con personas, organizaciones y localizaciones detectadas en texto en inglés.
- Prototipado docente y experimentación: sirve como referencia reproducible para practicar el flujo de fine-tuning de token classification con `transformers`.
- Anonimización o detección de menciones en documentos en inglés de dominio general, con la cautela de su F1 moderado (0,5656) que obliga a revisión humana.
- Indexación y búsqueda facetada: enriquecer documentos con etiquetas de entidades para filtrar por organización o lugar en un motor de búsqueda.
- Análisis de menciones en prensa o informes en inglés: agregar entidades detectadas para estudios cuantitativos de menciones, asumiendo la tasa de error documentada.
- Benchmark interno de comparación: línea base ligera en CPU para contrastar con modelos NER más grandes o con LLMs generativos en tareas de extracción estructurada.

## Benchmarks y rendimiento

Datos publicados en la model card del autor:

| Metrica | Valor |
|---|---|
| Overall F1 | 0,5656 |
| Overall Accuracy | 0,8366 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 65,2 M de parámetros; en fp32 ocupa aproximadamente 0,25 GB de pesos y en fp16 unos 0,13 GB, más el overhead de activaciones y tokenizador. Cabe holgadamente en GPU consumer de cualquier generación reciente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta con al menos 1-2 GB de VRAM libre es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales, además de en CPU.
- Opciones de despliegue: pipeline `token-classification` de `transformers`, `TextClassificationPipeline` equivalente, servidores de inferencia compatibles con `transformers` (por ejemplo TGI) y exportación a ONNX si se desea. No se documentan recetas para llama.cpp u Ollama, dado que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sposborn/llm-course-ch07-ner-token-classifier | 65,2 M | No disponible | F1 0,5656 / Acc 0,8366 (WikiANN en) | Apache 2.0 | Hugging Face |
| distilbert/distilbert-base-cased (base) | 65,2 M | No disponible | No disponible (no es NER) | Apache 2.0 | Hugging Face |
| dslim/bert-base-NER | 110 M aprox. | No disponible | No disponible en la información proporcionada | MIT (según su model card) | Hugging Face |

La información disponible no incluye métricas de benchmarks de los modelos alternativos, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Rendimiento moderado: F1 global de 0,5656 y accuracy de 0,8366 indican una precisión limitada en la detección de entidades; no es adecuado para producción sin revisión humana ni umbrales de confianza.
- Dominio restringido: afinado solo sobre WikiANN en inglés, con la distribución típica de Wikipedia; puede degradarse en textos técnicos, legales, jerga o conversacionales.
- Solo inglés: no hay soporte multilingüe.
- Sesgos heredados: DistilBERT base y WikiANN introducen sesgos de representación de nombres, países y organizaciones presentes en Wikipedia.
- Riesgo de alucinación: bajo en el sentido generativo (no genera texto libre), pero puede marcar entidades inexistentes o incorrectas en span, con falsos positivos derivados de la etiqueta de cada token.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que exige consultar la configuración del tokenizador antes de usarlo con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; deben conservarse avisos de licencia.
- Repositorio sin tracción: 0 descargas y 0 likes; no hay evidencia comunitaria de validación independiente.
- Etiquetas del esquema: adoptadas de WikiANN (BIO), por lo que cualquier mapeo a otro esquema (IOB2, BILOU) requiere post-procesado explícito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sposborn/llm-course-ch07-ner-token-classifier
- Modelo base: https://huggingface.co/distilbert/distilbert-base-cased
- Dataset de entrenamiento: https://huggingface.co/datasets/unimelb-nlp/wikiann
