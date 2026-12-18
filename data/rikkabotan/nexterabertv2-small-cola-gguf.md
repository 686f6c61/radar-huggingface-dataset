# RikkaBotan/NexteraBERTv2-small-cola-gguf

## Resumen

NexteraBERTv2-small-cola-gguf es un conjunto de ficheros GGUF cuantizados del modelo RikkaBotan/NexteraBERTv2-small-cola, un encoder de clasificación de secuencias afinado por el desarrollador independiente japonés RikkaBotan. El modelo original cuenta con 62.002.200 parámetros y está orientado a tareas de clasificación de texto en inglés (pipeline text-classification), con una licencia MIT permisiva.

La relevancia de esta publicación radica en que ofrece seis niveles de cuantización (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) generados con la herramienta propia NexteraBERTv2.cpp, con métricas de fidelidad frente al modelo en fp32. Sin embargo, y esto es crítico, los ficheros usan el contenedor GGUF y los formatos de cuantización de ggml, pero la arquitectura no es conocida por llama.cpp, por lo que no cargan en `llama-server` ni en `llama-embedding`: solo son utilizables mediante el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.

El modelo está pensado para escenarios donde se necesita un clasificador de texto pequeño (del orden de decenas de MiB en cuantización de 4 bits) que quepa en cualquier máquina y que pueda ejecutarse en CPU con un coste mínimo, aunque su integración está limitada al ecosistema específico del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), según tags del repositorio |
| Parametros totales | 62.002.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml) |

Detalle de los ficheros publicados:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---:|---:|
| `NexteraBERTv2-small-cola-F32.gguf` | F32 | sin cuantizar | 240,0 MiB |
| `NexteraBERTv2-small-cola-F16.gguf` | F16 | media precisión | 122,3 MiB |
| `NexteraBERTv2-small-cola-Q8_0.gguf` | Q8_0 | 8 bits | 67,1 MiB |
| `NexteraBERTv2-small-cola-Q6_K.gguf` | Q6_K | 6 bits | 55,3 MiB |
| `NexteraBERTv2-small-cola-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 49,6 MiB |
| `NexteraBERTv2-small-cola-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 44,2 MiB |

## Arquitectura y entrenamiento

La arquitectura corresponde a NexteraBERTv2, un encoder de la familia BERT según los tags del repositorio (`nexterabert_v2`, `encoder`). El modelo base es un ajuste fino para clasificación de secuencias (`sequence-classification`), aunque la model card no detalla el dataset de entrenamiento, el número de tokens, ni si hubo técnicas de alineación como RLHF o DPO. Tampoco se especifica la longitud máxima de contexto ni la dimensión oculta de las capas.

El proceso de cuantización se realizó con NexteraBERTv2.cpp, una implementación propia del autor. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normas, los kernels de convolución, los sesgos y otros tensores pequeños permanecen en flotante de 32 bits. Los tipos K requieren filas con un múltiplo de 256 pesos; el resto de filas usan el tipo uniforme más cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido: incluye pesos, hiperparámetros, tokenizador y cabeza del modelo.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Clasificación de pares de frases: el tokenizador acepta dos sentencias (`tokenizer("first sentence", "second sentence")`), lo que sugiere tareas de inferencia textual o similitud semántica.
- Extracción de logits por secuencia mediante `model(**inputs).logits`.
- Ejecución en PyTorch tras descomprimir los pesos con `load_model` del repositorio NexteraBERTv2.cpp.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio (es un encoder de clasificación).
- Capacidades multilingües: no; solo inglés.

## Casos de uso

- Clasificación de sentimiento o intención en inglés: el modelo puede procesar pares de frases y devolver logits para decidir entre clases, con un coste de 44 MiB en Q4_K_M, adecuado para servicios de bajo tráfico o entornos con CPU.
- Detección de duplicados o similitud semántica: al aceptar dos sentencias como entrada, puede usarse para decidir si dos textos son equivalentes, integrándose en pipelines de deduplicación de contenidos.
- Filtrado de contenido en pipelines de ingesta: clasificar documentos o comentarios en inglés antes de indexarlos, con un modelo lo bastante pequeño para ejecutarse en paralelo en varios hilos.
- Clasificación en dispositivos con recursos limitados: la versión Q4_K_M (44,2 MiB) cabe en cualquier máquina y permite inferencia en CPU sin GPU.
- Evaluación de calidad de datos: usar el clasificador para etiquetar muestras de un corpus en inglés y medir la distribución de clases antes de entrenar otros modelos.
- Prototipado de investigación en NLP: al ser un encoder pequeño con licencia MIT, es útil como línea base para comparar técnicas de cuantización (las métricas de MCC y acuerdo con fp32 están publicadas).
- Servicio de moderación ligero: clasificar mensajes en inglés en tiempo real en un servidor modesto, siempre que se integre mediante el script de NexteraBERTv2.cpp.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al modelo en fp32 (500 ejemplos de validación, posiciones enmascaradas para un encoder). Los valores distintos de la coseno están multiplicados por 100:

| Tipo de fichero | MCC | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 65,21 | - | - |
| F32 | 65,21 | 100,00 | 1,0000 |
| F16 | 65,21 | 100,00 | 1,0000 |
| Q8_0 | 64,75 | 99,80 | 0,9999 |
| Q6_K | 64,67 | 99,40 | 0,9985 |
| Q5_K_M | 65,74 | 99,40 | 0,9947 |
| Q4_K_M | 65,07 | 97,60 | 0,9876 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 44,2 MiB (Q4_K_M) y 240,0 MiB (F32) solo para los pesos; el modelo se descomprime a PyTorch, por lo que el consumo real en memoria es el del modelo en fp32 en RAM/VRAM más el fichero GGUF.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier tarjeta con más de 1 GB de VRAM puede alojarlo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (incluso integradas) por el tamaño reducido.
- Opciones de despliegue: únicamente mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp. No es compatible con vLLM, llama.cpp (`llama-server`, `llama-embedding`), Ollama ni TGI, porque llama.cpp no reconoce esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| NexteraBERTv2-small-cola-gguf | 62,0 M | no disponible | MIT | GGUF (solo NexteraBERTv2.cpp) | Clasificación en inglés; no carga en llama.cpp |
| BERT-base (referencia) | 110 M | 512 tokens | Apache 2.0 | safetensors, GGUF (compatible llama.cpp) | Ecosistema amplio, soporte en llama.cpp y transformers |
| DistilBERT-base | 66 M | 512 tokens | Apache 2.0 | safetensors, GGUF | Tamaño comparable, soporte estándar en herramientas |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada; la comparativa se limita a parámetros, licencia y compatibilidad de formato.

## Limitaciones y advertencias

- Los ficheros GGUF no cargan en `llama-server` ni en `llama-embedding`; el único camino de uso es el script Python del repositorio NexteraBERTv2.cpp, lo que limita la portabilidad y el soporte de la comunidad.
- El modelo solo soporta inglés; no se ha validado en otros idiomas.
- No se especifica la longitud máxima de contexto, lo que impide planificar entradas largas con seguridad.
- El ajuste fino es para clasificación de secuencias; no es un modelo generativo y no debe usarse para tareas de generación.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre tasas de alucinación (no aplica en clasificación, pero sí el riesgo de clasificaciones erróneas en dominios fuera de distribución).
- La licencia MIT permite uso comercial, pero la dependencia de una implementación propia del autor (NexteraBERTv2.cpp) implica revisar el mantenimiento y la licencia de ese repositorio antes de llevarlo a producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-cola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-cola
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
