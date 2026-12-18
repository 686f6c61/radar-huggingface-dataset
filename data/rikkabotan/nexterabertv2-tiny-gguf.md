# RikkaBotan/NexteraBERTv2-tiny-gguf

## Resumen

NexteraBERTv2-tiny-gguf es la version cuantizada en formato GGUF del modelo encoder RikkaBotan/NexteraBERTv2-tiny, un transformer de tipo BERT con cabeza de masked language modeling (MLM) desarrollado por RikkaBotan, investigador independiente japones. El modelo base cuenta con 34.239.954 parametros y esta orientado a tareas de fill-mask en ingles, es decir, predecir tokens enmascarados dentro de una secuencia.

La relevancia de esta publicacion radica en que distribuye los pesos en el contenedor GGUF con los formatos de cuantizacion de ggml (los mismos que usa llama.cpp), pero la arquitectura no es reconocida por llama.cpp, por lo que no carga en `llama-server` ni en `llama-embedding`. En su lugar, los ficheros se cargan mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch. Cada fichero es autocontenido: incluye pesos, hiperparametros, tokenizer y cabeza del modelo.

El repositorio ocupa 0,4 GB y ofrece seis variantes de cuantizacion, desde F32 sin cuantizar (134,0 MiB) hasta Q4_K_M (29,0 MiB), con una degradacion medida muy contenida respecto al modelo fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo BERT con cabeza de masked language modeling (MLM) |
| Parametros totales | 34.239.954 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml), cargable mediante NexteraBERTv2.cpp |

Tamano de cada fichero:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---|---:|
| `NexteraBERTv2-tiny-F32.gguf` | F32 | sin cuantizar | 134,0 MiB |
| `NexteraBERTv2-tiny-F16.gguf` | F16 | media precision | 69,2 MiB |
| `NexteraBERTv2-tiny-Q8_0.gguf` | Q8_0 | 8 bits | 38,8 MiB |
| `NexteraBERTv2-tiny-Q6_K.gguf` | Q6_K | 6 bits | 38,8 MiB |
| `NexteraBERTv2-tiny-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 30,7 MiB |
| `NexteraBERTv2-tiny-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 29,0 MiB |

## Arquitectura y entrenamiento

Se trata de un encoder transformer con cabeza MLM, en la linea de BERT, con 34,2 millones de parametros. La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto, por lo que esos datos figuran como no disponibles. Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de ajuste como RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Los ficheros se generan con NexteraBERTv2.cpp y se cargan descomprimiendo los pesos al modelo PyTorch original.

## Capacidades

- Relleno de mascaras (fill-mask / masked language modeling) en ingles: predice el token enmascarado a partir del contexto.
- Codificacion de secuencias: al ser un encoder, produce representaciones contextuales de tokens utiles para tareas downstream.
- Evaluacion de modelos de lenguaje enmascarado: permite comparar la fidelidad de la cuantizacion frente al modelo fp32.
- Inferencia en CPU o GPU con requisitos de memoria muy reducidos gracias a las variantes de 4 a 8 bits.
- No dispone de generacion autoregresiva de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- Soporte multilingue limitado al ingles segun los metadatos del modelo.

## Casos de uso

- Relleno de huecos en textos en ingles: el modelo predice el token enmascarado en frases como "The capital of France is [MASK]", lo que resulta util en tareas de completado asistido y correccion de texto.
- Prototipado de pipelines NLP en entornos con poca memoria: las variantes Q4_K_M (29,0 MiB) y Q5_K_M (30,7 MiB) permiten ejecutar el encoder en equipos modestos o contenedores con limites estrictos de RAM.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas de acuerdo y coseno frente al modelo fp32, lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto de Q8_0, Q6_K, Q5_K_M y Q4_K_M en un encoder pequeno.
- Extraccion de representaciones para clasificacion de texto: las salidas del encoder pueden alimentar clasificadores de sentimiento, deteccion de spam o etiquetado de temas en ingles.
- Educacion y experimentacion con formatos GGUF: sirve para estudiar el contenedor GGUF y los formatos de cuantizacion ggml en una arquitectura distinta de las que soporta llama.cpp.
- Investigacion sobre encoders ligeros: con 34,2 millones de parametros, es adecuado para experimentos academicos que requieren iteraciones rapidas y bajo coste computacional.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo fp32, evaluadas sobre 1370 ejemplos de validacion (posiciones enmascaradas). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Fichero | MLM top-1 | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 39,34 | - | - |
| F32 | 39,34 | 100,00 | 1,0000 |
| F16 | 39,34 | 99,93 | 1,0000 |
| Q8_0 | 39,71 | 98,03 | 0,9999 |
| Q6_K | 39,71 | 98,03 | 0,9999 |
| Q5_K_M | 40,29 | 92,85 | 0,9992 |
| Q4_K_M | 39,85 | 92,41 | 0,9988 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, SQuAD u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 29,0 MiB (Q4_K_M) y 134,0 MiB (F32) solo para los pesos; el overhead de PyTorch y del tokenizer es adicional pero reducido.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 2 GB o menos de VRAM, e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090, etc.), asi como en Apple Silicon.
- Opciones de despliegue: no es compatible con llama.cpp (`llama-server`, `llama-embedding`) ni, por extension, con Ollama o TGI, porque llama.cpp no reconoce la arquitectura. La carga se realiza con `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-tiny-gguf | 34,2 M | No disponible | GGUF (carga via NexteraBERTv2.cpp) | MIT | Encoder MLM en ingles, 6 cuantizaciones |
| NexteraBERTv2-tiny (base) | 34,2 M | No disponible | PyTorch | MIT | Version original sin cuantizar |
| BERT-tiny (Google) | ~4,4 M | 512 tokens | PyTorch, TF | Apache 2.0 | Encoder MLM en ingles, referencia clasica |
| DistilBERT-base | ~66 M | 512 tokens | PyTorch, ONNX | Apache 2.0 | Encoder MLM en ingles, mas grande |

La comparativa con BERT-tiny y DistilBERT-base se ofrece como referencia de categoria (encoders MLM en ingles); no se dispone de datos de rendimiento de NexteraBERTv2-tiny frente a ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros GGUF no cargan en llama.cpp, Ollama ni TGI: requieren el script de carga de NexteraBERTv2.cpp, lo que limita su integracion en stacks de despliegue estandar.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Al ser un modelo de 34,2 millones de parametros, su calidad en tareas complejas de comprension del lenguaje es limitada en comparacion con encoders de mayor tamano.
- La metrica MLM top-1 ronda el 39-40 sobre los ejemplos de validacion, lo que indica un rendimiento modesto en la tarea de prediccion de tokens enmascarados.
- Riesgo de alucinacion en el sentido de predicciones plausibles pero incorrectas en posiciones enmascaradas; no es un modelo generativo, por lo que el riesgo se limita a tareas de fill-mask.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en produccion ni validacion externa.
- No se dispone de informacion sobre sesgos del modelo ni sobre la composicion de los datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny
- Proyecto NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil X (Twitter) del autor: https://twitter.com/peony__snow
