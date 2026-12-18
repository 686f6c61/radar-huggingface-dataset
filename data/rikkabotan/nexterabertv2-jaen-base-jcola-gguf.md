# RikkaBotan/NexteraBERTv2-JaEn-base-jcola-gguf

## Resumen

NexteraBERTv2-JaEn-base-jcola-gguf es la distribucion cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-base-jcola, un encoder basado en la arquitectura NexteraBERTv2 afinado para tareas de clasificacion de texto en japones e ingles. Lo desarrolla RikkaBotan, investigador independiente japones centrado en procesamiento de lenguaje natural, y se publica bajo licencia CC-BY-SA-4.0.

El modelo resuelve el problema de ejecutar un encoder de clasificacion en entornos con recursos limitados: los ficheros GGUF van desde 112,4 MiB (Q4_K_M) hasta 633,5 MiB (F32), e incluyen pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico contenedor autocontenido. La relevancia practica es que permite desplegar clasificacion Ja/En con una huella de memoria muy reducida y con perdida de precision minima respecto al modelo fp32 original.

Es importante senalar que estos GGUF no son compatibles con llama.cpp: la arquitectura NexteraBERTv2 no esta soportada por `llama-server` ni `llama-embedding`, y deben cargarse mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que desquantiza los pesos a un modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder NexteraBERTv2 (family `nexterabert_v2`) |
| Parametros totales | no disponible (el repo ocupa 1,6 GB y el F32 pesa 633,5 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor ggml) |

Tamano por fichero:

| Fichero | Tipo | Peso | Tamano |
|---|---|---|---|
| `NexteraBERTv2-JaEn-base-jcola-F32.gguf` | F32 | sin cuantizar | 633,5 MiB |
| `NexteraBERTv2-JaEn-base-jcola-F16.gguf` | F16 | media precision | 320,8 MiB |
| `NexteraBERTv2-JaEn-base-jcola-Q8_0.gguf` | Q8_0 | 8 bits | 174,2 MiB |
| `NexteraBERTv2-JaEn-base-jcola-Q6_K.gguf` | Q6_K | 6 bits | 142,5 MiB |
| `NexteraBERTv2-JaEn-base-jcola-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 127,0 MiB |
| `NexteraBERTv2-JaEn-base-jcola-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 112,4 MiB |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, derivado del checkpoint base RikkaBotan/NexteraBERTv2-JaEn-base-jcola, que a su vez es un modelo afinado para clasificacion de secuencias (`sequence-classification`). La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el volumen de tokens de entrenamiento, por lo que esos datos figuran como no disponibles.

La cuantizacion se aplica exclusivamente a los pesos bidimensionales de las capas lineales y a la matriz de embeddings. Las normas, kernels de convolucion, sesgos y demas tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas de un multiplo de 256 pesos; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido: incluye pesos, hiperparametros, tokenizador y cabeza del modelo.

La fidelidad respecto al modelo fp32 original se evalua desquantizando cada fichero y ejecutandolo en el mismo modelo PyTorch, con 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Los resultados muestran una concordancia practicamente total: F32 y F16 alcanzan 100,00 de acuerdo y coseno 1,0000; Q8_0 obtiene 99,80 y 1,0000; Q6_K, 99,60 y 0,9998; Q5_K_M, 100,00 y 0,9995; y Q4_K_M, 100,00 y 0,9987.

## Capacidades

- Clasificacion de texto (tarea principal declarada en el pipeline: `text-classification`).
- Clasificacion de pares de frases: el tokenizador acepta dos cadenas (`tokenizer("first sentence", "second sentence")`), lo que habilita tareas de inferencia textual tipo NLI o similitud.
- Soporte bilingue japones-ingles (ja, en).
- Inferencia con logits directos sobre la cabeza de clasificacion incluida en el GGUF.
- Ejecucion en CPU o GPU via PyTorch tras desquantizacion con el loader de NexteraBERTv2.cpp.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio, al ser un encoder de clasificacion.

## Casos de uso

