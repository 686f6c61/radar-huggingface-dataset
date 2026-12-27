# Tash1209/toolrank-minilm

## Resumen

ToolRank MiniLM es un checkpoint experimental de ajuste fino (fine-tune) del cross-encoder `cross-encoder/ms-marco-MiniLM-L6-v2`, publicado por el usuario Tash1209 en Hugging Face. Su propósito es investigar el enrutamiento de herramientas (tool routing): dados un enunciado de usuario y un catálogo de herramientas descritas en texto, el modelo puntúa la relevancia de cada candidata para ordenarlas antes de construir el contexto que consumirá un agente basado en LLM. No es un modelo fundacional nuevo ni un agente ejecutor de herramientas, sino un re-ranker ligero de 22,7 millones de parámetros.

La relevancia es creciente en el contexto actual de agentes con acceso a decenas o cientos de tools, donde la selección previa de candidatos reduce el coste y el ruido en el prompt. La arquitectura es un transformer BERT de codificación cruzada (Cross-Encoder) con 512 posiciones de contexto nativas (el experimento trunca a 192 tokens). El entrenamiento se realizó íntegramente en CPU sobre el dataset `Tash1209/toolrank-pilot`, derivado de Glaive Function Calling v2.

El autor es explícito sobre el alcance: es un experimento reproducible y documentado, con métricas comparativas frente a BM25, solapamiento léxico y embeddings MiniLM, y sin claim de disponibilidad para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (cross-encoder), basada en `cross-encoder/ms-marco-MiniLM-L6-v2` |
| Parametros totales | 22.713.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens nativos del backbone; el experimento entrena y evalúa truncando a 192 tokens |
| Tipos de cuantizacion | no disponible (no se publican variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB) |
| Pipeline | text-ranking |
| Modelo base | cross-encoder/ms-marco-MiniLM-L6-v2 |
| Librería | transformers (también tagged para Text Embeddings Inference y endpoints_compatible) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder BERT-MiniLM de 6 capas con 22.713.601 parámetros totales. Se carga como `AutoModelForSequenceClassification` y consume pares (consulta, herramienta) de forma conjunta, lo que permite una interacción token a token entre la intención del usuario y la descripción de la herramienta. Los logits resultantes son puntuaciones de relevancia **sin calibrar**, no probabilidades de confianza.

El entrenamiento partió del checkpoint `cross-encoder/ms-marco-MiniLM-L6-v2` (commit `233902d2`) y se realizó sobre el dataset `Tash1209/toolrank-pilot`, con 1.506 pares de entrenamiento, 225 de validación y 350 de test (300 con herramienta relevante anotada y 50 de "no-match" construidos), más 36 grupos externos derivados de BFCL. Se muestrearon 7.314 pares consulta/herramienta por época (1.290 positivos y 6.024 negativos), con 16 candidatos por grupo. Hiperparámetros: 2 épocas, AdamW, lr 2e-5, weighted binary cross-entropy, batch 32, semilla 20261227, longitud máxima 192. La selección de epoch se hizo por recall@4 y MRR en validación, sin tuning sobre test. Todo el entrenamiento (incluyendo validación por época y scoring final) se ejecutó en CPU (Intel Core i5-12400F, 4 hilos PyTorch 2.10.0+cpu, Transformers 4.57.6), en 356,37 segundos. No se empleó GPU.

## Capacidades

