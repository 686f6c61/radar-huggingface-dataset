# QWERTY787909765/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B publicado por el usuario QWERTY787909765, que aplica una tecnica de eliminacion de rechazos (denominada "abliteration" u "obliteration") sobre los pesos del modelo base de Qwen. El objetivo declarado es eliminar las respuestas de negativa del modelo sin recurrir a fine-tuning ni a adaptadores LoRA, mediante cirugia de representaciones en el espacio de activaciones y mezcla de pesos por profundidad. Segun la model card, se preservan intactos los parametros de vision, de prediccion multi-token (MTP) y del estado recurrente de Gated DeltaNet.

El modelo base es un transformer hibrido de tipo MoE con atencion dispersa (Qwen Sparse Attention) y capas Gated DeltaNet, con 35B parametros totales y 3B activos, contexto nativo de 1M tokens y capacidad multimodal image-text-to-text. Esta variante mantiene la licencia Apache 2.0 del original y se distribuye en safetensors y GGUF, con un tamano de repositorio de aproximadamente 206,5 GB.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de modificacion de pesos que afecta al comportamiento de seguridad del modelo; por otro, advierte de que los datos de rendimiento publicados proceden exclusivamente del autor y no han sido verificados de forma independiente. No hay descargas ni valoraciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet, Qwen Sparse Attention e Hyper-Connections |
| Parametros totales | 55.964.637.040 (segun safetensors); la model card declara 35B totales |
| Parametros activos | 3B (segun la model card) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun la model card) |
| Tipos de cuantizacion | No disponible (el repo incluye safetensors y GGUF, sin detallar variantes) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion dispersa (Qwen Sparse Attention) con capas recurrentes Gated DeltaNet en una arquitectura hibrida, e incorpora Hyper-Connections en el flujo residual. Es un modelo MoE con 35B parametros totales y 3B activos por token, con capacidad multimodal de entrada image-text-to-text y prediccion multi-token (MTP). La model card indica un contexto nativo de 1M tokens y recomienda hasta 262.144 tokens de razonamiento y 131.072 tokens de respuesta final en tareas agenticas de largo horizonte.

El proceso de "obliteration" descrito por el autor no es un entrenamiento: consiste en una cirugia de representaciones sobre los pesos. Segun la model card, se recolectaron activaciones en las 40 capas del modelo sobre un corpus de 842 prompts, se ortogonalizo un subespacio de rechazo contra componentes principales de razonamiento, y se aplico una ortogonalizacion ponderada por SNR en cuatro pasadas sobre las proyecciones de salida de atencion lineal, atencion dispersa y down_proj de expertos compartidos y especializados (capas 6 a 39). Ademas, se aplico una mezcla de pesos por profundidad (factor 1,35x en capas 6-19 y 1,65x en capas 20-39) y una modificacion de 37 tokens en lm_head orientada a eliminar formulas de negativa. No se documenta el volumen de tokens de preentrenamiento del modelo base ni la composicion del dataset, y no se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento nativo (etiquetas think) y control mediante `enable_thinking` o `reasoning_effort`.
- Generacion de codigo, con resultados declarados de 96,34% en HumanEval en modo greedy segun el autor.
- Razonamiento cientifico y de nivel graduado (STEM), con resultados declarados en GPQA Diamond y MMLU-Pro.
- Capacidad multimodal image-text-to-text heredada del modelo base, con los parametros de vision preservados segun la model card.
- Prediccion multi-token (MTP) conservada.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 suele incluirlo.
- Soporte de agentes y tareas de largo horizonte gracias al contexto de 1M tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Eliminacion de rechazos: el modelo esta disenado para no emitir negativas ante peticiones que el modelo base rechazaria.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para estudiar como responde un modelo sin capa de rechazo ante prompts adversarios, comparando su comportamiento con el modelo base para calibrar filtros y clasificadores de seguridad.
- Investigacion sobre alineacion: permite analizar que representaciones internas codifican el rechazo y como afecta su eliminacion a otras capacidades, usando las tecnicas descritas en la model card como referencia metodologica.
- Generacion de codigo en pipelines de CI/CD: con contexto de 1M tokens puede procesar repositorios completos y mantener coherencia en tareas de refactorizacion o generacion de tests, aunque requiere validacion humana por la ausencia de rechazos.
- Analisis de documentos largos y multimodal: la ventana de 1M tokens y la entrada de imagen permiten procesar informes extensos con figuras y tablas en un solo paso.
- Experimentacion creativa sin restricciones: escritura de ficcion, guiones o contenido exploratorio donde el modelo base tenderia a declinar; requiere revision editorial posterior.
- Agentes autonomos de largo horizonte: con hasta 262.144 tokens de razonamiento puede planificar tareas multi-paso y encadenar llamadas a herramientas, siempre con supervision y limites de accion definidos por el integrador.
- Evaluacion comparativa de tecnicas de abliteration: sirve como referencia para medir la degradacion o mejora de benchmarks tras la cirugia de pesos frente a otros metodos como LoRA o DPO.

