# s1mply-parad0x1cal/EmbeddingGemma-2-270M-IDP-PDX

## Resumen

EmbeddingGemma-2-270M-IDP-PDX es una imagen de pesos cuantizada del encoder bidireccional Google EmbeddingGemma 2 (270M de parámetros), empaquetada por el usuario s1mply-parad0x1cal en el formato propietario PDX v2 del motor de inferencia Paradox Engine. El modelo original de Google es un encoder de texto y código diseñado para generar un vector L2-normalizado por entrada, orientado a búsqueda semántica, recuperación de información y comparación de similitud entre textos y fragmentos de código.

La imagen aplica cuantización IDP-Trellis con escalas BF16 y calibración específica para recuperación en cuatro anchos Matryoshka (MRL): 768, 512, 256 y 128 dimensiones. El paquete pesa 207.222.036 bytes entre la imagen principal (175.042.560 bytes) y ocho archivos auxiliares, y ocupa una arena estática de GPU de 343,97 MiB para 8.192 tokens empaquetados.

Su relevancia radica en que ofrece una alternativa de muy bajo consumo de VRAM (en torno a 450-487 MiB de proceso medido) para indexación masiva de documentos y código, con aceleraciones de hasta 3,57× frente a GGUF Q8_0 en la GTX 1070 y 1,72× en la RX 6900 XT. La contrapartida es que requiere Paradox Engine v0.7.0 y un tokenizador específico: ni Transformers, ni vLLM, ni las herramientas GGUF pueden cargar la imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional tipo transformer (EmbeddingGemma 2 de Google, extraído como encoder de texto) |
| Parametros totales | 270M (según el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens empaquetados (tamaño de la arena estática); límite por petición de 8.192 tokens totales incluyendo prefijos y tokens de frontera |
| Tipos de cuantizacion | IDP-Trellis con escalas BF16; comparado en la model card frente a GGUF Q8_0 y Q4_0 |
| Idiomas soportados | No disponible (la model card no especifica lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | PDX v2 (formato propietario de Paradox Engine); no compatible con safetensors, GGUF ni otros formatos estándar |

## Arquitectura y entrenamiento

El modelo base es Google EmbeddingGemma 2, un encoder bidireccional que produce un único vector unitario por entrada. Paradox Engine extrae el encoder de texto del modelo original, lo cuantiza mediante IDP-Trellis con escalas BF16 y lo calibra para tareas de recuperación en cuatro anchos Matryoshka (MRL) de 768, 512, 256 y 128 dimensiones. La normalización L2 se realiza en FP32 tras el recorte de dimensiones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card indica que los pesos, el tokenizador y los ajustes de tarea provienen de Google bajo licencia Apache-2.0, y que la imagen PDX incorpora atribución y registro de cambios en los archivos LICENSE y NOTICE. La cuantización y calibración son mediciones locales del autor de la imagen, no del modelo original.

## Capacidades

- Generación de embeddings de texto y código: un vector L2-normalizado por entrada, con anchos seleccionables de 768 (por defecto), 512, 256 o 128 dimensiones.
- Tareas gestionadas mediante el parámetro `task` o `prompt_name`: `query`, `code_query`, `document` (con `title` opcional), `sts`, `classification` y `clustering`.
- Modo raw para texto sin formatear o matrices de IDs de tokens enteros usados literalmente.
- Búsqueda y recuperación: ranking por producto escalar descendente entre vectores de consulta y de documento.
- Soporte de API compatible con OpenAI en el endpoint `/v1/embeddings`, con formatos de codificación `float` y `base64` (float32 little-endian IEEE-754).
- Procesamiento por lotes: entrada única o array ordenado de cadenas o arrays de tokens; límites de 32 elementos por lote, 8.192 tokens totales y 1 MiB de JSON.
- Sin capacidades de chat, imagen, audio ni vídeo: el worker solo sirve texto y código.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar fragmentos de documentación con la tarea `document` y consultar con `query`, usando vectores de 512 o 768 dimensiones para equilibrar calidad y tamaño del índice.
- Recuperación de código en repositorios: emplear `code_query` para localizar funciones o fragmentos relevantes a partir de descripciones en lenguaje natural, aprovechando la calibración específica del modelo en MTEB(Code, v1).
- Sistemas RAG de bajo presupuesto de VRAM: desplegar el worker en una GTX 1070 con unos 454 MiB de VRAM de proceso, lo que permite convivir con un modelo generador en la misma GPU.
- Clasificación y clustering de textos: generar embeddings con las tareas `classification` o `clustering` y aplicar clasificadores lineales o algoritmos de agrupamiento sobre los vectores resultantes.
- Deduplicación y similitud entre documentos: comparar pares de textos con la tarea `sts` para detectar duplicados o medir proximidad semántica.
- Indexación masiva por lotes: procesar lotes de 16 × 512 tokens con aceleraciones de 1,72× a 3,57× frente a GGUF Q8_0, reduciendo el tiempo de construcción de índices grandes.
- Búsqueda híbrida con recorte Matryoshka: almacenar vectores de 128 o 256 dimensiones para una primera fase de recuperación y recalcular a 768 dimensiones solo sobre los candidatos.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| MTEB(Code, v1) | 78,9204 | Imagen calibrada limpia, 12 tareas; medición local |
| Diferencia vs. profesor BF16 | -0,3497 puntos | La imagen queda por debajo del modelo BF16 original |
| Diferencia vs. Q4_0 | +0,6045 puntos | La imagen supera a la cuantización Q4_0 |
| nDCG@10 a 768d | 0,86773059 | Panel separado de 4.096 consultas y 12.288 documentos |
| Consistencia entre GPUs | 16.384 vectores idénticos bit a bit | GTX 1070 FE y RX 6900 XT |

| GPU | VRAM de servicio | Latencia p95 de consulta | Vectores/s PDX | Vectores/s Q8_0 | Aceleración de indexación |
|---|---:|---:|---:|---:|---:|
| GTX 1070 FE (Pascal) | 454,00 MiB | 9,979 ms | 19,755 | 5,530 | 3,57× |
| RX 6900 XT (RDNA2) | 486,57 MiB | 6,556 ms | 33,765 | 19,624 | 1,72× |

La comparativa P2 usa vectores de 768 dimensiones, lotes de indexación de 16 × 512 tokens y el GGUF de mayor calidad que cumple el umbral en cada tarjeta. Los tiempos de Radeon incluyen regulación térmica emparejada. El adaptador de prueba nativo mide la ruta del encoder; la latencia HTTP depende además de tokenización, serialización y transporte. El autor advierte que la precisión y el rendimiento en otros conjuntos de datos o dispositivos pueden diferir.

## Requisitos de hardware

- VRAM de inferencia: arena estática de GPU de 360.681.472 bytes (343,97 MiB) para 8.192 tokens empaquetados; el proceso completo mide 454,00 MiB en GTX 1070 FE y 486,57 MiB en RX 6900 XT, incluyendo runtime y driver.
- GPU validadas: GTX 1070 FE (Pascal, `cuda sm_61 cuda:0`) y RX 6900 XT (RDNA2, `hip gfx1030 hip:0`).
- Cabe holgadamente en GPU consumer: el consumo inferior a 500 MiB permite ejecutarlo junto a otros modelos en tarjetas de 8 GB o más.
- Despliegue: exclusivamente mediante Paradox Engine v0.7.0 con el tokenizador suministrado; no es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p95 de consulta de 9,979 ms en GTX 1070 y 6,556 ms en RX 6900 XT; 19,755 y 33,765 vectores/s respectivamente en indexación PDX.
- Compilación: requiere compilar el backend con `make PARADOX_BACKEND=... PARADOX_ARCH=... all primitives` y validar con `tools/paradox-probe --suite qualify` antes de servir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma-2-270M-IDP-PDX | 270M | 8.192 tokens empaquetados | MTEB(Code, v1) 78,9204 (medición local) | Apache-2.0 | Solo Paradox Engine v0.7.0 |
| Google EmbeddingGemma 2 (BF16) | 270M | No disponible | 0,3497 puntos por encima de la imagen PDX | Apache-2.0 | Pesos originales en Hugging Face |
| EmbeddingGemma 2 en GGUF Q8_0 | 270M | No disponible | Inferior en velocidad: 5,530 vs. 19,755 vectores/s en GTX 1070 | Apache-2.0 (derivada) | Herramientas GGUF |
| EmbeddingGemma 2 en GGUF Q4_0 | 270M | No disponible | 0,6045 puntos por debajo de la imagen PDX en MTEB(Code, v1) | Apache-2.0 (derivada) | Herramientas GGUF |

## Limitaciones y advertencias

- Dependencia de un runtime propietario: la imagen solo carga en Paradox Engine v0.7.0 con el tokenizador suministrado; no funciona con Transformers, vLLM ni herramientas GGUF.
- Pérdida de precisión frente al modelo original: 0,3497 puntos por debajo del profesor BF16 en MTEB(Code, v1), según mediciones locales del autor.
- Sin información sobre idiomas soportados ni sobre sesgos del modelo base en la documentación disponible.
- Riesgo de alucinación no aplica en sentido generativo, pero los embeddings pueden producir recuperaciones erróneas en dominios fuera de la calibración; el autor advierte que la precisión en otros datasets puede diferir.
- Límites estrictos de entrada: las peticiones que superan 32 elementos, 8.192 tokens totales o 1 MiB de JSON se rechazan sin truncar, lo que exige trocear manualmente los lotes grandes.
- Los vectores de un índice deben generarse siempre con el mismo modelo, las mismas convenciones de tarea y el mismo ancho; mezclar configuraciones invalida la comparación por producto escalar.
- Validación limitada a dos GPUs concretas (GTX 1070 FE y RX 6900 XT); el rendimiento en otras arquitecturas no está verificado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción comunitaria ni de mantenimiento continuado.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones de LICENSE y NOTICE del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/s1mply-parad0x1cal/EmbeddingGemma-2-270M-IDP-PDX
- Modelo base: https://huggingface.co/google/embeddinggemma-2/tree/f9972ac22e696a105c482202646979e33e4b5a1e
- Repositorio Paradox Engine: https://github.com/s1mply-parad0x1cal/paradox-engine
- Informes de cualificación v0.7: https://github.com/s1mply-parad0x1cal/paradox-engine/tree/v0.7.0/docs/v0.7/embeddinggemma2
