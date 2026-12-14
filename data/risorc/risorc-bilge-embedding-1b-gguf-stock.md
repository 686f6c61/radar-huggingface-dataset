# risorc/risorc-Bilge-embedding-1B-GGUF-stock

## Resumen

risorc-Bilge-embedding-1B-GGUF-stock es una cuantizacion no oficial en formato GGUF del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) disenado para generar representaciones vectoriales de 2048 dimensiones a partir de texto en turco e ingles, orientado a tareas de similitud semantica, busqueda y RAG. No genera texto: convierte pasajes en vectores normalizados L2 comparables mediante similitud coseno.

El modelo base tiene 1.268.058.144 parametros (aproximadamente 1,27 mil millones) y sigue una arquitectura transformer estilo Llama de 16 capas con atencion bidireccional, pooling por media sobre todos los tokens (incluido el token inicial) y normalizacion L2. Su longitud maxima de entrada es de 8192 tokens, aunque las mediciones publicadas se realizaron con textos de hasta 512 tokens.

La relevancia de esta variante concreta radica en que utiliza la etiqueta de tokenizador estandar `llama-bpe` en lugar de la regla `bilge` original, lo que permite cargar los archivos en versiones sin parchear de llama.cpp, Ollama y LM Studio. El repositorio ofrece cuantizaciones desde F16 hasta 2 bits (IQ2_M), con tamanos que van de 2,54 GB a 0,54 GB, lo que facilita el despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama de 16 capas con atencion bidireccional, mean pooling y normalizacion L2 |
| Parametros totales | 1.268.058.144 (aproximadamente 1,27 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens maximos de entrada (mediciones realizadas con hasta 512 tokens) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, Q3_K_M, IQ3_M, Q2_K, IQ2_M |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama y LM Studio) |
| Dimension de salida | 2048 dimensiones, similitud coseno |
| Modelo base | BILGEM-AI/Bilge-embedding-1B |
| Tamano del repositorio | 10,0 GB |
| Libreria | gguf |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base es un transformer de 16 capas estilo Llama que opera con atencion bidireccional: cada token atiende a la totalidad del texto de entrada, a diferencia de los modelos causales. Tras el paso por las capas, se aplica mean pooling sobre todos los tokens (incluido el token especial `<|begin_of_text|>`) y se normaliza el vector resultante con L2, produciendo una representacion de 2048 dimensiones apta para similitud coseno.

Esta variante GGUF-stock es una conversion de formato y cuantizacion de los pesos originales; no se realizo entrenamiento ni fine-tuning adicional. La unica diferencia respecto al repositorio GGUF con tokenizador `bilge` es la etiqueta del tokenizador: los tensores son identicos byte a byte entre ambos repositorios. La regla `llama-bpe` es la mas cercana disponible en llama.cpp sin parches, aunque introduce diferencias en textos con apostrofes (por ejemplo, `Ankara'da`, `Türkiye'nin`, `don't`): segun la model card, 494 de 2694 lineas de prueba (18,337 %) se tokenizan de forma distinta, todas ellas entre las 1351 lineas que contienen apostrofes, lo que supone 1004 tokens adicionales sobre 197 329. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto de 2048 dimensiones para similitud semantica y recuperacion de informacion.
- Extraccion de caracteristicas (feature-extraction) sobre pasajes de hasta 8192 tokens.
- Similitud entre frases (sentence-similarity) mediante similitud coseno.
- Soporte bilingue turco-ingles.
- Capacidad de busqueda semantica, RAG, clasificacion y agrupamiento (clustering) a partir de los vectores generados.
- No es un modelo generativo: no produce texto, no soporta tool calling, ni razonamiento multi-paso, ni agentes, ni vision, ni audio.

## Casos de uso

