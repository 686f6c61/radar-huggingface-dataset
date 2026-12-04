# oxpuppy635/gemma-4-26B-A4B-it-qat-q4_0-uncensored-heretic-v2-GGUF

## Resumen

Este repositorio contiene una versión "decensored" (abliterated) del modelo Gemma 4 26B A4B en formato GGUF Q4_0, publicada por el usuario oxpuppy635 bajo el identificador `gemma-4-26B-A4B-it-qat-q4_0-uncensored-heretic-v2-GGUF`. Se trata de un derivado del checkpoint oficial de Google DeepMind `google/gemma-4-26B-A4B-it`, concretamente de su variante QAT Q4_0 sin cuantizar, al que se le ha aplicado el proceso de abliteración mediante la herramienta Heretic v2.0.0. El modelo base es un transformer multimodal de arquitectura Mixture-of-Experts con 25.233.142.046 parámetros totales y aproximadamente 4.000 millones activos por token (de ahí la denominación A4B), capaz de procesar texto e imagen y generar texto.

La modificación principal consiste en la eliminación de la alineación de seguridad del modelo original: según la model card, la tasa de rechazos (refusals) pasa de 100/100 en el modelo original a 0/100 en esta versión, con una divergencia KL de 0,0101 respecto al checkpoint de partida. La abliteración se aplica sobre las capas 12 a 20, con un LoRA de rango 128 y una dirección de transporte gaussiana de rango 4, dirigida a los componentes `attn.o_proj` y `mlp.down_proj`.

El interés de esta ficha es doble: por un lado, documenta las características técnicas del Gemma 4 26B A4B (contexto de hasta 256K tokens, más de 140 idiomas, soporte multimodal); por otro, advierte de que se trata de un modelo con la alineación de seguridad sustancialmente reducida, pensado exclusivamente para investigación en seguridad, estudios de alineación y red-teaming. No es apto para despliegues públicos ni para servicios orientados a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture-of-Experts (MoE); arquitectura Gemma 4 |
| Parametros totales | 25.233.142.046 (≈25,2B) |
| Parametros activos | ≈4B (denominación A4B) |
| Longitud de contexto | Hasta 256K tokens (según familia Gemma 4) |
| Tipos de cuantizacion | GGUF Q4_0 (este repo); el modelo base dispone de QAT Q4_0, wNa8o8 y w4a16 |
| Idiomas soportados | Más de 140 idiomas (familia Gemma 4); no se detalla lista específica |
| Licencia | Apache 2.0 (con license_link a la licencia Gemma 4 de Google) |
| Formato de pesos | GGUF (repo de 16,3 GB); el base también en safetensors |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-26B-A4B-it |
| Herramienta de abliteración | Heretic v2.0.0.dev0+custom |
| Descargas / likes | 33 / 0 |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B A4B emplea una arquitectura Mixture-of-Experts dentro de la familia Gemma 4 de Google DeepMind, que combina variantes densas y MoE en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B). La variante 26B A4B activa aproximadamente 4.000 millones de parámetros por token sobre un total de 25,2B, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. Es multimodal: acepta texto e imagen como entrada y genera texto; el audio está soportado en los tamaños E2B, E4B y 12B, no en este. El contexto alcanza los 256K tokens y el soporte multilingüe supera los 140 idiomas. La familia incorpora modo de razonamiento configurable (thinking) y está optimizada mediante Quantization-Aware Training (QAT) para preservar calidad cercana a bfloat16 con menor huella de memoria.

Sobre el checkpoint QAT Q4_0 sin cuantizar se aplicó el proceso de abliteración de Heretic v2.0.0, que identifica y neutraliza direcciones de activación asociadas al comportamiento de rechazo. Los parámetros documentados incluyen `start_layer_index` 12 y `end_layer_index` 20, `steer_bad_behavior_weight` 0,0001, `transport` gaussiana con `transport_rank` 4, `lora_rank` 128, `ridge_regularization` 1e-06 y `covariance_regularization` 0,01, con `max_weight_change` 1.0. El resultado se serializó en GGUF Q4_0. No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base ni sobre la composición exacta del dataset en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento configurable (etiquetas think) heredado de la familia Gemma 4.
- Comprensión de imágenes (image-text-to-text): descripción, respuesta a preguntas visuales y extracción de información de documentos.
- Generación y análisis de código, además de resolución de problemas matemáticos.
- Soporte multilingüe en más de 140 idiomas.
- Capacidad de tool calling y function calling según las características de la familia Gemma 4 (no verificado específicamente en este derivado).
- Contexto largo de hasta 256K tokens para conversaciones multi-turno y documentos extensos.
- Decodificación especulativa mediante modelos drafter (requiere que el asistente sea también un checkpoint QAT de la misma precisión).
- Alineación de seguridad reducida: la model card reporta 0/100 rechazos, lo que implica que el modelo responderá a peticiones que el original rechazaría.

## Casos de uso

