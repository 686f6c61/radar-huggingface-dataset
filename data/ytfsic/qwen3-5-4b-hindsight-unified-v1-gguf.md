# ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF

## Resumen

Qwen3.5-4B-Hindsight-Unified-v1-GGUF es la distribucion cuantizada en formato GGUF del modelo ytfsic/Qwen3.5-4B-Hindsight-Unified-v1, un fine-tune de Qwen/Qwen3.5-4B orientado a tareas de memoria estructurada del sistema Hindsight (v1.2.3+). El modelo base es un transformer hibrido Gated DeltaNet + Full Attention de 32 capas (24 DeltaNet y 8 de atencion completa) con 4.205.751.296 parametros totales, publicado bajo licencia Apache-2.0 y entrenado para operar en ingles y portugues.

La relevancia de esta publicacion reside en su enfoque de cuantizacion: el autor preserva las 24 puertas recurrentes ssm_beta_alpha (in_proj_a / in_proj_b) en F16 dentro del GGUF, evitando la degradacion tipica de los modelos hibridos DeltaNet al cuantizarse. Incluye ademas correcciones de metadatos y plantilla de chat para compatibilidad con llama.cpp b12774, con paridad verificada de 42/42 tokens de prompt entre transformers y llama.cpp.

Se ofrecen cuatro cuantizaciones calibradas con importance matrix (Q8_0-H, UD-Q5_K_XL, UD-Q4_K_XL y Q5_K_M) y un fichero imatrix independiente. El modelo no es de proposito general: esta especializado en 11 cargas de trabajo de extraccion de hechos y sintesis (Retain y 10 subtareas de Synthesis/Reflection), por lo que su uso previsto es como componente de un pipeline de memoria, no como asistente conversacional generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated DeltaNet + Full Attention (32 capas: 24 Gated DeltaNet + 8 Full Attention) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 64K (referencias de memoria a 16K, 32K, 48K y 64K segun cuantizacion) |
| Tipos de cuantizacion | Q8_0-H, UD-Q5_K_XL, UD-Q4_K_XL, Q5_K_M (GGUF); BF16 en transformers; MLX 8-bit y MLX 6-bit mixed |
| Idiomas soportados | en, pt |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp b12774, `-DLLAMA_LLGUIDANCE=ON`); BF16 safetensors en el repo base; MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer hibrido que combina 24 capas Gated DeltaNet (atencion lineal recurrente con puertas) y 8 capas de atencion completa. El fine-tune se realizo en dos etapas sobre corpus bilingues publicos y sinteticos auditados, con cero datos privados de usuario. La etapa 1 consistio en un LoRA multi-tarea en BF16 (ASFT r=32 mas Consensus-CE r=64) con batching estratificado por tarea y agrupado por longitud (38% Retain, 56% Synthesis, 6% Replay KL ancla EN+PT), seguido de un merge cross-rank exacto en FP32.

La etapa 2 aplico un pulido DPO-norm mas NLL ponderado por tokens en los tramos de divergencia, con una divergencia KL respecto al modelo base de 0,00806 nats/token, mezclado en espacio ΔW en FP32 a 0,65x. El objetivo declarado es corregir fallos concretos: blanqueo en consolidaciones mixtas obsoletas+frescas, fugas de esquema en reflect_shorten multi-seccion, sobrescrituras en delta_ops y bucles de etiquetas sin limite. La exportacion GGUF preserva las 24 puertas ssm_beta_alpha en F16 y elimina las capas MTP huerfanas (mtp_num_hidden_layers = 0), con pad_token configurado a `<|vision_pad|>` (id 248055).

## Capacidades

- Extraccion de hechos atomicos anclados (Retain) con filtrado por mision/alcance, anclaje temporal, etiquetado de entidades y abstencion calibrada ante fragmentos vacios (`{"facts": []}`).
- Consolidacion de memoria y deduplicacion (consolidation, consolidation_dedup).
- Operaciones de modelo mental: mental_model_delta_ops y mental_model_retraction_ops para actualizar y retirar conocimiento.
- Reflexion: reflect:done, reflect_shorten y reflect_query.
- Tool calling estructurado en reflexion: reflect_tool_call:next_call, reflect_tool_call:recall y reflect_tool_call:search_observations.
- Salida estructurada JSON con enmascaramiento de esquema (coste aproximado de 50 microsegundos con LLGuidance).
- Bilinguismo ingles-portugues en todas las tareas entrenadas.
- No dispone de modo thinking, vision ni audio: el tag hybrid-deltanet describe la arquitectura, no capacidades multimodales.

## Casos de uso

