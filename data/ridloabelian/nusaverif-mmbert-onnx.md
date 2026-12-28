# ridloabelian/nusaverif-mmbert-onnx

## Resumen
NusaVerif-mmBERT v1.0 es un detector de alucinaciones a nivel de token diseñado para respuestas generadas por sistemas RAG en indonesio. Lo desarrolla el autor independiente ridloabelian y se construye sobre `jhu-clsp/mmBERT-small` (arquitectura ModernBERT de 22 capas y 384 dimensiones ocultas), afinado como clasificador de tokens con dos etiquetas: soportado o alucinado.

Su rasgo diferencial es la ventana de contexto de 8.192 tokens, que permite localizar el fragmento exacto (span de caracteres) en el que una respuesta contradice, niega o inventa datos respecto a la evidencia recuperada, incluso cuando esta aparece muy al final de un documento largo. Se distribuye en dos formatos: pesos PyTorch FP16 (`model.safetensors`, unos 267 MB) y un ONNX cuantizado a QUInt8 de 255,71 MB con paridad casi exacta frente a FP16 (caída de F1 de 0,0000 en las suites propias).

Es relevante para equipos que despliegan RAG en indonesio, javanés, sundanés o inglés y necesitan verificación barata en CPU: el autor incluye un ejemplo de inferencia que funciona solo con `onnxruntime`, `numpy` y un tokenizador BPE propio, sin PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (`ModernBertForTokenClassification`), 22 capas, 384 d de dimensión oculta |
| Parámetros totales | 140.642.306 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (ventana RoPE); validado hasta 2.048 tokens en evaluación y ONNX CPU |
| Tipos de cuantización | FP16 (PyTorch `safetensors`), QUInt8 (ONNX int8) |
| Idiomas soportados | Indonesio (id), javanés (jv), sundanés (su), inglés (en) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (PyTorch, ~267 MB) y ONNX (`onnx/nusaverif-mmbert-v1-int8.onnx`, 255,71 MB) |

