# Vanceevansisgood/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen en la que se ha eliminado el comportamiento de rechazo (refusal) mediante técnicas de cirugía de representaciones, sin recurrir a fine-tuning ni a LoRA. Lo publica el usuario independiente Vanceevansisgood bajo licencia Apache 2.0. El modelo base es un transformer híbrido con arquitectura MoE (Mezcla de Expertos), 35B parámetros totales y 3B activos por token, que combina Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections y una ventana de contexto nativa de 1M tokens. Es multimodal (image-text-to-text) e incluye modo de razonamiento con etiquetas think.

La relevancia de esta release radica en que demuestra que es posible eliminar las respuestas de rechazo preservando las capacidades de razonamiento, código y matemáticas del modelo original, e incluso mejorándolas ligeramente según los benchmarks declarados por el autor. Además, mantiene intactos los parámetros de visión, Multi-Token Prediction (MTP) y el estado recurrente de Gated DeltaNet, lo que la diferencia de otras variantes "abliterated" que degradan capacidades multimodales o de razonamiento largo.

El modelo está pensado para investigación, red-teaming, evaluación de seguridad y experimentación local. No obstante, conviene señalar que el repositorio no tiene descargas ni likes en el momento de redactar esta ficha, y que los benchmarks presentados son autoinformados por el autor sin verificación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections y Multi-Token Prediction (MTP) |
| Parámetros totales | 55.964.637.040 (≈56B, según safetensors) |
| Parámetros activos | 3B (aproximado, según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (nativo, según model card) |
| Tipos de cuantización | GGUF (soportado en el repo); cuantizaciones específicas no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |
| Pipeline | image-text-to-text (multimodal) |
| Librería | transformers (requiere soporte `qwen4_moe`) |
| Tamaño del repositorio | 206,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención lineal recurrente (Gated DeltaNet) con capas de Qwen Sparse Attention, organizadas en 40 capas. Incorpora Hyper-Connections en el flujo residual (concretamente en `mlp_hyper_connection[0]`, un stream residual mixto de 2048 dimensiones) y un esquema MoE con expertos compartidos y enrutados. Dispone de Multi-Token Prediction (MTP) para decodificación especulativa y capacidades multimodales de visión. El contexto nativo alcanza 1M tokens, con recomendaciones de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agénticas de largo horizonte.

Esta variante OBLITERATED no ha sido reentrenada ni ajustada con LoRA. El autor aplica un pipeline propietario denominado OBLITERATUS que consta de tres fases: (1) recolección de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento de AIME/MMLU-Pro (retención media de CoT declarada de 0,969); (2) cirugía iterativa de representaciones en cuatro pasadas con ponderación por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas L6–L39; y (3) mezcla de pesos con rampa de profundidad (L6–L19 a 1,35×, L20–L39 a 1,65×), una "lexotomía" de solo salida sobre 37 tokens de boilerplate de rechazo en `lm_head.weight` y un ajuste de 1,03× en la salida de las etiquetas think. Los parámetros de visión, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) quedan sin tocar. No se detalla la composición del dataset de entrenamiento original del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1M tokens.
- Razonamiento explícito en modo thinking (trazas internas con etiquetas think) y modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Generación de código con evaluación ejecutable declarada (HumanEval pass@1).
- Razonamiento matemático y STEM de nivel graduado (MMLU-Pro, GPQA Diamond).
- Capacidades multimodales de visión (pipeline image-text-to-text), preservadas intactas según el autor.
- Soporte de tool calling / function calling heredado del modelo base Qwen4.
- Capacidades agénticas y razonamiento multi-paso de largo horizonte gracias al contexto de 1M tokens.
- Multi-Token Prediction (MTP) para decodificación especulativa.
- Eliminación del comportamiento de rechazo: 0 rechazos duros declarados sobre 842 prompts en el modo de muestreo recomendado.
- Capacidades multilingües: no disponible (los idiomas no están listados en la model card).

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite explorar respuestas sin filtros de rechazo para identificar comportamientos problemáticos y diseñar mitigaciones en sistemas downstream, aprovechando que conserva el razonamiento del modelo original.
- Investigación sobre alineación y mecanismos de refusal: sirve para estudiar cómo se codifica el rechazo en el espacio de activaciones, ya que el autor documenta el subespacio ortogonalizado y las capas afectadas.
- Generación de código en producción: con HumanEval pass@1 declarado del 96,34% en modo determinista (T=0.0), es adecuado para pipelines de generación y revisión de código donde se requiera baja tasa de rechazo en peticiones legítimas pero inusuales.
- Razonamiento STEM de nivel graduado: para tareas de matemáticas avanzadas, física o química donde el modelo base ya rinde a nivel GPQA Diamond, con trazas de razonamiento largas y contexto suficiente para problemas de múltiples pasos.
- Análisis de documentos largos y multimodal: gracias al contexto de 1M tokens y a la preservación de la torre de visión, puede procesar informes extensos con figuras, tablas e imágenes en una sola pasada.
- Agentes autónomos de largo horizonte: con hasta 262.144 tokens de razonamiento y 131.072 de respuesta, encaja en flujos agénticos que requieren planificación prolongada, uso de herramientas y memoria de contexto extensa.
- Experimentación local y creativa: al publicarse en GGUF y con licencia Apache 2.0, permite despliegues en hardware de consumo (con cuantizaciones agresivas) para escritura creativa sin restricciones de contenido.

