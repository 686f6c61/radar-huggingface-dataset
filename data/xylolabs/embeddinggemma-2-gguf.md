# Xylolabs/embeddinggemma-2-GGUF

## Resumen
EmbeddingGemma 2 GGUF es la version cuantizada en formato GGUF de google/embeddinggemma-2, un modelo de embeddings multimodal desarrollado por Google DeepMind. La cuantizacion la firma Xylolabs con tecnicas de imatrix y esta pensada para ejecutarse en llama.cpp, tanto en CPU como en GPU de consumo, facilitando el despliegue local de pipelines de recuperacion semantica.

El modelo base combina una columna vertebral de texto de 270M de parametros (130M de transformer y 140M de embedder) con encoders modulares de vision (170M) y audio (300M), totalizando 740M de parametros. Proyecta texto (incluido codigo), imagenes, video y audio en un unico espacio vectorial de 768 dimensiones, con soporte de Matryoshka Representation Learning para truncar los embeddings a 128, 256 o 512 dimensiones.

Su relevancia actual radica en que permite construir sistemas de RAG, busqueda semantica y clasificacion completamente en local con una huella de memoria muy reducida (los archivos cuantizados van de 187.8 MB a 309.9 MB), sin depender de APIs externas y con calidad practicamente identica al modelo en BF16 para Q8_0 y Q6_K.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings multimodal (Gemma 4) con encoders de vision y audio; capas con atencion local/global (ventana deslizante de 1024 tokens), GQA/MQA, 24 capas, dimension 512, hidden 2048, 4 heads, 262.144 tokens de vocabulario |
| Parametros totales | 740M en el modelo base (270M backbone + 170M vision + 300M audio); 271.002.648 segun metadatos del Hub para los pesos de este repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens (ventana local de 1.024 tokens, ratio local:global 5:1) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M; el proyector multimodal se distribuye en Q8_0 |
| Idiomas soportados | 100 o mas idiomas segun la model card del modelo base; el campo de idiomas del Hub no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); archivos de 152.9 MB a 309.9 MB, proyector multimodal de 551.8 MB |

## Arquitectura y entrenamiento
El modelo se apoya en una arquitectura transformer tipo Gemma 4 de 24 capas y dimension de modelo 512, con dimension oculta de 2048, 4 cabezas de atencion, atencion con ventana deslizante de 1024 tokens y proporciones local:global de 5:1. La salida es un vector de 768 dimensiones (18/512/768, reducible a 128/256/512 mediante Matryoshka Representation Learning), y la capa de embedding/embedder suma 140M de parametros sobre el tronco de 130M del transformer.

La parte multimodal es opcional: un encoder de vision de 170M y otro de audio de 300M pueden cargarse o no en funcion del caso de uso. Los encoders se distribuyen como un proyector multimodal separate (mmproj, en este repositorio en Q8_0 de 551.8 MB). Respecto al entrenamiento, la model card del modelo base indica que hereda avances de Gemma 4, pero no detalla tokenes de entrenamiento, composicion del dataset ni si hubo RLHF/DPO; esos datos no estan disponibles en la informacion proporcionada. La cuantizacion de Xylolabs usa imatrix para calibrar los pesos, y el repositorio incluye datos de fidelidad frente a BF16 en 230 pasajes WikiText-2 y held-out.

## Capacidades
- Generacion de embeddings semanticos en un unico espacio de 768 dimensiones para texto (incluido codigo), imagenes, video y audio, y combinaciones de estas modalidades.
- Representaciones controladas por tarea ("task-steered"): prefijos de instruccion ligeros permiten optimizar los embeddings para busqueda, clasificacion, clustering o similitud semantica.
- Matryoshka Representation Learning: truncado nativo de embeddings a 128, 256, 512 o 768 dimensiones, con reduccion de hasta 6x del almacenamiento vectorial.
- Capacidad multilingue en 100 o mas idiomas; la model card del modelo base indica una mejora de aproximadamente el 14% en tareas de codigo respecto a la generacion anterior.
- Contexto de 8.000 tokens, suficiente para procesar minutos de audio o video por ventana.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni modo de razonamiento; su tarea es feature-extraction (embeddings).
- Ejecucion local mediante llama.cpp (llama-server, llama-embedding) y las herramientas que lo integran (Ollama, interfaces compatibles con la API de OpenAI endpoints para embeddings).

## Casos de uso
- Generacion aumentada por recuperacion (RAG) en local: indexar documentacion corporativa con embeddings de 512 o 128 dimensiones (MRL) y recuperar fragmentos relevantes sin salir del portatil, usando Q8_0 (309.9 MB) o Q6_K (247.3 MB) para calidad practicamente igual a BF16.
- Busqueda semantica en un buscador interno: desplegar llama-server con `--embedding --pooling mean` y un servicio vectorial (FAISS, Qdrant, pgvector); el contexto de 8.000 tokens permite fragmentar pasajes largos sin perder coherencia.
- Indexacion multimodal de imagenes y audio: cargar el proyector mmproj Q8_0 y generar embeddings unificados de capturas, videos o transcripciones, de modo que una consulta de texto recupere imagenes o clips relacionados en el mismo espacio vectorial.
- Clasificacion y deduplicacion de contenido en movil o edge: con la variante cuantizada Q4_K_M (194.8 MB) o Q3_K_M (152.9 MB) se pueden etiquetar tickets, correos o articulos por similitud a prototipos, con requisitos de memoria muy bajos.
- Clustering de bases de datos de texto y codigo: explotar la mejora del 14% en tareas de codigo para agrupar repositorios, fragmentos de codigo o incidencias por similitud semantica en investigacion de seguridado y analisis de dependencias.
- Recomendacion de contenido y sistemas de alerta temprana: comparar embeddings de noticias, publicaciones o audios contra un corpus de referencia para detectar duplicados o temas emergentes en tiempo casi real.
- Soporte a pipelines de agente con memoria vectorial: alimentar la memoria de trabajo de un asistente local con embeddings de bajo coste (Q4_K_S, 187.8 MB), utilizando los prefijos de instruccion para separar embeddings de consulta y de pasajes.