## Arquitectura y entrenamiento
El modelo parte de `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingüe con atención RoPE que soporta ventanas de 8.192 tokens. Sobre esa base se aplica un cabezal de clasificación de tokens con dos clases (`0: supported`, `1: hallucinated`). El ajuste fino emplea entropía cruzada asimétrica con pesos `[1.0, 1.4]` e `ignore_index=-100`, lo que penaliza algo más los falsos negativos en la detección de spans alucinados.

Los datos de entrenamiento proceden del corpus `ridloabelian/nusaverif-bench` (4.800 filas en 56 clústeres de entrenamiento) enriquecido con 2.400 pares de grounding en Wikipedia en indonesio derivados de TyDiQA-ID train, para un total de 7.200 filas y sin solapamiento de clúster, contexto ni respuesta con los splits de validación y test. El umbral recomendado es 0,40, calibrado sobre 600 filas de validación no vistas con `val_score = 0,9657`.

## Capacidades
- Clasificación de tokens a nivel de span: identifica qué caracteres concretos de una respuesta RAG son alucinados o no están soportados por la evidencia.
- Detección de fabricaciones numéricas y legales (cifras, cláusulas, fechas).
- Detección de negaciones y afirmaciones no soportadas.
- Localización en contexto largo: funciona con evidencias situadas después del token 512, dentro de una ventana de hasta 8.192 tokens.
- Multilingüe en indonesio, javanés, sundanés e inglés.
- Ejecución sin PyTorch en CPU con `onnxruntime` + `numpy` + tokenizador BPE en Python puro.
- Paridad FP16/INT8: `token_flip_rate = 0,0000` y similitud de coseno de probabilidades de 0,999998.
- No es un clasificador NLI de tres clases; no está publicado como herramienta de generación, tool calling ni agentes.

## Casos de uso
- Verificación de respuestas de un chatbot RAG en indonesio: antes de entregar la respuesta al usuario, se pasa el par contexto + pregunta + respuesta por el modelo y se resaltan los spans marcados como alucinados para revisión o re-generación.
- Control de calidad de atención al cliente automatizada: con contexto de hasta 8.192 tokens, el modelo puede procesar hilos largos con múltiples turnos y la documentación recuperada al final del prompt, algo que falla en clasificadores con recorte a 512 tokens.
- Filtrado de contenido generado en bases de conocimiento jurídicas o financieras: es especialmente fuerte en fabricaciones numéricas y legales (F1 de span de 0,9761 en la suite `test_span_numeric_legal`), por lo que encaja en pipelines de documentos contractuales o tablas regulatorias.
- Auditoría de outputs en pipelines de evaluación continua: sirve como metica automática de fidelidad (faithfulness) que mide spans, no solo una etiqueta global, y puede combinarse con métricas semánticas.
- Despliegue en infraestructura modesta: el ONNX int8 de 255,71 MB con `onnxruntime` en CPU permite verificar cientos de respuestas por segundo en servidores sin GPU o en el borde, a un coste computacional bajo.
- Investigación multilingüe en la región Nusa: el modelo cubre javanés y sundanés además de indonesio e inglés, útil para estudios de alucinación en lenguas poco representadas.
- Guardarraíl pre-commit o pre-publicación en CMS: validar borradores generados por LLM contra fuentes citadas y bloquear los que contengan cifras o afirmaciones sin respaldo.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados externamente) sobre NusaVerif-Bench y dos suites zero-shot. La tabla siguiente representa los resultados publicados por el autor frente a tres modelos comparables (también reportados por el autor):

| Modelo | `test_span_numeric_legal` (n=400) Ex-Macro F1 / Char-Span F1 | `test_span_negation_unsupported` (n=400) Ex-Macro F1 / Char-Span F1 | `test_long_context_hallucination` (n=300, ≥750w) Ex-Macro F1 / Char-Span F1 | Kicaulah rag-faithfulness (n=93) Ex-Macro F1 / ROC-AUC | mteb/indonli `test_expert` (n=2.040) Ex-Macro F1 / ROC-AUC |
|---|---:|---:|---:|---:|---:|
| `jhu-clsp/mmBERT-small` sin afinar | 0,3333 / 0,1463 | 0,3333 / 0,1695 | 0,3333 / 0,1616 | 0,5360 / 0,4233 | 0,3525 / 0,5099 |
| `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli` (límite 512) | 0,7251 / — | 0,7520 / — | 0,3407 / — | 0,6171 / 0,7604 | 0,7966 / 0,8742 |
| `KRLabsOrg/lettucedect-v2-mmbert-base` | 0,8519 / 0,7967 | 0,7659 / 0,5998 | 0,8897 / 0,7197 | 0,5828 / 0,8233 | 0,6855 / 0,7411 |
| **NusaVerif-mmBERT v1.0 FP16** | 0,9775 / 0,9761 | 0,9675 / 0,9611 | 0,9800 / 0,9824 | 0,6702 / 0,8196 | 0,5325 / 0,5480 |
| **NusaVerif-mmBERT v1.0 QUInt8 ONNX (C5)** | 0,9775 / 0,9761 | 0,9675 / 0,9611 | 0,9800 / 0,9824 | 0,6702 / 0,8189 | 0,5319 / 0,5477 |

Diferencias destacadas reportadas por el autor: +17,94 puntos de Char-Span F1 sobre `lettucedect-v2-mmbert-base` en fabricación numérica/legal, +36,13 puntos en negación/no soportado y +26,27 puntos en contexto largo; `mDeBERTa-v3-mnli-xnli` cae de 0,7520 a 0,3407 en contexto largo porque el recorte a 512 tokens elimina la evidencia. En `mteb/indonli` (NLI de tres clases) el modelo queda por detrás de los clasificadores NLI entrenados, lo que el autor describe como frontera de especialización.

## Requisitos de hardware
- Inferencia en CPU: viable con el ONNX QUInt8 de 255,71 MB y `onnxruntime` + `numpy`; sin requisitos especiales de memoria.
- FP16 PyTorch: pesos de unos 267 MB; requiere aproximadamente 0,6-1,5 GB de VRAM según tamaño de lote y longitud de secuencia (estimación a partir del tamaño del checkpoint y del contexto de 2.048 tokens validado).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4070, RTX 4090) es suficiente para FP16; A100, H100 o L4 son adecuadas para lotes grandes en producción.
- Opciones de despliegue: `transformers` (PyTorch), `onnxruntime` (CPU o GPU), y el ejemplo incluido `inference_example.py`; no se ha publicado integración con vLLM, TGI, llama.cpp ni Ollama (estos dos últimos no aplican al ser un encoder de dos clases).
- Latencia y throughput: no disponibles en la documentación aportada.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Tarea | Licencia | Punto fuerte | Punto débil |
|---|---|---|---|---|---|---|
| NusaVerif-mmBERT v1.0 | mmBERT-small (141 M parámetros) | 8.192 tokens | Span de alucinación en RAG indonesio | MIT | Localización de spans y contexto largo | Bajo en NLI general (`indonli` 0,5325) |
| `KRLabsOrg/lettucedect-v2-mmbert-base` | mmBERT-base | Contexto largo | Detección de alucinación RAG multilingüe | No disponible en la información aportada | Buen equilibrio general | -26 a -36 puntos en las suites indonesias del autor |
| `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli` | mDeBERTa-v3-base | 512 tokens | NLI de tres clases | No disponible en la información aportada | Mejor en NLI (`indonli` 0,7966) | Sin localización de spans y fallo en contexto largo |
| `jhu-clsp/mmBERT-small` sin afinar | ModernBERT small | 8.192 tokens | Encoder base | No disponible en la información aportada | Base flexible | No detecta alucinaciones por sí solo |

## Limitaciones y advertencias
- Es un detector de spans para el formato concreto contexto + pregunta + respuesta; como NLI genérico rinde notablemente peor (0,5325 en `mteb/indonli`).
- Los resultados de benchmarks son declarados por el autor, no verificados de forma independiente (campo `verified: false` en el model-index).
- Sesgos concretos, idiomas de exclusión y riesgos de alucinación del propio modelo no están documentados en la información disponible.
- Los idiomas soportados son id, jv, su y en; otros idiomas regionales de Indonesia no están cubiertos explícitamente.
- La ventana de 8.192 tokens está respaldada por la arquitectura de la base, pero la evaluación y el ONNX CPU solo se validaron hasta 2.048 tokens.
- La licencia MIT permite uso comercial y modificación con atribución y sin garantía; conviene conservar el aviso de copyright.
- El umbral recomendado (0,40) está calibrado para las suites del autor; en dominios distintos conviene recalibrar.
- El modelo está orientado a tokens y no genera reformulaciones ni explicaciones: produce marcas sobre la respuesta original.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaverif-mmbert-onnx
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/ridloabelian/nusaverif-bench
- Dataset hermano NusaRAG: https://huggingface.co/datasets/ridloabelian/nusarag-bench
- Referencia arXiv citada en tags: arxiv:2612.31735 (URL canónica no incluida en la información aportada)
- Perfil del autor con el resto de piezas de la trilogía NusaStack: https://huggingface.co/ridloabelian
