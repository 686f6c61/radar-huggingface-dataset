# RikkaBotan/NexteraBERTv2-base-qnli-gguf

## Resumen

NexteraBERTv2-base-qnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-base-qnli, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (sequence classification) sobre el corpus QNLI. Lo publica RikkaBotan, un investigador independiente japones, y su proposito es ofrecer el modelo en contenedores GGUF ligeros (desde 90,6 MiB en Q4_K_M hasta 494,6 MiB en F32) manteniendo practicamente intacta la precision del modelo original en fp32.

El modelo tiene 128.751.832 parametros y esta etiquetado para la tarea text-classification en ingles. La relevancia de esta publicacion es doble: por un lado, demuestra que es posible cuantizar encoders BERT-like con los formatos ggml de llama.cpp (Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16, F32) con una caida de exactitud inferior al 0,2 % en la tarea evaluada; por otro, introduce un runtime propio, NexteraBERTv2.cpp, porque llama.cpp no reconoce esta arquitectura y los ficheros no cargan en `llama-server` ni en `llama-embedding`.

Al tratarse de un encoder de clasificacion y no de un modelo generativo, no dispone de ventana de contexto conversacional ni de capacidades de generacion de texto, tool calling o razonamiento multi-paso. Su uso esta acotado a inferencia de clasificacion (por ejemplo, inferencia de relacion textual / NLI) en pipelines de PyTorch tras dequantizar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | 128.751.832 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml; incluye pesos, hiperparametros, tokenizer y cabeza del modelo) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, una variante de arquitectura BERT con 128.751.832 parametros, afinado para clasificacion de secuencias sobre QNLI (inferencia de relacion textual en lenguaje natural). La model card no detalla el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni la longitud maxima de secuencia, por lo que esos datos se consideran no disponibles.

En cuanto al proceso de cuantizacion, solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, kernels de convolucion, sesgos y demas tensores pequenos permanecen en float de 32 bits. Los tipos K (Q4_K_M, Q5_K_M, Q6_K) requieren filas con un numero de pesos multiplo de 256; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Los ficheros son autocontenidos (pesos, hiperparametros, tokenizer y cabeza) y se cargan mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que dequantiza los pesos al modelo PyTorch. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni sobre si se aplico RLHF o DPO.

## Capacidades

- Clasificacion de secuencias de texto en ingles (pipeline text-classification), orientada a tareas tipo QNLI (inferencia de relacion textual).
- Inferencia sobre pares de frases (el tokenizer acepta dos sentencias o una sola).
- Ejecucion en PyTorch tras dequantizar los pesos GGUF mediante NexteraBERTv2.cpp.
- No soporta generacion de texto, tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del modelo.

## Casos de uso

- Clasificacion de pares de frases en pipelines de NLP: el modelo recibe dos sentencias y devuelve logits de clasificacion; es adecuado para tareas de inferencia textual (NLI) en ingles dentro de un servicio de PyTorch.
- Filtrado y enrutado de contenido: al ser un encoder ligero (90,6 MiB en Q4_K_M), puede desplegarse para clasificar rapidamente pares de textos en sistemas de moderacion o enrutado de consultas.
- Evaluacion de calidad de respuestas en sistemas de QA: comparar pregunta y respuesta candidata para detectar si la respuesta se deriva de la pregunta o es contradictoria.
- Deduplicacion semantica de pares de documentos: clasificar si dos fragmentos de texto son equivalentes o contradictorios en corpus en ingles.
- Prototipado en entornos con recursos limitados: la version Q4_K_M (90,6 MiB) permite ejecutar el modelo en CPU o en GPU de gama baja para experimentos de investigacion.
- Integracion en pipelines de anotacion automatica: clasificar pares de oraciones en conjuntos de datos de entrenamiento para generar etiquetas preliminares antes de revision humana.
- Benchmarking de cuantizacion: comparar la exactitud de los distintos formatos GGUF (F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M) frente al modelo fp32 en tareas de clasificacion.

## Benchmarks y rendimiento

La model card publica exactitud y acuerdo con el modelo fp32 sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de fichero | Exactitud | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 93,20 | - | - |
| F32 | 93,20 | 100,00 | 1,0000 |
| F16 | 93,20 | 100,00 | 1,0000 |
| Q8_0 | 93,00 | 99,80 | 0,9999 |
| Q6_K | 93,40 | 99,80 | 0,9994 |
| Q5_K_M | 93,20 | 99,60 | 0,9986 |
| Q4_K_M | 93,00 | 99,00 | 0,9952 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 90,6 MiB (Q4_K_M) y 494,6 MiB (F32) solo para los pesos; el runtime de PyTorch anade overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe en GPU consumer de gama baja (GTX 1050, RTX 3050, etc.) y tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, dado el tamano reducido del modelo.
- Opciones de despliegue: no es compatible con llama.cpp (`llama-server`, `llama-embedding`) porque llama.cpp no reconoce la arquitectura NexteraBERTv2. El despliegue se realiza mediante `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que dequantiza los pesos y ejecuta el modelo en PyTorch. No se dispone de informacion sobre vLLM, TGI, Ollama u otros runtimes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-base-qnli-gguf | 128,75 M | No disponible | Clasificacion de secuencias (QNLI) | cc-by-sa-4.0 | GGUF en Hugging Face |
| NexteraBERTv2-base-qnli (base) | 128,75 M | No disponible | Clasificacion de secuencias (QNLI) | cc-by-sa-4.0 | Pesos originales en Hugging Face |
| BERT-base (referencia generica) | ~110 M | 512 tokens (tipico) | Clasificacion / encoder | Apache 2.0 | Multiples formatos |

La comparativa con BERT-base se ofrece como referencia de categoria (encoder de ~110-130 M de parametros); no se dispone de datos de rendimiento comparativos entre ambos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en clasificacion de secuencias en ingles; no es un modelo generativo y no debe usarse para generacion de texto, chat, tool calling ni agentes.
- No es compatible con llama.cpp ni con `llama-server`/`llama-embedding`; requiere el runtime propietario NexteraBERTv2.cpp para cargar los ficheros GGUF.
- La licencia cc-by-sa-4.0 impone atribucion y compartir bajo la misma licencia las obras derivadas; es necesario revisar las implicaciones para uso comercial y distribucion.
- La model card no detalla la composicion del dataset de entrenamiento, sesgos conocidos ni riesgos de alucinacion (aunque al ser un clasificador, el riesgo de alucinacion se traduce en errores de clasificacion).
- La longitud maxima de contexto no esta documentada, lo que limita el diseno de pipelines que requieran secuencias largas.
- El modelo base y la version cuantizada comparten licencia; cuantizar no cambia los terminos.
- El autor es un investigador independiente; no hay informacion sobre soporte, mantenimiento ni validacion externa del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-qnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-qnli
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
