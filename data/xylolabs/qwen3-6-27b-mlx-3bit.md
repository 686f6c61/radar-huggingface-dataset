# Xylolabs/Qwen3.6-27B-MLX-3bit

## Resumen

Qwen3.6-27B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer causal de 27.000 millones de parametros con arquitectura hibrida que combina capas Gated DeltaNet (atencion lineal) y capas Gated Attention clasica, ademas de un codificador de vision en el modelo original. Esta version cuantizada elimina el codificador de vision y la cabeza MTP, dejando unicamente los pesos de lenguaje.

El interes de esta ficha radica en que permite ejecutar un modelo de 27B en entornos con memoria limitada: el repo ocupa 13,4 GB y emplea 3,99 bits efectivos por peso, lo que lo hace viable en equipos Apple Silicon con 16-24 GB de memoria unificada. La cuantizacion se ha calibrado con Full-Hessian Block-OBS, GPTQ intra-bloque y reconstruccion por bloques con group_size=64, una tecnica mas sofisticada que el redondeo simple (RTN).

No obstante, la degradacion respecto al modelo BF16 es notable: la coincidencia top-1 cae al 88,78 % en WikiText-2 y el modelo acierta 6 de 7 respuestas en la comprobacion de respuestas frente a 7/7 de las variantes de 4, 6 y 8 bits. Es, por tanto, una opcion de compromiso para escenarios con restricciones de memoria, no la recomendada cuando hay margen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (Gated DeltaNet + Gated Attention) con FFN; vision encoder omitido en esta cuantizacion |
| Parametros totales | 26.895.993.856 (26,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens (modelo base) |
| Tipos de cuantizacion | 3-bit affine (g64) en proyecciones de atencion y MLP; 6-bit affine (g64) en v_proj e in_proj_{a,b}; 8-bit affine (g64) en embed_tokens y lm_head; normas en bfloat16; 3,99 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards), libreria MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B emplea una arquitectura hibrida con 64 capas organizadas en 16 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). La dimension oculta es 5120, el embedding y la salida LM tienen 248.320 entradas (con padding), y la FFN intermedia alcanza 17.408. Las capas Gated DeltaNet usan 48 cabezas lineales para V y 16 para QK con dimension de cabeza 128; las capas Gated Attention usan 24 cabezas para Q y 4 para KV con dimension 256 y RoPE de 64 dimensiones. Incluye entrenamiento con multiples pasos de MTP (multi-token prediction), aunque la cabeza MTP se ha eliminado en esta cuantizacion.

El modelo original se entreno en dos fases (pre-entrenamiento y post-entrenamiento) e incorpora un codificador de vision, ausente aqui. La model card del modelo base menciona mejoras en codificacion agentica y una opcion de "preservacion del razonamiento" (thinking preservation) que retiene contexto de razonamiento de mensajes historicos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion de Xylolabs se calibro contra la referencia BF16 con step=1024, usando Full-Hessian Block-OBS, GPTQ intra-bloque y reconstruccion por bloques.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general.
- Codificacion agentica: la model card del modelo base destaca manejo de flujos de frontend y razonamiento a nivel de repositorio.
- Preservacion del razonamiento entre mensajes historicos (thinking preservation), util para desarrollo iterativo.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Vision: no disponible en esta cuantizacion (el codificador de vision se ha omitido).
- Tool calling / function calling: no confirmado explicitamente en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: inferido de las mejoras en codificacion agentica del modelo base, aunque sin confirmacion detallada.
- Etiquetas think para modos de razonamiento: no confirmado en la informacion disponible para esta variante.

## Casos de uso

