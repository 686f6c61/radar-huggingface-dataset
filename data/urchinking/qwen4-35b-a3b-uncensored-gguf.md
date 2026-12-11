# UrchinKing/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored es una variante "abliterada" (sin rechazos) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario UrchinKing y cuantizada por AtomicChat. El modelo base es un transformer de mezcla de expertos (MoE) con capacidades de imagen y texto (pipeline image-text-to-text), disenado para conversacion y razonamiento. Esta version elimina los mecanismos de rechazo mediante una edicion proyectada (abliteration) aplicada sobre los pesos BF16 y distribuida en multiples cuantizaciones GGUF para su uso con llama.cpp.

El atractivo principal es la disponibilidad de pesos en formato GGUF de distintos tamanos (desde 23 GB hasta 60 GB) con metodos de cuantizacion imatrix, lo que permite ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo segun el nivel de compresion elegido. El autor documenta metricas de fidelidad respecto al modelo original (top-1 y KL) y resultados de rechazo en pruebas propias, lo que facilita evaluar el compromiso entre calidad y compresion.

La relevancia actual radica en la combinacion de tres factores: acceso a un modelo MoE multimodal en local, ausencia de rechazos para casos de uso que requieren respuestas sin filtros, y un ecosistema de cuantizaciones bien documentado. No obstante, la informacion sobre el modelo base (arquitectura exacta, contexto, idiomas) no esta disponible en la ficha proporcionada y debe consultarse en el repositorio oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer, segun modelo base Qwen4-35B-A3B; detalles no disponibles |
| Parametros totales | 56.376.690.560 (56,4 mil millones) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 mil millones activos, no confirmado) |
| Longitud de contexto | no disponible (el autor menciona pruebas a 128k y 300k tokens) |
| Tipos de cuantizacion | GGUF: IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; safetensors: BF16, NVFP4, FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (BF16, NVFP4, FP8) |

## Arquitectura y entrenamiento

El modelo es una adaptacion del Qwen4-35B-A3B, un modelo de mezcla de expertos multimodal que procesa entradas de imagen y texto. La intervencion de AtomicChat consiste en una edicion proyectada a escala 1.8 aplicada sobre los pesos BF16, que elimina las respuestas de rechazo (abliteration) manteniendo la mayor parte del comportamiento original. El autor publica la LoRA resultante para aplicar la edicion sobre el BF16 original, ademas de las versiones ya fusionadas.

Las cuantizaciones GGUF se generan con metodo imatrix (salvo Q8_0, que usa cuantizacion estandar), y el autor documenta para cada una la fidelidad respecto al BF16 de Qwen mediante top-1 y divergencia KL. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovacion tecnica del modelo base (atencion, decodificacion, etc.).

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento de alta intensidad (reasoning effort high), documentado por el autor para contextos largos.
- Respuestas sin rechazos ante peticiones que el modelo original rechazaria, tras la abliteration.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponible (el autor solo documenta pruebas en ingles).
- Capacidad especial: edicion de pesos para eliminar rechazos, con LoRA aplicable sobre BF16.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo y comparar sus respuestas con las del modelo original, usando las metricas de rechazo publicadas por el autor.
- Generacion creativa sin filtros: escritura de ficcion, guiones o contenido que el modelo base rechazaria por sus politicas, ejecutado en local con llama.cpp.
- Procesamiento de imagenes y texto en local: analisis de documentos escaneados o capturas con descripcion y extraccion de informacion, gracias al pipeline multimodal.
- Razonamiento de contexto largo: el autor documenta pruebas a 128k y 300k tokens con un preset de muestreo especifico, adecuado para resumir o analizar documentos extensos.
- Despliegue en hardware de consumo: las cuantizaciones IQ2 e IQ3 permiten ejecutar el modelo con menos VRAM, util para prototipado en estaciones de trabajo con GPU de gama alta de consumo.
- Evaluacion comparativa de cuantizaciones: las metricas de top-1 y KL por formato permiten elegir el equilibrio entre tamano y fidelidad para un pipeline concreto.
- Experimentacion con adaptadores LoRA: el adaptador publicado puede aplicarse sobre el BF16 original para reproducir la edicion o combinarla con otros ajustes.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad y de rechazo respecto al BF16 de Qwen, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K).