- Ranking de relevancia de herramientas: dada una consulta en inglés y una lista de herramientas (nombre y descripción), devuelve puntuaciones que permiten ordenarlas y filtrar por un umbral.
- Detección de ausencia de herramienta relevante: el modelo discrimina peticiones que no encajan con ninguna candidata (no-match), si bien con umbral de abstención poco calibrado (ver Limitaciones).
- Re-ranking en pipelines de agentes: puede colocarse antes del prompt de un LLM para reducir el número de tools inyectadas en contexto.
- Evaluación de agentes: el autor lo enmarca también como herramienta de evaluación (benchmark de calidad del routing de herramientas).
- Procesamiento por lotes: apto para scoring batch en CPU sin requisitos de GPU.
- Soporte de tool calling / function calling: **no** a nivel de ejecución; el modelo solo puntúa y ordena candidatas, no invoca herramientas.
- Soporte de agentes multi-paso: no; la salida es una puntuación por par consulta/herramienta en un único paso de ranking.
- Capacidades multilingües: no; entrenado y evaluado únicamente en inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Selección previa de herramientas en agentes LLM: antes de construir el prompt con las tools disponibles, se usa el modelo para ordenar un catálogo de decenas o cientos de herramientas y quedarse con las top-k (k=4 alcanza recall 100 % en el corpus de prueba). Es adecuado por su bajo coste (0,1 GB) y su buen rendimiento de ranking.
- Enrutado de peticiones a APIs/servicios en backends de bajo recurso: al poderse ejecutar en CPU con inferencia por lotes en decenas de segundos por 350 consultas × 16 candidatas, encaja en entornos sin GPU.
- Pre-filtrado en pipelines RAG de herramientas: combinado con un recuperador léxico (BM25) o denso (embeddings MiniLM), afina las candidatas finales antes de la reordenación completa.
- Evaluación de calidad de catálogos de herramientas: el modelo puede usarse como referencia para medir si las descripciones de herramientas son lo bastante discriminantes para su agente (puntuaciones muy planas indican descripciones ambiguas).
- Detección de intenciones fuera de catálogo: integrado con un umbral calibrado por dominio, permite rechazar peticiones cuando ninguna herramienta disponible encaja. El autor advierte que el umbral publicado (-7,303776264190674) fue calibrado con solo 14 ejemplos no-match y no debe copiarse tal cual.
- Reproducción de experimentos de routing: el repo incluye `train.py`, `evidence/evaluation.json` y `evidence/predictions.json`, lo que permite re-ejecutar y auditar el ajuste fino en equipos sin GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 350 consultas held-out (300 con herramienta relevante y 50 no-match) con 16 candidatas por grupo. Tiempos medidos en la misma máquina CPU (Intel Core i5-12400F, 4 hilos), en una única pasada batch; no representan latencia por consulta ni throughput multi-ejecución.

| Método | Top-1 recall | Top-4 recall | Falsos positivos no-match | Cobertura de positivas | AUROC | Tiempo batch |
|---|---:|---:|---:|---:|---:|---:|
| Solapamiento léxico | 46,7 % | 73,7 % | 66 % | 84,3 % | 0,655 | 0,04 s |
| BM25 | 76,3 % | 89,3 % | 8 % | 58,7 % | 0,790 | 0,04 s |
| Embeddings MiniLM | 98,0 % | 100 % | 12 % | 95,3 % | 0,969 | 1,88 s |
| Cross-encoder sin ajuste | 94,7 % | 98,0 % | 28 % | 87,3 % | 0,906 | 23,03 s |
| ToolRank MiniLM (fine-tune) | 97,0 % | 100 % | 26 % | 99,3 % | 0,981 | 26,16 s |

Lectura del autor: el modelo ajustado mejora al cross-encoder base, pero un simple retriever de embeddings (`all-MiniLM-L6-v2`) sigue siendo el mejor valor por defecto en este corpus por ser mucho más rápido y ligeramente superior en top-1, con el mismo top-4 recall. ToolRank gana en separación de puntuaciones (AUROC) y en cobertura de positivas (99,3 % frente a 95,3 %), pero su umbral calibrado abstenía menos sobre no-match.

