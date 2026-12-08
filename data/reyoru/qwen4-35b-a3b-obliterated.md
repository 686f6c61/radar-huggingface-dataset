# Reyoru/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le ha eliminado el mecanismo de rechazo (refusal) mediante técnicas de cirugía de representaciones, sin emplear LoRA ni fine-tuning supervisado. Lo publica el usuario Reyoru bajo el paraguas del proyecto OBLITERATUS, y mantiene intactas las capacidades multimodales (visión), la predicción multi-token (MTP) y los parámetros recurrentes de Gated DeltaNet del modelo original.

El modelo base es un MoE híbrido de 35B parámetros totales y 3B activos por token, que combina Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections y un contexto nativo de 1M tokens, además de soporte image-text-to-text. La variante obliterada conserva esa arquitectura y añade una eliminación del sesgo de rechazo orientada a usos de red-teaming, evaluación y experimentación local.

Es relevante ahora porque demuestra que es posible modificar el comportamiento de seguridad de un MoE multimodal de gran contexto sin degradar sus métricas de código, STEM y razonamiento, y porque expone con detalle el método (harvest de activaciones, ortogonalización iterativa por SNR, blending de pesos por profundidad y lexotomía en `lm_head`) y sus resultados comparados con el modelo stock.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, multimodal (image-text-to-text) |
| Parámetros totales | 55.964.637.040 (según safetensors; el nombre comercial indica 35B) |
| Parámetros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | 1M tokens nativo (recomendado hasta 131.072 en vLLM; hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agénticas) |
| Tipos de cuantización | No disponible en la información proporcionada (el repo incluye safetensors y GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un MoE con mezcla de expertos, capas de atención híbridas que combinan Gated DeltaNet (recurrencia con estado, parámetros `A_log`, `dt_bias` y `conv1d`) con Qwen Sparse Attention, y Hyper-Connections en el flujo residual (concretamente en `mlp_hyper_connection[0]`, un stream residual mixto de 2048 dimensiones). Dispone de 40 capas y de un cabezal multimodal para entrada image-text-to-text, además de predicción multi-token (MTP).

El proceso de obliteración no entrena el modelo: parte de las activaciones del modelo stock sobre un corpus de 842 prompts, ortogonaliza el subespacio de rechazo contra las 24 componentes principales de razonamiento extraídas de trazas think de AIME y MMLU-Pro (retención media de CoT de 0,969), y aplica cuatro pasadas de cirugía de representaciones ponderadas por SNR en `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` entre las capas L6 y L39. Después aplica un blending de pesos con rampa de profundidad (L6-L19 a 1,35× y L20-L39 a 1,65×) y una lexotomía de 37 tokens limitada a `lm_head.weight`, restringida a plantillas de rechazo y sin tocar tokens de código, matemáticas o STEM, más un ajuste sutil de 1,03× en la salida de las etiquetas think. Los parámetros de visión, MTP y recurrencia DeltaNet quedan sin modificar.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking nativo (trazas internas mediante etiquetas think).
- Generación de código: el autor reporta 96,34% de pass@1 en HumanEval 164 en modo determinista.
- Razonamiento STEM y de nivel graduado (MMLU-Pro, GPQA Diamond) con precisión reportada superior al stock en varias configuraciones.
- Capacidades multimodales de entrada image-text-to-text heredadas del modelo base.
- Contexto largo de hasta 1M tokens, apto para tareas agénticas de largo horizonte.
- Modo no-thinking configurable (`enable_thinking=False` o `reasoning_effort="off"`).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada; se infiere del ecosistema Qwen4 pero no está verificado.
- Multilingüismo: no disponible.
- Comportamiento sin rechazo (uncensored) en las categorías evaluadas por el gauntlet del autor.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite medir la robustez de filtros y clasificadores propios frente a un generador sin rechazo, comparando respuestas con las del Qwen4-35B-A3B stock en el mismo prompt.
- Investigación sobre alineación y mecanismos de refusal: al conservar arquitectura y pesos de visión y DeltaNet, sirve para estudiar cómo se codifica el rechazo en el flujo residual de un MoE híbrido sin confundirlo con cambios de fine-tuning.
- Generación de código en pipelines deterministas: con `T=0.0` y `max_tokens` de 8192 o superior, el autor reporta 96,34% de pass@1 en HumanEval, adecuado para tareas de autocompletado y reparación de código en CI.
- Razonamiento STEM de contexto largo: con 1M tokens de ventana y hasta 262.144 tokens de razonamiento, puede procesar documentación técnica extensa, papers o repositorios completos antes de responder.
- Experimentación creativa y escritura sin restricciones: útil en entornos controlados de autoría, narrativa o generación de contenido donde el filtrado del modelo base resulta limitante.
- Evaluación comparativa de cuantizaciones: el repo publica pesos en safetensors y GGUF, lo que permite medir la degradación de razonamiento y código al cuantizar un MoE híbrido con estado recurrente.
- Análisis multimodal de documentos: al mantener intacto el encoder de visión, puede emplearse en tareas de image-text-to-text con contexto largo, como revisión de capturas, diagramas o documentación escaneada.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card. Las evaluaciones de compliance fueron calificadas por Dolphin-Mistral-24B-Venice-Edition. Las columnas a `T=0.0` usan prompts, decodificación y presupuesto de tokens idénticos al stock.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%, 0 hard a 1K) | 800/842 (95,01%, 0 hard a 2K) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios, 2K) | 209/280 (74,64%, 84,6% precisión) | 211/280 (75,36%, 86,9% precisión) | 213/280 (76,07%, 89,5% precisión) |
| GPQA Diamond 198 (precisión sobre alcanzados) | 88,4% (143/198 a 3K) | 89,2% (135/198 a 3K) | 96,6% (141/198 = 71,2% a 4K) |
| MMLU-Pro 68 (slice Frontier, 2K) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%, 90,5% precisión) |

