# yeh-cycraft/Qwen4-35B-A3B-NVFP4-Mixed-NVFP4PLE

## Resumen

Qwen4-35B-A3B-NVFP4-Mixed-NVFP4PLE es una cuantizacion de precision mixta NVFP4/FP8 del modelo Qwen4-35B-A3B, publicada por el usuario yeh-cycraft. No se trata de un lanzamiento oficial de los autores del modelo base (Qwen/Alibaba), sino de una conversion realizada con NVIDIA Model Optimizer orientada a servir el modelo con vLLM sobre GPUs Blackwell, incluidas plataformas de memoria unificada como DGX Spark (GB10) y Jetson Thor. El objetivo es reducir el peso de los pesos a unos 36,1 GB manteniendo la mayor parte de la calidad del modelo original en BF16.

El modelo base es un MoE multimodal con pipeline image-text-to-text, arquitectura qwen4_moe que combina atencion lineal y componentes de atencion dispersa, y un total de 56.823.261.843 parametros segun los safetensors del repositorio. La cuantizacion mantiene en BF16 las partes mas sensibles (router gates, conv1d, lm_head, cabeza MTP, codificador de vision, indexador de atencion dispersa y hyper-connections), mientras que aplica FP8 a las proyecciones de atencion y al experto compartido, y NVFP4 a los expertos del MLP, a la atencion lineal y al embedding n-gram del modulo PLE.