- Pipeline de memoria a largo plazo para agentes: el modelo actua como extractor de hechos (Retain) sobre fragmentos de conversacion, devolviendo JSON atomico con anclaje temporal y etiquetas de entidad; encaja en arquitecturas tipo Hindsight donde la memoria se almacena y consolida por separado.
- Consolidacion nocturna de memoria: la subtarea consolidation_dedup fusiona entradas redundantes y elimina duplicados antes de persistir en la base vectorial, reduciendo el ruido acumulado.
- Actualizacion de conocimiento en produccion: mental_model_delta_ops y mental_model_retraction_ops permiten aplicar cambios incrementales y retiradas sobre el modelo mental del agente sin reentrenar.
- Agente de recuperacion con tool calling: reflect_tool_call:next_call, recall y search_observations generan llamadas estructuradas a herramientas de busqueda y recuperacion, lo que permite orquestar bucles multi-paso de consulta-observacion.
- Resumen y reescritura controlada de reflexiones: reflect_shorten comprime reflexiones largas respetando el esquema, util para mantener ventanas de contexto acotadas en agentes con historial extenso.
- Despliegue en hardware de consumo: con UD-Q4_K_XL (2,71 GiB) cabe en GPUs de 6 GB con contexto de 16K, o en 8 GB a 64K, lo que habilita prototipos de memoria persistente en portatiles y estaciones de trabajo modestas.
- Servicio bilingue EN/PT: atencion al cliente o asistentes internos en portugues e ingles que necesiten extraer y consolidar hechos de conversaciones sin salir del ecosistema llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona metricas internas de fidelidad de cuantizacion:

| Fichero | Tamano | KLD media vs BF16 | Notas |
|---|---:|---:|---|
| Q8_0-H | 4,18 GiB | 0,00803 | Referencia de calidad; ~5,3 GiB a 32K, ~6,0 GiB a 64K |
| UD-Q5_K_XL | 3,03 GiB | 0,01205 | Punto dulce para GPU de 8 GB; ~4,42 GiB pico a 48K con KV q8_0; 0,0000 de diferencia en Retain y +1,32% neto en Synthesis frente a Q8_0-H |
| UD-Q4_K_XL | 2,71 GiB | 0,03345 | GPU de 6 GB (~3,44 GiB a 16K) o 64K en 8 GB (~4,48 GiB); -0,27 pp en Retain frente a Q8_0-H |
| Q5_K_M | 2,88 GiB | 0,01484 | Baseline calibrado sin overrides de tipo de tensor |
| imatrix-75-25 | 6,0 MiB | no aplica | Importance matrix de 80 chunks (-c 8192), 75% Hindsight y 25% general EN/PT |

## Requisitos de hardware

- VRAM estimada: 2,71 GiB (UD-Q4_K_XL) hasta 4,18 GiB (Q8_0-H) solo para pesos; con KV cache q8_0 el pico va de ~3,44 GiB a 16K hasta ~6,0 GiB a 64K.
- GPU recomendadas: cualquier GPU CUDA con SM75 o superior (Turing, Ampere, Ada, Blackwell) por la preservacion F16 de las puertas DeltaNet; tambien Vulkan y Metal.
- GPU de consumo: si, en tarjetas de 6 GB (UD-Q4_K_XL a 16K) y de 8 GB (UD-Q5_K_XL a 48K o UD-Q4_K_XL a 64K). Apple Silicon via Metal o MLX.
- Opciones de despliegue: llama.cpp / llama-server (>= b12723, compilar con `-DLLAMA_LLGUIDANCE=ON`), Ollama, LM Studio, vllm-mlx o mlx-lm >= 0.32.2 para las variantes MLX. El repo base BF16 admite vLLM, SGLang y Transformers.
- Latencia y throughput: no disponibles. La model card solo menciona un coste aproximado de 50 microsegundos por mascara de esquema JSON con LLGuidance.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---:|---|---|---|
| Qwen3.5-4B-Hindsight-Unified-v1-GGUF | 4,2B | hasta 64K | Apache-2.0 | Memoria estructurada Hindsight (EN/PT), cuantizacion DeltaNet-safe |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Apache-2.0 | Proposito general, sin especializacion en memoria |
| Variantes MLX 8-bit y 6-bit mixed del mismo autor | 4,2B | hasta 64K | Apache-2.0 | Mismo fine-tune para Apple Silicon |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no esta disenado como asistente general; su rendimiento fuera de las 11 tareas de Hindsight no esta documentado y puede degradarse.
- Cobertura linguistica limitada a ingles y portugues; no se ha validado su comportamiento en castellano.
- Riesgo de alucinacion en extraccion de hechos si el fragmento de entrada es ambiguo; la abstencion calibrada mitiga pero no elimina el problema.
- La calidad depende de la cuantizacion: UD-Q4_K_XL presenta 0,03345 de KLD media y -0,27 pp en Retain frente a Q8_0-H, aceptable para prototipos pero no para produccion critica.
- Requiere llama.cpp >= b12723 y compilacion con LLGuidance para el enmascaramiento de esquema; versiones anteriores pueden romper la paridad de tokens.
- Las puertas DeltaNet deben mantenerse en F16/BF16; cuantizarlas a tipos de menor precision degrada el modelo hibrido.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica sin descargas ni validacion externa (0 descargas, 0 likes en el momento de la ficha).
- El tag `base_model:quantized` indica que es una derivacion; cualquier cambio en el modelo base invalida las metricas de fidelidad reportadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF
- Modelo base BF16: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1
- Variante MLX 8-bit: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit
- Variante MLX 6-bit mixed: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
