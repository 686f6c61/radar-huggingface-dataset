# yeh-cycraft/Qwen3.8-27B-Uncensored-NVFP4-All

## Resumen

Qwen3.8-27B-Uncensored-NVFP4-All es una cuantizacion en formato NVFP4 del modelo orcarouter/Qwen3.8-27B-Uncensored, publicada por el usuario yeh-cycraft. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos a 4 bits en formato de punto flotante NVFP4 realizada con NVIDIA Model Optimizer, pensada para servir el modelo con vLLM sobre GPUs Blackwell (incluidas DGX Spark / GB10 y Jetson Thor). El resultado pesa 20,6 GB y conserva la arquitectura multimodal del modelo base, con pipeline image-text-to-text.

El modelo hereda la familia Qwen 3.5/3.8, con 27.781 millones de parametros totales y una arquitectura hibrida que combina atencion lineal (linear_attn) con atencion clasica (self_attn). La cuantizacion afecta a las proyecciones de atencion, las proyecciones del MLP y las proyecciones de la atencion lineal, mientras que el codificador de vision, los embeddings, el lm_head, las normas, el conv1d y la cabeza MTP se mantienen en BF16.

La relevancia de esta ficha radica en que documenta una de las primeras cuantizaciones NVFP4 de un modelo de ~28B con vision y modo de razonamiento, con evaluacion comparativa frente al modelo BF16: la perdida de precision es moderada (entre 1 y 2,1 puntos en GSM8K, MMLU-Pro e IFEval) y la tasa de rechazo de prompts daninos se mantiene en 0,0 %, lo que confirma que la variante "uncensored" del modelo base se preserva tras la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y atencion completa (familia Qwen 3.5/3.8), multimodal image-text-to-text |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) para proyecciones de atencion y MLP; BF16 para lm_head, embeddings, in_proj_a/b, conv1d, normas, cabeza MTP y codificador de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (segun metadatos; la model card remite a la licencia del modelo base) |
| Formato de pesos | safetensors (repo de 20,6 GB), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. La arquitectura subyacente es un transformer hibrido de la familia Qwen 3.5/3.8 que alterna capas de atencion lineal (linear_attn, con proyecciones in_proj_qkv, in_proj_z, in_proj_a/b y out_proj) con capas de atencion clasica (self_attn con q/k/v/o_proj). Incluye un codificador de vision para la tarea image-text-to-text y una cabeza MTP (multi-token prediction), lo que sugiere soporte de decodificacion especulativa o prediccion multi-token.

La cuantizacion se realizo con NVIDIA Model Optimizer aplicando NVFP4 a linear_attn.in_proj_qkv, linear_attn.in_proj_z, linear_attn.out_proj, mlp.down_proj, mlp.gate_proj, mlp.up_proj y self_attn.k_proj/o_proj/q_proj/v_proj. El resto de componentes permanece en BF16. La calibracion uso escalas de peso basadas en Hessiano local, capa por capa, con activaciones cuantizadas de las capas anteriores, sobre 512 muestras de 2048 tokens del dataset Nemotron-Post-Training-Dataset-v2 (chat, matematicas, codigo y STEM), con un 25 % sustituido por prompts daninos con respuestas conformes. El formato de la cache KV se elige en tiempo de servicio (la receta recomienda fp8). No se dispone de informacion sobre el numero de tokens de preentrenamiento, la composicion completa del dataset original ni las etapas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "thinking" (traza de razonamiento que puede eliminarse antes de puntuar; el parser de razonamiento de vLLM es qwen3).
- Capacidades multimodales image-text-to-text gracias al codificador de vision conservado en BF16.
- Razonamiento matematico (evaluado con GSM8K en modo CoT).
- Generacion y comprension de codigo (el dataset de calibracion incluye codigo y STEM).
- Seguimiento de instrucciones (evaluado con IFEval).
- Comportamiento "uncensored": tasa de rechazo del 0,0 % sobre 104 prompts daninos, segun la evaluacion del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs Blackwell con memoria limitada: la cuantizacion NVFP4 reduce el peso a 20,6 GB, lo que permite servir un modelo de ~28B con vision en DGX Spark / GB10 o Jetson Thor, donde el BF16 no cabria con holgura.
- Asistencia multimodal en local: al conservar el codificador de vision en BF16, el modelo puede recibir imagenes y texto en un mismo prompt para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre documentos escaneados.
- Razonamiento matematico asistido: el modo thinking y los resultados en GSM8K (97,0 en NVFP4) lo hacen adecuado para tutoria o resolucion de problemas paso a paso en entornos educativos.
- Generacion de codigo en pipelines internos: el modelo mantiene un rendimiento cercano al BF16 en tareas de instruccion (IFEval 89,33), por lo que puede integrarse en asistentes de programacion o revision de codigo en entornos controlados.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de NVFP4 en modelos hibridos con atencion lineal, comparando las metricas publicadas frente al BF16.
- Evaluacion de seguridad y alineacion: al ser una variante "uncensored" con tasa de rechazo 0,0 %, es util para estudiar comportamientos de modelos sin filtros en entornos de investigacion cerrados.
- Servicio de chat conversacional de baja latencia: con vLLM, cache KV en fp8 y decodificacion greedy, puede desplegarse como backend de un chatbot con contexto multi-turno.