- Busqueda semantica en corpus turcos: el modelo genera vectores de 2048 dimensiones normalizados L2 que permiten indexar y recuperar documentos por similitud coseno, con soporte de contextos de hasta 8192 tokens para pasajes largos.
- RAG (generacion aumentada por recuperacion) sobre documentacion en turco e ingles: los embeddings alimentan una base vectorial que recupera fragmentos relevantes antes de pasarlos a un modelo generativo, aprovechando el soporte bilingue.
- Clasificacion de textos por similitud a prototipos: calculando el embedding de cada texto y comparandolo con vectores de referencia de cada clase mediante similitud coseno, sin necesidad de entrenar un clasificador supervisado.
- Agrupamiento (clustering) de documentos: los vectores normalizados permiten aplicar tecnicas como k-means sobre grandes colecciones de textos turcos para descubrir temas.
- Deduplicacion y deteccion de near-duplicates: comparando embeddings de pasajes con un umbral de similitud coseno se identifican documentos casi identicos en corpus de gran tamano.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (0,83 GB) o IQ2_M (0,54 GB) permiten ejecutar el modelo en CPU o en GPU de consumo con requisitos de memoria de 1,2 a 1,5 GB, segun las estimaciones de la model card.
- Servicio de embeddings en produccion con llama-server: la model card reporta 100 a 128 textos por segundo en una RTX 5090 con 16 slots paralelos de 1024 tokens, lo que lo hace adecuado para pipelines de ingestion de documentos.

## Benchmarks y rendimiento

La model card incluye comparativas de fidelidad de embeddings respecto a la referencia (token ids del tokenizador HF original) y puntuaciones medias en 11 tareas:

| Pesos | Tokenizacion | cos mean vs referencia | cos min | top-1 | Media (11 tareas) |
|---|---|---:|---:|---:|---:|
| F16 | token ids del tokenizador HF original | 1,00000 | 1,0000 | 99,7 | 75,17 |
| F16 | llama.cpp `bilge` | 1,00000 | 1,0000 | 99,7 | 75,17 |
| F16 | llama.cpp `llama-bpe` (este repo) | 0,99946 | 0,9698 | 95,8 | 75,22 |
| Q4_K_M | token ids del tokenizador HF original | 0,99542 | 0,9906 | 90,5 | 75,10 |
| Q4_K_M | llama.cpp `bilge` | 0,99542 | 0,9906 | 90,5 | 75,10 |
| Q4_K_M | llama.cpp `llama-bpe` (este repo) | 0,99487 | 0,9690 | 88,3 | 75,10 |

Rendimiento por archivo (RTX 5090 con llama-server, 16 slots, 4 hilos cliente, lotes de 16 textos; CPU con Ryzen 9 3900X a 24 hilos):

| Archivo | Tamano (GB) | RAM/VRAM minima estimada | RTX 5090: textos/s | RTX 5090: tokens/s | CPU: textos/s | CPU: tokens/s |
|---|---:|---:|---:|---:|---:|---:|
| F16 | 2,54 | 3,2 GB | 100 | 10 372 | no medido | no medido |
| Q8_0 | 1,35 | 2,1 GB | 113 | 11 708 | 2,2 | 207 |
| Q6_K | 1,05 | 1,7 GB | 101 | 10 490 | no medido | no medido |
| Q5_K_M | 0,94 | 1,6 GB | 113 | 11 718 | no medido | no medido |
| Q4_K_M | 0,83 | 1,5 GB | 119 | 12 326 | 2,9 | 268 |
| Q4_0 | 0,80 | 1,5 GB | 128 | 13 250 | no medido | no medido |
| Q3_K_M | 0,71 | 1,4 GB | 114 | 11 793 | no medido | no medido |
| IQ3_M | 0,68 | 1,4 GB | 119 | 12 381 | no medido | no medido |
| Q2_K | 0,60 | 1,3 GB | 108 | 11 154 | 3,0 | 283 |
| IQ2_M | 0,54 | 1,2 GB | 112 | 11 564 | no medido | no medido |

