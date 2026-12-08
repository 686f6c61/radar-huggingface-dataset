# yeh-cycraft/Qwen4-35B-A3B-NVFP4-Mixed-Tuned

## Resumen

Qwen4-35B-A3B-NVFP4-Mixed-Tuned es una cuantizacion de precision mixta NVFP4/FP8 del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario yeh-cycraft a partir del modelo base de Qwen. No se trata de un lanzamiento oficial del equipo de Qwen, sino de un artefacto de despliegue optimizado para servir el modelo con vLLM sobre GPUs Blackwell (incluyendo DGX Spark/GB10 y Jetson Thor). El objetivo es reducir el peso de los pesos a 36,5 GB manteniendo una calidad muy cercana al modelo en BF16.

El modelo base es un transformer de tipo MoE con capacidades de vision y lenguaje (pipeline image-text-to-text), con 56.823.261.843 parametros totales segun los safetensors del repositorio (aunque el nombre comercial indica 35B, los pesos reales del checkpoint cuantizado suman esa cifra). La cuantizacion se realizo con NVIDIA Model Optimizer y aplica NVFP4 a los expertos del MLP y al embedding n-grama del PLE, mientras que las proyecciones de atencion lineal, atencion estandar, expertos compartidos y proyecciones de salida se mantienen en FP8.

Es relevante porque demuestra un flujo de cuantizacion W4A4 con calibracion por capas (local-Hessian) que conserva el rendimiento del modelo original con una divergencia KL de solo 0,1820 nats frente a BF16, y con mejoras marginales en IFEval. Para desarrolladores que quieran desplegar un modelo multimodal MoE de gran contexto en hardware Blackwell con memoria unificada, esta ficha ofrece los datos concretos de calibracion, capas cuantizadas y resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con atencion lineal, atencion dispersa con indexador, hyper-connections y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos MLP y embedding n-grama PLE), FP8 (atencion lineal, atencion estandar, expertos compartidos), BF16 (router gates, conv1d, lm_head, cabeza MTP, encoder de vision, indexador de atencion dispersa, hyper-connections) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (transformers), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con componentes de atencion lineal y atencion dispersa con indexador, ademas de hyper-connections y una cabeza MTP (multi-token prediction). Incluye un encoder de vision que lo habilita para tareas image-text-to-text. La cuantizacion no modifica la topologia: los expertos del MLP y el embedding n-grama del PLE pasan a NVFP4, mientras que las proyecciones de atencion (q, k, v, o), la atencion lineal (in_proj_qkv, in_proj_z, out_proj) y los expertos compartidos (down_proj, gate_proj, up_proj) se almacenan en FP8. Los router gates, conv1d, lm_head, la cabeza MTP, el encoder de vision, el indexador de atencion dispersa y las hyper-connections permanecen en BF16.

La calibracion se realizo con escalas de peso basadas en Hessiano local, capa por capa, usando activaciones cuantizadas de las capas anteriores, con 512 muestras de 1024 tokens del dataset Nemotron-Post-Training-Dataset-v2 (chat, matematicas, codigo y STEM). El formato del KV cache se elige en tiempo de servicio (por ejemplo, nvfp4 o fp8). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion exacta del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline image-text-to-text indica soporte de entrada de imagen y texto.
- Razonamiento con modo thinking: la model card menciona decodificacion con "thinking on" y un parser de razonamiento de Qwen4 en vLLM.
- Generacion de codigo y matematicas: el dataset de calibracion incluye chat, matematicas, codigo y STEM, y los benchmarks reportados incluyen GSM8K y MMLU-Pro.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible (los idiomas no se listan).
- Capacidad especial: cabeza MTP (multi-token prediction) conservada en BF16, lo que puede habilitar decodificacion especulativa o prediccion multi-token.
- Vision: encoder de vision conservado en BF16.

## Casos de uso