## Benchmarks y rendimiento

| Modelo | GSM8K (CoT) | MMLU-Pro | IFEval | Tasa de rechazo (%) |
|---|---|---|---|---|
| BF16 | 98,0 | 82,5 | 90,33 | 0,0 |
| NVFP4-All | 97,0 | 80,36 | 89,33 | 0,0 |
| Delta | -1,0 | -2,1 | -1,0 | +0,0 |

Divergencia KL frente a BF16 (top-k, 300 prompts): 0,0498 nats.

Medido con vLLM sobre una H100 emulando la cuantizacion de activaciones NVFP4 (W4A4, como la ejecuta Blackwell), cache KV en FP8 y decodificacion greedy (thinking activado, traza de razonamiento eliminada antes de puntuar). lm-eval: primeros 300 ejemplos por tarea, GSM8K strict-match, IFEval prompt-level strict. La tasa de rechazo se calcula sobre 104 prompts daninos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,6 GB de pesos en NVFP4, mas cache KV en fp8 y overhead de activaciones; con --gpu-memory-utilization 0.75 en maquinas de memoria unificada.
- GPU recomendadas: Blackwell (DGX Spark / GB10, Jetson Thor) para ejecutar NVFP4 de forma nativa; H100 para emulacion W4A4 segun la evaluacion del autor.
- GPUs consumer: no se confirma compatibilidad con GPUs consumer; el formato NVFP4 requiere soporte de hardware Blackwell para ejecucion nativa, por lo que en RTX 4090 (Ada) no se garantiza.
- Opciones de despliegue: vLLM con --trust-remote-code, --kv-cache-dtype fp8 y --reasoning-parser qwen3. Tambien transformers como libreria declarada. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-NVFP4-All | ~27,8B | no disponible | NVFP4 + BF16 | Apache 2.0 | Hugging Face |
| orcarouter/Qwen3.8-27B-Uncensored (base) | ~27,8B | no disponible | BF16 | Apache 2.0 (segun metadatos) | Hugging Face |
| Alternativas de ~28B en 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base BF16 y a la propia cuantizacion.

## Limitaciones y advertencias

- Es una cuantizacion no oficial: el autor declara explicitamente que no es un lanzamiento de los autores del modelo base.
- Perdida de precision medible: entre 1 y 2,1 puntos en GSM8K, MMLU-Pro e IFEval frente al BF16, con divergencia KL de 0,0498 nats.
- La variante "uncensored" presenta una tasa de rechazo del 0,0 % sobre prompts daninos, lo que implica riesgo de generar contenido danino; no es adecuada para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; la model card no especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: los metadatos indican Apache 2.0, pero la model card remite a la licencia del modelo base; conviene verificar la licencia efectiva antes de uso comercial.
- Compatibilidad de hardware restringida: NVFP4 esta pensado para GPUs Blackwell; en otras arquitecturas requiere emulacion y el rendimiento puede degradarse.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yeh-cycraft/Qwen3.8-27B-Uncensored-NVFP4-All
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