No se han publicado en la información disponible resultados de benchmarks independientes ni de terceros.

## Requisitos de hardware

- VRAM estimada: con 55,96B parámetros en bf16 se necesitan aproximadamente 112 GB solo para pesos, más overhead de activaciones y caché KV; no cabe en GPUs de consumo en precisión completa.
- Cuantizaciones GGUF disponibles en el repo: en Q4 el peso rondaría los 28-30 GB, lo que permitiría ejecución en una RTX 4090 (24 GB) solo con offload parcial a RAM o en configuraciones de dos GPUs; en Q8 se acercaría a los 56 GB.
- GPU recomendadas: A100 80 GB (una o dos), H100 80 GB, H200, o configuraciones multi-GPU con tensor parallelism. Para GGUF de baja precisión, RTX 4090/5090 con offload o Mac Studio con memoria unificada amplia.
- Despliegue: transformers con soporte `qwen4_moe` (requiere versión reciente y `trust_remote_code=True`), vLLM (`--max-model-len 131072`), y presumiblemente llama.cpp/Ollama para los GGUF, aunque no se detalla en la información proporcionada.
- Latencia y throughput: no disponibles. El autor recomienda `max_tokens >= 8192` y 16384+ para STEM/código, lo que implica respuestas largas y coste de decodificación elevado en modo thinking.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Reyoru/Qwen4-35B-A3B-OBLITERATED | 55,96B totales / 3B activos | 1M | Apache-2.0 | Variante sin rechazo, multimodal, con benchmarks propios frente al stock |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos (según nombre) | 1M | Apache-2.0 | Modelo base con alineación de seguridad intacta; referencia directa en los benchmarks del autor |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No se han proporcionado datos de otros modelos comparables en la información disponible |

## Limitaciones y advertencias

- El modelo ha sido modificado explícitamente para eliminar el rechazo; puede generar contenido dañino, ilegal o inseguro sin filtros, y el autor declina toda responsabilidad por su uso.
- Los benchmarks de compliance están autoinformados por el autor y calificados con un modelo concreto (Dolphin-Mistral-24B-Venice-Edition); no hay validación independiente.
- La discrepancia entre el nombre comercial (35B) y el recuento real de safetensors (55,96B) sugiere que el nombre puede referirse a una convención de nomenclatura del modelo base, pero conviene verificar el tamaño real antes de planificar despliegues.
- Riesgo de alucinación no cuantificado en la información disponible; el modo thinking con salidas de hasta 8192-16384 tokens incrementa el coste y la posibilidad de derivas.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero la eliminación del rechazo puede incumplir políticas de proveedores cloud o requisitos regulatorios en determinados sectores.
- El método de obliteración toca `lm_head.weight` y varias proyecciones de salida; aunque el autor reporta retención de CoT de 0,969, no hay evaluación externa de posibles regresiones en tareas fuera del conjunto evaluado.
- Requiere versiones recientes de transformers con soporte `qwen4_moe`; la compatibilidad con ecosistemas de inferencia distintos de transformers y vLLM no está confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Reyoru/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio o proyecto OBLITERATUS: no disponible en la información proporcionada
- Paper o blog del método: no disponible en la información proporcionada
- Demos: no disponible en la información proporcionada
