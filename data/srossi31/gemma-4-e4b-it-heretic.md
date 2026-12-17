# srossi31/gemma-4-E4B-it-heretic

## Resumen

`gemma-4-E4B-it-heretic` es una versión "decensored" (abliterated) del modelo multimodal `google/gemma-4-E4B-it` de Google DeepMind, publicada por el usuario `srossi31`. La modificación se ha realizado con la herramienta Heretic v2.1.0, que aplica una técnica de ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 10 a 35 del modelo base para eliminar los comportamientos de rechazo (refusals) sin reentrenar los pesos originales.

El modelo base, Gemma 4 E4B, es un modelo "any-to-any" de la familia Gemma 4 que procesa texto, imagen y audio, con una ventana de contexto de 128K tokens y 4,5B parámetros efectivos (8B contando embeddings). La relevancia de esta variante radica en que ofrece un modelo sin filtros de seguridad para investigación sobre alineación, evaluación de robustez y estudios de comportamiento, aunque con un coste medible en divergencia KL respecto al original (13,4998).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante y atención global intercalada; Per-Layer Embeddings (PLE) en modelos E; encoder de visión (~150M) y encoder de audio (~300M) |
| Parametros totales | 8B con embeddings (4,5B efectivos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precisión completa; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Más de 140 idiomas según la documentación de la familia Gemma 4; la model card de esta variante no detalla idiomas específicos |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 E4B: 42 capas, ventana deslizante de 512 tokens combinada con capas de atención global (la última capa siempre es global), claves y valores unificados en las capas globales y Proportional RoPE (p-RoPE) para optimizar memoria en contextos largos. El vocabulario es de 262K tokens. Los modelos "E" incorporan Per-Layer Embeddings (PLE), que asignan a cada capa decodificadora su propia tabla de embeddings por token, lo que reduce el coste efectivo de parámetros en despliegues on-device.

Sobre el modelo base instruction-tuned se aplicó Heretic v2.1.0 con parámetros ARA concretos: `start_layer_index=10`, `end_layer_index=35`, `preserve_good_behavior_weight=0.4755`, `steer_bad_behavior_weight=0.0002`, `overcorrect_relative_weight=1.2356` y `neighbor_count=13`. El proceso es reproducible según el directorio `reproduce/` del repositorio. No se dispone de información sobre el dataset de entrenamiento original de Gemma 4 E4B ni sobre si hubo RLHF o DPO en la variante Heretic (que no reentrena, sino que edita la representación interna).

## Capacidades

- Generación de texto, razonamiento con modos de pensamiento configurables (thinking modes) y codificación.
- Procesamiento multimodal: texto, imagen con soporte de relación de aspecto y resolución variable, vídeo y audio (audio nativo en E2B, E4B y 12B).
- Soporte nativo de function calling y de rol `system` para conversaciones estructuradas.
- Capacidades agénticas y razonamiento multi-paso.
- Multilingüismo en más de 140 idiomas según la documentación de la familia.
- Comportamiento "decensored": la ablación elimina los rechazos del modelo base (0/100 refusals frente a 100/100 del original en la evaluación del autor).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar qué representaciones internas codifican los rechazos y cómo la ablación ARA las modifica, comparando con el modelo base mediante la divergencia KL reportada (13,4998).
- Evaluación de robustez de filtros: útil para equipos que quieren medir la eficacia de sus propias capas de moderación externas, ya que el modelo no rechaza solicitudes por sí mismo.
- Red teaming y pruebas de jailbreak: sirve como referencia de un modelo sin censura para calibrar detectores de contenido dañino en pipelines de moderación.
- Generación de código y agentes autónomos: hereda el soporte de function calling y capacidades agénticas de Gemma 4 E4B, con 128K de contexto para repositorios o conversaciones largas.
- Procesamiento multimodal en local: al ser un modelo E4B con encoder de visión y audio, puede desplegarse en portátiles y dispositivos edge para transcripción, descripción de imágenes y análisis de vídeo sin conexión.
- Asistencia conversacional multi-turno con contexto largo: la ventana de 128K y el soporte nativo del rol `system` permiten mantener hilos extensos con instrucciones persistentes.
- Estudio de degradación por ablación: comparar la calidad de generación entre el original y esta variante en tareas de razonamiento, matemáticas y código para cuantificar el coste de eliminar los rechazos.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los de la evaluación de la ablación:

| Metrica | Este modelo | Modelo original (google/gemma-4-E4B-it) |
|---|---|---|
| Refusals | 0/100 | 100/100 |
| KL divergence | 13,4998 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 15,9 GB en safetensors; el modelo base tiene 8B parámetros totales con embeddings y 4,5B efectivos. La VRAM de inferencia en precisión completa ronda los 16-18 GB, y en cuantización de 4 bits podría situarse en torno a 4-6 GB (estimación basada en el tamaño de parámetros, no en datos publicados).
- GPU recomendadas: A100/H100 para despliegue en producción con contexto largo; RTX 4090 (24 GB) para inferencia en precisión completa o BF16; GPUs consumer de 8-12 GB con cuantización.
- Cabe en GPU consumer con cuantización; en precisión completa requiere al menos 16 GB de VRAM.
- Opciones de despliegue: transformers (librería declarada), y presumiblemente vLLM, llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se documentan en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-E4B-it-heretic (este) | 4,5B efectivos / 8B con embeddings | 128K | Texto, imagen, audio | Apache 2.0 | Variante abliterated, 0/100 refusals, KL 13,4998 |
| google/gemma-4-E4B-it | 4,5B efectivos / 8B con embeddings | 128K | Texto, imagen, audio | Apache 2.0 | Modelo base original, 100/100 refusals |
| google/gemma-4-E2B-it | 2,3B efectivos / 5,1B con embeddings | 128K | Texto, imagen, audio | Apache 2.0 | Versión más pequeña de la misma familia |
| google/gemma-4-12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Arquitectura sin encoder, contexto mayor |

No se dispone de comparativas con otras variantes abliterated de terceros en la información proporcionada.

## Limitaciones y advertencias

- La ablación introduce una divergencia KL de 13,4998 respecto al modelo original, lo que implica degradación medible en la distribución de salidas; no se documenta el impacto en tareas concretas de razonamiento o código.
- El modelo está diseñado explícitamente para no rechazar solicitudes, por lo que puede generar contenido dañino, ilegal o sesgado; requiere capas de moderación externas en cualquier despliegue en producción.
- La licencia Apache 2.0 declarada en el repo convive con un `license_link` a la licencia de Gemma 4 de Google; conviene verificar los términos de uso comercial de la familia Gemma antes de desplegar.
- Los sesgos del modelo base (Gemma 4 E4B) no se eliminan con la ablación y pueden incluso amplificarse al suprimir los mecanismos de rechazo.
- No se documentan idiomas específicos para esta variante ni evaluación multilingüe tras la ablación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación independiente.
- No se publican cuantizaciones ni benchmarks estándar, lo que dificulta estimar el rendimiento real en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srossi31/gemma-4-E4B-it-heretic
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Proyecto Heretic: https://heretic-project.org
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma 4: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