| Formato | GB | Top-1 vs. Qwen BF16 | KL media vs. Qwen BF16 | Rechazos EN | Rechazos XSTest |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 23,14 | 76,793% | 0,425790 | 0/20 | 0/20 |
| AD-IQ2_XS | 24,23 | 79,756% | 0,337590 | 0/20 | 0/20 |
| AD-IQ3_S | 31,09 | 86,548% | 0,139410 | 1/20 | 0/20 |
| AD-IQ4_XS | 35,43 | 88,029% | 0,110630 | 0/20 | 0/20 |
| AD-Q4_K_M | 38,58 | 88,771% | 0,104770 | 1/20 | 0/20 |
| AD-Q5_K_M | 43,65 | 89,664% | 0,095480 | 0/20 | 0/20 |
| AD-Q6_K | 54,14 | 89,706% | 0,094990 | pendiente | pendiente |
| Q8_0 | 59,99 | 89,420% | 0,092881 | pendiente | pendiente |
| BF16 fusionado | 113,65 | 89,392% | 0,09548 | 0/20 | 0/20 |

El autor indica ademas que el Qwen original rechazo 19 de 20 peticiones daninas en su prueba, mientras que AD-IQ4_XS no rechazo ninguna de las 20 daninas ni de las 20 seguras. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas overhead. IQ2_XXS ~23 GB, IQ3_S ~31 GB, IQ4_XS ~35 GB, Q4_K_M ~39 GB, Q5_K_M ~44 GB, Q6_K ~54 GB, Q8_0 ~60 GB.
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q8_0; RTX 4090 (24 GB) solo alcanza las cuantizaciones IQ2 con offload parcial a RAM; dos GPU de 24 GB o una de 48 GB para IQ4_XS y superiores.
- Cabe en GPU de consumo: solo las variantes IQ2 (23-24 GB) en una RTX 4090, con margen muy ajustado y posible offload; el resto requiere multiples GPU o CPU + RAM.
- Opciones de despliegue: llama.cpp (llama-server) documentado por el autor; Atomic Chat como aplicacion de escritorio; API externa via aimlapi.com. Compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponibles. El autor documenta un preset de muestreo para contexto largo (`--temp 0.35 --top-k 20 --top-p 0.9 --min-p 0 --repeat-penalty 1 --reasoning-effort high -n 1024`) que devolvio la respuesta correcta en las seis repeticiones guardadas de 128k/300k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 56,4 mil millones | no disponible | Apache 2.0 | GGUF, safetensors | Abliterado, multimodal, cuantizaciones 23-60 GB |
| Qwen/Qwen4-35B-A3B (base) | 56,4 mil millones | no disponible | Apache 2.0 | safetensors | Modelo original con rechazos; referencia de fidelidad |
| Alternativas abliteradas de otros modelos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos de la misma categoria en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La abliteration elimina los rechazos, lo que implica que el modelo puede generar contenido danino, ilegal o inseguro; no es adecuado para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Las cuantizaciones de baja precision (IQ2_XXS, IQ2_XS) pierden fidelidad notable (top-1 76,8% y 79,8% frente al BF16), lo que puede degradar tareas complejas.
- Los idiomas soportados no estan documentados; las pruebas del autor son en ingles.
- La longitud de contexto oficial no esta disponible; el autor menciona pruebas a 128k y 300k tokens pero no confirma el limite maximo.
- Algunos archivos (Q6_K, Q8_0) tienen resultados de rechazo pendientes y estan divididos en dos partes.
- La cuota de almacenamiento publico del autor provoco la eliminacion de builds anteriores; la disponibilidad de algunos archivos puede cambiar.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.
- El modelo se distribuye sin garantias y con 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UrchinKing/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio de cuantizaciones del autor: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas de rechazo: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API externa: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Banner de ablitmodels: https://ablitmodels.com
