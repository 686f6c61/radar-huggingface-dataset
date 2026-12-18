# RikkaBotan/NexteraBERTv2-small-qqp-gguf

## Resumen

NexteraBERTv2-small-qqp-gguf es una version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-small-qqp, un encoder basado en arquitectura NexteraBERTv2 afinado para clasificacion de secuencias (pipeline text-classification) sobre la tarea QQP (Quora Question Pairs, deteccion de preguntas duplicadas). Lo desarrolla RikkaBotan, investigador independiente japones, y se publica bajo licencia MIT con soporte exclusivo para ingles.

El modelo cuenta con 62.002.200 parametros y se distribuye en seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que van desde 240 MiB hasta 44,2 MiB. Cada fichero GGUF es autocontenido: incluye pesos, hiperparametros, tokenizer y cabeza de clasificacion. La particularidad principal es que estos ficheros no son compatibles con llama.cpp (que no reconoce la arquitectura), sino que se cargan mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.

Su relevancia radica en que permite ejecutar un clasificador de pares de frases con precision casi identica al modelo fp32 original (91,20 de accuracy en 500 ejemplos de validacion) usando ficheros de menos de 50 MiB, lo que facilita su despliegue en entornos con memoria muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder) |
| Parametros totales | 62.002.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, afinado para clasificacion de secuencias sobre QQP. La model card no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni el dataset de entrenamiento o si se aplicaron tecnicas como RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable reside en el proceso de cuantizacion: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Las cuantizaciones de tipo K requieren filas con un multiplo de 256 pesos; el resto de filas usa el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Los ficheros resultantes se descomprimen a PyTorch para su inferencia, de modo que la unica diferencia respecto al modelo original es la cuantizacion.

## Capacidades

- Clasificacion de pares de frases (sequence classification) en ingles, orientada a la tarea QQP de deteccion de preguntas duplicadas.
- Generacion de logits por par de entradas; el tokenizer admite una o dos frases como argumentos.
- Inferencia en modo encoder con posiciones enmascaradas, segun la evaluacion descrita en la model card.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, capacidades de agente, vision ni audio.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Deteccion de preguntas duplicadas en foros y plataformas de preguntas y respuestas: el modelo compara dos preguntas y devuelve la probabilidad de que sean equivalentes, con un accuracy de referencia de 91,20 en validacion.
- Moderacion de contenido duplicado en comunidades: permite agrupar publicaciones repetidas antes de que lleguen a moderacion humana, usando la variante Q4_K_M de 44,2 MiB para ejecucion en CPU.
- Deduplicacion de tickets de soporte: clasifica pares de incidencias para identificar casos ya reportados y reducir el volumen de tickets nuevos.
- Enrutado de consultas en buscadores internos: compara la consulta del usuario con un catalogo de preguntas frecuentes y decide si existe coincidencia semantica.
- Filtrado de pares de entrenamiento para modelos mayores: se usa como clasificador auxiliar para descartar ejemplos duplicados en pipelines de curación de datos.
- Despliegue en dispositivos con memoria restringida: al ocupar entre 44,2 MiB (Q4_K_M) y 240 MiB (F32), es viable en entornos embebidos o contenedores ligeros donde no cabe un modelo mayor.
- Evaluacion comparativa de cuantizaciones: los seis ficheros permiten medir el impacto de cada nivel de cuantizacion sobre la precision, con datos publicados de acuerdo con fp32 entre 99,20 y 100,00.

## Benchmarks y rendimiento

La model card publica resultados de accuracy sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder), comparando cada cuantizacion con el modelo PyTorch fp32:

| Fichero | Accuracy | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 91,20 | - | - |
| F32 | 91,20 | 100,00 | 1,0000 |
| F16 | 91,20 | 100,00 | 1,0000 |
| Q8_0 | 91,60 | 99,60 | 1,0000 |
| Q6_K | 91,20 | 100,00 | 0,9998 |
| Q5_K_M | 91,20 | 99,60 | 0,9989 |
| Q4_K_M | 91,60 | 99,20 | 0,9976 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las variantes; los ficheros pesan entre 44,2 MiB (Q4_K_M) y 240 MiB (F32), por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier tarjeta moderna (RTX 4090, RTX 3060, incluso GPUs integradas).
- Opciones de despliegue: no es compatible con llama.cpp (`llama-server` ni `llama-embedding` no reconocen la arquitectura); se carga mediante `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a PyTorch. No se indica soporte para vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento QQP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-small-qqp-gguf | 62.002.200 | no disponible | 91,20 accuracy (500 ejemplos) | MIT | Hugging Face, GGUF |
| RikkaBotan/NexteraBERTv2-small-qqp | no disponible | no disponible | no disponible | MIT (modelo base) | Hugging Face |
| Otros clasificadores BERT para QQP | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada; la unica alternativa documentada es el modelo base sin cuantizar del que derivan estos ficheros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: al ser un encoder de clasificacion, no genera texto; el riesgo se limita a clasificaciones erroneas en pares de frases ambiguos.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial.
- Caveat importante para produccion: los ficheros GGUF no cargan en llama.cpp ni en herramientas basadas en el; es imprescindible usar el script de carga de NexteraBERTv2.cpp. El modelo tiene 0 descargas y 0 likes en el Hub, por lo que no cuenta con validacion de la comunidad.
- La evaluacion se limita a 500 ejemplos de validacion; no hay datos de rendimiento en conjuntos externos ni en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-qqp-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-qqp
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
