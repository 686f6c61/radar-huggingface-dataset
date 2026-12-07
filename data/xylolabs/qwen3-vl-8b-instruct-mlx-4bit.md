# Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal Qwen3-VL-8B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba y adaptado para Apple Silicon por Xylolabs. El modelo base combina comprension de texto e imagen dentro de la familia Qwen3-VL, y esta version comprimida reduce el peso de los pesos a 4,72 GB para que pueda ejecutarse en equipos con memoria unificada de 16 GB, como un MacBook Air o un Mac mini.

La relevancia de esta ficha radica en que permite desplegar un modelo vision-lenguaje de 8.190 millones de parametros en hardware de consumo Apple, manteniendo una ventana de contexto de 32K tokens segun la model card del autor. La cuantizacion emplea una mezcla de precisiones (4, 6 y 8 bits) con calibracion Hessian OBS y normas, escalas y sesgos en BF16, lo que busca preservar la fidelidad respecto al modelo de referencia BF16.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para inferencia local en macOS mediante la libreria MLX. No se dispone de informacion sobre los idiomas soportados en la ficha de Hugging Face, aunque el modelo base Qwen3-VL es multilingue por diseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3-VL), cuantizado en MLX |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun la model card del autor) |
| Tipos de cuantizacion | 4 bits mixto (4/6/8 bits, affine g=64) con calibracion Hessian OBS; existe variante de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 4,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer multimodal de la familia Qwen3-VL, disenado para tareas de vision y lenguaje. Esta version concreta no reentrena el modelo, sino que aplica una cuantizacion post-entrenamiento orientada a MLX: una mezcla de precisiones de 4, 6 y 8 bits con agrupacion affine de tamano 64, calibrada mediante el metodo Hessian OBS (Optimal Brain Surgeon), manteniendo normas, escalas y sesgos en BF16. El checkpoint base referenciado es `0c351dd0` de Qwen/Qwen3-VL-8B-Instruct.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que la model card del autor no detalla esos datos. La innovacion tecnica destacable de esta publicacion es la estrategia de cuantizacion mixta y la evaluacion de fidelidad mediante divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y otros idiomas del modelo base (no confirmados en la ficha).
- Comprension de imagenes y tareas vision-lenguaje, heredadas de Qwen3-VL-8B-Instruct.
- Razonamiento y respuesta a instrucciones en formato chat.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado en esta cuantizacion).
- Capacidades de agente y razonamiento multi-paso segun el modelo base (no verificado en esta cuantizacion).
- Ejecucion local en Apple Silicon mediante MLX.

## Casos de uso

- Asistente local en MacBook Air o Mac mini de 16 GB: el modelo cabe en memoria unificada y permite conversaciones con contexto de hasta 32K tokens sin conexion a la nube.
- Analisis de documentos e imagenes en local: al ser multimodal, puede describir capturas, diagramas o fotos en flujos de trabajo personales o de investigacion con requisitos de privacidad.
- Prototipado rapido de aplicaciones de vision-lenguaje: desarrolladores que quieran validar prompts y pipelines en Apple Silicon antes de desplegar en servidores con el modelo BF16.
- Generacion asistida de codigo y explicaciones tecnicas: util para tareas de desarrollo en local cuando no se dispone de GPU dedicada.
- Educacion e investigacion: experimentacion con cuantizacion y evaluacion de fidelidad (KL, top-1) usando la variante de 4 bits frente a la de 8 bits.
- Automatizacion de tareas de oficina en macOS: resumen de documentos, extraccion de informacion de imagenes y redaccion asistida dentro de aplicaciones locales.

## Benchmarks y rendimiento

La model card del autor publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 4,72 GB | 0,021952 | 93,24% | 0,018502 | 94,36% |
| Xylolabs MLX 8-bit | 8,7 GB | 0,0013217 | 97,84% | 0,0011853 | 98,35% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,72 GB de pesos; en la practica se recomienda al menos 16 GB de memoria unificada para contexto de 32K.
- Equipos compatibles segun el autor: MacBook Air, Mac mini, MacBook Pro y Mac Studio con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada.
- Cabe en GPU de consumo Apple Silicon; no esta pensado para GPUs NVIDIA (formato MLX).
- Despliegue mediante la libreria MLX (`mlx_lm.generate`) y ecosistema MLX; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit | 8,19B | 32K | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit | 8,19B | 32K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8,19B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con otras familias de modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce una divergencia media respecto a BF16 (KL de 0,021952 en WikiText-2), con un acuerdo top-1 del 93,24%; la variante de 8 bits es notablemente mas fiel (97,84%).
- No se han publicado evaluaciones de sesgos, alucinacion ni seguridad para esta cuantizacion concreta.
- Los idiomas soportados no estan documentados en la ficha de Hugging Face.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 convencionales.
- Las capacidades de tool calling y agente dependen del modelo base y no han sido verificadas en esta cuantizacion.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Qwen3-VL-8B-Instruct antes de uso comercial.
- El modelo tiene 65 descargas y 0 likes en el momento de la consulta; es una publicacion reciente con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Variante de 8 bits: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