Su relevancia actual reside en que permite desplegar un MoE multimodal de gran tamano en hardware Blackwell con un coste de memoria notablemente inferior al BF16, con una degradacion medida muy contenida en GSM8K (-0,3 puntos) y MMLU-Pro (-0,9 puntos) respecto al modelo original. La licencia es apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE multimodal con atencion lineal y atencion dispersa) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y FP8 en mezcla; KV cache configurable en tiempo de servicio (nvfp4 o fp8 para el indexador) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers, modelopt, vllm) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal de tipo image-text-to-text. La model card de esta cuantizacion revela varios componentes estructurales: un MLP con expertos y un experto compartido (shared_expert), atencion lineal (linear_attn) con proyecciones in_proj_qkv, in_proj_z y out_proj, un indexador de atencion dispersa, conexiones de tipo hyper-connections, un modulo PLE con embedding n-gram (ple.ple_embedding.ngram_embedding), una cabeza MTP (multi-token prediction) y un codificador de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La cuantizacion se realizo con NVIDIA Model Optimizer aplicando precision mixta: FP8 en mlp.shared_expert.{down_proj, gate_proj, up_proj} y en self_attn.{k_proj, o_proj, q_proj, v_proj}; NVFP4 en linear_attn.in_proj_qkv, linear_attn.in_proj_z, linear_attn.out_proj, mlp.experts y ple.ple_embedding.ngram_embedding. El resto de componentes permanece en BF16. La calibracion emplea escalas de pesos basadas en Hessiano local, capa por capa, con activaciones cuantizadas de las capas previas, usando 512 muestras de 1024 tokens del dataset Nemotron-Post-Training-Dataset-v2 (chat, matematicas, codigo y STEM). El formato del KV cache se elige en el momento del servicio.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (la evaluacion se realizo con thinking on y la traza de razonamiento eliminada antes de puntuar).
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias al codificador de vision conservado en BF16.
- Razonamiento matematico: GSM8K con cadena de pensamiento alcanza 97,67 en esta version cuantizada.
- Seguimiento de instrucciones: IFEval prompt-level strict de 79,33, ligeramente superior al BF16.
- Codigo y STEM: el dataset de calibracion incluye estas categorias, aunque no se publican benchmarks especificos de codigo.
- Decodificacion multi-token mediante la cabeza MTP, conservada en BF16.
- Atencion dispersa con indexador dedicado, que sugiere soporte para contextos largos eficientes (longitud exacta no disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue en DGX Spark o Jetson Thor: el formato NVFP4 esta pensado para GPUs Blackwell de memoria unificada; con `--gpu-memory-utilization 0.75` se reserva espacio para el host, lo que permite ejecutar un MoE de 56,8 mil millones de parametros en equipos de escritorio de gama alta.
- Servicio de inferencia con vLLM en produccion: la configuracion documentada (`--kv-cache-dtype nvfp4`, `--reasoning-parser qwen4`) permite levantar un endpoint compatible con la API de OpenAI para aplicaciones de chat con razonamiento.
- Asistentes multimodales: al conservar el codificador de vision en BF16, puede emplearse en tareas de pregunta-respuesta sobre imagenes, extraccion de datos de documentos escaneados o descripcion de capturas.
- Razonamiento matematico y STEM: su rendimiento en GSM8K (97,67) lo hace adecuado para tutoria automatica, verificacion de calculos o generacion de problemas resueltos paso a paso.
- Evaluacion de alineacion y seguridad: la model card reporta una tasa de rechazo del 74 % frente a 104 prompts daninos, superior al 63,5 % del BF16, lo que resulta util en filtros de contenido o moderacion.
- Investigacion sobre cuantizacion: la divergencia KL de 0,2309 nats frente a BF16 y las metricas por tarea sirven como referencia para estudiar el impacto de W4A4 en modelos MoE multimodales.
- Prototipado con coste reducido: los 36,1 GB de pesos permiten iterar en una sola GPU Blackwell de 48-80 GB en lugar de requerir el despliegue BF16 completo.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con vLLM en una H100 emulando cuantizacion de activaciones NVFP4 (W4A4), KV cache NVFP4 y decodificacion greedy, sobre las primeras 300 muestras de cada tarea:

| Modelo | GSM8K (CoT) | MMLU-Pro | IFEval | Refusal % |
|---|---|---|---|---|
| BF16 (base) | 98,0 | 82,98 | 78,0 | 63,5 |
| NVFP4-Mixed-NVFP4PLE | 97,67 | 82,07 | 79,33 | 74,0 |
| Delta | -0,3 | -0,9 | +1,3 | +10,5 |

Divergencia KL frente a BF16 (top-k, 300 prompts): 0,2309 nats.

## Requisitos de hardware

- VRAM estimada: unos 36,1 GB solo para pesos; hay que sumar el KV cache y las activaciones, por lo que en la practica se recomienda un minimo de 48 GB.
- GPUs objetivo: arquitectura Blackwell, incluyendo DGX Spark (GB10), Jetson Thor y GPUs de centro de datos Blackwell. La evaluacion se realizo en H100 con emulacion de NVFP4.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 (Ada Lovelace) ni con generaciones anteriores, ya que NVFP4 esta orientado a Blackwell.
- Despliegue: vLLM con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--tokenizer-mode qwen4` y `--reasoning-parser qwen4`.
- Memoria unificada: en GB10 y Thor se recomienda `--gpu-memory-utilization 0.75` para dejar margen al sistema anfitrion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 56,8 mil millones | no disponible | BF16 safetensors | apache-2.0 | Referencia de calidad; mayor huella de memoria |
| Este modelo (NVFP4/FP8 mixto) | 56,8 mil millones | no disponible | safetensors NVFP4/FP8 | apache-2.0 | 36,1 GB, pensado para vLLM en Blackwell |
| Alternativas de otros MoE cuantizados | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No es un lanzamiento oficial de Qwen: la conversion la realiza un tercero (yeh-cycraft) y no cuenta con el respaldo de los autores del modelo base.
- Dependencia de hardware Blackwell: el formato NVFP4 no es portable a GPUs anteriores sin emulacion, lo que limita su uso en parques existentes.
- Perdida de calidad medible: -0,9 puntos en MMLU-Pro y -0,3 en GSM8K respecto a BF16, con divergencia KL de 0,2309 nats.
- Cambio de comportamiento en rechazos: la tasa de rechazo sube 10,5 puntos (de 63,5 % a 74 %), lo que puede provocar negativas excesivas en consultas legitimas.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad ni de tasas de alucinacion.
- Idiomas soportados: no documentados; se desconoce el comportamiento fuera del ingles.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con ventanas largas sin verificacion previa.
- Licencia: apache-2.0 heredada, pero conviene revisar las condiciones del modelo base antes de un uso comercial.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeh-cycraft/Qwen4-35B-A3B-NVFP4-Mixed-NVFP4PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
