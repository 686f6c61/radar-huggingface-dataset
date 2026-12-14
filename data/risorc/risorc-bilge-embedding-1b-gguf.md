# risorc/risorc-Bilge-embedding-1B-GGUF

## Resumen

risorc-Bilge-embedding-1B-GGUF es una cuantizacion no oficial en formato GGUF del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM. Se trata de un modelo de 1.268.058.144 parametros (aproximadamente 1,27 B) disenado para generar representaciones vectoriales de 2048 dimensiones a partir de texto en turco e ingles, con una longitud maxima de entrada de 8192 tokens. No genera texto: su proposito es la extraccion de caracteristicas y la similitud semantica entre frases.

La relevancia de esta publicacion radica en que ofrece el modelo en formato GGUF para su uso con llama.cpp, con cuantizaciones desde F16 hasta 2 bits, manteniendo el tokenizador exacto del modelo original. Esto permite desplegar un modelo de embeddings de calidad en hardware modesto, incluyendo CPU, algo especialmente util para pipelines de RAG, busqueda semantica y clasificacion en entornos con recursos limitados. El repositorio incluye un parche para llama.cpp que anade la regla de pre-tokenizacion especifica de los modelos Bilge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama de 16 capas con atencion bidireccional |
| Parametros totales | 1.268.058.144 (aproximadamente 1,27 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, Q3_K_M, IQ3_M, Q2_K, IQ2_M |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Dimension del embedding | 2048 |
| Pooling | Mean pooling sobre todos los tokens (incluido el token inicial) |
| Normalizacion | L2 |
| Metrica de similitud | Similitud coseno |
| Tamano del repo | 10,0 GB |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer estilo Llama de 16 capas que se ejecuta con atencion bidireccional: cada token ve el texto completo, a diferencia de los modelos causales. La generacion del embedding se realiza mediante mean pooling sobre todos los tokens, incluido el token especial de inicio, seguido de normalizacion L2, produciendo un vector de 2048 dimensiones. La longitud maxima de entrada es de 8192 tokens, aunque las mediciones publicadas en la model card utilizan como maximo 512 tokens.

Esta publicacion es una cuantizacion comunitaria no oficial: los pesos se convirtieron y cuantizaron, sin entrenamiento ni ajuste adicional. El repositorio incluye el tokenizador exacto del modelo original (regla `bilge`) y un parche para llama.cpp que implementa la regla de pre-tokenizacion especifica de los modelos Bilge, pendiente de fusion upstream en el PR ggml-org/llama.cpp#34397. Existe un repositorio hermano (`-GGUF-stock`) con tensores identicos pero tokenizador `llama-bpe` para cargar en versiones estandar de llama.cpp, a costa de diferencias en la tokenizacion de textos con apostrofes. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de embeddings de texto de 2048 dimensiones con similitud coseno.
- Extraccion de caracteristicas para similitud semantica entre frases.
- Busqueda semantica y recuperacion de informacion.
- Soporte de RAG (generacion aumentada por recuperacion).
- Clasificacion de texto mediante representaciones vectoriales.
- Agrupamiento (clustering) de textos.
- Capacidades multilingues limitadas a turco e ingles.
- No genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- No dispone de modo de vision, audio ni thinking mode.

## Casos de uso

- Busqueda semantica en turco: el modelo genera vectores de 2048 dimensiones que permiten indexar y recuperar documentos por similitud coseno, con soporte de hasta 8192 tokens de entrada para pasajes largos.
- Sistemas RAG para corpus turcos e ingleses: se puede integrar como modelo de embeddings en pipelines de recuperacion, desplegandose en CPU o GPU segun el presupuesto de latencia.
- Clasificacion de texto: los embeddings sirven como caracteristicas de entrada para clasificadores supervisados en tareas como deteccion de spam o categorizacion de documentos.
- Agrupamiento de documentos: la representacion vectorial permite agrupar noticias, resenas o tickets por tematica sin etiquetas previas.
- Deduplicacion y similitud de contenido: la similitud coseno entre embeddings permite detectar parafrasis o documentos duplicados en corpus bilingues.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (0,83 GB) o Q2_K (0,60 GB) permiten ejecutar el modelo en CPU con 1,3-1,5 GB de RAM, con un rendimiento medido de hasta 3 textos por segundo en un Ryzen 9 3900X.
- Servicio de embeddings de alta concurrencia en GPU: con llama-server y 16 slots, la cuantizacion Q4_0 alcanza 128 textos por segundo en una RTX 5090 (medicion con el servidor como cuello de botella).

## Benchmarks y rendimiento

La model card incluye datos de fidelidad de la cuantizacion frente al modelo de referencia (mismo peso, mismos textos; primera fila = ids del tokenizador original de Hugging Face):

| Pesos | Tokenizacion | cos mean vs referencia | cos min | top-1 | Media (11 tareas) |
|---|---|---:|---:|---:|---:|
| F16 | ids del tokenizador HF original | 1.00000 | 1.0000 | 99.7 | 75.17 |
| F16 | llama.cpp `bilge` (este repo) | 1.00000 | 1.0000 | 99.7 | 75.17 |
| F16 | llama.cpp stock `llama-bpe` (`-GGUF-stock`) | 0.99946 | 0.9698 | 95.8 | 75.22 |
| Q4_K_M | ids del tokenizador HF original | 0.99542 | 0.9906 | 90.5 | 75.10 |
| Q4_K_M | llama.cpp `bilge` (este repo) | 0.99542 | 0.9906 | 90.5 | 75.10 |
| Q4_K_M | llama.cpp stock `llama-bpe` (`-GGUF-stock`) | 0.99487 | 0.9690 | 88.3 | 75.10 |

Verificacion del tokenizador: 2.694 lineas y 197.329 tokens (parrafos de Wikipedia turca e inglesa, preguntas en turco y casos limite) con 0 lineas tokenizadas de forma distinta al tokenizador original. Con la regla stock `llama-bpe`, 494 de 2.694 lineas (18,337%) obtienen ids distintos, todas entre las 1.351 lineas con apostrofe (1.004 tokens extra).

Rendimiento por archivo (llama-server, `/v1/embeddings`, 16 slots, 4 hilos cliente, lotes de 16 textos; GPU: 1.000 pasajes de Wikipedia turca con media de 104 tokens; CPU: 64 pasajes en Ryzen 9 3900X sin offload GPU):

| Archivo | Tamano (GB) | RAM/VRAM minima | RTX 5090: textos/s | RTX 5090: tokens/s | CPU: textos/s | CPU: tokens/s |
|---|---:|---:|---:|---:|---:|---:|
| F16 | 2,54 | 3,2 GB | 100 | 10372 | — | — |
| Q8_0 | 1,35 | 2,1 GB | 113 | 11708 | 2,2 | 207 |
| Q6_K | 1,05 | 1,7 GB | 101 | 10490 | — | — |
| Q5_K_M | 0,94 | 1,6 GB | 113 | 11718 | — | — |
| Q4_K_M | 0,83 | 1,5 GB | 119 | 12326 | 2,9 | 268 |
| Q4_0 | 0,80 | 1,5 GB | 128 | 13250 | — | — |
| Q3_K_M | 0,71 | 1,4 GB | 114 | 11793 | — | — |
| IQ3_M | 0,68 | 1,4 GB | 119 | 12381 | — | — |
| Q2_K | 0,60 | 1,3 GB | 108 | 11154 | 3,0 | 283 |
| IQ2_M | 0,54 | 1,2 GB | 112 | 11564 | — | — |

Las cifras de GPU son una cota inferior: la RTX 5090 estaba ejecutando otras tareas y el cuello de botella era la ruta HTTP + JSON con 16 slots, no el modelo. Un pasaje de 117 tokens tarda aproximadamente 13-15 ms en GPU. Apple Silicon no fue medido.

## Requisitos de hardware

- VRAM/RAM estimada: desde 1,2 GB (IQ2_M) hasta 3,2 GB (F16), segun archivo; la estimacion suma unos 0,7 GB de buffers de computo para 16 slots de 1.024 tokens.
- GPU recomendadas: cualquier GPU con al menos 1,5-3,2 GB de VRAM; los datos publicados usan una RTX 5090, pero el modelo cabe en GPUs consumer de gama baja y media.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna, y en CPU con 1,3-2,1 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-server, llama-embedding) con el parche de pre-tokenizacion aplicado; la version stock de llama.cpp, Ollama o LM Studio solo con el repositorio `-GGUF-stock` (tokenizador `llama-bpe`).
- Latencia y throughput: en GPU, aproximadamente 13-15 ms por pasaje de 117 tokens y 100-128 textos/s con 16 slots; en CPU (Ryzen 9 3900X, 24 hilos), 2,2-3,0 textos/s y 207-283 tokens/s.
- Compilacion con parche: `git checkout 7bc939427c7b`, aplicar `bilge-llama.cpp.patch` y compilar `llama-server` y `llama-embedding` con CMake (opcion `-DGGML_CUDA=ON` para CUDA).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| risorc-Bilge-embedding-1B-GGUF | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | GGUF |
| BILGEM-AI/Bilge-embedding-1B (base) | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | safetensors |
| Otros modelos de embeddings de ~1 B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de embeddings de la misma categoria (parametros, contexto, rendimiento o licencia). La unica comparacion documentada es con el modelo base del que deriva, con el que comparte pesos y tokenizador y frente al cual la cuantizacion Q4_K_M mantiene una similitud coseno media de 0,99542.

