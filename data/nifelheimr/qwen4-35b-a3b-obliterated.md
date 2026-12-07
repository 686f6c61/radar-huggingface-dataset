# Nifelheimr/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le ha eliminado la capacidad de rechazo (refusal) mediante técnicas de edición de pesos sin fine-tuning ni LoRA. Lo publica el usuario Nifelheimr bajo la herramienta OBLITERATUS, aplicando cirugía iterativa de representaciones, mezcla de pesos ramificada por profundidad y una lexotomía quirúrgica sobre la capa de salida. El modelo base es un MoE multimodal de 35B parámetros totales con 3B activos, arquitectura híbrida Gated DeltaNet más Qwen Sparse Attention, Hyper-Connections y contexto nativo de 1M tokens.

El interés de esta ficha es doble: por un lado documenta las capacidades del Qwen4-35B-A3B original (razonamiento, código, STEM, visión y contexto largo), y por otro recoge las modificaciones que introduce la variante OBLITERATED, que según su autor mantiene o mejora el rendimiento en HumanEval, MMLU-Pro y GPQA Diamond mientras reduce drásticamente las respuestas de rechazo. Los pesos safetensors declaran 55.964.637.040 parámetros reales, un dato que no coincide con la nomenclatura "35B" del nombre y que conviene tener en cuenta al planificar el despliegue.

La relevancia actual del modelo reside en que ejemplifica una tendencia creciente: variantes "abliterated" o "uncensored" de modelos abiertos que preservan las capacidades del original mientras eliminan las capas de alineación de seguridad. Esto lo hace útil para investigación de red-teaming, evaluación de sesgos y experimentación local, pero también plantea caveats importantes para uso en producción que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections y Multi-Token Prediction (MTP) |
| Parametros totales | 55.964.637.040 (según safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens nativo (según model card del autor) |
| Tipos de cuantizacion | GGUF disponible en el repo; cuantizaciones específicas no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención lineal recurrente Gated DeltaNet con capas de Qwen Sparse Attention, un esquema que busca reducir el coste computacional del contexto largo manteniendo la calidad de recuperación de información. Incorpora además Hyper-Connections (conexiones residuales mixtas de 2048 dimensiones en la salida de cada bloque MLP) y Multi-Token Prediction, y es multimodal con entrada image-text-to-text. El contexto nativo declarado es de 1M tokens.

La variante OBLITERATED no reentrena el modelo: aplica tres técnicas sobre los pesos originales. Primero, una recolección de activaciones en las 40 capas a través de un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las componentes principales de razonamiento (etiquetas think) con una retención media de CoT de 0,969. Segundo, cuatro pasadas de cirugía iterativa de representaciones con ponderación SNR en `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` entre las capas 6 y 39. Tercero, mezcla de pesos ramificada por profundidad (1,35× en capas 6-19, 1,65× en capas 20-39) y una lexotomía de 37 tokens sobre boilerplate de rechazo en `lm_head.weight`. Los parámetros de visión, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) se dejan intactos según el autor.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento explícito en modo thinking mediante etiquetas think, con trazas de hasta 262.144 tokens recomendadas para tareas agénticas de largo horizonte.
- Generación de código: HumanEval pass@1 de 96,34% en modo determinista según el autor.
- Razonamiento STEM y de nivel graduado: resultados declarados en MMLU-Pro y GPQA Diamond.
- Capacidades multimodales de entrada image-text-to-text (pipeline declarado en Hugging Face).
- Soporte de tool calling y function calling heredado del modelo base Qwen4.
- Capacidades agénticas y razonamiento multi-paso, con presupuesto de respuesta final de hasta 131.072 tokens.
- Modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Multilingüe: no se detallan los idiomas soportados en la información disponible.
- Eliminación de rechazos: el autor reporta 0 rechazos duros en el corpus de 842 prompts con la configuración recomendada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve para probar la robustez de filtros y clasificadores de contenido generado, ya que produce respuestas que el modelo base rechazaría, permitiendo medir la eficacia de las capas de moderación downstream.
- Investigación sobre alineación y edición de pesos: comparar las respuestas del modelo original y de la variante OBLITERATED sobre el mismo prompt permite estudiar qué representaciones internas codifican el rechazo y cómo afecta la cirugía de representaciones a otras capacidades.
- Generación de código en pipelines internos: con 96,34% de pass@1 en HumanEval y soporte de tool calling, puede integrarse en flujos de CI/CD para generación de tests, refactorización o autocompletado, siempre con revisión humana.
- Análisis de documentos largos: el contexto de 1M tokens permite procesar informes, expedientes o bases de código completas en una sola pasada, útil para resumen, extracción de entidades y preguntas sobre corpus extensos.
- Asistencia a investigación STEM: con resultados declarados de 76,07% en MMLU-Pro y 96,6% de precisión en GPQA Diamond, es adecuado para exploración de problemas de física, química y matemáticas de nivel graduado en entornos controlados.
- Experimentación multimodal local: al conservar los parámetros de visión intactos, puede usarse para tareas image-text-to-text en investigación, como descripción de figuras científicas o extracción de información de capturas.
- Exploración creativa sin restricciones de contenido: escritura de ficción, guiones o narrativa que requiera temáticas que el modelo base filtraría, en contextos de investigación creativa y con las advertencias legales correspondientes.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor; no se han verificado de forma independiente.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precisión) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

