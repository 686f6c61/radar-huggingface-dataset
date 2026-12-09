# yeh-cycraft/Qwen4-35B-A3B-abliterated-NVFP4-Mixed-NVFP4PLE

## Resumen

Qwen4-35B-A3B-abliterated-NVFP4-Mixed-NVFP4PLE es una cuantizacion de precision mixta (NVFP4 y FP8) del modelo orcarouter/Qwen4-35B-A3B-abliterated, publicada por el usuario yeh-cycraft. No se trata de un lanzamiento oficial de los autores del modelo base, sino de un artefacto de despliegue optimizado para servir el modelo con vLLM sobre GPUs Blackwell (incluidas DGX Spark/GB10 y Jetson Thor). La cuantizacion se realizo con NVIDIA Model Optimizer y reduce el peso del repositorio a 36,1 GB.

El modelo subyacente es un transformer MoE multimodal (pipeline image-text-to-text) de la familia Qwen4, con 56.823.261.843 parametros totales segun los safetensors, de los cuales solo una fraccion se activa por token (la nomenclatura A3B sugiere aproximadamente 3.000 millones de parametros activos). Incorpora componentes poco habituales como atencion lineal, hiper-conexiones, un cabezal MTP, un indexador de atencion dispersa y un modulo PLE con embedding de n-gramas, lo que lo situa en la estirpe de arquitecturas hibridas de Qwen.

Su relevancia practica es doble: por un lado, demuestra que la cuantizacion NVFP4 de extremo a extremo (pesos de expertos, proyecciones de atencion lineal y el embedding de n-gramas del modulo PLE) preserva la calidad del BF16 con una divergencia KL de 0,2306 nats frente al original; por otro, ofrece una ruta de despliegue realista para hardware de memoria unificada y GPUs Blackwell, donde un modelo de este tamano no cabria en BF16. La variante "abliterated" del modelo base implica que se han eliminado o atenuado los mecanismos de rechazo, lo que condiciona su uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion lineal, hiper-conexiones, cabezal MTP, indexador de atencion dispersa y modulo PLE (embedding de n-gramas); tag qwen4_moe |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) y FP8 en capas seleccionadas; resto en BF16; KV cache configurable en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers, modelopt, vllm) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de la familia Qwen4 con una mezcla de mecanismos de atencion: capas de atencion estandar y capas de atencion lineal (linear_attn) con proyecciones in_proj_qkv, in_proj_z y out_proj. Ademas incorpora un modulo PLE (probablemente "parallel linear experts" o similar) con un embedding de n-gramas, hiper-conexiones para el flujo residual, un indexador de atencion dispersa y un cabezal MTP (multi-token prediction). El encoder de vision permanece en BF16, lo que confirma su naturaleza image-text-to-text.

La cuantizacion aplicada por yeh-cycraft es de precision mixta: los expertos del MLP, las proyecciones de atencion lineal y el embedding de n-gramas del modulo PLE se cuantizan a NVFP4; las proyecciones de self-attention (q, k, v, o) y los expertos compartidos (down_proj, gate_proj, up_proj) se mantienen en FP8; y los router gates, conv1d, lm_head, cabezal MTP, encoder de vision, indexador de atencion dispersa e hiper-conexiones permanecen en BF16. La calibracion uso escalas de pesos por Hessiano local, capa a capa, con activaciones cuantizadas de las capas previas, sobre 512 muestras de 1024 tokens del dataset Nemotron-Post-Training-Dataset-v2 (chat, matematicas, codigo y STEM), con un 25% sustituido por prompts daninos con respuestas complacientes. No se detalla el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): procesa imagenes y texto de forma conjunta.
- Modo de razonamiento ("thinking") con etiquetas think, segun el parser de razonamiento qwen4 indicado en el comando de servicio.
- Generacion de codigo y matematicas, respaldada por los resultados en GSM8K (97,67 con CoT) y MMLU-Pro (81,86).
- Seguimiento de instrucciones: IFEval de 82,33 a nivel de prompt.
- Capacidades de agente y razonamiento multi-paso: el cabezal MTP y el soporte de tool calling del ecosistema Qwen4 lo habilitan, aunque la model card no lo detalla explicitamente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modulo PLE con embedding de n-gramas, orientado a mejorar la representacion de secuencias largas o patrones repetidos.
- Variante "abliterated": rechazo reducido (2,9% en 104 prompts daninos), lo que altera el comportamiento por defecto en temas sensibles.

## Casos de uso

