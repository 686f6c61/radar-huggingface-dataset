# yeh-cycraft/Qwen4-35B-A3B-abliterated-NVFP4-Mixed-Tuned

## Resumen

Qwen4-35B-A3B-abliterated-NVFP4-Mixed-Tuned es una cuantizacion de precision mixta NVFP4/FP8 del modelo orcarouter/Qwen4-35B-A3B-abliterated, publicada por el usuario yeh-cycraft. Se trata de un derivado no oficial: el autor de la ficha no es el desarrollador original del modelo base. El objetivo es reducir el peso de los pesos (36,3 GB en el repositorio) para servir el modelo con vLLM sobre GPUs Blackwell, incluidas plataformas de memoria unificada como DGX Spark (GB10) y Jetson Thor.

El modelo conserva la arquitectura MoE del base (etiqueta qwen4_moe) con capacidades multimodales de imagen a texto (pipeline image-text-to-text) y un modo de razonamiento explicito, segun el parser qwen4 referenciado en las instrucciones de servicio. La cuantizacion se realizo con NVIDIA Model Optimizer, manteniendo en BF16 los componentes sensibles (router gates, conv1d, lm_head, cabeza MTP, codificador de vision, indexador de atencion dispersa y hyper-connections) y aplicando FP8 o NVFP4 al resto.