Segun la model card, la RTX 5090 ejecutaba otras tareas en paralelo y el limite era la ruta de peticion (HTTP + JSON), por lo que las cifras de GPU deben leerse como cota inferior. Un pasaje de 117 tokens tarda aproximadamente 13-15 ms en GPU. La memoria estimada incluye unos 0,7 GB adicionales para buffers de computo con 16 slots de 1024 tokens. No se midio Apple Silicon.

## Requisitos de hardware

- VRAM/RAM estimada: entre 1,2 GB (IQ2_M) y 3,2 GB (F16), incluyendo unos 0,7 GB para buffers de computo con 16 slots de 1024 tokens.
- GPU recomendadas: RTX 5090 (medida en la model card); por tamano, cualquier GPU con 2-4 GB de VRAM es suficiente, incluidas GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, todas las cuantizaciones caben en GPU con 4 GB o mas de VRAM; las variantes Q2_K e IQ2_M caben incluso en 1,5 GB.
- Despliegue: llama.cpp (llama-server con endpoint `/v1/embeddings`), Ollama y LM Studio; la etiqueta `llama-bpe` permite cargar en versiones sin parches.
- CPU: funciona en CPU sin offload de GPU; en un Ryzen 9 3900X (24 hilos) se midieron 2,2-3,0 textos/s y 207-283 tokens/s para Q8_0, Q4_K_M y Q2_K.
- Latencia: aproximadamente 13-15 ms por pasaje de 117 tokens en GPU.
- Throughput en GPU: 100-128 textos/s y 10 372-13 250 tokens/s en RTX 5090 segun el archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| risorc-Bilge-embedding-1B-GGUF-stock | 1,27 B | 8192 tokens | 2048 | tr, en | bilge-community-1.0 | GGUF |
| BILGEM-AI/Bilge-embedding-1B (original) | 1,27 B | 8192 tokens | 2048 | tr, en | bilge-community-1.0 | safetensors (formato original) |
| risorc-Bilge-embedding-1B-GGUF (tokenizador `bilge`) | 1,27 B | 8192 tokens | 2048 | tr, en | bilge-community-1.0 | GGUF |

No se dispone de datos de benchmarks frente a otros modelos de embeddings de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta creada, probada, respaldada ni soportada por TUBITAK ni por TUBITAK BILGEM; los archivos fueron modificados (conversion de formato y cuantizacion) sin entrenamiento adicional.
- La tokenizacion con `llama-bpe` difiere de la original en textos con apostrofes: 494 de 2694 lineas de prueba (18,337 %) obtienen ids distintos, lo que reduce la similitud coseno minima a 0,9698 en F16 y 0,9690 en Q4_K_M respecto a la referencia.
- Modelo no generativo: no produce texto, no razona ni soporta tool calling, agentes o vision.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de sesgos y alucinacion en la recuperacion: no se han publicado analisis de sesgo en la informacion disponible; los errores de recuperacion dependen de la calidad de los embeddings y del corpus indexado.
- Restricciones de licencia: la licencia bilge-community-1.0 debe consultarse antes de cualquier uso comercial; la model card enlaza a https://bilge.gov.tr/license.
- Las cifras de rendimiento en GPU son cotas inferiores porque la RTX 5090 ejecutaba otras tareas en paralelo y el cuello de botella era la ruta HTTP/JSON; no se midio Apple Silicon.
- Las mediciones de calidad se realizaron con textos de hasta 512 tokens, aunque el modelo admite hasta 8192; el comportamiento en contextos mas largos no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-embedding-1B-GGUF-stock
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Repositorio GGUF con tokenizador `bilge`: https://huggingface.co/risorc/risorc-Bilge-embedding-1B-GGUF
- Sitio del cuantizador: https://risorc.com
- Licencia Bilge: https://bilge.gov.tr/license
- Pull request de llama.cpp para el tokenizador Bilge: https://github.com/ggml-org/llama.cpp/pull/34397