- Desarrollo asistido en equipos Apple Silicon con memoria limitada: ejecutar un modelo de 27B en 13,4 GB permite usar asistentes de codigo locales en Mac con 16-24 GB de memoria unificada, sin depender de la nube.
- Prototipado de agentes de codigo en local: la orientacion del modelo base hacia flujos agenticos y razonamiento de repositorio lo hace adecuado para experimentar con pipelines de edicion de codigo antes de migrar a un despliegue mayor.
- Generacion de texto y redaccion tecnica offline: con contexto de hasta 262.144 tokens, puede procesar documentos largos y mantener coherencia en tareas de resumen o reescritura.
- Evaluacion de tecnicas de cuantizacion: util como referencia practica para comparar el impacto de 3 bits frente a 4, 6 y 8 bits en un mismo modelo, gracias a la tabla de KL y top-1 publicada.
- Chat conversacional de larga duracion: la ventana de contexto extendida permite mantener conversaciones multi-turno con historial amplio, aunque la degradacion de calidad a 3 bits desaconseja usos criticos.
- Investigacion en eficiencia de inferencia: sirve para medir latencia y throughput en MLX con modelos de ~27B cuantizados, comparando con alternativas GGUF en llama.cpp.

## Benchmarks y rendimiento

Resultados de la cuantizacion frente a la referencia Qwen3.6-27B BF16 (step=1024), segun la model card del autor:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Aciertos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,580 | 0,002949 | 98,00 | no disponible | no disponible | 0,001016 | 98,56 | 7/7 |
| Xylolabs MLX 6-bit | 21,856 | 0,005205 | 97,56 | 0,002666 | 98,25 | 0,003258 | 98,03 | 7/7 |
| Xylolabs MLX 4-bit | 15,495 | 0,028544 | 93,56 | no disponible | no disponible | 0,036375 | 94,11 | 7/7 |
| Xylolabs MLX 3-bit | 13,401 | 0,081288 | 88,78 | 0,115968 | 88,80 | 0,114786 | 88,72 | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion en la informacion disponible. La model card del modelo base referencia una imagen de resultados comparativos con Qwen3.5-27B, Qwen3.5-397B-A17B, Gemma4-31B, Claude 4.5 Opus y Qwen3.6-35B-A3B, pero los valores numericos no estan disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM/memoria estimada: 13,4 GB de pesos; con overhead de inferencia, se recomienda al menos 16 GB de memoria unificada o VRAM.
- GPU recomendadas: no disponible de forma especifica; al ser formato MLX, esta orientado a Apple Silicon (M1/M2/M3/M4 con 16 GB o mas). No es compatible directamente con CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16-24 GB de memoria unificada. En GPUs NVIDIA de consumo seria necesario convertir los pesos a otro formato.
- Opciones de despliegue: mlx-lm (libreria oficial de MLX); otros backends requeririan conversion desde safetensors MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-3bit | 26,9B | 262.144 (ext. 1,01M) | Apache 2.0 | MLX safetensors | 3,99 bits efectivos, 13,4 GB |
| Xylolabs/Qwen3.6-27B-MLX-4bit | 26,9B | 262.144 (ext. 1,01M) | Apache 2.0 | MLX safetensors | 15,5 GB, 7/7 aciertos, mejor calidad |
| Qwen/Qwen3.6-27B (BF16) | 27B | 262.144 (ext. 1,01M) | Apache 2.0 | safetensors Transformers | Referencia completa, incluye vision y MTP |
| Qwen3.5-27B | 27B | no disponible | no disponible | no disponible | Generacion anterior, comparado en benchmarks del modelo base |

## Limitaciones y advertencias

- Degradacion de calidad significativa a 3 bits: KL de 0,081 en WikiText-2 frente a 0,029 de la version de 4 bits y 0,005 de la de 6 bits; top-1 del 88,78 % frente al 93,56 % de 4 bits.
- La comprobacion de respuestas acierta 6 de 7 frente a 7/7 de las variantes superiores, lo que indica fallos ocasionales en tareas de respuesta concreta.
- Sin codificador de vision: no puede procesar imagenes, aunque el modelo base si lo soporte.
- Sin cabeza MTP: se pierde la capacidad de prediccion multi-token del modelo original.
- Solo compatible con MLX (Apple Silicon); no es utilizable directamente en CUDA, vLLM, TGI o llama.cpp sin conversion.
- Idiomas soportados no documentados en esta ficha; verificar el comportamiento multilingue antes de usarlo en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion agresiva puede incrementarlo.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de calibracion.
- El autor recomienda explicitamente la version de 4 bits cuando la memoria lo permita; la de 3 bits es para escenarios con restricciones estrictas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante de 4 bits: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-27b
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