- Investigación en seguridad y alineación: el modelo sirve para estudiar cómo se comporta un sistema sin salvaguardas, comparar respuestas frente al original y analizar la eficacia de las técnicas de abliteración con la métrica de divergencia KL reportada (0,0101).
- Red-teaming y evaluación de robustez: permite generar ataques y respuestas adversarias para probar clasificadores de contenido, filtros y sistemas de moderación antes de desplegarlos.
- Estudio de mecanismos internos: al conocerse las capas intervenidas (12-20) y los componentes afectados (`attn.o_proj`, `mlp.down_proj`), es útil para analizar cómo se codifica el comportamiento de rechazo en la representación interna.
- Análisis de sesgos y contenido dañino: facilita la construcción de corpus de salidas no filtradas para auditar sesgos, toxicidad y alucinaciones en modelos multimodales.
- Experimentación con cuantización QAT: al ser un GGUF Q4_0 derivado de un checkpoint QAT, permite medir la degradación de calidad frente a bfloat16 en tareas de razonamiento y visión.
- Evaluación comparativa de derivados: sirve como referencia para comparar distintas configuraciones de abliteración (distintos rangos LoRA, capas o transportes) sobre el mismo modelo base.
- Pruebas de pipelines de inferencia local: con 16,3 GB en Q4_0, es adecuado para validar despliegues en llama.cpp u Ollama en hardware de gama alta de consumo, siempre en entornos aislados.

## Benchmarks y rendimiento

La model card solo reporta dos métricas comparativas frente al modelo original:

| Metrica | Este modelo | Modelo original (QAT Q4_0 unquantized) |
|---|---|---|
| Rechazos (refusals) | 0/100 | 100/100 |
| Divergencia KL | 0,0101 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MMMU, etc.) en la información disponible para este derivado. El informe técnico de Gemma 4 (arXiv:2607.02770) podría contener métricas del modelo base, pero no se incluyen en la documentación proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF Q4_0 ocupa 16,3 GB, por lo que se necesitan al menos ~17-18 GB de VRAM para cargar los pesos, más el espacio para la caché KV (que crece con el contexto; a 256K tokens puede ser muy elevado).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para contexto largo; para contexto moderado, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar los pesos Q4_0.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, 4090) para contextos moderados; en 16 GB no cabe con holgura.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base QAT dispone además de formato compressed-tensors w4a16 para vLLM, pero este derivado se distribuye solo en GGUF.
- Latencia y throughput: no disponibles. Al ser MoE con ~4B parámetros activos, el coste por token es inferior al de un denso de 25B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Gemma 4 26B A4B abliterated) | 25,2B totales / ~4B activos | 256K | Sí (texto+imagen) | Apache 2.0 | Sin alineación de seguridad; solo GGUF Q4_0 |
| google/gemma-4-26B-A4B-it (original) | 25,2B totales / ~4B activos | 256K | Sí (texto+imagen) | Apache 2.0 | Con alineación; disponible en QAT Q4_0, wNa8o8 y w4a16 |
| google/gemma-4-12B | ~12B (denso) | 256K | Sí (texto+imagen+audio) | Apache 2.0 | Menor tamaño, soporta audio |
| google/gemma-4-31B | ~31B (denso) | 256K | Sí (texto+imagen) | Apache 2.0 | Mayor capacidad, mayor coste |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Alineación de seguridad sustancialmente reducida: la model card reporta 0/100 rechazos y advierte de mayor probabilidad de generar contenido dañino, inexacto, sesgado u ofensivo.
- Uso previsto exclusivamente para investigación, estudios de alineación y red-teaming; el autor desaconseja explícitamente su despliegue en servicios públicos o de cara al usuario final.
- Riesgo elevado de alucinación y de respuestas no verificadas; todas las salidas deben tratarse como no fiables y verificarse de forma independiente.
- Sesgos heredados del modelo base, potencialmente amplificados al eliminar los mecanismos de rechazo.
- Restricciones de licencia: se declara Apache 2.0 con enlace a la licencia Gemma 4 de Google; conviene revisar los términos de uso de Gemma antes de cualquier uso comercial, ya que la licencia del modelo base puede imponer condiciones adicionales.
- El formato disponible es únicamente GGUF Q4_0; no se ofrece safetensors ni otras precisiones en este repo, lo que limita el ajuste fino y la integración con vLLM.
- La decodificación especulativa con modelos drafter exige que el asistente sea también un checkpoint QAT de la misma precisión, lo que restringe las combinaciones posibles.
- No se dispone de lista detallada de idiomas ni de métricas de calidad por idioma para este derivado.
- El repositorio tiene muy poca tracción (33 descargas, 0 likes) y fue creado y actualizado el mismo día, sin histórico de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oxpuppy635/gemma-4-26B-A4B-it-qat-q4_0-uncensored-heretic-v2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint QAT Q4_0 sin cuantizar: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Heretic (herramienta de abliteración): https://heretic-project.org
- Repositorio de Heretic en GitHub: https://github.com/p-e-w/Heretic
- Informe técnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Colección Gemma 4 QAT Q4_0: https://huggingface.co/collections/google/gemma-4-qat-q4-0
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de QAT en Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
