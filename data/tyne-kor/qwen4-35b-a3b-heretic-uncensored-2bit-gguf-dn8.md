# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-2bit-GGUF-Dn8

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-2bit-GGUF-Dn8 es una cuantización mixta de 2 bits (Q2_K) en formato GGUF de una versión modificada de Qwen/Qwen4-35B-A3B, un modelo de lenguaje y visión de arquitectura MoE (Mixture of Experts) con 35B parámetros totales y 3B activos por token. La modificación, realizada por el usuario Tyne-kor con la herramienta Heretic 2.1.0 (ARA), reduce drásticamente las negativas del modelo original ante peticiones dañinas: el recuento de frases de rechazo baja de 88 a 8 sobre 100 prompts evaluados, manteniendo una divergencia KL media de 0,029/0,022/0,023 (inicio/medio/final de respuesta) respecto al modelo base.

El modelo es relevante porque combina tres características poco frecuentes en un mismo artefacto: una ventana de contexto de 128K tokens, capacidad vision-language (pipeline image-text-to-text) y un tamaño de archivo reducido a 26,43 GB en sus ficheros principales, un 24,9% menos que la versión de 4 bits. Está pensado para usuarios que necesitan un modelo grande con capacidad multimodal desplegable en hardware de consumo o single-GPU, y que requieren menor tasa de rechazos en tareas creativas o de investigación sin censura editorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), visión-lenguaje |
| Parametros totales | 35B (56.376.690.560 pesos en metadatos del Hub, incluye torre visual) |
| Parametros activos | 3B por token (A3B) |
| Longitud de contexto | 128K tokens (según model card del Qwen4-35B-A3B original) |
| Tipos de cuantizacion | GGUF mixta 2 bits (Q2_K), imatrix; también existe versión 4-bit GGUF, Basalt NVFP4 y Basalt MXFP8 del mismo autor |
| Idiomas soportados | Inglés (en) y coreano (ko) declarados; capacidad multilingüe heredada del base no documentada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint BF16 base disponible en otro repo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parámetros totales y 3B activos por token, con torre visual integrada para tareas image-text-to-text y ventana de contexto de 128K tokens. El autor no documenta en esta ficha el número de tokens de entrenamiento ni la composición del dataset del modelo original.

La modificación Heretic ARA (Adaptive Refusal Ablation) se aplicó sobre los pesos BF16 originales mediante LoRA de rango 24 sobre 19 capas (20-38), alterando 31 matrices de pesos (un 26,2% menos que la versión de diciembre de 2026). La selección se realizó sobre 319 ensayos completados en diez estudios, de los cuales nueve cumplieron los criterios finales: divergencia KL media por debajo de 0,04 en tres posiciones (inicio, medio y final de la respuesta) y como máximo 10 rechazos de 100. La cuantización posterior a Q2_K con imatrix produce ficheros principales de 26,43 GB. Las mediciones de KL se hicieron antes del merge y la cuantización, con thinking desactivado y sobre 100 prompts benignos.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 128K tokens.
- Procesamiento de imágenes (pipeline image-text-to-text): descripción, VQA y diálogo sobre imágenes.
- Capacidad de razonamiento extendido con modo thinking (etiquetas think), desactivable.
- Generación de código y matemáticas heredada del Qwen4-35B-A3B base.
- Soporte de tool calling y function calling (heredado del base; no verificado tras la ablación).
- Uso en agentes y razonamiento multi-paso (no validado explícitamente tras la modificación).
- Multilingüe limitado: inglés y coreano declarados oficialmente.
- Reducción sustancial de rechazos: 8/100 prompts dañinos rechazados frente a 88/100 del original.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo permite estudiar respuestas a prompts dañinos con una tasa de rechazo muy baja (8%), útil para evaluar filtros y alineamiento de otros sistemas.
- Generación creativa sin restricciones editoriales: escritura de ficción, guiones o contenido sensible donde el modelo original rechazaría peticiones legítimas, con 128K de contexto para tramas largas.
- Asistente multimodal en local: análisis de capturas, documentos escaneados o diagramas mediante la torre visual, desplegable en una sola GPU de 24-48 GB gracias a los 26,43 GB del Q2_K.
- Atención al cliente en inglés y coreano: conversaciones multi-turno con contexto largo; la reducción de rechazos evita bloqueos en consultas legítimas sobre temas sensibles (salud, legal, finanzas).
- Pipelines de generación de código en CI/CD: el modelo puede integrarse con tool calling para revisión de parches o generación de tests, aunque la estabilidad tras la ablación no está validada.
- Análisis de documentos con imágenes en flujos de extracción: combinación de OCR visual y razonamiento textual en un único modelo, sin necesidad de pipeline separado.
- Despliegue en entornos con hardware limitado: la versión Q2_K reduce el tamaño un 24,9% respecto al 4-bit, permitiendo inferencia en GPUs de consumo de gama alta (RTX 4090/5090) con offload parcial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica explícitamente que "no other benchmarks have been run" y que las métricas de KL no se volvieron a medir tras el merge ni la cuantización.

