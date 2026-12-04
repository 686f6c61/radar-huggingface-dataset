# serda-dev/Jamba2-3B-Turkish

## Resumen

Jamba2-3B-Turkish es una adaptación al turco del modelo AI21 Jamba2-3B, desarrollada por el autor independiente serda-dev. Se trata de un modelo de generación de texto de aproximadamente 3.040 millones de parámetros que emplea la arquitectura híbrida JambaForCausalLM, combinando capas de atención con capas de espacio de estados (SSM/Mamba). El autor lo posiciona explícitamente como un prototipo de investigación, no como un modelo listo para producción.

El entrenamiento se realizó en dos fases: un preentrenamiento continuado (CPT) sobre 1.000 millones de tokens con una mezcla del 80% turco y 20% inglés, seguido de un ajuste supervisado (SFT) de parámetros completos sobre 63.083 conversaciones de entrenamiento y 680 de validación. El modelo conserva el vocabulario original de 69.632 tokens y la plantilla ChatML del modelo base.

La relevancia de esta ficha radica en su transparencia metodológica: el autor documenta que el CPT por sí solo degradó los resultados en benchmarks y que fue el SFT el que recuperó parte del rendimiento, sin que ello demuestre una mejora global frente al modelo original. Es un caso útil para estudiar los efectos de la adaptación lingüística sobre arquitecturas híbridas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | JambaForCausalLM (híbrida Mamba/atención) |
| Parámetros totales | 3.039.823.232 (~3,04B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el SFT usó secuencias de 2.048 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en BF16 sin cuantizar) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, dos shards) |

## Arquitectura y entrenamiento

El modelo parte de AI21 Jamba2-3B, una arquitectura híbrida que intercala bloques de atención con bloques Mamba (SSM). Conserva el vocabulario de 69.632 tokens y la plantilla de chat ChatML original, con el token de fin de turno `<|im_end|>` (ID 519). Los pesos se distribuyen en dos shards safetensors en BF16 sin cuantizar; el uso de estados de optimizador de 8 bits durante el SFT no implica que los pesos finales estén cuantizados.

El entrenamiento constó de dos etapas. Primero, un CPT sobre 1.000 millones de tokens (80% turco, 20% inglés). Después, un SFT de parámetros completos con pérdida solo sobre turnos del asistente, optimizador AdamW con estados de 8 bits, tasa de aprendizaje 1e-5, batch global de 32 (microbatch 4 × acumulación 8), 2 épocas y 3.944 pasos de optimizador, ejecutado en una única A100 SXM de 80 GB. El checkpoint exportado es `checkpoint-3900`, seleccionado por pérdida de validación. Los datos de SFT provienen de Turkce-Atlas-Instruct, turkish_instructions, el subconjunto turco de aya_dataset, turkish-knowledge-sft, ultrachat_200k y ejemplos generados por el proyecto con formato verificable. El autor advierte que las respuestas sintéticas no están garantizadas como factualmente correctas.

## Capacidades

- Generación de texto conversacional en turco e inglés, con plantilla ChatML.
- Razonamiento básico y respuesta a preguntas de conocimiento general (rendimiento limitado, ver benchmarks).
- Matemáticas elementales, con mejor resultado en prompts cortos que en formato de 8 ejemplos.
- Seguimiento de instrucciones, aunque con una caída notable en la métrica estricta respecto al modelo base.
- Conversaciones multiturno, limitadas en entrenamiento a secuencias de 2.048 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión ni audio.
- No se documenta un modo de razonamiento explícito (thinking mode).

## Casos de uso

- Prototipado de asistentes conversacionales en turco: el modelo puede mantener diálogos multiturno con la plantilla ChatML y servir como base para experimentos de adaptación lingüística antes de invertir en modelos mayores.
- Investigación sobre arquitecturas híbridas Mamba/atención: permite estudiar cómo responde una arquitectura SSM híbrida al CPT y al SFT en un idioma de recursos medios como el turco.
- Punto de partida para ajuste adicional: al publicarse los pesos completos en BF16 y con licencia Apache-2.0, es adecuado como base para SFT o DPO posteriores en dominios turcos específicos.
- Evaluación comparativa de metodologías de adaptación: su documentación de CPT frente a SFT lo convierte en un caso de estudio para medir regresiones y recuperaciones de rendimiento.
- Generación de datos sintéticos en turco para experimentos internos: puede producir conversaciones de entrenamiento, siempre con revisión humana dada la advertencia del autor sobre corrección factual.
- Docencia y demostraciones: su tamaño de 3B permite ejecutarlo en hardware modesto para ilustrar el funcionamiento de modelos híbridos y de pipelines de ajuste supervisado.

## Benchmarks y rendimiento

Resultados del 14 de octubre de 2026, con el mismo protocolo para los cinco checkpoints. Filas ordenadas como original → CPT → SFT, seguidas de dos modelos de referencia.

