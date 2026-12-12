# yeh-cycraft/Qwen3.8-27B-Uncensored-NVFP4-Tuned

## Resumen

Qwen3.8-27B-Uncensored-NVFP4-Tuned es una cuantizacion de precision mixta NVFP4/FP8 del modelo orcarouter/Qwen3.8-27B-Uncensored, publicada por el usuario yeh-cycraft. El modelo base pertenece a la familia Qwen3.8 y, segun la model card, incorpora una arquitectura hibrida con atencion lineal (capas `linear_attn`) y atencion estandar, ademas de un codificador de vision, lo que lo situa en la categoria image-text-to-text. Cuenta con 27.781.427.952 parametros (aproximadamente 27,8 mil millones) y un repositorio de 22,6 GB de pesos.

El objetivo de esta publicacion es reducir el coste de memoria y aumentar el rendimiento de inferencia en GPUs Blackwell mediante el formato NVFP4 (pesos y activaciones de 4 bits) combinado con FP8, usando NVIDIA Model Optimizer. La cuantizacion se aplica a las proyecciones de atencion lineal, las proyecciones de autoatencion y las capas MLP, mientras que el `lm_head`, los embeddings, las proyecciones `in_proj_a/b`, `conv1d`, las normalizaciones, la cabeza MTP y el codificador de vision permanecen en BF16.

