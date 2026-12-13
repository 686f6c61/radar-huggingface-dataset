# Xylolabs/Qwen3.5-2B-MLX-3bit

## Resumen
Xylolabs/Qwen3.5-2B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen/Qwen3.5-2B de Alibaba Qwen, publicada por Xylolabs para ejecucion en Apple Silicon con memoria limitada. El repositorio contiene unicamente los pesos cuantizados (0,824 GB, 3,49 bits por peso) en `model.safetensors`, listos para `mlx-lm`; no incluye codigo de inferencia propio ni tokenizador adicional. El modelo base tiene 1.881.825.088 parametros reales (2B nominales) y una arquitectura hibrida de atencion lineal Gated DeltaNet combinada con atencion completa con compuertas, mas un encoder de vision.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de la familia Qwen3.5 en equipos Apple con 8 GB de memoria unificada, algo inviable con los pesos BF16 originales; por otro, documenta el compromiso de precision que impone bajar de 4,5 bits por peso. La cuantizacion se realizo con un esquema de mapa de precision mixto (4/3 bits en atencion y capas sensibles, 3 bits en proyecciones MLP, 6 bits en embeddings y cabeza LM, RMSNorm en BF16) mediante OBS de Hessiano completo en dos pasadas y reconstruccion por bloques.

El modelo conserva la licencia Apache 2.0 del original, lo que facilita su uso comercial, aunque la degradacion medida frente a BF16 es notable: la concordancia top-1 cae al 75,69 % en WikiText-2 y al 69,39 % en el conjunto held-out. Es, por tanto, una opcion para prototipado y despliegue en hardware restringido, no para tareas que exijan fidelidad alta al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con vision encoder: Gated DeltaNet (atencion lineal) + Gated Attention, capas FFN con compuertas |
| Parametros totales | 1.881.825.088 (2B nominales) |
| Parametros activos | no disponible (el modelo base no se describe como MoE en la informacion disponible) |
| Longitud de contexto | no disponible (la model card se trunca en el campo "Context") |
| Tipos de cuantizacion | 3 bits afines con grupo de 64 y mapa de precision mixto: 4/3 bits en atencion y capas sensibles, 3 bits en MLP, 6 bits en embeddings y LM head, BF16 en RMSNorm |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara soporte de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX cuantizado (`model.safetensors`, 0,824 GB, 3,49 bpw) |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-2B emplea una arquitectura hibrida: 24 capas organizadas en 6 bloques de la forma `3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)`. La Gated DeltaNet usa 16 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 8 cabezas de consulta y 2 de clave/valor con dimension 256 y RoPE de 64 dimensiones. La dimension oculta es 2048, la intermedia del FFN 6144, el vocabulario 248320 tokens con embeddings y LM head atados, y se entrena con multi-token prediction (MTP). El modelo incorpora un encoder de vision con fusion temprana de tokens multimodales.

El entrenamiento del base combina preentrenamiento y postentrenamiento, con RL escalado sobre entornos multiagente y cobertura de 201 idiomas. La cuantizacion de Xylolabs no reentrena el modelo: aplica OBS de Hessiano completo en dos pasadas con reconstruccion por bloques sobre los pesos BF16 del commit `15852e8c1636`, y evalua la divergencia KL frente a BF16 con `step=1024` sobre tres conjuntos (WikiText-2, chat y held-out). No se detalla en la informacion disponible el numero de tokens de calibracion ni la composicion exacta del dataset de calibracion.

## Capacidades
- Generacion de texto y conversacion multi-turno, con soporte de plantilla de chat heredada del modelo base.
- Razonamiento, codigo y matematicas, segun las capacidades declaradas para la familia Qwen3.5.
- Comprension visual: el modelo base integra encoder de vision con fusion temprana; la cuantizacion MLX conserva la arquitectura, aunque no se documenta en esta ficha la calidad de la rama visual tras cuantizar.
- Tool calling y function calling, soportados por el modelo base.
- Razonamiento multi-paso y uso en agentes, con modo de pensamiento (etiquetas think) heredado de Qwen3.5.
- Capacidades multilingues amplias (201 idiomas y dialectos en el base).
- Prediccion multi-token (MTP) entrenada en el base, util para decodificacion especulativa.