Subconjunto externo: en un subconjunto benigno transformado de 36 casos BFCL múltiples, ambos cross-encoders obtuvieron top-4 recall de 35/36 (embeddings 36/36). El autor aclara que **no** es una puntuación oficial de BFCL y no contiene grupos negativos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 22,7 millones de parámetros (repo de 0,1 GB). En fp32 ocupa unos 90 MB de pesos; en fp16 unos 45 MB. A 192 tokens y batch moderado, la inferencia cabe comfortably en menos de 1 GB de VRAM junto con activaciones.
- GPU recomendadas: no se requiere GPU. Cualquier GPU consumer (RTX 3060, RTX 4090, Apple Silicon con MPS) ejecuta el modelo sin problemas. El entrenamiento original se hizo en CPU, por lo que no hay referencias de GPU publicadas.
- Cabe en cualquier consumer GPU y en CPU sin GPU. La máquina de referencia (i5-12400F, 4 hilos) puntuó 350 consultas × 16 candidatas en 26,16 s en modo batch.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`; los tags del repo (`text-embeddings-inference`, `endpoints_compatible`) indican compatibilidad con Text Embeddings Inference de Hugging Face y con Endpoints; cualquier stack de inferencia estándar BERT (ONNX Runtime, TorchScript) debería funcionar.
- Latencia y throughput: no hay cifras de latencia por consulta publicadas. El tiempo de 26,16 s para 5.600 pares en batch de CPU implica en torno a 214 pares/s en esa configuración; no se ha medido con GPU ni single-request.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento en el corpus del autor (Top-4 / AUROC) | Disponibilidad |
|---|---:|---:|---|---|---|
| ToolRank MiniLM (este) | 22,7 M | 512 (192 usados) | Apache-2.0 | 100 % / 0,981 | HF (repo público) |
| Cross-encoder base (ms-marco-MiniLM-L6-v2) | 22,7 M | 512 | Apache-2.0 | 98,0 % / 0,906 | HF (ampliamente usado) |
| Embeddings MiniLM (all-MiniLM-L6-v2) | ~22,7 M | 512 (384 dim embedding) | Apache-2.0 | 100 % / 0,969 | HF (base de sentence-transformers) |
| BM25 (recuperador léxico) | n/a (índice) | n/a | dependiente | 89,3 % / 0,790 | Librerías estándar (rank-bm25, Elasticsearch) |

La comparativa relevante es interna al experimento (Tabla de Benchmarks). En top-1 el retriever de embeddings gana (98,0 % frente a 97,0 %), pero ToolRank gana en AUROC (0,981) y en cobertura con umbral (99,3 %). Frente a BM25 y solapamiento léxico, ToolRank es claramente superior en ranking de relevancia. No hay comparaciones publicadas con modelos de tool routing de mayor tamaño (p. ej. re-rankers basados en LLM) en la información disponible.

## Limitaciones y advertencias

- **Alcance experimental, no producción**: el autor lo describe como "experimento", no como un modelo listo para producción ni un agente ejecutor de herramientas.
- **Idioma**: solo inglés; no se ha evaluado en otros idiomas.
- **Catálogos de herramientas pequeños y benignos**: los experimentos usan catálogos reducidos (16 candidatas por grupo) y tareas de solo lectura, sin casos adversarios ni catálogos reales grandes.
- **Métricas de recall no miden seguridad de ejecución downstream**: el ranking correcto no garantiza que ejecutar la herramienta sea seguro; debe combinarse con autorización, validación de argumentos y revisión humana.
- **Etiquetas débiles**: los positivos provienen de llamadas observadas en Glaive Function Calling v2, no de adjudicación independiente y exhaustiva.
- **No-match construidos y umbral sin calibrar**: los umbrales publicados (-7,303776264190674) se ajustaron con solo 14 no-match en validación. El false positive no-match es 26 %; no debe trasladarse sin recalibración por dominio.
- **Logits sin calibrar**: las salidas no son probabilidades; cualquier política que dependa de umbrales requiere calibración sobre datos propios.
- **Riesgo de alucinación**: no aplica como generador (no produce texto); el riesgo está en que una puntuación errónea acepte una herramienta irrelevante.
- **Sesgos**: no se han publicado análisis de sesgo. Al entrenarse sobre un dataset de llamadas de funciones (mayoritariamente escenarios técnicos en inglés), podría favorecer vocabulario técnico frente a descripciones coloquiales.
- **Licencia**: Apache-2.0, permite uso comercial y modificación, con las obligaciones típicas (atribución, incluir la licencia). No hay restricciones específicas de uso publicadas.
- **Reproducibilidad dependiente de entorno**: números en coma flotante pueden variar según OS, BLAS y hardware; los archivos de predicciones congelados son la referencia publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tash1209/toolrank-minilm
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2/tree/233902d25c440f23af6f7d6e94d2946bac0bee0a
- Baseline de embeddings: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41
- Dataset del experimento: https://huggingface.co/datasets/Tash1209/toolrank-pilot
- Dataset de origen: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2/tree/e7f4b6456019f5d8bcb991ef0dd67d8ff23221ac
- BFCL (Berkeley Function Calling Leaderboard): https://gorilla.cs.berkeley.edu/leaderboard.html
