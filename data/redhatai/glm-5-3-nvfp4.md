# RedHatAI/GLM-5.3-NVFP4

## Resumen

GLM-5.3-NVFP4 es un checkpoint cuantizado en NVFP4 (FP4 E2M1) del modelo zai-org/GLM-5.3, publicado por RedHatAI con el objetivo de reducir el coste de memoria y aumentar el rendimiento de inferencia en hardware Blackwell sin sacrificar de forma apreciable la calidad del modelo original. Se trata de un modelo de lenguaje de gran escala con arquitectura GlmMoeDsaForCausalLM (mezcla de expertos con atención dispersa), 435.002.791.154 parámetros totales y pesos en formato compressed-tensors, pensado para servirse con vLLM.

La relevancia de esta ficha radica en que demuestra una ruta práctica para desplegar un modelo de más de 400.000 millones de parámetros en FP4 con decodificación especulativa (método mtp o DSpark), manteniendo una recuperación de precisión respecto a la línea base FP8 superior al 98% en la mayoría de benchmarks evaluados. El modelo base está entrenado principalmente en inglés y chino, y la licencia es propia (glm-5.3), lo que condiciona su uso comercial.

El checkpoint está optimizado para GPUs Blackwell (B200) y se distribuye con instrucciones de despliegue concretas para vLLM, incluyendo tensor-parallel-size 4, caché KV en fp8_e4m3 y un parser de razonamiento específico (glm45).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GlmMoeDsaForCausalLM (MoE con atención dispersa) |
| Parámetros totales | 435.002.791.154 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (FP4 E2M1) en pesos y activaciones; capas no-MoE recuantizadas a su precisión original; caché KV fp8_e4m3 en despliegue |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | glm-5.3 (other) |
| Formato de pesos | safetensors, compressed-tensors NVFP4 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GlmMoeDsaForCausalLM, una variante de mezcla de expertos (MoE) con atención dispersa (DSA) del linaje GLM. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base; estos datos corresponden a zai-org/GLM-5.3 y no se reproducen en la model card del checkpoint cuantizado.

La innovación técnica de este checkpoint es el proceso de cuantización: se emplea LLM Compressor con compresión/descompresión por capas experimental, un esquema NVFP4 con calibración `perfectblend` y observadores imatrix expandidos. Las capas no-MoE se recuantizan a su precisión original para preservar calidad. El resultado es un checkpoint en formato compressed-tensors compatible con vLLM, con soporte de decodificación especulativa mediante el método mtp (5 tokens) o el draft model DSpark (8 tokens).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático de varios pasos (GSM8K Platinum, MATH-500, AIME 2025).
- Razonamiento científico y de conocimiento experto (GPQA Diamond, MMLU-Pro).
- Seguimiento estricto de instrucciones (IFEval prompt-level strict).
- Modo de razonamiento explícito, gestionado en despliegue mediante el parser `glm45`.
- Decodificación especulativa integrada para acelerar la generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el modelo obtiene 96,60% en MATH-500 y 92,50% en AIME 2025, por lo que resulta adecuado para tutores o verificadores de problemas matemáticos donde se requiere precisión de varios pasos y se puede aprovechar el modo de razonamiento con parser glm45.
- Generación de código y resolución de problemas técnicos: aunque no se publican resultados en HumanEval, el perfil de razonamiento y el contexto conversacional permiten integrarlo en asistentes de programación servidos con vLLM y decodificación especulativa para reducir latencia.
- Evaluación automatizada de conocimiento experto: con 90,40% en GPQA Diamond y 87,66% en MMLU-Pro, sirve para pipelines de QA científico y auditoría de respuestas técnicas en inglés.
- Atención al cliente bilingüe inglés-chino: el modelo soporta ambos idiomas de forma nativa y mantiene conversaciones multi-turno; el despliegue con caché KV fp8_e4m3 y tensor-parallel 4 permite servir varias sesiones concurrentes.
- Despliegue en infraestructura Blackwell con FP4: al estar optimizado para B200 y vLLM, encaja en clústeres que buscan maximizar throughput por GPU reduciendo el peso en memoria frente a FP8.
- Generación aumentada por recuperación (RAG) en entornos con presupuesto de memoria ajustado: la cuantización NVFP4 reduce el footprint del checkpoint de 435.000 millones de parámetros, facilitando su integración en servicios con requisitos estrictos de VRAM.
- Aceleración de inferencia con decodificación especulativa: el uso del draft model DSpark o del método mtp permite aumentar la tasa de tokens por petición en cargas de razonamiento matemático, según la evaluación de rendimiento publicada.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con lighteval sobre un servidor vLLM en 4xB200, temperatura 1.0, parser glm45 y caché KV FP8 E4M3. La recuperación es relativa al modelo base zai-org/GLM-5.3 en FP8.