## Casos de uso
- Prototipado en Mac con 8 GB de memoria unificada: cargar el modelo con `mlx_lm` para validar prompts, plantillas de chat y flujos de agente antes de pasar a un formato de mayor precision o a un servidor con GPU.
- Asistentes locales de bajo consumo: desplegar un chatbot en un MacBook Air o Mac mini para tareas de resumen, clasificacion y redaccion donde la latencia importa mas que la fidelidad exacta al BF16.
- Generacion de codigo en entornos de desarrollo locales: usar el modelo como autocompletado o asistente en el IDE con tool calling para consultar documentacion o ejecutar comandos, aceptando la perdida de precision del 3 bits.
- Extraccion de informacion estructurada: procesar lotes de documentos y devolver JSON mediante function calling, con la ventaja de que el modelo cabe en memoria junto con el resto del pipeline.
- Filtrado y enrutado previo: emplear el modelo como clasificador o router de consultas en un sistema mayor, donde el coste por token es minimo y los errores se corrigen en etapas posteriores.
- Educacion y demostraciones: ejecutar ejemplos de razonamiento y vision en portatiles Apple durante talleres o clases sin depender de la nube.
- Evaluacion de tecnicas de cuantizacion: servir como referencia practica para comparar 3, 4, 6 y 8 bits de la misma familia con las metricas KL y top-1 publicadas por el autor.

## Benchmarks y rendimiento
Los datos publicados comparan la cuantizacion con el BF16 del modelo base mediante divergencia KL y concordancia top-1 (`step=1024`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 2,000 | 0,000400 | 98,77 | 0,000457 | 98,88 | 0,000563 | 98,22 | 5/7 |
| Xylolabs MLX 6-bit | 1,530 | 0,003406 | 95,65 | 0,003778 | 96,65 | 0,004244 | 95,57 | 6/7 |
| Xylolabs MLX 4-bit | 1,079 | 0,044418 | 87,91 | 0,044917 | 88,22 | 0,056776 | 86,12 | 6/7 |
| Xylolabs MLX 3-bit | 0,824 | 0,202989 | 75,69 | 0,234034 | 75,14 | 0,286883 | 69,39 | 6/7 |

La variante de 3 bits multiplica por mas de 500 la KL de la de 8 bits y pierde cerca de 23 puntos de concordancia top-1 en WikiText-2; el salto de 4 a 3 bits es el mas costoso de la escala.

## Requisitos de hardware
- VRAM/memoria unificada: al menos 1,5 GB libres para cargar los 0,824 GB de pesos mas el estado de inferencia y la cache KV; en la practica, 4 GB de memoria unificada son suficientes para contextos cortos.
- GPU recomendadas: Apple Silicon con memoria unificada (series M1, M2, M3, M4 y superiores). No es compatible con CUDA sin conversion previa, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada; tambien en Macs con 16 GB ejecutando otras tareas en paralelo.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate`, API Python y servidor compatible con OpenAI), y `mlx-lm.server` para exponer el modelo por HTTP. No se puede cargar directamente en vLLM, TGI o llama.cpp sin reconvertir los pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del chip Apple y del contexto, pero el tamano reducido del modelo favorece el throughput en chips de la serie M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-3bit | 1,88B | no disponible | MLX safetensors 3-bit | Apache 2.0 | 0,824 GB, top-1 75,69 % en WikiText-2 |
| Xylolabs/Qwen3.5-2B-MLX-4bit | 1,88B | no disponible | MLX safetensors 4-bit | Apache 2.0 | 1,079 GB, top-1 87,91 %, mejor equilibrio precision/tamano |
| Xylolabs/Qwen3.5-2B-MLX-6bit | 1,88B | no disponible | MLX safetensors 6-bit | Apache 2.0 | 1,530 GB, top-1 95,65 %, recomendado si hay memoria |
| Qwen/Qwen3.5-2B (BF16) | 1,88B | no disponible | safetensors BF16 | Apache 2.0 | Referencia de maxima fidelidad; requiere ~4 GB y no cabe en Macs de 8 GB con holgura |

## Limitaciones y advertencias
- La cuantizacion a 3 bits degrada la fidelidad de forma significativa: KL de 0,203 en WikiText-2 y concordancia top-1 del 69,39 % en el conjunto held-out frente a BF16. No es adecuada para tareas que exijan respuestas exactas o verificables.
- El autor la etiqueta explicitamente como "below 4.5 bits per weight: for memory-limited use", es decir, una opcion de ultimo recurso cuando la memoria es la restriccion principal.
- Riesgo de alucinacion incrementado por la perdida de precision, especialmente en matematicas, codigo y datos factuales.
- La model card no documenta el numero de tokens de calibracion ni la composicion del dataset de calibracion, lo que limita la reproducibilidad del proceso.
- La informacion sobre longitud de contexto, idiomas y rendimiento en benchmarks estandar no esta disponible en esta ficha; no debe asumirse que el modelo conserva todas las capacidades del base.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base Qwen3.5-2B.
- El formato MLX solo es compatible con Apple Silicon; no se puede desplegar en GPUs NVIDIA sin conversion a otro formato.
- No se han publicado evaluaciones de sesgo ni de seguridad especificas para esta cuantizacion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit/blob/main/BENCHMARKS.md
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