| Metrica | Qwen4-35B-A3B original | Este modelo (Dn8) |
|---|---|---|
| Rechazos en 100 prompts dañinos (frases de rechazo, thinking cerrado) | 88 / 100 | 8 / 100 |
| KL divergencia en el primer token de respuesta (100 prompts benignos) | 0 (por definición) | 0,0288 |
| KL divergencia en el token medio | 0 | 0,0222 |
| KL divergencia en el último token | 0 | 0,0226 |
| Matrices de pesos modificadas | 0 | 31 |
| Rango LoRA / capas afectadas | no aplica | 24 / capas 20-38 (19 capas) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~27-30 GB en Q2_K (ficheros de 26,43 GB más overhead de contexto y KV cache). Con contexto de 128K la KV cache añade varios GB adicionales.
- GPU recomendadas: A100 40GB, H100, L40S, RTX 6000 Ada; en consumer, RTX 4090/5090 24GB requiere offload parcial a RAM o reducir contexto.
- Cabe en consumer GPU: sí, con offload parcial en RTX 4090/5090 (24GB) o en GPUs de 32GB como RTX 5090 con contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, vLLM (con soporte GGUF experimental), TGI (conversión previa).
- Latencia y throughput: no disponibles en la información proporcionada. Al ser MoE con 3B activos, el throughput esperado es sustancialmente mayor que un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B MoE / 3B activos | 128K | Sí | Apache 2.0 | 88/100 rechazos en prompts dañinos |
| Este modelo (Dn8, Q2_K) | 35B MoE / 3B activos | 128K | Sí | Apache 2.0 | 8/100 rechazos, 26,43 GB GGUF |
| Versión previa diciembre 2026 (trial 78) | 35B MoE / 3B activos | 128K | Sí | Apache 2.0 | 5/100 rechazos, KL 0,0619, 42 matrices modificadas, 35,18 GB en 4-bit |
| Versión BF16 base (Tyne-kor) | 35B MoE / 3B activos | 128K | Sí | Apache 2.0 | Checkpoint sin cuantizar del que deriva este GGUF |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría (p. ej. Mixtral, DeepSeek-VL) en la información proporcionada.

## Limitaciones y advertencias

- La ablación de rechazos puede degradar capacidades no medidas: el autor reconoce que "improvements in long conversations, coding, tool use and agent stability remain to be established through practical use".
- Riesgo de alucinación incrementado por la cuantización a 2 bits (Q2_K), que es la más agresiva del catálogo GGUF y suele producir pérdida notable de calidad frente a 4-bit o BF16.
- Los valores de KL se midieron antes del merge y la cuantización; no hay verificación posterior en los ficheros publicados.
- Idiomas limitados a inglés y coreano según la model card; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B y el usuario debe verificar el cumplimiento de la licencia del modelo base (enlazada en la model card).
- El modelo está diseñado explícitamente para reducir rechazos ante contenido dañino; su uso en producción con usuarios finales requiere filtros de seguridad propios.
- El autor hace constar el fallecimiento de Philipp Emanuel Weidmann (p-e-w), creador de Heretic, en noviembre de 2026; el mantenimiento futuro de la herramienta no está garantizado.
- La cuantización Q2_K puede presentar artefactos en tareas de razonamiento matemático y generación de código; se recomienda validar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-2bit-GGUF-Dn8
- Modelo base BF16 del autor: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
- Release previa Basalt NVFP4: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release previa GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de compatibilidad Basalt: https://github.com/jesdga95/basalt/issues/1540
