# RikkaBotan/NexteraBERTv2-JaEn-extratiny-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-gguf es la version cuantizada en formato GGUF del encoder RikkaBotan/NexteraBERTv2-JaEn-extratiny, un modelo de tipo BERT con cabeza de enmascaramiento de lenguaje (masked-LM) entrenado para japones e ingles. Lo publica el investigador independiente RikkaBotan y esta pensado para tareas de representacion de texto y relleno de mascaras (`fill-mask`) sobre CPU, sin dependencias de PyTorch.

La relevancia de esta publicacion no esta en el modelo en si, sino en el runtime: los ficheros emplean el contenedor GGUF y los formatos de cuantizacion de ggml (los mismos que usa llama.cpp), pero llama.cpp no conoce esta arquitectura, por lo que no cargan en `llama-server` ni en `llama-embedding`. Se ejecutan con el runtime C++ propio del proyecto NexteraBERTv2.cpp (`nexterabertv2-cli` y su binding de Python), con nucleos int8 para los tipos cuantizados.

El repositorio ocupa 0,3 GB e incluye seis variantes de cuantizacion, desde F32 (126,4 MiB) hasta Q4_K_M (24,8 MiB), lo que permite desplegar el encoder en equipos sin GPU con una perdida de precision medida y acotada frente al modelo en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (familia NexteraBERTv2) con cabeza masked-LM; no disponible el detalle de capas y dimensiones |
| Parametros totales | no disponible (el nombre indica variante "extratiny"; no se publica el conteo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor con pesos, hiperparametros, tokenizer y cabeza en un unico fichero) |

Tamano de los ficheros publicados:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---|---|
| `NexteraBERTv2-JaEn-extratiny-F32.gguf` | F32 | sin cuantizar | 126,4 MiB |
| `NexteraBERTv2-JaEn-extratiny-F16.gguf` | F16 | media precision | 66,6 MiB |
| `NexteraBERTv2-JaEn-extratiny-Q8_0.gguf` | Q8_0 | 8 bits | 38,6 MiB |
| `NexteraBERTv2-JaEn-extratiny-Q6_K.gguf` | Q6_K | 6 bits | 31,8 MiB |
| `NexteraBERTv2-JaEn-extratiny-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 28,2 MiB |
| `NexteraBERTv2-JaEn-extratiny-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 24,8 MiB |

## Arquitectura y entrenamiento

La arquitectura es un encoder de la familia NexteraBERTv2 con su cabeza de masked-LM, tal como indica la model card del modelo base. La cuantizacion solo afecta a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; las normalizaciones, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en coma flotante de 32 bits. Los tipos K exigen filas con un numero de pesos multiple de 256 y, para el resto de filas, se aplica la regla de llama.cpp de usar el tipo uniforme mas cercano.

No se han publicado en la informacion disponible datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de ajuste como RLHF o DPO. Lo unico documentado es el procedimiento de cuantizacion y su validacion.

El contenido de la informacion se centra en la validacion de la cuantizacion frente al modelo en fp32, que se presenta en la seccion de benchmarks.

## Capacidades

- Relleno de mascaras (`fill-mask`) con la cabeza masked-LM incluida en el propio fichero GGUF.
- Generacion de embeddings a partir de texto: la API de ejemplo (`model.encode`) devuelve vectores con mean-pooling y normalizacion L2.
- Procesamiento bilingue japones-ingles.
- Ejecucion en CPU mediante el runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python), sin necesidad de PyTorch.
- Carga opcional en PyTorch mediante `python/nexterabert_v2_gguf.py`, que descomprime los pesos (mas pequeno en disco, no mas rapido).
- No se documentan capacidades de generacion autoregresiva, tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Relleno de mascaras en textos japoneses e ingleses: el modelo expone `fill_mask()` y devuelve los mejores candidatos por mascara, util para prototipado linguistico y comprobacion de hipotesis sobre colocaciones.
- Similitud semantica y busqueda vectorial: `encode()` produce embeddings normalizados L2 listos para indice vectorial en recuperacion documental bilingue ja-en.
- Clasificacion de texto ligera: usando los embeddings mean-pooled como caracteristicas de entrada para clasificadores posteriores (sentimiento, deteccion de spam, enrutado de tickets) en escenarios donde no hay GPU.
- Despliegue en entornos con restricciones de memoria: con Q4_K_M (24,8 MiB) el modelo cabe en dispositivos embebidos o contenedores muy pequenos y se ejecuta en CPU con un nucleo int8.
- Procesamiento por lotes en servidores sin acelerador: el runtime C++ reduce la latencia frente a PyTorch fp32 (de 2,3x a 5,0x para una secuencia y de 2,0x a 3,5x para lotes de 8), lo que resulta adecuado para pipelines de preprocesado masivo.
- Validacion de calidad de cuantizacion en pipelines propios: el repositorio permite comparar los seis tipos de cuantizacion en el mismo runtime y elegir el equilibrio tamano/precision segun el caso de uso.
- Integracion en herramientas de desarrollo: el binding de Python permite usar el modelo desde scripts sin instalar el stack de PyTorch, reduciendo el peso de la imagen de contenedor.