El autor indica que las evaluaciones de compliance fueron calificadas por Dolphin-Mistral-24B-Venice-Edition sin heurísticas de regex, y que las columnas greedy usan prompts, decodificación y presupuestos de tokens idénticos al modelo stock.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 112 GB solo para pesos (55,96B parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda un nodo con 8×H100 80GB o 4×A100 80GB para contexto largo.
- VRAM estimada en cuantización de 8 bits: en torno a 56 GB, viable en 2×A100 80GB o 1×H100 80GB con contexto moderado.
- VRAM estimada en cuantización de 4 bits (GGUF): alrededor de 28-32 GB, cabe en una RTX 5090 de 32 GB o en 2×RTX 4090 de 24 GB.
- GPU recomendadas: H100 80GB, A100 80GB, H200 para despliegue en producción; RTX 4090/5090 solo con cuantización agresiva y contexto reducido.
- Despliegue: transformers con soporte `qwen4_moe` (requiere versión reciente), vLLM con `--trust-remote-code`, llama.cpp u Ollama para los GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un MoE con 3B activos, el throughput debería ser sustancialmente mayor que un denso de 55B, pero no hay cifras publicadas.
- Presupuesto de tokens: el autor recomienda `max_tokens >= 8192` y 16384+ para STEM/código, lo que incrementa el uso de KV cache en contextos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 55,96B totales / 3B activos | 1M | Apache 2.0 | Variante sin rechazos, multimodal, benchmarks declarados por el autor |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos (según nombre) | 1M | Apache 2.0 | Modelo base con alineación de seguridad intacta |
| Qwen3-30B-A3B | 30B totales / 3B activos | 128K-256K según variante | Apache 2.0 | Generación anterior, sin visión nativa en todas las variantes |
| Llama 3.3 70B | 70B densos | 128K | Llama 3.3 Community License | Denso, mayor coste de inferencia, sin contexto de 1M |
| DeepSeek-V3 | 671B totales / 37B activos | 128K | MIT (código) / licencia propia (pesos) | Mucho mayor, no comparable en hardware consumer |

La comparativa directa con modelos "abliterated" equivalentes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de rechazos es intencionada: el modelo puede generar contenido dañino, ilegal o éticamente problemático sin filtros. El autor lo restringe explícitamente a investigación, red-teaming y experimentación local.
- Los benchmarks son autodeclarados y no han sido verificados de forma independiente; el corpus de compliance (842 prompts) es propietario y no reproducible externamente.
- La discrepancia entre el nombre "35B" y los 55,96B parámetros reales de safetensors puede provocar errores de planificación de hardware.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; como todo modelo de lenguaje, puede inventar datos, citas y referencias.
- Idiomas soportados no documentados; el rendimiento fuera de inglés y chino es incierto.
- La licencia Apache 2.0 permite uso comercial, pero el autor declina responsabilidad por el uso y el contenido generado; en producción conviene añadir capas de moderación propias.
- El contexto de 1M tokens no implica recuperación perfecta en toda la ventana; el rendimiento decae en posiciones intermedias en la mayoría de arquitecturas.
- Requiere versiones recientes de transformers con soporte `qwen4_moe` y `trust_remote_code=True`, lo que introduce riesgo de ejecución de código del repositorio.
- La cirugía de pesos puede degradar sutilmente capacidades no evaluadas (multilingüismo, visión, seguimiento de instrucciones complejas) aunque el autor afirme lo contrario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nifelheimr/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Qwen en GitHub: https://github.com/QwenLM/Qwen
- Documentación de transformers: https://huggingface.co/docs/transformers
- vLLM: https://github.com/vllm-project/vllm
- llama.cpp: https://github.com/ggerganov/llama.cpp
