# SentienIO/decider-small

## Resumen

Decider Small es un modelo de clasificación de texto especializado en inferencia de lenguaje natural (NLI) y verificación de hechos, desarrollado por SentienIO. Se trata de un cross-encoder basado en RoBERTa de seis capas, afinado a partir del checkpoint `cross-encoder/nli-MiniLM2-L6-H768`, con 82 millones de parámetros totales. Su función concreta es recibir un par formado por un pasaje de evidencia y una afirmación, y puntuar tres posibilidades: que el pasaje respalde la afirmación, la contradiga o no ofrezca información suficiente.

El modelo resulta relevante en el contexto actual de despliegue de sistemas RAG y agentes generativos, donde la detección de alucinaciones y la verificación automática de respuestas frente a documentos recuperados es un problema operativo de primer orden. Decider Small ofrece una alternativa ligera (328 MB en FP32) que se ejecuta en CPU con latencias de milisegundos, lo que permite integrarla en pipelines de validación en producción sin depender de GPU.

La versión Small se complementa con Decider Medium (basada en ModernBERT-base NLI, 598 MB y 512 tokens de contexto). Ambas se distribuyen bajo licencia Apache 2.0 y están orientadas exclusivamente a texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa de 6 capas (cross-encoder), basada en `cross-encoder/nli-MiniLM2-L6-H768` |
| Parametros totales | 82.120.707 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (incluyendo tokens especiales) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; FP32 como referencia) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Decider Small es un cross-encoder basado en una arquitectura RoBERTa de seis capas con representación oculta de 768 dimensiones. A diferencia de los bi-encoders, procesa conjuntamente el pasaje de evidencia y la afirmación en una sola pasada, lo que le permite modelar interacciones token a token entre ambos textos. La cabeza de clasificación produce tres logits correspondientes a las etiquetas de NLI (entailment, contradiction y neutral), que se normalizan con softmax.

El entrenamiento partió del checkpoint `cross-encoder/nli-MiniLM2-L6-H768` y utilizó 114.455 pares de evidencia y afirmación con objetivos suaves de tres vías. Cada época completa añadió 49.052 muestras extraídas de un pool de 42.660 ejemplos de replay. El checkpoint final se seleccionó en la época 5.5 (paso 56.210). Los umbrales de decisión binaria (cutoff de soporte de 0.3873 para Small) se calibraron para precisión equilibrada usando 6.031 ejemplos de validación y 3.270 ejemplos difíciles de desarrollo, y se congelaron antes de las evaluaciones públicas. La truncación se aplica primero a la evidencia y, si la afirmación sola impide que el par encaje, se usa truncación longest-first, lo que puede provocar pérdida de evidencia al final del pasaje.

## Capacidades

- Clasificación de relaciones NLI en tres clases: soporte (entailment), contradicción y neutralidad.
- Verificación de hechos: comprobar si un pasaje respalda o contradice una afirmación concreta.
- Detección de alucinaciones en respuestas generadas, comparándolas con documentos de referencia.
- Puntuación de soporte calibrada: el modelo expone una probabilidad de soporte que se compara con un umbral configurable (`thresholds.json`).
- Procesamiento por pares en lote mediante tokenización con padding y truncación controlada.
- Ejecución en CPU sin GPU, con latencias de milisegundos por par.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Verificación de respuestas RAG: dado un conjunto de documentos recuperados y la respuesta generada por un LLM, Decider Small puntúa cada afirmación de la respuesta contra la evidencia y marca como no soportadas aquellas que superan el umbral de contradicción o quedan por debajo del cutoff de soporte. Es adecuado por su bajo coste computacional y su capacidad de ejecutarse en CPU dentro del mismo pipeline.
- Detección de alucinaciones en resúmenes: comparar cada frase de un resumen automático con el documento original para identificar afirmaciones sin respaldo, con una F1 de 53,39% en RAGTruth.
- Validación de respuestas de atención al cliente: comprobar que una respuesta automática no promete condiciones que la política de la empresa no contempla (por ejemplo, devoluciones fuera de plazo o sobre artículos de venta final), como ilustra la model card.
- Control de calidad en pipelines de generación aumentada: filtrar respuestas antes de mostrarlas al usuario final, descartando o marcando aquellas con afirmaciones no respaldadas por las fuentes.
- Auditoría de contenido factual: revisar artículos, informes o fichas técnicas comparando afirmaciones con documentación de referencia.
- Moderación de precisión factual en foros o comentarios: verificar afirmaciones contra una base de conocimiento curada y señalar discrepancias.
- Preprocesamiento para sistemas de decisión: usar la puntuación de soporte como señal de entrada para un clasificador posterior o un enrutador de decisiones.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados con umbral 0.5):