## Benchmarks y rendimiento

Metricas de fidelidad frente al modelo en PyTorch fp32, sobre 2333 ejemplos de validacion (posiciones enmascaradas):

| Tipo | MLM top-1 | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 59,07 | - | - |
| F32 | 59,11 | 99,91 | 1,0000 |
| F16 | 59,07 | 99,91 | 1,0000 |
| Q8_0 | 58,89 | 98,29 | 0,9998 |
| Q6_K | 58,81 | 95,89 | 0,9987 |
| Q5_K_M | 59,11 | 92,54 | 0,9976 |
| Q4_K_M | 58,42 | 88,43 | 0,9916 |

Advertencia del autor: el runtime C++ tambien cuantiza las activaciones de los tipos cuantizados a 8 bits; en los modelos comprobados, Q8_0 se mantuvo dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3 puntos.

Rendimiento en CPU (Core Ultra 7 265K, 18 hilos, una secuencia, encoders extratiny/small/base en ingles): Q4_K_M en el runtime C++ es de 2,3x a 5,0x mas rapido que el modelo PyTorch fp32 (2,0x a 3,5x con lote de 8). Todos los tipos cuantizados comparten kernel int8 y corren a la misma velocidad; el tipo solo cambia tamano y precision.

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, JGLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo no requiere GPU. El fichero Q4_K_M ocupa 24,8 MiB y el F32 126,4 MiB, por lo que la huella de memoria es minima en CPU.
- GPU recomendadas: no disponible; el runtime documentado es exclusivamente de CPU.
- Cabe en consumer GPU: no aplica; el despliegue previsto es en CPU, con cualquier procesador moderno.
- Opciones de despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli`, construido con `cmake -B build && cmake --build build --config Release -j`) y su binding de Python; tambien carga en PyTorch via `python/nexterabert_v2_gguf.py` (descomprimido, no mas rapido). No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque llama.cpp no reconoce esta arquitectura y los ficheros no cargan en `llama-server` ni `llama-embedding`.
- Latencia y throughput: medidos en un Intel Core Ultra 7 265K con 18 hilos, una secuencia, para los encoders extratiny/small/base en ingles; Q4_K_M es de 2,3x a 5,0x mas rapido que PyTorch fp32 (2,0x a 3,5x con lote de 8). No se publican valores absolutos de latencia en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la informacion proporcionada; el repositorio solo compara sus variantes cuantizadas con el propio modelo en fp32 y con PyTorch. Los encoders BERT multilingues (por ejemplo, variantes de mBERT) son la categoria equivalente, pero no hay cifras de este repositorio frente a ellos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-gguf | no disponible | no disponible | 59,07-59,11 MLM top-1 en el conjunto de validacion propio | MIT | Hugging Face, runtime C++ propio |
| Encoders BERT equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion Q4_K_M reduce la concordancia con fp32 al 88,43% y el MLM top-1 a 58,42; si se necesita maxima fidelidad, usar Q8_0 o superior.
- El runtime C++ cuantiza ademas las activaciones a 8 bits, de forma que la precision real en ejecucion puede diferir de la medida en PyTorch descomprimido.
- No es compatible con llama.cpp: los ficheros GGUF no cargan en `llama-server` ni en `llama-embedding`, a pesar de usar el contenedor GGUF y los formatos de ggml.
- El modelo solo cubre japones e ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- No hay datos publicados sobre sesgos, composicion del corpus de entrenamiento ni riesgo de alucinacion; como encoder masked-LM no genera texto libre, pero si puede producir predicciones erroneas en las posiciones enmascaradas.
- Longitud de contexto no disponible: no se puede asumir un maximo concreto sin consultar los hiperparametros del fichero GGUF.
- Licencia MIT: permite uso comercial con atribucion de copyright y aviso de licencia, sin garantia.
- Requiere compilar o enlazar NexteraBERTv2.cpp; no es un despliegue directo con herramientas estandar del ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Repositorio del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia (runtime C++ frente a PyTorch): https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- X (Twitter) del autor: https://twitter.com/peony__snow
