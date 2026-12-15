# SlayerLab/SlayerQ-1B-Base

## Resumen

SlayerQ-1B-Base es un modelo de lenguaje base bilingüe (polaco e inglés) de 1,515 millones de parámetros desarrollado por SlayerLab. Se construye trasplantando el tokenizador de Qwen 3.5 (vocabulario de 248.320 tokens, ByteLevel BPE) sobre el modelo base SlayerLab/Slayer1B-1.10-Base-08.12 mediante Fast Vocabulary Transfer (FVT) y un entrenamiento de recuperación en dos fases.

El modelo combina un cuerpo transformer de 1.007B parámetros (20 capas, 2.048 de dimensión, 16 cabezas, SwiGLU, RMSNorm, QK-Norm y Value Residual) con embeddings atados de 508,6M, ofreciendo una ventana de contexto nativa de 16.384 tokens con RoPE θ = 2.000.000. Su relevancia radica en que demuestra una técnica de adaptación de vocabulario para modelos pequeños bilingües con un coste de entrenamiento relativamente bajo (5,24B tokens en 8× H200).

Es un modelo base sin ajuste por instrucciones (no es instruct/chat), pensado para fine-tuning posterior y como referencia de investigación en transferencia de vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MHA, SwiGLU, RMSNorm, QK-Norm, Value Residual) |
| Parametros totales | 1.515B (1.007B cuerpo transformer + 508,6M embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (RoPE θ = 2.000.000) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tokenizador | Qwen 3.5 (vocab_size = 248.320, ByteLevel BPE) |
| Capas / dimension / cabezas | 20 / 2.048 / 16 |
| Modelo base | SlayerLab/Slayer1B-1.10-Base-08.12 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only con atención multi-cabeza estándar (MHA), activación SwiGLU, RMSNorm, QK-Norm y Value Residual. La innovación principal es el trasplante de vocabulario: se sustituye el tokenizador original del modelo base (20.638 tokens) por el de Qwen 3.5 (248.320 tokens) mediante Fast Vocabulary Transfer, inicializando los 248.320 embeddings a partir de 20.638 coincidencias exactas y 227.439 medias de subpalabras normalizadas por norma, sin fallbacks. La pérdida inicial en el paso 1 fue de 5,41 frente a 12,42 con inicialización aleatoria.

El entrenamiento de recuperación se dividió en dos fases. La fase 1 (alineamiento con cuerpo congelado) consumió 1,57B tokens en 1.500 pasos, congelando las 20 capas transformer y entrenando solo tok.weight con lr = 1e-3 → 2e-4 (coseno); la pérdida bajó de 5,41 a 2,20. La fase 2 (descongelación progresiva del modelo completo) consumió 3,67B tokens en los pasos 1.501–5.000, con tasas de aprendizaje diferenciales (tok.weight: 3e-4 → 3e-5; capas transformer: 5e-5 → 5e-6). El total fue de 5,24B tokens sobre 8× H200, con datos de alta calidad en polaco, inglés, educación, matemáticas y ciencia.

## Capacidades

- Generación de texto en polaco e inglés (modelo base, sin ajuste por instrucciones).
- Modelado de lenguaje y continuación de contexto con ventana nativa de 16.384 tokens.
- Capacidad multilingüe bilingüe pl/en con tokenizador de vocabulario amplio (248.320 tokens) que reduce la fragmentación en polaco.
- Punto de partida para fine-tuning supervisado (SFT), RLHF/DPO y ajuste de tareas específicas.
- No dispone de tool calling, function calling, modo de razonamiento (etiquetas think), visión ni audio en la información disponible.
- No es un modelo instruct: no está optimizado para seguir instrucciones directamente.

## Casos de uso

- Fine-tuning para clasificación o etiquetado de texto en polaco: al ser un modelo base bilingüe con tokenizador de vocabulario amplio, sirve como backbone para tareas downstream (análisis de sentimiento, NER, moderación) tras SFT con datasets etiquetados.
- Generación de texto en polaco con contexto largo: la ventana de 16.384 tokens permite procesar documentos completos (artículos, contratos, informes) en una sola pasada para resumen o continuación.
- Investigación en transferencia de vocabulario: el modelo documenta una receta reproducible de FVT y recuperación en dos fases, útil como referencia para adaptar tokenizadores a modelos pequeños.
- Modelado de lenguaje para sistemas de autocompletado o corrección en polaco e inglés: su naturaleza base y su contexto de 16k lo hacen adecuado para puntuar y predecir continuaciones en editores o teclados predictivos.
- Base para modelos instruct bilingües de bajo coste: al tener solo 1,5B parámetros y licencia Apache-2.0, se puede ajustar en una sola GPU para crear asistentes ligeros en polaco/inglés.
- Extracción de características y embeddings de texto: el cuerpo transformer puede usarse para representaciones contextuales en pipelines de búsqueda semántica o clustering en entornos con recursos limitados.
- Evaluación de técnicas de entrenamiento: sirve como banco de pruebas para experimentos de descongelación progresiva, tasas diferenciales y recuperación tras cambios de tokenizador.

## Benchmarks y rendimiento

Resultados publicados en la model card (CodeSOTA, 0-shot):

| Benchmark | Step 0 (FVT puro) | Step 1000 (1B, fase 1) | Step 2500 (2,6B) | Step 5000 (5,2B, final) |
|---|---:|---:|---:|---:|
| ARC-Easy | 58,21 | 69,19 | 69,78 | 69,74 |
| ARC-Challenge | 33,62 | 37,12 | 37,12 | 37,29 |
| HellaSwag | 41,34 | 53,24 | 53,31 | 53,58 |
| PIQA | 59,96 | 69,91 | 70,02 | 70,35 |
| MultiBLiMP (polaco) | 85,30 | 96,45 | 96,49 | 96,45 |
| WikiText-2 (bpb ↓) | 3,216 | 1,798 | 1,787 | 1,784 |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3 GB para los 1,515B parámetros más overhead de activaciones y KV cache.
- En cuantización de 8 bits: aproximadamente 1,5–2 GB; en 4 bits: aproximadamente 1–1,5 GB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para fp16; RTX 3060/4060, RTX 4090, A100 u H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (RTX 3050 8GB, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: al estar en safetensors, es compatible con transformers; para cuantización y despliegue ligero se puede convertir a GGUF y usar llama.cpp u Ollama, aunque no se documenta soporte oficial. vLLM y TGI deberían funcionar al ser una arquitectura transformer estándar, pero no está confirmado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SlayerQ-1B-Base | 1,515B | 16.384 | pl, en | Apache-2.0 | Base, tokenizador Qwen 3.5 |
| Slayer1B-1.10-Base-08.12 | no disponible | no disponible | no disponible | no disponible | Modelo padre, tokenizador original de 20.638 tokens |
| Qwen 2.5 1.5B | 1,54B | 32.768 | multilingüe | Apache-2.0 | Modelo base/instruct de Alibaba, referencia de tamaño similar |

La comparativa con Qwen 2.5 1.5B es orientativa: no se han publicado resultados de SlayerQ-1B-Base frente a ese modelo en la información disponible. El modelo padre Slayer1B-1.10-Base-08.12 es la referencia directa, pero sus especificaciones completas no están en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable sin fine-tuning previo.
- Solo soporta polaco e inglés; no hay evidencia de capacidades en otros idiomas.
- Riesgo de alucinación inherente a modelos de 1,5B parámetros entrenados con 5,24B tokens; el volumen de entrenamiento es bajo en comparación con modelos de referencia.
- Los benchmarks publicados son limitados (ARC, HellaSwag, PIQA, MultiBLiMP, WikiText-2); no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base no está listo para producción sin ajuste y evaluación adicionales.
- El modelo se creó en diciembre de 2026 y tiene 0 descargas y 0 likes en Hugging Face, por lo que no hay validación comunitaria ni ecosistema probado.
- El trasplante de vocabulario puede introducir degradación en tokens raros o poco representados en los datos de recuperación; no se documenta análisis de cobertura por token.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/SlayerQ-1B-Base
- Modelo base: https://huggingface.co/SlayerLab/Slayer1B-1.10-Base-08.12
