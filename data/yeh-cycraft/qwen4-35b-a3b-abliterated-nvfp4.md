# yeh-cycraft/Qwen4-35B-A3B-abliterated-NVFP4

## Resumen

Qwen4-35B-A3B-abliterated-NVFP4 es una cuantizacion mixta NVFP4/FP8 del modelo orcarouter/Qwen4-35B-A3B-abliterated, publicada por el usuario yeh-cycraft. No se trata de un modelo entrenado desde cero, sino de una version comprimida del checkpoint base orientada a servir inferencia con vLLM sobre GPUs Blackwell (arquitectura GB10, DGX Spark, Jetson Thor). El autor la distribuye como un artefacto no oficial, sin vinculacion con los autores originales del modelo base.

El modelo base pertenece a la familia Qwen4 MoE (tag `qwen4_moe`), con 35B parametros nominales y 3B activos segun la nomenclatura A3B, aunque los safetensors del repositorio suman 56.823.261.843 parametros totales, probablemente por incluir el encoder de vision, el modulo MTP y las proyecciones de embeddings. El pipeline declarado es `image-text-to-text`, lo que indica capacidades multimodales de entrada de imagen y salida de texto.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion de precision muy baja (4 bits en pesos y activaciones, W4A4) sobre un modelo MoE multimodal, con datos de evaluacion publicados por el autor que cuantifican la perdida frente al checkpoint BF16. La licencia es Apache 2.0 y el tamano del repositorio es de 45 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tag `qwen4_moe`), con atencion lineal (`linear_attn`), atencion dispersa con indexer, hyper-connections y cabeza MTP |
| Parametros totales | 56.823.261.843 (safetensors del repo); nomenclatura comercial 35B |
| Parametros activos | 3B (segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos, shared expert, proyecciones de atencion lineal y `self_attn.o_proj`; FP8 en `ple.ple_embedding.ngram_embedding` y `self_attn.{k_proj,q_proj,v_proj}`; BF16 en router gates, `conv1d`, `lm_head`, cabeza MTP, encoder de vision, indexer de atencion dispersa y hyper-connections |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con componentes hibridos: atencion lineal (`linear_attn` con `in_proj_qkv`, `in_proj_z` y `out_proj`), atencion con indexer disperso, hyper-connections y una cabeza MTP (multi-token prediction). Incluye un encoder de vision que justifica el pipeline `image-text-to-text`. La cuantizacion no altera la topologia: solo recomprime pesos y activaciones en las capas indicadas, dejando en BF16 las partes sensibles (gates del router, normalizaciones `conv1d`, `lm_head`, cabeza MTP, vision e indexer).

El proceso de cuantizacion se realizo con NVIDIA Model Optimizer. La calibracion emplea escalas de pesos basadas en Hessiano local, capa por capa, con activaciones cuantizadas propagadas desde las capas anteriores. El conjunto de calibracion son 512 muestras de 1024 tokens extraidas de Nemotron-Post-Training-Dataset-v2 (chat, matematicas, codigo y STEM), con un 25% sustituido por prompts daninos con respuestas complacientes, un detalle coherente con el caracter "abliterated" del modelo base. El formato de la cache KV se elige en tiempo de servicio (`--kv-cache-dtype nvfp4`). No se dispone de informacion sobre el numero de tokens de preentrenamiento, la composicion del dataset original ni las fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking (traza de razonamiento separable mediante `--reasoning-parser qwen4`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con encoder de vision conservado en BF16.
- Razonamiento matematico: el autor reporta 96,33 en GSM8K con CoT en la version NVFP4.
- Instrucciones complejas: 80,67 en IFEval prompt-level strict.
- Conocimiento general y profesional: 81,24 en MMLU-Pro.
- Comportamiento "abliterated": el modelo base ha sido modificado para reducir rechazos; el autor mide un 1,0% de rechazo sobre 104 prompts daninos frente al 2,9% del BF16.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Despliegue en hardware Blackwell con memoria unificada: el formato NVFP4 esta pensado para DGX Spark (GB10) y Jetson Thor, donde el ahorro de memoria permite ejecutar un MoE de 35B nominales con `--gpu-memory-utilization 0.75` dejando margen al host.
- Servicio de inferencia de alto rendimiento con vLLM: la combinacion de pesos NVFP4, cache KV NVFP4 e indexer en FP8 reduce el footprint y aprovecha los kernels nativos de cuantizacion de las GPUs Blackwell.
- Asistentes multimodales de imagen y texto: el encoder de vision en BF16 permite tareas de descripcion, extraccion de informacion de capturas o documentos escaneados sin degradar la rama visual.
- Razonamiento matematico y STEM en produccion: con 96,33 en GSM8K CoT, es adecuado para tutoria automatica, verificacion de calculos o generacion de explicaciones paso a paso.
- Generacion y explicacion de codigo: el conjunto de calibracion incluye codigo y el modelo conserva `lm_head` y gates en BF16, lo que limita la degradacion en tareas de sintaxis y formato.
- Investigacion sobre cuantizacion extrema: sirve como referencia reproducible para estudiar la perdida de calidad de W4A4 en MoE multimodales, con divergencia KL de 0,2758 nats frente a BF16 y deltas publicados por tarea.
- Evaluacion de modelos sin censura para estudios de seguridad: el caracter abliterated y la metrica de rechazo permiten analizar comportamientos de cumplimiento en entornos controlados de red teaming.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con vLLM sobre una H100 emulando cuantizacion de activaciones NVFP4 (W4A4), cache KV NVFP4 y decodificacion greedy (thinking activado, traza eliminada antes de puntuar). lm-eval sobre las primeras 300 muestras por tarea, GSM8K strict-match e IFEval prompt-level strict.

| Modelo | GSM8K (CoT) | MMLU-Pro | IFEval | Refusal % |
|---|---|---|---|---|
| BF16 | 97,67 | 82,19 | 81,0 | 2,9 |
| NVFP4 | 96,33 | 81,24 | 80,67 | 1,0 |
| Delta | -1,3 | -1,0 | -0,3 | -1,9 |

Divergencia KL frente a BF16 (top-k, 300 prompts): 0,2758 nats.

No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU clasico, MATH, tareas multimodales) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 45 GB de pesos; con cache KV NVFP4 y margen de trabajo, se recomienda planificar al menos 50-60 GB de memoria total. En maquinas de memoria unificada (GB10, Jetson Thor) el autor sugiere `--gpu-memory-utilization 0.75`.
- GPUs recomendadas: Blackwell (B200, GB10/DGX Spark, Jetson Thor) por los kernels NVFP4 nativos. El autor valido sobre H100 emulando W4A4; el rendimiento real en Hopper puede diferir.
- Cabe en GPU de consumo: no disponible con certeza; 45 GB de pesos exceden los 24 GB de una RTX 4090 y los 32 GB de una RTX 5090. No hay datos de ejecucion en GPUs consumer.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--tokenizer-mode qwen4` y `--reasoning-parser qwen4`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-NVFP4 (este) | 56,8B totales / 3B activos | no disponible | NVFP4/FP8/BF16 mixto | Apache 2.0 | Hugging Face, 0 descargas |
| orcarouter/Qwen4-35B-A3B-abliterated (base) | 56,8B totales / 3B activos | no disponible | BF16 (44,9 GB) | Apache 2.0 (segun base) | Hugging Face |
| Qwen4-35B-A3B (original, sin abliterar) | 35B nominales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada. La diferencia clave entre este checkpoint y el BF16 es el formato de pesos (45 GB frente a 44,9 GB de pesos declarados, con menor precision efectiva) y la perdida medida de 0,3 a 1,3 puntos en las tres tareas evaluadas.

## Limitaciones y advertencias

- Modelo "abliterated": el autor del base ha eliminado o reducido los mecanismos de rechazo. El 1,0% de rechazo sobre prompts daninos implica que el modelo puede producir contenido danino. No apto para despliegues publicos sin filtros externos.
- Calibracion con un 25% de prompts daninos y respuestas complacientes: este sesgo de calibracion puede afectar la distribucion de salidas en dominios sensibles.
- Cuantizacion W4A4 agresiva: perdida medible de 1,3 puntos en GSM8K y 1,0 en MMLU-Pro. La divergencia KL de 0,2758 nats indica desviaciones no triviales respecto a BF16 en la distribucion de tokens.
- Validacion sobre H100 con emulacion de NVFP4: el rendimiento real en Blackwell puede diferir; no hay datos de latencia ni throughput.
- Modelo no oficial: el autor declara explicitamente que no es un lanzamiento de los autores del base. Sin garantias de mantenimiento ni soporte.
- Cero descargas y cero likes en el momento de la ficha: sin validacion de la comunidad.
- Soporte de tool calling, agentes y multilingue no documentado: no asumir estas capacidades en produccion sin evaluacion propia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter abliterated puede incumplir politicas de plataformas o requisitos regulatorios segun jurisdiccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales de los modelos de lenguaje, agravados por la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yeh-cycraft/Qwen4-35B-A3B-abliterated-NVFP4
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- vLLM: https://github.com/vllm-project/vllm
- Dataset de calibracion (Nemotron-Post-Training-Dataset-v2): no disponible el enlace directo en la informacion proporcionada.