| Categoría | Benchmark | GLM-5.3-NVFP4 | GLM-5.3 (FP8) | Recuperación |
|---|---|---|---|---|
| Seguimiento de instrucciones | IFEval (prompt-level strict) | 89,83% | 90,76% | 99,0% |
| Razonamiento | GSM8K Platinum (strict-match) | 97,13% | 97,27% | 99,9% |
| Razonamiento | MATH-500 (pass@1) | 96,60% | 95,53% | 101,1% |
| Razonamiento | AIME 2025 (pass@1) | 92,50% | 92,92% | 99,6% |
| Razonamiento | GPQA Diamond (pass@1) | 90,40% | 92,26% | 98,0% |
| Conocimiento | MMLU-Pro (accuracy) | 87,66% | 87,69% | 100,0% |

La model card incluye además una gráfica de rendimiento (interactividad y throughput agregado) sobre el dataset `math_reasoning` con decodificación especulativa, pero no se proporcionan cifras numéricas en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1.353,1 GB, lo que da una referencia del tamaño de los pesos distribuidos.
- GPU recomendadas: NVIDIA Blackwell (B200), según la evaluación publicada en 4xB200 y la optimización declarada para inferencia Blackwell.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del modelo y el requisito de NVFP4 apuntan a hardware de centro de datos.
- Opciones de despliegue: vLLM con `--tensor-parallel-size 4`, `--kv-cache-dtype fp8_e4m3`, `--reasoning-parser glm45`, `--chat-template-content-format string` y `--trust-remote-code`; decodificación especulativa con `mtp` (5 tokens) o DSpark (8 tokens).
- Latencia y throughput: la model card publica una gráfica de interactividad y throughput agregado sobre `math_reasoning`, sin cifras numéricas en el texto.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/GLM-5.3-NVFP4 | 435.002.791.154 | NVFP4 (pesos y activaciones) | no disponible | glm-5.3 | Hugging Face |
| zai-org/GLM-5.3 | no disponible | FP8 (línea base de evaluación) | no disponible | glm-5.3 | Hugging Face |
| RedHatAI/GLM-5.3-speculator.dspark | no disponible (modelo draft) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparación de rendimiento se limita a la recuperación frente a la línea base FP8.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y no se garantiza.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; los benchmarks de conocimiento no eliminan este riesgo en producción.
- La licencia es propia (glm-5.3, etiquetada como "other"), por lo que es necesario revisar sus términos antes de cualquier uso comercial.
- La cuantización NVFP4 introduce una pérdida de precisión medible: la recuperación cae al 98,0% en GPQA Diamond y al 99,0% en IFEval respecto a FP8.
- El despliegue requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio y debe evaluarse en entornos de seguridad estrictos.
- El checkpoint está optimizado para hardware Blackwell; su rendimiento en otras generaciones de GPU no está documentado.
- No se detallan en la información disponible los sesgos conocidos del modelo base ni las limitaciones de longitud de contexto.
- El tamaño del repositorio (1.353,1 GB) exige planificación de almacenamiento y transferencia considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/GLM-5.3-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Modelo draft para decodificación especulativa: https://huggingface.co/RedHatAI/GLM-5.3-speculator.dspark
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Documentación de observadores imatrix: https://docs.vllm.ai/projects/llm-compressor/en/latest/guides/observers/#imatrix-observer
- Lighteval: https://github.com/huggingface/lighteval