| Modelo | HoVer accuracy | RAGTruth hallucination F1 | SciTail accuracy |
|---|---:|---:|---:|
| Decider Small | 57,98% | **53,39%** | 78,60% |
| Decider Medium | **73,15%** | 48,25% | **85,28%** |
| Jev 1.14 | 76,75% | 75,12% | — |
| Kev 4B r10 | 59,68% | 67,52% | — |
| Laya | 55,75% | 48,82% | — |

Las puntuaciones de Jev, Kev y Laya provienen del leaderboard fijado citado en la model card. Los guiones indican resultados no disponibles para el split completo. HoVer y RAGTruth son dos componentes públicos del Decision Index; el índice completo requiere evaluaciones privadas.

Rendimiento en CPU (Intel Core i9-14900F, cuatro hilos, mediciones en caliente de v0.2 con los mismos pesos):

| Checkpoint | Descarga FP32 | Limite de tokens | Cutoff de soporte | Tiempo mediano en CPU |
|---|---:|---:|---:|---:|
| Decider Small | 328 MB | 256 | 0,3873 | 8,16 ms |
| Decider Medium | 598 MB | 512 | 0,3919 | 22,31 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo completo en FP32 ocupa aproximadamente 328 MB en memoria.
- GPU recomendadas: no necesarias. Cualquier GPU con al menos 1 GB de memoria libre puede ejecutarlo, pero el diseño está orientado a CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU convencionales.
- Opciones de despliegue: transformers (probado con `torch>=2.6,<3` y `transformers>=5.24.1,<6` en Python 3.11+), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles. No se menciona soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia: 8,16 ms por par corto (26 tokens) en CPU con cuatro hilos. Throughput no publicado para lotes grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HoVer accuracy | RAGTruth F1 | SciTail accuracy | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| Decider Small | 82 M | 256 | 57,98% | 53,39% | 78,60% | Apache 2.0 | Hugging Face |
| Decider Medium | No disponible | 512 | 73,15% | 48,25% | 85,28% | Apache 2.0 | Hugging Face |
| Jev 1.14 | No disponible | No disponible | 76,75% | 75,12% | No disponible | No disponible | Leaderboard Decision Index |
| Kev 4B r10 | ~4 B | No disponible | 59,68% | 67,52% | No disponible | No disponible | Leaderboard Decision Index |
| Laya | No disponible | No disponible | 55,75% | 48,82% | No disponible | No disponible | Leaderboard Decision Index |

Decider Small es el más ligero de la comparativa, con un rendimiento en HoVer inferior a Jev 1.14 y Kev 4B, pero superior a Laya. En RAGTruth supera a Laya y a Decider Medium, aunque queda por debajo de Jev y Kev. Su ventaja principal es el coste computacional: 82 millones de parámetros y ejecución en CPU con latencias de milisegundos.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- Ventana de contexto de 256 tokens, incluyendo tokens especiales. La truncación prioriza recortar la evidencia, por lo que la evidencia situada al final del pasaje puede perderse.
- Riesgo de alucinación inherente a la tarea: el modelo puntúa soporte, pero no genera explicaciones ni garantiza corrección factual absoluta; sus resultados en HoVer (57,98%) y RAGTruth (53,39% F1) indican un rendimiento moderado.
- El umbral de decisión (0,3873) está calibrado para precisión equilibrada en datos de desarrollo concretos; puede requerir reajuste según el dominio de aplicación.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de un checkpoint NLI entrenado con datos no especificados, puede heredar sesgos de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones; no se detallan en la información disponible.
- No dispone de tool calling, agentes, visión ni modo de razonamiento extendido.
- El enlace de Colab del repositorio GitHub requiere acceso al repositorio; el notebook público debe subirse manualmente a Colab.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SentienIO/decider-small
- Modelo Decider Medium: https://huggingface.co/SentienIO/decider-medium
- Modelo base Small: https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768
- Modelo base Medium: https://huggingface.co/tasksource/ModernBERT-base-nli
- Notebook público (descarga): https://huggingface.co/SentienIO/decider-small/resolve/v0.3/decider.ipynb?download=true
- Repositorio GitHub (requiere acceso): https://github.com/sentien-io/decider
- Leaderboard Decision Index (snapshot): https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/ef514b2341041e31d20ac0515271d5b3582b3022/data/index.json
- Scorer Decision Index: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
