# ryuma007/ettin-17m-decide-distill-GGUF

## Resumen

Ettin-17M Distilled + Domain Decision Bi-Encoder (GGUF) es un modelo bi-encoder ultraligero de 16.797.440 parámetros derivado de jhu-clsp/ettin-encoder-17m, un encoder ModernBERT de 7 capas con dimensión oculta de 256 y 4 cabezas de atención. Lo publica el usuario ryuma007 bajo licencia Apache 2.0 y está pensado para una tarea muy concreta: la clasificación rápida de opciones (`kiln_decide`) dentro del proyecto kiln, ejecutándose íntegramente en CPU.

El modelo se ha destilado a partir de un profesor de 24 capas (EmbeddingGemma 2 en F16) combinando dos objetivos: destilación de matrices de similitud relacional (MSE más divergencia KL con temperatura) y entrenamiento supervisado de matching de opciones sobre AG News, SST-2, Banking77 y Yelp. El resultado es un encoder que genera embeddings de decisión en menos de un milisegundo en CPU de Apple M4 Pro, con un tamaño de 10,71 MB en Q4_0 y 18,72 MB en Q8_0.

Su relevancia actual reside en la eficiencia extrema: frente a la línea base de 167,54 MB, la variante Q4_0 es 15,6 veces más pequeña y 15,6 veces más rápida en CPU, reteniendo el 97,3 % de la precisión media. La variante Q8_0 iguala prácticamente la precisión de la línea base (75,18 % frente a 75,28 %) con un tamaño 8,95 veces menor. Es, por tanto, una pieza de infraestructura para clasificación de intenciones y enrutamiento semántico en dispositivos con recursos limitados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, bi-encoder) |
| Parametros totales | 16.797.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantizacion | Q4_0 (pesos y token_embd), Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ggml), derivado de safetensors del modelo base |
| Capas | 7 |
| Dimension oculta | 256 |
| Cabezas de atencion | 4 |
| Tamano Q4_0 | 10,71 MB |
| Tamano Q8_0 | 18,72 MB |

## Arquitectura y entrenamiento

La base es jhu-clsp/ettin-encoder-17m, un encoder ModernBERT de 7 capas, dimensión 256, 4 cabezas de atención y 8.000 tokens de contexto. Sobre esta columna vertebral se construye un bi-encoder que produce embeddings para comparar una consulta con un conjunto de opciones predefinidas, emitiendo la opción más probable. El modelo no genera texto: es un extractor de características orientado a decisión.

El entrenamiento se realizó durante 6 épocas en Modal A100 con un esquema híbrido. Por un lado, destilación de la matriz de similitud relacional contra el profesor congelado EmbeddingGemma 2 F16 (24 capas) sobre 20.000 textos ingleses no pertenecientes a evaluación, usando MSE más divergencia KL escalada por temperatura. Por otro, entrenamiento supervisado de entropía cruzada para matching de opciones sobre los splits no de evaluación de AG News, SST-2, Banking77 y Yelp. Esta combinación permite que un modelo de 17M parámetros retenga la estructura semántica del profesor de 24 capas a una fracción del coste computacional.

## Capacidades

- Generación de embeddings para clasificación de intenciones y enrutamiento semántico.
- Matching de opciones (option matching) entre una consulta y un conjunto cerrado de etiquetas o categorías.
- Clasificación de texto en dominios de noticias (AG News), análisis de sentimiento (SST-2, Yelp) e intenciones bancarias (Banking77).
- Inferencia en CPU con latencias sub-milisegundo (0,97 ms en Q4_0, 1,23 ms en Q8_0 sobre Apple M4 Pro).
- Ejecución on-device en dispositivos con recursos muy limitados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.
- Multilingüismo limitado al inglés.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz embebidos: el modelo clasifica la consulta del usuario contra un conjunto fijo de intenciones en menos de 1 ms, lo que permite integrarlo en el bucle de captura de audio sin introducir latencia perceptible.
- Clasificación de tickets de soporte en el borde: desplegado en un servidor modesto o incluso en un portátil, asigna categorías (facturación, tarjeta, cuenta) con la precisión medida en Banking77 (80,4 % en Q8_0), evitando enviar datos sensibles a la nube.
- Moderación y etiquetado de contenido en tiempo real: al ocupar 10,71 MB en Q4_0, puede cargarse en memoria junto a otros modelos y clasificar flujos de texto continuos con un coste energético mínimo.
- Filtrado semántico previo en pipelines RAG: actúa como primera etapa para decidir si una consulta requiere recuperación o puede resolverse con una respuesta en caché, reduciendo llamadas a modelos grandes.
- Análisis de sentimiento en dispositivos móviles: con la variante Q8_0 y su 74,1 % en SST-2, permite etiquetar reseñas o comentarios localmente sin conexión.
- Enrutamiento de consultas en sistemas multi-modelo: selecciona qué modelo especializado (código, matemáticas, texto general) debe atender cada petición, aprovechando su velocidad para no penalizar la latencia total.
- Clasificación de noticias en agregadores de bajo consumo: con un 88,8 % en AG News en Q8_0, etiqueta artículos por temática en dispositivos con CPU de gama baja.