## Benchmarks y rendimiento
La model card incluye pruebas de fidelidad de las cuantizaciones frente a BF16 en llama.cpp (build b13270, `--embedding --pooling mean`) sobre 230 pasajes WikiText-2 y held-out:

| Cuantizacion | Tamano | Cosine medio | Distancia coseno | NN Top-1 | Self-retrieval |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 309.9 MB | 0.999814 | 0.000186 | 96.96% | 100.00% |
| Q6_K | 247.3 MB | 0.999426 | 0.000574 | 95.22% | 100.00% |
| Q5_K_M | 232.1 MB | 0.998504 | 0.001496 | 96.52% | 100.00% |
| Q4_K_M | 194.8 MB | 0.995452 | 0.004548 | 90.43% | 100.00% |
| Q4_K_S | 187.8 MB | 0.994493 | 0.005507 | 88.26% | 100.00% |
| Q3_K_M | 152.9 MB | 0.978704 | 0.021296 | 76.09% | 100.00% |

No se han publicado resultados de benchmarks estandar (tipo MMLU, HumanEval o MTEB) en la informacion disponible. El repositorio referencia un BENCHMARKS.md y un accuracy-by-size.csv con comparativa con modelos rivales, pero su contenido no se ha incluido en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: unos 0,2 GB para Q4_K_M (194.8 MB), 0,25 GB para Q6_K (247.3 MB) y 0,31 GB para Q8_0 (309.9 MB); el proyector multimodal Q8_0 anade unos 552 MB si se usan imagen/audio. Con overhead de contexto de 8.000 tokens y el pooling, el pico real es de aproximadamente 1 a 2 GB de memoria.
- Cabe en cualquier GPU de consumo actual: entra sobradamente en GPUs integradas, RTX 3060 8 GB, RTX 4090 (24 GB), e incluso en dispositivos moviles; tambien funciona en CPU (la model card indica mediciones en CPU con llama.cpp).
- GPUs recomendadas: no requeridas para calidad maxima; para alto throughput, una RTX 4090 o A100/H100 permiten procesar lotes grandes de pasajes por segundo, aunque el cuello de botella tipico es la indexacion, no el calculo.
- Opciones de despliegue: llama.cpp (llama-server con `--embedding --pooling mean`), Ollama y cualquier servidor compatible con la API de embeddings de OpenAI; el repositorio esta etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de 270M parametros en GGUF, la inferencia en CPU es susceptible de ejecutarse en decenas de milisegundos por pasaje, pero no se aportan cifras oficiales.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Dimensiones | Licencia | Formato | Rendimiento en benchmarks | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Xylolabs/embeddinggemma-2-GGUF | 271M (repositorio); 740M base | 8.000 | 768 (MRL 128/256/512) | Apache-2.0 | GGUF | Fidelidad frente a BF16: 0.9998 cosine en Q8_0 | Hub, 1.294 descargas |
| google/embeddinggemma-2 | 740M (270M texto + 170M vision + 300M audio) | 8.000 | 768 (MRL) | Apache-2.0 | Safetensors u otros (no disponible) | Mejora de ~14% en codigo frente al predecesor segun la model card | Hub, modelo base |
| Predecesor EmbeddingGemma (generacion anterior) | No disponible | No disponible | No disponible | Apache-2.0 segun la model card del modelo base | No disponible | Referencia frente a la que se mide la mejora del 14% en codigo | Hub |
| Otros modelos de embeddings comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona una comparativa de rivales en BENCHMARKS.md, pero no se ha facilitado el contenido; por tanto no se pueden citar cifras de terceros.

## Limitaciones y advertencias
- No es un modelo generativo: no genera texto, no hace razonamiento ni tool calling; se usa exclusivamente para extraer embeddings.
- Sesgos: al heredar el entrenamiento de EmbeddingGemma 2/Gemma 4, puede reflejar sesgos del corpus de entrenamiento no documentado en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los resultados de recuperacion dependen de la calidad del corpus indexado y del prefijo de instruccion empleado.
- Limitacion de contexto: 8.000 tokens por fragmento; los documentos mas largos deben dividirse en pasajes.
- Restricciones de licencia: Apache-2.0 permite uso comercial, aunque conviene revisar NOTICE y las condiciones de uso de Gemma que el modelo base enlaza para conocer obligaciones adicionales; la model card del repositorio indica Apache-2.0.
- Caveats de produccion: las cuantizaciones por debajo de Q5_K_M reducen el NN Top-1 (90.43% en Q4_K_M, 88.26% en Q4_K_S, 76.09% en Q3_K_M); para recuperacion sensible conviene Q6_K o Q8_0. El proyector multimodal debe cargarse por separado si se usan imagenes, video o audio. La ventana deslizante de 1024 tokens y el pooling media afectan la representacion de pasajes largos. No hay resultados de MTEB ni de benchmarks estandar publicados en la informacion disponible, por lo que la calidad frente a modelos de terceros no esta verificada aqui.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Xylolabs/embeddinggemma-2-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Documentacion de EmbeddingGemma: https://ai.google.dev/gemma/docs/embeddinggemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Informe tecnico (arXiv): https://arxiv.org/abs/2610.37364
- GitHub de Gemma: https://github.com/google-gemma
- Licencia Gemma 4 (enlazada desde el modelo base): https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/embeddinggemma-2-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/embeddinggemma-2-GGUF/blob/main/accuracy-by-size.csv