La relevancia actual es practica: permite ejecutar un modelo de gran tamano con cuantizacion de activaciones a 4 bits (W4A4) en hardware Blackwell, con una degradacion medida muy pequena frente al BF16 en las tareas evaluadas. La licencia declarada es apache-2.0, heredada del modelo base, aunque el autor remite a la ficha del base para los terminos exactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con atencion lineal, atencion dispersa con indexador, hyper-connections y cabeza MTP |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y FP8 en mezcla; KV cache configurable en tiempo de servicio (nvfp4 en el ejemplo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (segun tags; el autor remite al modelo base) |
| Formato de pesos | safetensors (libreria transformers, compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del base orcarouter/Qwen4-35B-A3B-abliterated, no un entrenamiento nuevo. La arquitectura subyacente combina un backbone MoE con componentes de atencion lineal (linear_attn) y atencion dispersa con indexador, ademas de hyper-connections y una cabeza MTP (multi-token prediction). El pipeline declarado es image-text-to-text, por lo que incluye un codificador de vision que se mantiene en BF16.

La cuantizacion se realizo con NVIDIA Model Optimizer aplicando FP8 a las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj), a las proyecciones del experto compartido (down_proj, gate_proj, up_proj) y a las proyecciones de atencion lineal (in_proj_qkv, in_proj_z, out_proj), con mezcla FP8/NVFP4 en estas ultimas. Los expertos del MoE (mlp.experts) y el ngram_embedding de PLE se cuantizaron a NVFP4. El resto de componentes permanece en BF16. La calibracion uso escalas de peso local-Hessian capa por capa con activaciones cuantizadas de las capas previas, sobre 512 muestras de 1024 tokens del dataset Nemotron-Post-Training-Dataset-v2 (chat, matematicas, codigo y STEM), con un 25 por ciento sustituido por prompts daninos con respuestas conformes. No se detalla el entrenamiento original del modelo base (numero de tokens, composicion del dataset ni etapas de RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento explicito (thinking), con parser de razonamiento qwen4 en vLLM.
- Procesamiento de imagen a texto: el pipeline declarado es image-text-to-text e incluye codificador de vision.
- Razonamiento matematico y de codigo, segun las tareas de evaluacion reportadas (GSM8K, MMLU-Pro).
- Seguimiento de instrucciones, medido con IFEval.
- Comportamiento "abliterated": el modelo base ha sido modificado para reducir rechazos ante prompts daninos, con una tasa de rechazo medida del 1,9 por ciento frente al 2,9 por ciento del BF16.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs Blackwell con vLLM: el formato NVFP4/FP8 esta pensado para servir el modelo en hardware Blackwell, incluida memoria unificada (GB10, Thor), reduciendo el peso frente al BF16 y aprovechando la cuantizacion de activaciones W4A4.
- Evaluacion de razonamiento matematico: el modelo mantiene un GSM8K (CoT) de 98,33 en la version cuantizada, por lo que es adecuado para pipelines de resolucion de problemas matematicos con traza de razonamiento.
- Tareas de conocimiento general y profesional: con MMLU-Pro de 82,33, sirve para clasificacion, respuesta a preguntas y tareas de dominio que requieran conocimiento amplio.
- Seguimiento de instrucciones en produccion: el IFEval de 80,67 lo hace util para asistentes que deban respetar formatos y restricciones estrictas.
- Procesamiento multimodal imagen-texto: al conservar el codificador de vision en BF16, puede emplearse en tareas de descripcion de imagenes o extraccion de informacion visual, aunque no se detallan capacidades concretas.
- Experimentacion con modelos "abliterated": util para investigadores que estudien el comportamiento de modelos con rechazos reducidos, con la advertencia de los riesgos asociados.
- Servicio en entornos de memoria unificada: con la recomendacion de `--gpu-memory-utilization 0.75`, encaja en dispositivos como DGX Spark o Jetson Thor para inferencia local.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos con vLLM en una H100 con cuantizacion de activaciones NVFP4 emulada (W4A4), KV cache NVFP4 y decodificacion greedy (thinking activado, traza de razonamiento eliminada antes de puntuar). lm-eval: primeras 300 muestras por tarea, GSM8K strict-match, IFEval prompt-level strict.

| Modelo | GSM8K (CoT) | MMLU-Pro | IFEval | Refusal % |
|---|---|---|---|---|
| BF16 | 97,67 | 82,19 | 81,0 | 2,9 |
| NVFP4-Mixed-Tuned | 98,33 | 82,33 | 80,67 | 1,9 |
| Delta | +0,7 | +0,1 | -0,3 | -1,0 |

Divergencia KL frente a BF16 (top-k, 300 prompts): 0,1983 nats.

## Requisitos de hardware

- Peso del repositorio: 36,3 GB de pesos cuantizados.
- VRAM estimada para inferencia: no disponible de forma explicita; el peso de los pesos (36,3 GB) mas KV cache y overhead debe caber en memoria. En memoria unificada se recomienda `--gpu-memory-utilization 0.75`.
- GPU recomendadas: Blackwell (incluidas DGX Spark / GB10 y Jetson Thor) para aprovechar NVFP4 de forma nativa; el autor midio en H100 con NVFP4 emulado.
- Cabe en GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 u otras consumer.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--tokenizer-mode qwen4` y `--reasoning-parser qwen4`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (NVFP4-Mixed-Tuned) | 56,8B totales | no disponible | 98,33 | 82,33 | apache-2.0 | Hugging Face |
| Base BF16 (orcarouter/Qwen4-35B-A3B-abliterated) | no disponible | no disponible | 97,67 | 82,19 | apache-2.0 (segun base) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica comparacion posible es contra el modelo base en BF16.

## Limitaciones y advertencias

- Es una cuantizacion no oficial: el autor no es el desarrollador del modelo base y no se trata de un lanzamiento oficial.
- El caracter "abliterated" reduce los rechazos ante prompts daninos (1,9 por ciento de rechazo en 104 prompts), lo que implica un riesgo elevado de generar contenido danino o inapropiado; no es apto para produccion sin filtros adicionales.
- Riesgo de alucinacion: no se reportan evaluaciones de veracidad ni de calibracion.
- La cuantizacion introduce una divergencia respecto al BF16 (KL de 0,1983 nats) y una ligera caida en IFEval (-0,3), por lo que puede haber degradacion en tareas no evaluadas.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Longitud de contexto no documentada.
- La licencia apache-2.0 se declara en los tags, pero el autor remite a la ficha del modelo base; conviene verificar los terminos exactos antes de uso comercial.
- Requiere hardware Blackwell para aprovechar NVFP4 de forma nativa; en otras GPUs la cuantizacion se emula y el rendimiento puede diferir.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yeh-cycraft/Qwen4-35B-A3B-abliterated-NVFP4-Mixed-Tuned
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