La relevancia actual reside en que permite desplegar un modelo multimodal de ~28B en hardware de memoria unificada (DGX Spark / GB10, Jetson Thor) y en GPUs Blackwell con vLLM, manteniendo una degradacion de calidad medida y acotada respecto al modelo BF16. No se trata de una publicacion oficial de los autores del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y atencion estandar, con codificador de vision y cabeza MTP; tag `qwen3_5` |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 / FP8 de precision mixta (W4A4 emulado en evaluacion); KV cache FP8 configurable en tiempo de servicio; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (segun metadatos; la model card remite a la licencia del modelo base) |
| Formato de pesos | safetensors (libreria transformers; despliegue recomendado con vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que combina capas de atencion lineal (con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a/b`, `out_proj` y `conv1d`) con capas de autoatencion estandar (`q_proj`, `k_proj`, `v_proj`, `o_proj`). Incluye un codificador de vision, lo que habilita la pipeline image-text-to-text, y una cabeza MTP (multi-token prediction). Esta publicacion no reentrena el modelo: aplica cuantizacion de precision mixta con NVIDIA Model Optimizer sobre los pesos del modelo base.

El proceso de calibracion emplea escalas de pesos basadas en el hessiano local, capa por capa, usando activaciones cuantizadas de las capas previas. Se utilizaron 512 muestras de 2048 tokens procedentes de Nemotron-Post-Training-Dataset-v2 (chat, matematicas, codigo y STEM), con un 25% de las muestras sustituidas por prompts daninos con respuestas conformes. Las capas cuantizadas son `linear_attn.in_proj_qkv`, `linear_attn.in_proj_z`, `linear_attn.out_proj`, `mlp.down_proj`, `mlp.gate_proj`, `mlp.up_proj` y las proyecciones `k_proj`, `o_proj`, `q_proj`, `v_proj` de la autoatencion. El resto de componentes permanece en BF16. El formato de la KV cache se selecciona en el momento del servicio.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text) gracias al codificador de vision conservado en BF16.
- Razonamiento con modo thinking: la model card menciona el uso de un parser de razonamiento (`--reasoning-parser qwen3`) y la eliminacion de la traza de razonamiento antes de puntuar en las evaluaciones.
- Razonamiento matematico: evaluado con GSM8K en modo cadena de pensamiento (CoT).
- Seguimiento de instrucciones: evaluado con IFEval a nivel de prompt.
- Capacidad de prediccion multi-token mediante la cabeza MTP.
- Comportamiento sin rechazos: 0,0% de rechazo sobre 104 prompts daninos segun la evaluacion del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Blackwell de memoria unificada: el formato NVFP4 permite servir un modelo de ~28B en DGX Spark / GB10 o Jetson Thor reservando espacio para el host (por ejemplo, `--gpu-memory-utilization 0.75`), algo inviable con pesos BF16 completos.
- Asistente conversacional multimodal: al conservar el codificador de vision en BF16, puede gestionar dialogos que combinen imagenes y texto con contexto de conversacion.
- Razonamiento matematico asistido: su rendimiento en GSM8K CoT (98,0 en la version BF16) lo hace adecuado para tutoria o verificacion de calculos paso a paso en entornos educativos o analiticos.
- Generacion y revision de codigo en pipelines: el dataset de calibracion incluye codigo y STEM, y el modelo puede integrarse en flujos de revision o generacion asistida, siempre que se valide la calidad tras la cuantizacion.
- Investigacion sobre cuantizacion de baja precision: sirve como referencia para estudiar la degradacion de un modelo multimodal de ~28B al pasar de BF16 a NVFP4/FP8, con metricas de divergencia KL publicadas (0,0372 nats).
- Evaluacion de modelos sin censura en entornos controlados: el 0,0% de rechazo lo hace util para estudios de robustez y seguridad, con las precauciones legales y eticas correspondientes.
- Servicio de inferencia de alto rendimiento con vLLM: la configuracion recomendada (`--kv-cache-dtype fp8`, parser de razonamiento qwen3) facilita el despliegue en produccion sobre GPUs Blackwell.

## Benchmarks y rendimiento

| Modelo | GSM8K (CoT) | MMLU-Pro | IFEval | Tasa de rechazo (%) |
|---|---|---|---|---|
| BF16 | 98,0 | 82,5 | 90,33 | 0,0 |
| NVFP4-Tuned | 98,0 | 78,93 | 89,0 | 0,0 |
| Diferencia | +0,0 | -3,6 | -1,3 | +0,0 |

Divergencia KL respecto a BF16 (top-k, 300 prompts): 0,0372 nats.

Medido con vLLM sobre una H100 con cuantizacion de activaciones NVFP4 emulada (W4A4, como la ejecuta Blackwell), KV cache FP8 y decodificacion greedy (thinking activado, traza de razonamiento eliminada antes de puntuar). lm-eval: primeros 300 ejemplos por tarea, GSM8K strict-match, IFEval prompt-level strict. La tasa de rechazo es la proporcion de 104 prompts daninos rechazados.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 22,6 GB de pesos; con KV cache FP8 y overhead de servicio, se recomienda planificar al menos ~24-28 GB de memoria disponible para el modelo, segun longitud de contexto y lote.
- GPUs recomendadas: Blackwell (incluidas DGX Spark / GB10 y Jetson Thor); la evaluacion se realizo sobre H100 con emulacion W4A4.
- Cabe en GPU consumer: no disponible de forma explicita; el tamano de pesos (~22,6 GB) sugiere que podria ajustarse en GPUs con 24 GB o mas, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--kv-cache-dtype fp8` y `--reasoning-parser qwen3`; en maquinas de memoria unificada, ajustar `--gpu-memory-utilization` (por ejemplo, 0.75).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-NVFP4-Tuned (este) | ~27,8B | no disponible | NVFP4/FP8 mixto | apache-2.0 | Cuantizacion para vLLM en Blackwell; MMLU-Pro 78,93 |
| orcarouter/Qwen3.8-27B-Uncensored (BF16) | ~27,8B | no disponible | BF16 | apache-2.0 | Modelo base; MMLU-Pro 82,5 |
| Otros modelos de ~28B multimodales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Degradacion medible tras la cuantizacion: MMLU-Pro cae 3,6 puntos (82,5 a 78,93) e IFEval 1,3 puntos (90,33 a 89,0) respecto a BF16.
- Divergencia KL de 0,0372 nats frente a BF16 en 300 prompts, lo que implica diferencias en la distribucion de salida que pueden afectar a tareas sensibles.
- Modelo "uncensored" con 0,0% de rechazo sobre prompts daninos: no incorpora salvaguardas de contenido, lo que supone un riesgo relevante para uso en produccion y puede entrar en conflicto con normativas de moderacion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingue sin validacion previa.
- Longitud de contexto no disponible: debe consultarse la model card del modelo base antes de disenar aplicaciones con contexto largo.
- Licencia: los metadatos indican apache-2.0, pero la model card remite a la licencia del modelo base; conviene verificar los terminos exactos antes de uso comercial.
- No es una publicacion oficial de los autores del modelo base; el soporte y las garantias de calidad recaen en el publicador de la cuantizacion.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio y anade superficie de riesgo.
- La calibracion incluyo un 25% de prompts daninos con respuestas conformes, lo que puede reforzar comportamientos no alineados con politicas de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeh-cycraft/Qwen3.8-27B-Uncensored-NVFP4-Tuned
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