## Benchmarks y rendimiento

Evaluación sobre 3.300 preguntas retenidas (AG News 1.000, SST-2 800, Banking77 1.000, Yelp 500) en Apple M4 Pro con `kiln_decide`:

| Modelo | Tamano | Compresion | AG News | SST-2 | Banking77 | Yelp | Precision media | CPU (ms) | Aceleracion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline EG2 (24L/262k Q4_K_XL, zero-shot) | 167,54 MB | 1,00x | 73,3 % | 83,0 % | 84,8 % | 60,0 % | 75,28 % | 15,16 | 1,00x |
| Ettin-17M Hybrid Q4_0 | 10,71 MB | 15,64x | 83,2 % | 72,6 % | 79,3 % | 58,0 % | 73,28 % | 0,97 | 15,63x |
| Ettin-17M Hybrid Q8_0 | 18,72 MB | 8,95x | 88,8 % | 74,1 % | 80,4 % | 57,4 % | 75,18 % | 1,23 | 12,33x |

La variante Q4_0 retiene el 97,3 % de la precisión media de la línea base con una aceleración de 15,63x. La variante Q8_0 retiene el 99,9 % con 12,33x de aceleración. Destaca que ambas variantes superan a la línea base en AG News (83,2 % y 88,8 % frente a 73,3 %), mientras que quedan por debajo en SST-2 y Yelp.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para inferencia en CPU. En Q4_0 ocupa 10,71 MB y en Q8_0 18,72 MB de memoria.
- GPU recomendadas: no aplica; cualquier GPU sería sobredimensionada para este modelo.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con más de 20 MB de memoria libre.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF/ggml; el uso documentado es mediante `kiln-cli` del proyecto kiln.
- Latencia: 0,97 ms por embedding en Q4_0 y 1,23 ms en Q8_0 sobre Apple M4 Pro (CPU). El throughput no se ha publicado en la información disponible, pero a partir de la latencia se puede estimar en torno a 800-1.000 embeddings por segundo en un solo hilo de M4 Pro, cifra no confirmada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (3.300 Qs) | Tamano | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Ettin-17M Hybrid Q4_0 | 16,8M | 8.000 | 73,28 % | 10,71 MB | Apache 2.0 | Hugging Face (GGUF) |
| Ettin-17M Hybrid Q8_0 | 16,8M | 8.000 | 75,18 % | 18,72 MB | Apache 2.0 | Hugging Face (GGUF) |
| EmbeddingGemma 2 (24L/262k Q4_K_XL) | no disponible | no disponible | 75,28 % | 167,54 MB | no disponible | no disponible |
| jhu-clsp/ettin-encoder-17m (base) | 16,8M | 8.000 | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación directa con EmbeddingGemma 2 es la más relevante: el modelo destilado iguala su precisión media con un tamaño 8,95 veces menor en Q8_0. El modelo base Ettin-17M no publica resultados en la información disponible para esta tarea específica de decisión.

## Limitaciones y advertencias

- Modelo especializado en clasificación de opciones; no genera texto ni mantiene conversaciones.
- Solo soporta inglés; cualquier uso en otros idiomas carece de garantías.
- Riesgo de degradación fuera de los dominios de entrenamiento (noticias, sentimiento, banca, reseñas); la precisión en Yelp es notablemente inferior (57,4-58,0 %) a la línea base en otros conjuntos.
- La evaluación se realizó exclusivamente en Apple M4 Pro; el rendimiento en otras CPU puede variar.
- No se han publicado análisis de sesgos; al entrenarse sobre AG News, SST-2, Banking77 y Yelp, puede heredar sesgos de esos corpus.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el profesor (EmbeddingGemma 2) pueden tener condiciones adicionales que conviene verificar antes de un despliegue en producción.
- El repositorio tiene 0,0 GB reportados y solo 274 descargas, con fecha de creación en diciembre de 2026; la madurez y el mantenimiento del proyecto no están garantizados.
- No dispone de soporte para tool calling ni agentes, por lo que no debe emplearse en pipelines que requieran razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryuma007/ettin-17m-decide-distill-GGUF
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Proyecto kiln: https://github.com/RaihanulHaque/kiln
