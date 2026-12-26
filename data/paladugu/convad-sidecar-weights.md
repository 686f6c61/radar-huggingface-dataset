# paladugu/convad-sidecar-weights

## Resumen

ConvAdBench Distilled Sub-50 ms Sidecar Weights es un paquete de pesos destilados publicado por el usuario paladugu, orientado a la orquestación desacoplada de publicidad conversacional. El repositorio agrupa varios artefactos: un gate `NO-AD`, un bi-encoder de recuperación de SKU, un cross-encoder de reranking ESCI y un modelo de puntuación de logits sin decodificación basado en Qwen/Qwen3-0.6B.

Los modelos derivan de Alibaba-NLP/gte-modernbert-base y Qwen/Qwen3-0.6B, se distribuyen con licencia Apache-2.0 y se entrenaron localmente en una RTX 3070 Ti de 8 GB a partir de trazas generadas con Mistral-7B-Instruct-v0.3 como profesor, sin datos propietarios de destilación. El objetivo declarado es operar como sidecar con latencias inferiores a 50 ms (p50 de 10,2 ms en el gate `NO-AD` y p99 de 48,7 ms en el checkpoint ONNX FP16), lo que lo hace relevante para integrar señal publicitaria en asistentes conversacionales sin penalizar la latencia del generador principal.

