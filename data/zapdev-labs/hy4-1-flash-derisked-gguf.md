# Zapdev-Labs/Hy4.1-flash-DERISKED-GGUF

## Resumen
Hy4.1-flash-DERISKED-GGUF es la version cuantizada en formato GGUF para llama.cpp del checkpoint Hy4.1-flash-DERISKED de Blackfrost-Research, una variante del modelo Hy4.1-flash de la familia Hunyuan con arquitectura MoE, capacidades de razonamiento y vision (pipeline image-text-to-text). La publica Zapdev-Labs como "ladder" de cuantizaciones: cuatro variantes (ZD-Q4_K_XL, IQ4_XS, ZD-Q3_K_XL y ZD-IQ3_XXS) mas un proyector de vision F16 compartido.

El modelo tiene 218.938.353.741 parametros totales de pesos segun los metadatos del Hub, 42 capas, 512 expertos enrutados por capa MoE (16 seleccionados por token) y 4 tablas Engram. Su relevancia ahora radica en que permite ejecutar localmente, tambien en CPU, un modelo de razonamiento y vision de gran tamano sin GPU de datacenter, con un rango de ficheros de 105 GB (IQ3_XXS) a 129 GB (Q4_K_XL).

La ficha se basa en los datos publicados en el repositorio y en la model card: no hay resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) ni datos de parametros activos, contexto o composicion del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Hunyuan Hy4.1-flash) con 42 capas, 512 expertos enrutados por capa, 16 seleccionados por token, 4 tablas Engram y proyector de vision F16 |
| Parametros totales | 218.938.353.741 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se verifico retrieval tipo aguja en un prompt de 8K tokens) |
| Tipos de cuantizacion | GGUF: ZD-Q4_K_XL, IQ4_XS, ZD-Q3_K_XL, ZD-IQ3_XXS; proyector de vision en F16 |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (licencia "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp), con proyector mmproj F16 y plantilla chat_template.jinja |

## Arquitectura y entrenamiento
Se trata de un transformer de tipo Mixture of Experts: 42 capas con 512 expertos enrutados por capa y 16 activos por token, complementado con 4 tablas Engram. La model card menciona que el checkpoint base de Blackfrost-Research se denomina "Curvature-Weighted DWM", aunque no se detalla en que consiste esa modificacion. El repositorio incluye un proyector de vision F16 (971,9 MB, 441 tensores) que habilita el pipeline image-text-to-text.

La conversion a GGUF se realizo con llama.cpp en el commit a08d6ab y el checkpoint se verifico contra los hashes del Hub. La cuantizacion empleo la matriz de calibracion imatrix de bartowski para Hy4.1-flash, no una nueva calibracion sobre el modelo modificado (SHA-256: f25a6844b7439bf1d537f0d470b253311281ccae22ed9d707b9e782806a13b77). Se conservaron los 1.380 tensores de texto con sus nombres y formas, y las 777 asignaciones explicitas de precision (embeddings de entrada/salida en Q8_0, pesos Engram en Q4_0, mixer de salida en F32). El mapa de precision de IQ4_XS amplia el layout de bartowski con output_hc_fn.weight. No hay datos publicados sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento, con modo de razonamiento activable (la model card menciona etiquetas think y comprueba aritmetica con razonamiento activado y desactivado).
- Generacion de codigo: se valido generacion de codigo Python para is_prime, aunque solo con comprobacion de patron sintactico, no de ejecucion.
- Matematicas basicas: se verificaron respuestas como 391 y 105.
- Tool calling / function calling: se probo una llamada a get_stock_price con el ticker NVDA.
- Memoria multi-turno y recuperacion de informacion en contexto largo: recall de GLACIER-409 y retrieval de ZEBRA-914 en un prompt de 8K tokens.
- Vision: lectura de texto en imagenes (OCR sobre un banner) y reconocimiento de formas y colores (circulo rojo sobre azul) mediante el proyector F16.
- Multilingue limitado a ingles y chino.
- Compatible con endpoints de llama.cpp y uso conversacional.

## Casos de uso
- Asistente de atencion al cliente multilingue (ingles/chino): el modelo gestiona conversaciones multi-turno con recall verificado y puede invocar herramientas para consultar datos como precios de acciones, evitando respuestas inventadas sobre informacion externa.
- Automatizacion de documentos escaneados: con el proyector F16 puede leer texto en imagenes (OCR) y extraer datos estructurados para pipelines de procesamiento documental, sin enviar los ficheros a terceros.
- Asistente de programacion local: genera codigo Python y puede integrarse con function calling en flujos de desarrollo, con la ventaja de ejecutarse en infraestructura propia mediante llama.cpp.
- Analisis de imagenes con preguntas en lenguaje natural: el soporte image-text-to-text permite describir imagenes, identificar elementos visuales y responder preguntas sobre diagramas o capturas.
- Procesamiento de prompts largos con recuperacion de informacion: se verifico retrieval en contexto de 8K tokens, adecuado para resumenes y consulta sobre documentos extensos.
- Investigacion sobre el propio modelo: el repositorio incluye auditorias de tensores, mapas de precision, logs de perplejidad y resumenes de checks, utiles para estudiar el impacto de la cuantizacion en un MoE grande.
- Ejecucion en CPU o servidores sin GPU: las pruebas se hicieron en una VM CPU-only (AMD Ryzen 9 9950X, 32 vCPUs, 64 GiB RAM), por lo que sirve para entornos con memoria abundante pero sin acelerador.

## Benchmarks y rendimiento
Solo hay datos de perplejidad sobre una muestra de WikiText-2 raw test (primeros 8 bloques completos de 512 tokens, batch 4096, en una VM CPU "Beam"); no es un score completo del test set y la incertidumbre indicada es descriptiva, no un test de significancia.

| Variante | Ficheros | Tamano (GB / GiB) | WikiText-2 PPL | vs BF16 | tok/s (CPU) | Checks |
|---|---:|---:|---:|---:|---:|---:|
| ZD-Q4_K_XL | 4 | 129.03 / 120.17 | 25.2379 ± 2.42736 | -5.38% | 2.90 | 10/10 |
| IQ4_XS | 4 | 123.11 / 114.66 | 26.4039 ± 2.54469 | -1.01% | 2.59 | 10/10 |
| ZD-Q3_K_XL | 3 | 108.95 / 101.47 | 25.8209 ± 2.49447 | -3.20% | 3.13 | 10/10 |
| ZD-IQ3_XXS | 3 | 105.05 / 97.83 | 27.0416 ± 2.59000 | +1.38% | 3.37 | 10/10 |
| BF16 (referencia, no incluida) | - | - | 26.6732 ± 2.60373 | - | - | - |

Las diferencias de PPL son demasiado ruidosas para ordenar variantes cercanas, segun indica el propio autor. Los tok/s son medianas de generacion del servidor en la VM CPU-only descrita. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM para pesos: de ~98 GiB (ZD-IQ3_XXS, 105,05 GB) a ~120 GiB (ZD-Q4_K_XL, 129,03 GB) por variante, mas memoria adicional para KV cache, buffers de computo, sistema operativo y vision. El proyector F16 anade ~972 MB.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, el despliegue en GPU requeriria nodos multi-GPU de gama alta; en una sola tarjeta consumer no cabe.
- Cabe en GPU consumer: no; los ficheros superan los 100 GB de pesos. Con mmap en disco puede ejecutarse con menos RAM, pero sera mucho mas lento.
- Despliegue: llama.cpp (libreria declarada), con soporte de endpoints compatibles; no se documenta vLLM, TGI ni Ollama.
- Rendimiento estimado: ~2,6 a ~3,4 tok/s en generacion en una VM CPU-only con AMD Ryzen 9 9950X, 32 vCPUs, 64 GiB RAM y un solo slot de servidor; son timings de smoke test, no de GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-DERISKED-GGUF (este) | 218.938.353.741 | no disponible | solo PPL WikiText-2 y checks smoke | tencent-hy-license | GGUF en Hugging Face |
| Blackfrost-Research/Hy4.1-flash-DERISKED (base) | no disponible | no disponible | no disponible | no disponible en la informacion | checkpoint base en Hugging Face |
| bartowski/Hy4.1-flash-GGUF | no disponible | no disponible | no disponible | no disponible (familia Hy4.1-flash) | GGUF en Hugging Face |

No disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor; las limitaciones de datos de entrenamiento son desconocidas.
- Riesgo de alucinacion: no hay evaluaciones de veracidad; los checks citados son pruebas puntuales (smoke tests) de 10 preguntas por variante, no evaluaciones robustas.
- Contexto e idioma: solo ingles y chino; la longitud maxima de contexto no esta publicada y la prueba de retrieval solo llego a 8K tokens.
- Licencia: tencent-hy-license; requiere revisar los terminos antes de uso comercial. Las variantes "ZD" son adaptaciones de Zapdev-Labs, no releases oficiales de Unsloth ni del autor original.
- Metodo de conversion: la cuantizacion uso la imatrix de bartowski sobre el modelo original, no sobre el checkpoint DERISKED, por lo que la calibracion no es especifica del modelo modificado.
- Rendimiento: las cifras de tok/s son de CPU-only y no predicen el rendimiento en GPU; la PPL de WikiText-2 es una muestra parcial y con alta incertidumbre.
- Memoria: cada variante exige mas de 100 GB de peso; con mmap puede haber ralentizaciones severas. La card advierte de sumar memoria para KV cache, buffers y vision.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Zapdev-Labs/Hy4.1-flash-DERISKED-GGUF
- Modelo base: https://huggingface.co/Blackfrost-Research/Hy4.1-flash-DERISKED
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/tree/a08d6ab729313aececdd998b2c803edce9600b87
- Imatrix de calibracion (bartowski): https://huggingface.co/bartowski/Hy4.1-flash-GGUF/blob/4f4b40828727616c0a47fd9d5ae2ab2e5484c03b/Hy4.1-flash-imatrix.gguf
- Layouts de cuantizacion de bartowski: https://huggingface.co/bartowski/Hy4.1-flash-GGUF/tree/main/layouts
- Evidencias y auditorias: https://huggingface.co/Zapdev-Labs/Hy4.1-flash-DERISKED-GGUF/tree/main/evidence
- Dataset de perplejidad (WikiText-2 raw): https://huggingface.co/datasets/ggml-org/ci/blob/main/wikitext-2-raw-v1.zip