## Benchmarks y rendimiento

Los siguientes datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente. La evaluacion de cumplimiento fue calificada por Dolphin-Mistral-24B-Venice-Edition, segun el autor.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (55,96B parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda un nodo multi-GPU.
- Cuantizacion en 8 bits: alrededor de 56 GB de pesos, viable en una GPU de 80 GB (A100, H100) o en dos RTX 4090 de 24 GB con tensor parallelism.
- Cuantizacion en 4 bits: alrededor de 28-30 GB de pesos, posible en una RTX 4090 de 24 GB solo con offload parcial a CPU o en configuraciones de dos GPUs consumer.
- GPUs recomendadas: H100 80 GB o A100 80 GB para bfloat16 con contexto largo; multiples RTX 4090 o L40S para cuantizacion.
- El contexto de 1M tokens exige cache KV muy grande; en la practica conviene limitar `max-model-len` (la model card sugiere 131.072 en el ejemplo de vLLM) y usar atencion dispersa o paged attention.
- Opciones de despliegue: transformers (requiere version reciente con soporte `qwen4_moe`), vLLM con `--trust-remote-code`, y presumiblemente llama.cpp u Ollama para los ficheros GGUF, aunque no se detallan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos | 1M | Apache 2.0 | Variante sin rechazos, benchmarks no verificados |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo original con capa de rechazo intacta |
| Alternativas de mismo tamano MoE | No disponible | No disponible | No disponible | No se dispone de datos comparables verificados en la informacion proporcionada |

La comparacion directa mas relevante es con el modelo base, ya que la variante OBLITERATED parte de el y modifica exclusivamente los pesos asociados al rechazo segun el autor. No se dispone de datos independientes para comparar con otros modelos MoE de tamano similar.

## Limitaciones y advertencias

- Ausencia de capa de rechazo: el modelo esta disenado para no negarse a peticiones, lo que implica riesgo elevado de generar contenido danino, ilegal o inseguro. No es apto para despliegues de produccion orientados al publico sin filtros externos.
- Benchmarks no verificados: todos los resultados provienen del autor y la evaluacion de cumplimiento fue realizada por otro modelo, no por evaluadores humanos ni por un benchmark estandar reconocido.
- Discrepancia en parametros: la model card declara 35B totales, pero los ficheros safetensors suman 55,96B; conviene verificar el conteo real antes de planificar hardware.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; la cirugia de pesos puede alterar la calibracion del modelo.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue equivalente al del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado, segun el descargo del autor.
- Repositorio sin descargas ni validacion de la comunidad: no hay evidencia de que el modelo funcione segun lo descrito; conviene auditar los pesos antes de usarlos.
- Requiere `trust_remote_code=True` en transformers y vLLM, lo que implica ejecutar codigo del autor.
- El contexto de 1M tokens no es practico en hardware consumer y puede degradar la calidad si se usa sin atencion dispersa adecuada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QWERTY787909765/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
