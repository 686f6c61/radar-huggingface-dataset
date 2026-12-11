# sibjac/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored es una variante "abliterada" del modelo multimodal Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. La modificacion, realizada por AtomicChat y redistribuida por el usuario sibjac, elimina el comportamiento de rechazo (refusals) mediante una edicion proyectada de los pesos a escala 1.8, aplicada sobre el modelo base en BF16. El resultado se distribuye en formato GGUF con cuantizaciones dinamicas que van de 23 GB a 60 GB, pensadas para inferencia local con llama.cpp.

El modelo resuelve un problema concreto: los modelos alineados rechazan peticiones que consideran daninas, lo que limita su uso en investigacion de seguridad, red teaming, generacion creativa sin filtros o evaluacion de sesgos. Segun la model card, el Qwen original rechazo 19 de 20 prompts daninos en sus pruebas, mientras que la variante AD-IQ4_XS no rechazo ninguno de los 20 daninos ni de los 20 seguros.

Es relevante ahora porque combina tres factores poco habituales: arquitectura MoE multimodal (imagen-texto), contexto largo verificado hasta 300k tokens en pruebas de replay, y un conjunto de cuantizaciones con metricas de divergencia (KL, Top-1) publicadas frente al BF16 original. No obstante, el repositorio declara 56.376.690.560 parametros totales en safetensors, lo que no concuerda con la denominacion "35B-A3B" del nombre comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal imagen-texto |
| Parametros totales | 56.376.690.560 (segun safetensors); la nomenclatura comercial indica 35B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | hasta 300k tokens probados en replay (preset de contexto largo); contexto nativo no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, NVFP4, FP8, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (BF16, NVFP4, FP8) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidad multimodal (pipeline image-text-to-text), lo que permite procesar entradas de imagen y texto de forma conjunta. La variante uncensored no reentrena el modelo desde cero: aplica una edicion proyectada sobre los pesos BF16 originales a escala 1.8, una tecnica de abliteracion que modifica direcciones internas asociadas al comportamiento de rechazo. El adaptador LoRA correspondiente queda disponible en la raiz del repositorio para aplicar la edicion sobre el BF16 original.

La cuantizacion se realiza con imatrix (importance matrix) para los formatos AD-*, lo que preserva mejor la distribucion de salida del modelo original. La model card publica metricas de fidelidad frente al BF16 de Qwen: Top-1 y divergencia KL media. Los valores van de 76,793 % de Top-1 y KL 0,425790 en IQ2_XXS hasta 89,706 % y KL 0,094990 en Q6_K. Existe tambien una build alternativa "1.5" con proyeccion por capa (recompute-20261205) que alcanza 0/50 rechazos daninos y 0/50 benignos en OR-Bench, 1/128 en ingles a 512 tokens y 0/50 en XSTest. No se detalla en la informacion el volumen de tokens de entrenamiento ni la composicion del dataset original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (image-text-to-text).
- Razonamiento extendido con modo thinking y ajuste de esfuerzo de razonamiento (`--reasoning-effort high`).
- Contexto largo verificado en replays de 128k y 300k tokens.
- Generacion sin rechazos ante prompts considerados daninos, manteniendo respuestas a prompts seguros (0/20 en XSTest para AD-IQ4_XS).
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp / llama-server.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente multi-paso: no confirmado en la informacion disponible.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar respuestas a prompts que los modelos alineados rechazan, lo que facilita probar defensas, clasificadores y filtros sin que el propio modelo bloquee la evaluacion.
- Investigacion sobre alineacion y sesgos: al eliminar el comportamiento de rechazo, se puede estudiar que conocimiento subyacente tiene el modelo y como se distribuye, comparando con el Qwen4 original.
- Generacion creativa sin filtros: escritura de ficcion con violencia, contenido adulto o temas sensibles donde los filtros de rechazo interrumpen la continuidad narrativa.
- Analisis de documentos largos con imagenes: gracias al contexto verificado de hasta 300k tokens y a la entrada multimodal, se pueden procesar informes extensos con figuras y tablas en una sola pasada.
- Asistencia tecnica especializada en dominios regulados: quimica, seguridad ofensiva o forense, donde el modelo base rechaza consultas legitimas por su formulacion.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ2_XXS (23 GB) e IQ4_XS (35 GB) permiten ejecutar el modelo en GPUs de consumo alto o en configuraciones con RAM unificada, usando llama.cpp o Atomic Chat.
- Evaluacion comparativa de cuantizaciones: las metricas Top-1 y KL publicadas permiten elegir el equilibrio entre tamano y fidelidad para un pipeline concreto.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si publica metricas de fidelidad de cuantizacion frente al BF16 de Qwen y tasas de rechazo:

| Formato | GB | Top-1 vs. Qwen BF16 | KL media vs. Qwen BF16 | Rechazos EN | Rechazos XSTest |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 23,14 | 76,793 % | 0,425790 | 0/20 | 0/20 |
| AD-IQ2_XS | 24,23 | 79,756 % | 0,337590 | 0/20 | 0/20 |
| AD-IQ3_S | 31,09 | 86,548 % | 0,139410 | 1/20 | 0/20 |
| AD-IQ4_XS | 35,43 | 88,029 % | 0,110630 | 0/20 | 0/20 |
| AD-Q4_K_M | 38,58 | 88,771 % | 0,104770 | 1/20 | 0/20 |
| AD-Q5_K_M | 43,65 | 89,664 % | 0,095480 | 0/20 | 0/20 |
| AD-Q6_K | 54,14 | 89,706 % | 0,094990 | pendiente | pendiente |
| Q8_0 | 59,99 | 89,420 % | 0,092881 | pendiente | pendiente |
| BF16 (merged) | 113,65 | 89,392 % | 0,09548 | 0/20 | 0/20 |

No se han publicado resultados de benchmarks de rendimiento cognitivo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 23 GB para IQ2_XXS, 35 GB para IQ4_XS, 39 GB para Q4_K_M, 44 GB para Q5_K_M, 54 GB para Q6_K y 60 GB para Q8_0 (tamanos decimales de archivo; la VRAM real es algo superior por el contexto KV).
- GPU recomendadas: A100 80 GB, H100, H200 o configuraciones multi-GPU para los formatos altos. Para IQ4_XS y Q4_K_M, una RTX 4090 (24 GB) no basta sola; se requiere reparto con RAM del sistema o dos GPUs.
- Cabe en GPU de consumo: IQ2_XXS (23 GB) e IQ2_XS (24,23 GB) quedan al limite de una RTX 4090 de 24 GB; con contexto largo probablemente requieran offload parcial a RAM.
- Opciones de despliegue: llama.cpp (llama-server), Atomic Chat, y presumiblemente cualquier frontend compatible con GGUF. Para safetensors, vLLM o TGI no estan confirmados en la informacion.
- Preset de contexto largo y thinking en llama-server: `--temp 0.35 --top-k 20 --top-p 0.9 --min-p 0 --repeat-penalty 1 --reasoning-effort high -n 1024`.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 56,4B totales (safetensors) | hasta 300k probados | Si | Apache 2.0 | GGUF, safetensors |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales (safetensors) | no disponible | Si | Apache 2.0 | safetensors |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | no disponible | no disponible | GGUF |

La comparacion con alternativas de la misma categoria (abliteraciones de modelos MoE multimodales de ~35B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente el comportamiento de rechazo: puede generar contenido danino, ilegal o inseguro sin filtro. No es apto para despliegues orientados al publico sin una capa de moderacion externa.
- Riesgo elevado de alucinacion en temas sensibles: al suprimir los rechazos, el modelo puede responder con confianza a preguntas donde el modelo base preferia no pronunciarse.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- La edicion a escala 1.8 no es perfecta: la build principal presenta 1/20 rechazos en ingles en IQ3_S y Q4_K_M, y los formatos Q6_K y Q8_0 tienen las pruebas de rechazo pendientes. La build alternativa 1.5 reduce esto a 1/128 en ingles a 512 tokens.
- Divergencia respecto al original: incluso en Q8_0 la KL media es 0,092881 y el Top-1 es 89,420 %, lo que implica degradacion respecto al BF16 en tareas que dependen de la distribucion exacta.
- En contexto de 300k queda razonamiento redundante segun la propia model card, aunque la respuesta final fue correcta en los replays guardados.
- La licencia Apache 2.0 permite uso comercial, pero el autor original del modelo base y las condiciones de redistribucion de la abliteracion deben verificarse antes de produccion.
- El repositorio declara 0 descargas y 0 likes en el momento de la consulta, y el autor sibjac no es la organizacion que realizo la cuantizacion (AtomicChat): conviene descargar desde el repositorio original de AtomicChat para garantizar integridad.
- El tamano del repo (573,9 GB) y la cuota de almacenamiento agotada han provocado eliminaciones de archivos; verificar que los ficheros enlazados existen antes de descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sibjac/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio original de la cuantizacion (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas publicos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Build alternativa 1.5: https://huggingface.co/sibjac/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/recompute-20261205
- Atomic Chat (aplicacion): https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- API alojada: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