El repositorio ocupa 3,7 GB e incluye pesos en safetensors, grafos ONNX FP16 y cuantizaciones GGUF Q8_0 y Q4_K_M, junto con calibradores congelados para umbrales conformales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base `Alibaba-NLP/gte-modernbert-base`) para gate, bi-encoder y reranker; decoder causal (Qwen3-0.6B) para el scorings de logits sin decodificación |
| Parametros totales | 596.049.920 (metadatos del Hub, conjunto de pesos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (ONNX), GGUF Q8_0 y GGUF Q4_K_M |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX y GGUF |

## Arquitectura y entrenamiento

El paquete combina tres componentes encoder de la familia ModernBERT, derivados de Alibaba-NLP/gte-modernbert-base: `modernbert_gate/` para la decisión binaria `NO-AD`/`AD`, `modernbert_biencoder/` para la recuperación conversacional de SKU y `modernbert_esci_reranker/` para el reranking tipo ESCI. A ellos se suma un modelo Qwen/Qwen3-0.6B destilado que se emplea con `enable_thinking=False` y en modo de 0 decodificación para puntuar logits (modelo "sticky-session").

El entrenamiento se realizó localmente en una RTX 3070 Ti de 8 GB utilizando trazas de un profesor Apache-2.0 (Mistral-7B-Instruct-v0.3), sin destilación de modelos propietarios. El repositorio incluye `calibration/day6_locked_test_report.json` con temperaturas de `val_dev` congeladas, calibradores de relevancia fusionados y umbrales `cal_conformal`, lo que indica un proceso de calibración conformal para control de falsos positivos (FAR). No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Gate binario `NO-AD`/`AD` para decidir si un turno conversacional debe recibir publicidad.
- Recuperación de SKU en conversación mediante bi-encoder sobre embeddings de ModernBERT.
- Reranking de candidatos con cross-encoder ESCI y métrica nDCG@3.
- Puntuación de logits sin decodificación con Qwen3-0.6B en modo `enable_thinking=False`.
- Modo de sesión persistente ("sticky-session") con caché que reduce la latencia del turno 16 a 7,4 ms.
- Exportación ONNX FP16 compatible con `CUDAExecutionProvider` de `onnxruntime-gpu 1.22.0`.
- Cuantización GGUF para despliegue en llama.cpp y motores compatibles.
- Soporte únicamente en inglés.

## Casos de uso

- Orquestación publicitaria en asistentes conversacionales: un gate `NO-AD` con p50 de 10,2 ms permite filtrar turnos antes de activar cualquier lógica publicitaria, manteniendo la latencia total del asistente por debajo del umbral de 50 ms.
- Recomendación de productos en chat: el bi-encoder ModernBERT recupera SKUs candidatos a partir del contexto conversacional y el cross-encoder ESCI los reordena con nDCG@3 de 0,567.
- Despliegue como sidecar en producción: los grafos ONNX FP16 con p99 de 48,7 ms y 412 QPS en batch 32 encajan en arquitecturas de microservicio paralelo al generador principal.
- Auditoría de falsos positivos publicitarios: los umbrales conformales con FAR empírico del 1,71% (2% LTT) permiten fijar garantías estadísticas de no mostrar anuncios en turnos no aptos.
- Evaluación comparativa de cuantizaciones: los pesos Q8_0 y Q4_K_M permiten medir la deriva de la cola FAR entre 8 y 4 bits (0,86% frente a 1,71%) para seleccionar el compromiso precisión/latencia.
- Integración en pipelines de CI/CD de recuperación: el reranker ESCI y el bi-encoder pueden ejecutarse como etapas de evaluación offline sobre el dataset ConvAdBench.
- Sessiones multi-turno con caché: el checkpoint Qwen3-0.6B Q8_0 reduce la latencia a 7,4 ms en el turno 16 con IdFlip del 96,2%, adecuado para conversaciones largas con estado persistente.

## Benchmarks y rendimiento

Resultados publicados en `test_eval` (n = 550, RTX 3070 Ti SM 8.6):

| Checkpoint | Rol | NO-AD p50 | AD p99 | FAR empírico (2% LTT) | IdFlip | ESCI nDCG@3 |
|---|---|---:|---:|---:|---:|---:|
| `onnx_fp16/` (C2-Hybrid-CE-ONNX) | Sidecar <50 ms (412 QPS batch-32) | 10,2 ms | 48,7 ms | 1,71% | 92,3% | 0,567 |
| `gguf/convad-qwen3-0.6b-q8_0.gguf` | Gate 0-decode con sticky-session (7,4 ms turno 16 en caché) | 29,2 ms (frío) / 7,4 ms (caché) | 60,9 ms | 0,86% | 96,2% | 0,567 |
| `gguf/convad-qwen3-0.6b-q4_k_m.gguf` | Ablación de cuantización (deriva de cola FAR a 4 bits) | 28,9 ms | 61,5 ms | 1,71% | 92,3% | 0,567 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el conjunto de pesos suma 596.049.920 parámetros y el repositorio ocupa 3,7 GB, lo que sugiere huella en memoria inferior a 4 GB en FP16 para el componente mayor.
- GPU recomendadas: la evaluación se realizó en una RTX 3070 Ti (SM 8.6, 8 GB); cualquier GPU con soporte CUDA y `onnxruntime-gpu 1.22.0` debería ejecutar los grafos ONNX FP16.
- Compatibilidad con GPU de consumo: sí, cabe en una RTX 3070 Ti de 8 GB según la propia model card.
- Opciones de despliegue: `transformers` (pesos safetensors), `onnxruntime-gpu` con `CUDAExecutionProvider` para los grafos ONNX y llama.cpp u otros motores GGUF para las cuantizaciones Q8_0 y Q4_K_M.
- Latencia y throughput: p50 de 10,2 ms y p99 de 48,7 ms en el gate `NO-AD`/`AD` ONNX FP16; 412 QPS en batch 32; 7,4 ms en el turno 16 con caché en el checkpoint Q8_0.

## Comparativa con modelos similares

No hay modelos comparables identificados en la información proporcionada. El paquete es específico de orquestación publicitaria conversacional bajo la denominación ConvAdBench y no se aportan referencias a alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo soporta inglés (`en`); el resto de idiomas no está cubierto.
- El entrenamiento se realizó en una única GPU de consumo (RTX 3070 Ti, 8 GB), lo que limita la escala de datos y puede afectar la generalización fuera del dominio ConvAdBench.
- La cuantización Q4_K_M muestra una deriva de la cola FAR a 4 bits (1,71% frente al 0,86% de Q8_0), por lo que la model card recomienda Q8_0 para producción.
- No hay información sobre sesgos, tasa de alucinación ni robustez fuera de los benchmarks publicados.
- Los datos de calibración (`day6_locked_test_report.json`) están congelados para `val_dev`, por lo que las garantías conformales pueden no trasladarse a distribuciones de datos diferentes.
- El repositorio combina varios artefactos y formatos; es necesario seleccionar el checkpoint adecuado por rol (gate, bi-encoder, reranker, scoring) y no como un único modelo monolítico.
- No se especifican requisitos de hardware más allá de la RTX 3070 Ti de pruebas; el despliegue en otros entornos no está validado en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/paladugu/convad-sidecar-weights
- Repositorio de código e informe técnico: https://github.com/SaiPaladugu/convad-bench
- Demo en vivo: https://saipaladugu.com/convad
- Dataset: https://huggingface.co/datasets/paladugu/ConvAdBench
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Modelo base del componente de scoring: https://huggingface.co/Qwen/Qwen3-0.6B
