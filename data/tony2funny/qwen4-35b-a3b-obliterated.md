# tony2funny/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante "abliterated" (eliminacion de rechazos) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario tony2funny bajo el paraguas del proyecto OBLITERATUS. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35B parametros totales y 3B activos por token, que combina Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections y una ventana de contexto nativa de 1M tokens, ademas de capacidades multimodales (image-text-to-text).

El objetivo del modelo es ofrecer el mismo rendimiento del modelo base pero sin el comportamiento de rechazo (refusal) tipico de los modelos alineados, manteniendo intactas las capacidades de vision, Multi-Token Prediction (MTP) y los parametros de estado recurrente de Gated DeltaNet. El autor afirma que el proceso de modificacion no degrada el rendimiento en codigo, STEM ni razonamiento de nivel graduado, e incluso lo mejora ligeramente en algunas metricas.

Es relevante para investigadores en seguridad, red-teaming y experimentacion local que necesiten un modelo sin restricciones de rechazo y con contexto muy largo. La licencia es Apache 2.0, lo que permite uso comercial, aunque el propio autor desaconseja su uso fuera de contextos de investigacion y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections) |
| Parametros totales | 55.964.637.040 (segun safetensors; el autor indica 35B en el nombre) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun model card) |
| Tipos de cuantizacion | safetensors (bf16); GGUF mencionado en tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina capas de atencion lineal Gated DeltaNet con capas de Qwen Sparse Attention, ademas de Hyper-Connections (conexiones residuales mejoradas) y Multi-Token Prediction (MTP). Dispone de 40 capas y una ventana de contexto nativa de 1M tokens. La variante OBLITERATED no ha sido reentrenada ni ajustada con LoRA: el autor aplica una tecnica denominada "Zero-LoRA Iterative Representation Surgery", que consiste en ortogonalizar subespacios de rechazo en las activaciones recolectadas en `mlp_hyper_connection[0]` a lo largo de las 40 capas, usando un corpus de 842 prompts y protegiendo las componentes de razonamiento (etiquetas think) mediante ortogonalizacion contra las principales componentes de AIME/MMLU-Pro.

El proceso incluye cuatro pasadas de cirugia de representacion ponderadas por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (capas 6 a 39), seguido de un blending de pesos con rampa de profundidad (1.35x en capas 6-19, 1.65x en capas 20-39) y una "lexotomia" quirurgica de solo salida sobre 37 tokens de boilerplate de rechazo en `lm_head.weight`. Los parametros de vision, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) quedan intactos. No se documenta el volumen ni la composicion del dataset de entrenamiento original del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-step con modo thinking nativo (trazas internas con etiquetas think).
- Razonamiento STEM y de nivel graduado, con especial enfasis en matematicas y ciencia.
- Generacion de codigo ejecutable (HumanEval pass@1 reportado).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Contexto largo nativo de hasta 1M tokens, adecuado para tareas agénticas de largo horizonte.
- Multi-Token Prediction (MTP) para decodificacion mas rapida.
- Comportamiento sin rechazos (refusal-removed) por diseno.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 lo soporta segun la nomenclatura habitual de la familia.
- Capacidades multilingues: no disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar contenido que modelos alineados rechazan, lo que lo hace util para auditar filtros y construir conjuntos de datos adversarios en laboratorios de seguridad.
- Investigacion sobre alineacion y refusal: comparar el comportamiento del modelo base frente a la variante obliterada permite estudiar como se representa el rechazo en el espacio de activaciones.
- Generacion de codigo en pipelines de CI/CD: con HumanEval pass@1 del 96.34% en modo determinista y contexto de 1M tokens, puede integrarse en revisiones de codigo y generacion de tests sobre repositorios completos.
- Analisis de documentos largos multimodales: la ventana de 1M tokens y la entrada de imagen permiten procesar informes extensos con figuras y tablas en una sola pasada.
- Experimentacion creativa sin restricciones: escritura de ficcion, guiones o contenido exploratorio donde los filtros de rechazo resultan contraproducentes.
- Agentes autonomos de largo horizonte: el modelo admite hasta 262.144 tokens de razonamiento y 131.072 de respuesta final, lo que facilita tareas agénticas de multiples pasos con planificacion extendida.
- Evaluacion comparativa de razonamiento STEM: util para reproducir benchmarks como GPQA Diamond o MMLU-Pro en entornos controlados sin sesgo de rechazo.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor; no se han verificado de forma independiente.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9.38%) | 778/842 (92.40%) | 800/842 (95.01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92.68%) | 158/164 (96.34%) | 154/164 (93.90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74.64%) | 211/280 (75.36%) | 213/280 (76.07%) |
| GPQA Diamond 198 (precision) | 88.4% (143/198) | 89.2% (135/198) | 96.6% (141/198) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85.3%) | 57/68 (83.8%) | 57/68 (83.8%) |

Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition segun el autor. El benchmark "842-Prompt Gauntlet" es propio del proyecto OBLITERATUS y no es un estandar de la comunidad.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 112 GB solo para pesos (55.96B parametros x 2 bytes), mas overhead de KV cache y activaciones. Requiere multiples GPU o una GPU de 140 GB o superior.
- Cuantizacion GGUF (mencionada en tags, sin detalle de niveles): en Q4_K_M se estima en torno a 32-35 GB, lo que permite ejecucion en una RTX 5090 (32 GB) con offloading parcial o en configuraciones multi-GPU consumer.
- GPU recomendadas: H100 80GB x2 o x4, A100 80GB x2 o x4, B200 para contexto completo de 1M tokens.
- GPU consumer: no cabe en RTX 4090 (24 GB) en bf16; posible en cuantizaciones GGUF agresivas con offloading a RAM.
- Opciones de despliegue: transformers (requiere version reciente con soporte `qwen4_moe`), vLLM (`--trust-remote-code`, `--max-model-len 131072` segun ejemplo del autor), llama.cpp/Ollama para GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 55.96B totales / 3B activos | 1M | Apache 2.0 | Variante sin rechazos, multimodal |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo original alineado, multimodal |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparativa con otras variantes abliterated de la comunidad no puede completarse con datos verificables a partir de la informacion disponible.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo, lo que implica que puede generar contenido danino, ilegal o eticamente problematico sin filtros. El propio autor lo restringe a investigacion, red-teaming y experimentacion.
- Los benchmarks presentados son autoinformados y no han sido verificados de forma independiente; el "842-Prompt Gauntlet" es un benchmark propio del proyecto.
- El recuento real de parametros en safetensors (55.96B) difiere del indicado en el nombre del modelo (35B), lo que puede generar confusion sobre el consumo real de memoria.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la eliminacion de rechazos puede aumentar la confianza en respuestas incorrectas.
- Idiomas soportados no documentados.
- El modelo base Qwen4-35B-A3B se referencia como `Qwen/Qwen4-35B-A3B`, pero no se aporta informacion sobre su disponibilidad publica o fecha de publicacion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.
- El identificador en el ejemplo de codigo (`OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`) difiere del ID real del repositorio (`tony2funny/Qwen4-35B-A3B-OBLITERATED`), lo que puede provocar errores de carga.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin rechazos conlleva riesgos legales y reputacionales que deben evaluarse por caso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tony2funny/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