- Despliegue en DGX Spark/GB10 y Jetson Thor: el formato NVFP4 permite servir un modelo de ~57.000 millones de parametros en maquinas de memoria unificada, usando `--gpu-memory-utilization 0.75` para dejar margen al host. Es el escenario principal para el que se publico esta cuantizacion.
- Inferencia de alto rendimiento en GPUs Blackwell con vLLM: el comando de servicio incluido (`--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`) reduce el coste de memoria del KV cache y permite mayor concurrencia por GPU.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre contenido visual en flujos de digitalizacion, siempre que se valide la calidad del encoder de vision en BF16.
- Razonamiento matematico asistido: con GSM8K de 97,67 en modo CoT, es adecuado para tutoria o verificacion de calculos en pipelines educativos.
- Generacion de codigo en produccion: los resultados de MMLU-Pro y la preservacion de calidad frente a BF16 lo hacen viable para asistentes de programacion, con la salvedad de que la variante abliterated puede producir contenido no filtrado.
- Investigacion sobre cuantizacion: sirve como referencia reproducible de cuantizacion NVFP4 mixta con calibracion Hessiana local y evaluacion de divergencia KL, util para estudiar el impacto de W4A4 en arquitecturas MoE hibridas.
- Evaluacion de seguridad y alineamiento: la tasa de rechazo del 2,9% y la calibracion con prompts daninos lo convierten en un objeto de estudio para medir la eficacia de mecanismos de rechazo tras abliteration y cuantizacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (vLLM sobre H100 con cuantizacion de activaciones NVFP4 emulada, KV cache NVFP4, decodificacion greedy, thinking activado y traza de razonamiento eliminada antes de puntuar; lm-eval con las primeras 300 muestras por tarea):

| Modelo | GSM8K (CoT) | MMLU-Pro | IFEval | Refusal % |
|---|---|---|---|---|
| BF16 | 97,67 | 82,19 | 81,0 | 2,9 |
| NVFP4-Mixed-NVFP4PLE | 97,67 | 81,86 | 82,33 | 2,9 |
| Diferencia | +0,0 | -0,3 | +1,3 | +0,0 |

Divergencia KL frente a BF16 (top-k, 300 prompts): 0,2306 nats.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 36,1 GB en safetensors; en inferencia hay que sumar KV cache (configurable en NVFP4) y activaciones. En GPUs dedicadas se recomienda al menos 48 GB para margen operativo.
- GPUs recomendadas: Blackwell (B200, GB200) para NVFP4 nativo; DGX Spark/GB10 y Jetson Thor en memoria unificada; H100 valida la emulacion W4A4 pero no ejecuta NVFP4 de forma nativa.
- Consumer GPU: no cabe en GPUs de 24 GB (RTX 4090) en este formato; requeriria cuantizaciones GGUF adicionales no publicadas en este repositorio.
- Despliegue: vLLM con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--tokenizer-mode qwen4` y `--reasoning-parser qwen4`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (NVFP4-Mixed) | 56,8 B totales / ~3 B activos | no disponible | safetensors NVFP4/FP8 | apache-2.0 | Cuantizacion no oficial para vLLM en Blackwell |
| orcarouter/Qwen4-35B-A3B-abliterated (BF16) | 56,8 B totales / ~3 B activos | no disponible | safetensors BF16 | apache-2.0 | Modelo base; mayor huella de memoria, sin perdida de cuantizacion |
| Qwen4-35B-A3B (original) | 56,8 B totales / ~3 B activos | no disponible | safetensors | no disponible | Version sin abliteration; comportamiento de rechazo estandar |

No se dispone de datos de benchmarks de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "abliterated" reduce el rechazo a un 2,9%, por lo que puede generar contenido danino o sensible sin filtros; no es adecuada para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- La calibracion incluyo un 25% de prompts daninos con respuestas complacientes, lo que puede sesgar el comportamiento del modelo cuantizado hacia respuestas menos restrictivas.
- La cuantizacion NVFP4 introduce una divergencia KL de 0,2306 nats frente a BF16; aunque las metricas agregadas se mantienen, tareas de baja frecuencia o dominios no representados en el dataset de calibracion pueden degradarse.
- Es una publicacion no oficial: no hay garantia de soporte, mantenimiento ni validacion por parte de los autores del modelo base.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que impide garantizar su comportamiento en lenguas distintas del ingles o en ventanas largas.
- El despliegue requiere vLLM con `--trust-remote-code`, lo que implica ejecutar codigo remoto; conviene auditar el repositorio antes de usarlo en produccion.
- La licencia apache-2.0 se hereda del modelo base, pero el uso comercial debe verificar las condiciones del modelo original y del dataset de calibracion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yeh-cycraft/Qwen4-35B-A3B-abliterated-NVFP4-Mixed-NVFP4PLE
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- vLLM: https://github.com/vllm-project/vllm