| Modelo | MMLU | Belebele | Math (prompt corto) | Math (8-shot) | Instrucciones (estricto) |
|---|---:|---:|---:|---:|---:|
| Jamba2 original (3B) | 22,8% (205/900) | 49,0% (441/900) | 19,0% (38/200) | 20,0% (40/200) | 46,7% (56/120) |
| Jamba Turkish CPT (3B) | 19,8% (178/900) | 28,8% (259/900) | 9,5% (19/200) | 3,0% (6/200) | 13,3% (16/120) |
| **Jamba Turkish SFT (3B)** (este modelo) | 25,9% (233/900) | 49,9% (449/900) | 22,5% (45/200) | 12,5% (25/200) | 31,7% (38/120) |
| Qwen2.5 Instruct (3B) | 40,8% (367/900) | 67,0% (603/900) | 7,5% (15/200) | 42,0% (84/200) | 41,7% (50/120) |
| Qwen3 Instruct 2507 (4B) | 54,7% (492/900) | 78,0% (702/900) | 69,0% (138/200) | 70,0% (140/200) | 75,8% (91/120) |

Lectura de los datos según el autor: el CPT degradó los resultados (por ejemplo, Belebele de 49,0% a 28,8%) y el SFT los recuperó. Frente al Jamba2 original, MMLU, Belebele y matemáticas con prompt corto son numéricamente superiores, pero los intervalos de Wilson se solapan, por lo que no deben interpretarse como mejora. El seguimiento estricto de instrucciones (46,7% → 31,7%) y las matemáticas en 8-shot (20,0% → 12,5%) son inferiores. Los tres modelos Jamba puntúan cerca del azar en TurkishMMLU, por lo que ese benchmark los discrimina mal. Qwen3 tiene aproximadamente un 32% más de parámetros (4,02B), mientras que Qwen2.5 es de tamaño comparable.

## Requisitos de hardware

- VRAM estimada en BF16: unos 6,1 GB solo para pesos, más memoria para el estado de activaciones y caché; en la práctica, 10-12 GB para inferencia cómoda.
- En cuantización de 8 bits: aproximadamente 3-4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 80GB (usada en el SFT), H100 para despliegues de mayor throughput; una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para inferencia en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16; con cuantización podría caber en 8 GB, aunque no hay pesos GGUF publicados.
- Opciones de despliegue: transformers (librería declarada), y potencialmente vLLM o TGI si se añade soporte para la arquitectura Jamba; llama.cpp y Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput: el autor indica que la velocidad en contexto corto es comparable a modelos Transformer de tamaño similar; no se evaluaron velocidad ni calidad en contexto largo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU (turco) | Belebele | Instrucciones estricto | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Jamba2-3B-Turkish | 3,04B | no disponible | 25,9% | 49,9% | 31,7% | Apache-2.0 | Hugging Face |
| Jamba2-3B original | ~3B | no disponible | 22,8% | 49,0% | 46,7% | Apache-2.0 | Hugging Face (AI21) |
| Qwen2.5 Instruct 3B | ~3B | no disponible | 40,8% | 67,0% | 41,7% | Apache-2.0 | Hugging Face (Alibaba) |
| Qwen3 Instruct 2507 4B | 4,02B | no disponible | 54,7% | 78,0% | 75,8% | Apache-2.0 | Hugging Face (Alibaba) |

En términos de tamaño, Qwen2.5 3B es el comparable más directo y supera al modelo en MMLU y Belebele, aunque es peor en matemáticas con prompt corto. Qwen3 4B, con un 32% más de parámetros, domina en todas las métricas reportadas. El Jamba2 original mantiene mejor seguimiento estricto de instrucciones que la adaptación turca.

## Limitaciones y advertencias

- El propio autor lo califica como prototipo de investigación y no apto para producción.
- El CPT degradó los benchmarks y el SFT solo recuperó parte; no se ha demostrado que el CPT mejore el modelo (falta la ablación SFT-only y la perplejidad en turco retenido).
- Caída en seguimiento estricto de instrucciones (46,7% → 31,7%) y en matemáticas 8-shot (20,0% → 12,5%) frente al modelo base.
- Los tres modelos Jamba puntúan cerca del azar en TurkishMMLU, lo que limita la fiabilidad de esa métrica.
- Riesgo de alucinación: el autor advierte que las respuestas sintéticas del dataset de SFT no están garantizadas como factualmente correctas.
- No se evaluaron comportamiento en contexto largo, velocidad en contexto largo ni perplejidad en turco retenido.
- Sesgos conocidos: no documentados explícitamente en la información disponible; al derivar de un modelo post-entrenado por AI21 y de datasets diversos, pueden persistir sesgos de esos orígenes.
- Limitación de idioma: entrenado para turco e inglés; el rendimiento en otros idiomas no está evaluado.
- Licencia Apache-2.0 permite uso comercial, pero la calificación de prototipo y la falta de evaluación en producción desaconsejan ese uso sin validación adicional.
- El SFT excluyó conversaciones de más de 2.048 tokens, lo que puede limitar el comportamiento en diálogos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/serda-dev/Jamba2-3B-Turkish
- Modelo base: https://huggingface.co/ai21labs/AI21-Jamba2-3B
- Trabajo previo del autor (Mamba 370M Turkish): https://huggingface.co/serda-dev/mamba-370m-hf-turkish
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset turkish_instructions: https://huggingface.co/datasets/merve/turkish_instructions
- Dataset aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset turkish-knowledge-sft: https://huggingface.co/datasets/Uunan/turkish-knowledge-sft
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Manifiesto de entrenamiento: training/manifest.json (en el repositorio del modelo)
- Gráfica comparativa de benchmarks: benchmarks/20261014/comparison.png (en el repositorio del modelo)