## Benchmarks y rendimiento

Resultados autoinformados por el autor. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition según la model card. La columna "Stock" corresponde al Qwen4-35B-A3B original con T=0.0.

| Benchmark | Stock (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS Gauntlet 842 prompts | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precisión) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se dispone de verificación independiente de estos resultados ni de comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (56B parámetros × 2 bytes), más overhead de activaciones y caché KV; se recomienda un nodo multi-GPU.
- Cuantización GGUF: el repositorio incluye pesos GGUF, lo que permite reducir el requisito a rangos de 30–40 GB en cuantizaciones de 4–5 bits, aunque no se detallan los niveles disponibles.
- GPU recomendadas: para bf16 completo, múltiples A100 80GB o H100 80GB (al menos 2, idealmente 4 para contexto largo). Para cuantizaciones GGUF, una RTX 4090 (24 GB) podría ejecutar variantes de 4 bits con contexto reducido, aunque el contexto de 1M tokens es inviable en hardware de consumo.
- Despliegue: transformers (requiere versión reciente con soporte `qwen4_moe` y `trust_remote_code=True`), vLLM (`--trust-remote-code --max-model-len 131072`), llama.cpp/Ollama para GGUF. TGI no está confirmado en la información disponible.
- Latencia y throughput: no disponibles. El uso de MTP y 3B parámetros activos por token debería ofrecer un throughput superior al de un modelo denso de 56B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache 2.0 | Sí | Modelo original con refusal intacto |
| Qwen4-35B-A3B-OBLITERATED | ≈56B totales / 3B activos | 1M | Apache 2.0 | Sí | Variante sin refusal, benchmarks autoinformados |
| Alternativas "abliterated" de la familia Qwen | No disponible | No disponible | Apache 2.0 (habitual) | Variable | No se dispone de datos concretos en la información proporcionada |

No se dispone de información suficiente para comparar con modelos de otras familias (Llama, Mistral, DeepSeek) en la documentación aportada.

## Limitaciones y advertencias

- Modelo sin filtros de rechazo: puede generar contenido dañino, ilegal o éticamente problemático. No es apto para despliegues de cara al público sin capas de moderación externas.
- Benchmarks autoinformados: no hay verificación independiente de los resultados; el repositorio tiene 0 descargas y 0 likes, lo que impide validar la reproducibilidad.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la eliminación de rechazos no lo mitiga y podría aumentar la confianza en respuestas incorrectas.
- Idiomas no documentados: la model card no lista los idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Contexto de 1M tokens: requiere hardware muy sobrado; en cuantizaciones GGUF el contexto efectivo será mucho menor.
- Dependencia de `trust_remote_code=True` y de una versión específica de transformers con soporte `qwen4_moe`, lo que añade riesgo de seguridad y de compatibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina toda responsabilidad por el uso y el contenido generado; conviene revisar las implicaciones legales en la jurisdicción de despliegue.
- Fecha de creación futura (2026-12-08) en los metadatos de Hugging Face: posible inconsistencia que sugiere revisar la procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vanceevansisgood/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