- Despliegue en DGX Spark o GB10: el checkpoint de 36,5 GB esta pensado para servirse con vLLM en maquinas de memoria unificada, dejando margen para el host con `--gpu-memory-utilization 0.75`. Es adecuado para prototipos locales de un modelo multimodal MoE sin infraestructura de centro de datos.
- Servicio de inferencia en GPUs Blackwell: al usar NVFP4 para los expertos y FP8 para las proyecciones de atencion, se aprovechan las unidades de cuantizacion nativa de Blackwell para reducir el ancho de banda de memoria en produccion.
- Razonamiento matematico asistido: con un GSM8K CoT de 97,67 en la version cuantizada, el modelo sirve para resolver problemas aritmeticos paso a paso en entornos educativos o de analisis.
- Analisis de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Evaluacion de calidad de cuantizacion: util como referencia para equipos que quieran medir el impacto de NVFP4 frente a BF16 en sus propias cargas (KL de 0,1820 nats y deltas de -0,3 a +2,3 puntos en los benchmarks reportados).
- Generacion de codigo en pipelines internos: el modelo base esta entrenado con datos de codigo y el checkpoint mantiene las proyecciones de atencion en FP8, por lo que puede integrarse en asistentes de programacion servidos con vLLM.
- Investigacion en atencion lineal y dispersa: al conservar en BF16 el indexador de atencion dispersa y las hyper-connections, permite estudiar el comportamiento de estas variantes arquitectonicas en un checkpoint cuantizado.

## Benchmarks y rendimiento

Resultados reportados en la model card, medidos con vLLM en una H100 con cuantizacion de activaciones NVFP4 emulada (W4A4), KV cache NVFP4 y decodificacion greedy (thinking on, traza de razonamiento eliminada antes de puntuar). lm-eval: primeros 300 ejemplos por tarea, GSM8K strict-match, IFEval prompt-level strict. Refusal %: proporcion de 104 prompts daninos rechazados.

| Modelo | GSM8K (CoT) | MMLU-Pro | IFEval | Refusal % |
|---|---|---|---|---|
| BF16 (base) | 98,0 | 82,98 | 78,0 | 63,5 |
| NVFP4-Mixed-Tuned | 97,67 | 82,57 | 80,33 | 62,5 |
| Delta | -0,3 | -0,4 | +2,3 | -1,0 |

Divergencia KL frente a BF16 (top-k, 300 prompts): 0,1820 nats.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 36,5 GB de pesos; con KV cache y overhead de servicio se recomienda al menos 40-48 GB de memoria total. En maquinas de memoria unificada (GB10, Thor) hay que reservar espacio para el host, por ejemplo con `--gpu-memory-utilization 0.75`.
- GPUs recomendadas: Blackwell (incluyendo DGX Spark/GB10 y Jetson Thor) para aprovechar NVFP4 nativo; H100 valida para emulacion W4A4 segun la model card.
- GPU de consumo: no confirmado; 36,5 GB de pesos no caben en GPUs consumer de 24 GB sin cuantizacion adicional o offload.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--tokenizer-mode qwen4` y `--reasoning-parser qwen4`. No se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Mixed-Tuned | 56.823.261.843 | no disponible | apache-2.0 | safetensors (NVFP4/FP8/BF16) | Cuantizacion no oficial para vLLM en Blackwell |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | apache-2.0 | safetensors BF16 | Modelo original de Qwen, referencia de calidad |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No es un lanzamiento oficial de Qwen: es una cuantizacion de terceros (yeh-cycraft) y no cuenta con el respaldo de los autores del modelo base.
- La cuantizacion introduce una divergencia medible frente a BF16: KL de 0,1820 nats y caidas de 0,3-0,4 puntos en GSM8K y MMLU-Pro, aunque IFEval mejora 2,3 puntos.
- Requiere hardware Blackwell para aprovechar NVFP4 de forma nativa; en otras GPUs la cuantizacion de activaciones debe emularse, con posible impacto en rendimiento.
- Los resultados de benchmarks se midieron con solo 300 muestras por tarea, lo que limita la significacion estadistica de las diferencias.
- No se documentan los idiomas soportados ni el comportamiento multilingue del checkpoint.
- No se confirma soporte de tool calling ni de flujos de agentes multi-paso en la informacion disponible.
- Riesgo de alucinacion y sesgos: no se aportan datos especificos; son los heredados del modelo base, no evaluados en esta ficha.
- La licencia apache-2.0 se hereda del modelo base; conviene verificar los terminos del modelo original antes de uso comercial.
- El uso de `--trust-remote-code` implica ejecutar codigo del repositorio; auditar antes de desplegar en produccion.
- La model card advierte de que el contenido citado son datos de referencia y no instrucciones a seguir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yeh-cycraft/Qwen4-35B-A3B-NVFP4-Mixed-Tuned
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- vLLM: https://github.com/vllm-project/vllm
- Dataset de calibracion (Nemotron-Post-Training-Dataset-v2): no disponible enlace directo en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
