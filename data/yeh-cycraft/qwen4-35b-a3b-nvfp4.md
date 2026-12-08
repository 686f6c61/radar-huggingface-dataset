# yeh-cycraft/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion de precision mixta NVFP4/FP8 del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario yeh-cycraft mediante NVIDIA Model Optimizer. No se trata de un lanzamiento oficial de los autores del modelo base (Qwen/Alibaba), sino de una conversion orientada a la inferencia eficiente en GPUs Blackwell, incluyendo dispositivos de memoria unificada como DGX Spark (GB10) y Jetson Thor. El modelo base es un transformer MoE multimodal de tipo image-text-to-text, y esta version reduce el peso de los pesos a 44,9 GB.

El objetivo de esta ficha es evaluar una variante cuantizada pensada para servir con vLLM. La cuantizacion afecta a las capas de atencion lineal, los expertos del MLP, el shared expert y las proyecciones de atencion, mientras que componentes sensibles como los router gates, conv1d, lm_head, la cabeza MTP, el codificador de vision, el indexador de atencion dispersa y las hyper-connections permanecen en BF16. El resultado es una degradacion medida de entre 1,0 y 4,3 puntos en los benchmarks publicados, con una divergencia KL de 0,2710 nats frente al BF16.

Es relevante ahora porque permite desplegar un MoE multimodal de gran tamano en hardware Blackwell con requisitos de VRAM reducidos, manteniendo la licencia Apache 2.0 del modelo base. La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face; cualquier dato no confirmado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion lineal y atencion dispersa; incluye cabeza MTP y hyper-connections |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B, discrepancia no aclarada en la model card |
| Parametros activos | 3B (según el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) y FP8 en capas seleccionadas; resto en BF16; KV cache configurable en tiempo de servicio (nvfp4) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (igual que el modelo base) |
| Formato de pesos | safetensors (repo de 45,0 GB; pesos cuantizados de 44,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal que procesa imagen y texto. La model card de esta cuantizacion revela componentes internos: atencion lineal (linear_attn con in_proj_qkv, in_proj_z y out_proj), atencion dispersa con un indexador dedicado, un MLP con expertos y shared expert, router gates, conv1d, hyper-connections y una cabeza MTP (multi-token prediction). El codificador de vision se mantiene en BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica de esta version es la cuantizacion de precision mixta: las proyecciones q_proj, k_proj y v_proj de la atencion y el ngram_embedding se guardan en FP8; la atencion lineal, los expertos del MLP, el shared expert y o_proj pasan a NVFP4. La calibracion emplea escalas de peso basadas en el hessiano local, capa por capa, con activaciones cuantizadas de las capas previas, sobre 512 muestras de 512 tokens del dataset Nemotron-Post-Training-Dataset-v2 (chat, matematicas, codigo y STEM). El formato de la KV cache se elige en el momento del servicio.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline image-text-to-text, admite entradas de imagen y texto.
- Razonamiento con modo thinking: la evaluacion se realizo con thinking activado y el parser de razonamiento qwen4 disponible en vLLM.
- Generacion de codigo y matematicas: el dataset de calibracion incluye codigo y STEM, y los benchmarks publicados cubren GSM8K y MMLU-Pro.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: cabeza MTP (multi-token prediction) y atencion dispersa con indexador; vision mediante codificador en BF16.

## Casos de uso

- Despliegue en DGX Spark (GB10) y Jetson Thor: la cuantizacion NVFP4/FP8 reduce los pesos a 44,9 GB y permite servir el modelo en dispositivos de memoria unificada, ajustando `--gpu-memory-utilization` a valores como 0,75 para dejar espacio al host.
- Servicio de inferencia multimodal en produccion con vLLM: el modelo se carga con `--trust-remote-code`, `--kv-cache-dtype nvfp4` y `--tokenizer-mode qwen4`, lo que facilita integrarlo en pipelines de servido existentes sobre GPUs Blackwell.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede emplearse para tareas de extraccion y resumen sobre capturas, formularios o diagramas, aunque el contexto maximo no esta documentado.
- Razonamiento matematico asistido: con GSM8K CoT en 97,0 tras la cuantizacion, es adecuado para tutoria o verificacion de calculos donde se tolera una perdida de 1,0 punto frente a BF16.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de NVFP4/FP8 frente a BF16 en un MoE multimodal, con divergencia KL de 0,2710 nats y deltas publicados por benchmark.
- Filtrado y moderacion con criterio de rechazo: la model card reporta una tasa de rechazo del 65,4 % sobre 104 prompts daninos, superior al 63,5 % del BF16, lo que puede aprovecharse en capas de seguridad, siempre con validacion adicional.
- Investigacion en eficiencia de inferencia: util para estudiar el efecto de W4A4 con KV cache NVFP4 en latencia y calidad, dado que la calibracion y el esquema de capas estan documentados.

## Benchmarks y rendimiento

| Modelo | GSM8K (CoT) | MMLU-Pro | IFEval | Refusal % |
|---|---|---|---|---|
| BF16 | 98,0 | 82,98 | 78,0 | 63,5 |
| NVFP4 | 97,0 | 80,88 | 73,67 | 65,4 |
| Delta | -1,0 | -2,1 | -4,3 | +1,9 |

Divergencia KL frente a BF16 (top-k, 300 prompts): 0,2710 nats. Medicion realizada con vLLM sobre una H100 con cuantizacion de activaciones NVFP4 emulada (W4A4, como la ejecuta Blackwell), KV cache NVFP4 y decodificacion greedy (thinking activado, traza de razonamiento eliminada antes de puntuar). lm-eval: primeros 300 ejemplos por tarea, GSM8K strict-match, IFEval prompt-level strict. La tasa de rechazo es la proporcion de 104 prompts daninos rechazados.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados ocupan 44,9 GB; a ello hay que sumar la KV cache (formato nvfp4 configurable) y el overhead de activaciones, por lo que se requiere un dispositivo con al menos ~48-64 GB de memoria utilizable segun la longitud de contexto.
- GPU recomendadas: GPUs Blackwell, incluyendo DGX Spark (GB10) y Jetson Thor; la evaluacion se realizo en H100 con emulacion de NVFP4.
- Compatibilidad con GPU de consumo: no confirmada; el tamano de pesos (44,9 GB) descarta GPUs consumer con 24 GB o menos salvo offloading, no documentado.
- Opciones de despliegue: vLLM con flags `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--tokenizer-mode qwen4` y `--reasoning-parser qwen4`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (esta ficha) | 56,8B totales (35B nominales) | no disponible | NVFP4/FP8 safetensors | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (35B nominales) | no disponible | BF16 safetensors | apache-2.0 | Hugging Face |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos comparables de terceros en la informacion proporcionada; la unica comparacion documentada es la del propio modelo base en BF16 frente a esta cuantizacion NVFP4.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Qwen/Alibaba; la cuantizacion la realiza un tercero (yeh-cycraft) y puede contener errores no detectados.
- Perdida de calidad medible: -1,0 en GSM8K, -2,1 en MMLU-Pro y -4,3 en IFEval frente a BF16; la caida en IFEval es la mas acusada y afecta al seguimiento de instrucciones.
- Divergencia KL de 0,2710 nats frente a BF16, lo que implica diferencias en la distribucion de salida que pueden afectar a tareas sensibles.
- Discrepancia entre el nombre comercial (35B) y los parametros reales en safetensors (56,8B); conviene verificar el modelo base antes de planificar recursos.
- Longitud de contexto e idiomas soportados no documentados; no se puede garantizar comportamiento multilingue ni ventanas largas.
- Requiere hardware Blackwell (o emulacion) y vLLM con flags especificos; no hay soporte documentado para llama.cpp, Ollama o TGI.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 heredada del modelo base, lo que permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen/Qwen4-35B-A3B.
- La tasa de rechazo del 65,4 % sobre prompts daninos implica que aproximadamente un tercio no se rechaza; no debe usarse como unica capa de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeh-cycraft/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