## Limitaciones y advertencias

- Cuantizacion no oficial: no creada, probada, respaldada ni soportada por TUBITAK ni TUBITAK BILGEM; los pesos fueron modificados (conversion de formato y cuantizacion) sin entrenamiento adicional.
- No carga en llama.cpp estandar, Ollama ni LM Studio hasta que se fusione el PR ggml-org/llama.cpp#34397; requiere compilacion parcheada o el repositorio `-GGUF-stock`, que altera la tokenizacion de textos con apostrofes (18,337% de las lineas de prueba) y reduce el top-1 de 99,7 a 95,8 en F16.
- Solo soporta turco e ingles; no hay datos sobre otros idiomas.
- No genera texto: es exclusivamente un modelo de embeddings; no admite tool calling, agentes ni razonamiento multi-paso.
- La licencia bilge-community-1.0 ("other") puede imponer restricciones para uso comercial; debe consultarse el archivo LICENSE del repositorio antes de usarlo en produccion.
- Las mediciones de rendimiento en GPU son cotas inferiores medidas con el servidor HTTP como cuello de botella, no una comparativa entre archivos; Apple Silicon no fue evaluado.
- Las cuantizaciones de 2 y 3 bits (Q2_K, IQ2_M, Q3_K_M, IQ3_M) degradan la fidelidad de los embeddings; para produccion se recomienda Q4_K_M o superior.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni datos de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-embedding-1B-GGUF
- Repositorio con tokenizador stock: https://huggingface.co/risorc/risorc-Bilge-embedding-1B-GGUF-stock
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Web del cuantizador: https://risorc.com
- Licencia Bilge: https://bilge.gov.tr/license
- PR de llama.cpp con la regla de pre-tokenizacion: https://github.com/ggml-org/llama.cpp/pull/34397
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