- Moderacion de contenido en japones e ingles: el modelo puede clasificar comentarios o publicaciones en categorias predefinidas con un coste de memoria de apenas 112-174 MiB en cuantizaciones Q4_K_M o Q8_0, lo que permite desplegarlo en servidores modestos o incluso en el borde.
- Filtrado de spam y abuso en foros bilingues: al soportar pares de frases y clasificacion de secuencia, se puede evaluar la similitud entre un mensaje y patrones conocidos de spam, integrandolo en un pipeline de preprocesado previo a la moderacion humana.
- Clasificacion de tickets de soporte Ja/En: etiquetado automatico de incidencias por categoria (facturacion, tecnico, reclamacion) con un modelo ligero que cabe en cualquier GPU consumer o incluso en CPU.
- Analisis de sentimiento en resenas de producto: la combinacion de japones e ingles permite procesar resenas de marketplaces internacionales con un unico modelo, evitando mantener dos clasificadores separados.
- Enrutamiento de consultas en chatbots: usar el encoder para decidir a que flujo o agente derivar una consulta del usuario antes de invocar un LLM generativo, reduciendo costes de inferencia.
- Investigacion en NLP comparativo Ja/En: el modelo sirve como baseline cuantizado para experimentos de clasificacion de bajo coste, con la ventaja de que la degradacion respecto a fp32 es inferior al 0,2 % en acuerdo en todas las cuantizaciones.
- Clasificacion de documentos en entornos con restricciones de memoria: en despliegues embebidos o contenedores con limites estrictos de RAM, la variante Q4_K_M (112,4 MiB) permite ejecutar inferencia sin GPU dedicada.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al modelo fp32 (500 ejemplos de validacion, posiciones enmascaradas):

| Fichero | Acuerdo con fp32 (%) | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,80 | 1,0000 |
| Q6_K | 99,60 | 0,9998 |
| Q5_K_M | 100,00 | 0,9995 |
| Q4_K_M | 100,00 | 0,9987 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, JGLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 112,4 MiB (Q4_K_M) y 633,5 MiB (F32) para los pesos; el loader desquantiza a PyTorch, por lo que el pico de memoria en ejecucion sera mayor que el tamano del fichero GGUF.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada para este tamano; tambien es viable en CPU.
- Cabe en consumer GPU: si, con amplio margen en practicamente cualquier GPU con al menos 2 GB de VRAM, y en CPU con unos pocos cientos de MiB de RAM.
- Opciones de despliegue: no compatible con llama.cpp (`llama-server`, `llama-embedding`); debe cargarse con `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza a PyTorch. No se mencionan integraciones con vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Alternativas de encoder bilingue Ja/En de tamano similar serian modelos como los derivados de BERT base multilingue o los encoders japoneses tipo Tohoku BERT; sin embargo, no hay datos en la informacion proporcionada que permitan comparar parametros, contexto ni rendimiento con ellos.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-jcola-gguf | no disponible | no disponible | CC-BY-SA-4.0 | Si (6 tipos) |
| Alternativas Ja/En comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los ficheros GGUF no cargan en llama.cpp ni en herramientas basadas en el (`llama-server`, `llama-embedding`): requieren el loader especifico de NexteraBERTv2.cpp.
- La licencia CC-BY-SA-4.0 impone atribucion y compartir bajo la misma licencia; cualquier uso derivado debe respetar esas condiciones, lo que puede ser restrictivo en productos comerciales cerrados.
- El modelo solo cubre japones e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Al ser un encoder de clasificacion, no genera texto ni razona de forma abierta; su uso esta limitado a tareas de clasificacion y similitud.
- No se han publicado datos sobre sesgos, tasas de alucinacion (no aplica en clasificacion, pero si posibles errores de etiquetado) ni evaluaciones en dominios especificos.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesado de documentos largos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La cuantizacion Q5_K_M y Q4_K_M mantienen las proyecciones de salida a 6 bits, lo que puede introducir diferencias sutiles en tareas sensibles a la calibracion de logits.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jcola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jcola
- Proyecto NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
