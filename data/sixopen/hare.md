# SixOpen/HARE

## Resumen

HARE (Stateful Embeddings via State Gated Parallel Recurrence) es una familia de modelos de embeddings de texto y multimodales desarrollada por SixOpen, construida sobre el backbone Alibaba-NLP/gte-modernbert-base. Su propuesta central es convertir un modelo de embeddings estatico en uno con estado: mantiene la atencion local por ventana deslizante del backbone e incorpora, en paralelo a cada capa local, una rama recurrente basada en la regla delta con compuertas Householder (SGPR).

El problema que resuelve es la necesidad de reencodificar desde cero todo el contenido cuando se anade informacion nueva a un documento. Con HARE, el chunk 0 se procesa de forma identica al modelo base (la compuerta residual se anula y los embeddings no cambian), pero se escribe una matriz de estado de tamano fijo (2,8 MB por flujo de texto, 2,6 MB por flujo multimodal). Los chunks de continuacion transportan el contexto del prefijo con memoria O(1) por flujo y computo total O(N), lo que permite streaming sin limite de longitud y busqueda progresiva sobre ficheros de video parcialmente descargados.

El modelo de texto HARE v2 tiene 191 millones de parametros y 768 dimensiones de embedding. La variante HARE-Omni anade 20 adaptadores SGPR (26,44 millones de parametros, 50,5 MiB) sobre las 20 capas de atencion por ventana deslizante de google/embeddinggemma-2 (740M) congelado. La licencia es Apache 2.0 y el repo ocupa 1,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HARE v2: ModernBERT (atencion local por ventana deslizante) + rama recurrente paralela con regla delta con compuertas Householder (SGPR). HARE-Omni: EmbeddingGemma 2 congelado + 20 adaptadores SGPR |
| Parametros totales | HARE v2: 191M (0,19B). HARE-Omni: 740M base congelado + 26,44M de adaptadores SGPR (50,5 MiB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana local del backbone; streaming sin limite mediante estado recurrente (evaluado con flujos de 32K tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga via transformers con trust_remote_code=True) |

## Arquitectura y entrenamiento

HARE v2 conserva intacta la atencion local por ventana deslizante preentrenada de GTE-ModernBERT-base y monta, junto a cada capa local, una rama recurrente paralela de regla delta con compuertas Householder (SGPR). La rama se activa mediante una compuerta residual condicionada a la presencia de una matriz de estado entrante: en entradas independientes (chunk 0) la compuerta evalua a cero y los embeddings del backbone quedan inalterados, mientras se escribe el estado inicial; en chunks de continuacion, la matriz de estado de tamano fijo transporta el contexto del prefijo. El coste es O(1) de memoria por flujo y O(N) de computo total en streaming.

El entrenamiento se realizo en dos fases y sin datos sinteticos de tipo needle ni passkey. La fase 1 alinea los embeddings de contenido con mean pooling frente a GTE-ModernBERT-base y Qwen3-Embedding-0.6B; la fase 2 congela el backbone y entrena unicamente los adaptadores causales de streaming. HARE-Omni aplica el mismo mecanismo sobre google/embeddinggemma-2 congelado, con 20 adaptadores SGPR sobre sus 20 capas de atencion por ventana deslizante, y mantiene paridad exacta (diferencia maxima absoluta 0,0) en entradas independientes de texto, video y voz.

## Capacidades

- Generacion de embeddings de texto para recuperacion y busqueda semantica (feature-extraction).
- Embeddings multimodales en HARE-Omni: texto, video real y voz (LibriSpeech 16 kHz).
- Streaming de contexto largo sin limite de longitud mediante estado recurrente de tamano fijo.
- Paridad exacta con el modelo base en entradas independientes (chunk 0), lo que permite sustitucion directa sin reentrenar pipelines existentes.
- Busqueda progresiva sobre ficheros de video fMP4 parcialmente descargados (evaluado a 25 %, 50 % y 100 % de bytes recibidos).
- Soporte de dimensiones MRL (Matryoshka Representation Learning) en HARE-Omni: 128, 256, 512 y 768.
- Recuperacion con MaxSim por tokens y con pooling CLS/mean segun configuracion.
- Capacidad de binding entre clips disjuntos de vocabulario mediante el estado transportado (cross clip binding).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento.

## Casos de uso

- Recuperacion sobre documentos muy largos en streaming: el modelo procesa un documento por chunks llevando el estado de 2,8 MB entre ellos, de modo que la recuperacion sobre textos de decenas de miles de tokens no requiere reencodificar el prefijo ni truncar el contexto.
- Busqueda progresiva sobre video en descarga: con HARE-Omni, a partir del 25 % de los bytes recibidos de un fMP4 ya hay 11 de 12 clips elegibles y la precision pasa del 50 % (reset sin estado) al 81,25 %, lo que permite indexar mientras se descarga.
- Indexacion incremental de bases documentales: al anadir contenido nuevo a un documento ya indexado solo se procesan los chunks nuevos con el estado previo, evitando el coste de reencodificar el documento completo.
- Busqueda semantica multilingue limitada a ingles en pipelines RAG: los embeddings de 768 dimensiones y la paridad exacta con GTE-ModernBERT-base permiten sustituir el modelo base en un pipeline existente sin recalibrar umbrales de similitud.
- Recuperacion de voz y video para archivado multimedia: HARE-Omni obtiene R@1 del 100 % en LibriSpeech y del 94,74 % en Kinetics-Mini en entradas independientes, con dimensiones reducibles a 128 para almacenamiento compacto.
- Analisis de documentos con referencias anafóricas: en el benchmark de recuperacion causal dura, el modo stream_carry alcanza 88,28 de nDCG@10 en Wiki Anaphora frente a 82,97 del baseline con solapamiento de 64 tokens.
- Deteccion de contenido relevante en flujos continuos: el estado fijo por flujo permite mantener contexto entre clips o fragmentos sucesivos sin almacenar el historial completo de tokens.

## Benchmarks y rendimiento

LongEmbed (6 tareas; Needle/Passkey nDCG@1, resto nDCG@10):

| Modelo / protocolo | Parametros | Needle | Passkey | NarrativeQA | QMSum | WikimQA | SummScreenFD | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| dewey_en_beta-MultiVectors (publicado, offline span) | 0,40B | 83,00 | 98,50 | 72,18 | 67,50 | 99,13 | 99,21 | 86,59 |
| HARE v2 (32K stream token MaxSim) | 0,19B | 79,50 | 97,00 | 69,74 | 74,61 | 99,21 | 97,24 | 86,22 |
| voyage-multilingual-2 (publicado, API) | API | 75,20 | 97,00 | 64,70 | 51,50 | 87,50 | 99,10 | 79,17 |
| dewey_en_beta-SingleVector (publicado) | 0,40B | 54,00 | 94,50 | 64,86 | 62,65 | 94,68 | 97,19 | 77,98 |
| HARE v2 (8K matched token MaxSim) | 0,19B | 71,00 | 84,75 | 50,74 | 59,76 | 93,94 | 98,28 | 76,41 |
| GTE-ModernBERT-base (8K token MaxSim) | 0,15B | 58,50 | 84,75 | 53,72 | 61,63 | 95,64 | 98,01 | 75,38 |
| inf-retriever-v1 (publicado) | 7,10B | 61,50 | 78,80 | 60,70 | 55,10 | 85,80 | 97,40 | 73,19 |
| GTE-ModernBERT-base (8K CLS indep) | 0,15B | 54,50 | 87,75 | 44,36 | 52,32 | 92,41 | 97,50 | 71,47 |
| HARE v1 (256 token chunk MaxSim) | 0,17B | 84,00 | 96,30 | 54,20 | 44,20 | 73,60 | 72,20 | 70,75 |

Recuperacion causal dura en streaming (460 documentos, nDCG@10):

| Modo | Wiki Anaphora | SummScreenFD | GovReport | Qasper | Media |
|---|---:|---:|---:|---:|---:|
| GTE overlap64 | 82,97 | 69,29 | 93,40 | 65,31 | 77,74 |
| GTE offline_late | 86,44 | 72,34 | 97,00 | 67,11 | 80,72 |
| HARE v2 reset | 84,85 | 69,47 | 93,09 | 65,55 | 78,24 |
| HARE v2 shuffled state (control) | 85,96 | 70,80 | 93,80 | 65,99 | 79,14 |
| HARE v2 overlap64 | 86,72 | 72,21 | 94,14 | 70,43 | 80,88 |
| HARE v2 stream_carry | 88,28 | 73,09 | 94,32 | 68,18 | 80,97 |
| HARE v2 offline_late | 94,00 | 96,80 | 98,82 | 90,58 | 95,05 |

BEIR corto y LoCo Core (nDCG@10):

| Modelo | SciFact | NFCorpus | LoCo Stream | LoCo Offline |
|---|---:|---:|---:|---:|
| GTE-ModernBERT-base (CLS) | 76,20 | 34,37 | 80,34 | 80,34 |
| GTE-ModernBERT-base (mean) | 69,91 | 30,66 | 75,38 | 70,50 |
| HARE v2 (unwrapped) | 71,93 | 19,27 | 77,90 | 79,43 |
| HARE v2 (CLS/SEP wrapped, content mean) | 74,41 | 34,61 | 77,90 | 79,43 |

HARE-Omni, paridad multimodal en entradas independientes (S = None):

| Modalidad / dataset | Dimensiones MRL | Diferencia maxima absoluta vs base | R@1 |
|---|---|---:|---:|
| Consultas de texto | 768 | 0,0 | no disponible |
| Video real (Kinetics-Mini, 19 clips) | 128, 256, 512, 768 | 0,0 | 94,74 % |
| Voz real (LibriSpeech 16 kHz, 12 clips) | 768 | 0,0 | 100,0 % |

HARE-Omni, cross clip binding (vocabulario disjunto, azar = 50,0 %):

| Distancia | HARE-Omni Carry | Reset | Indep Mean | Stock Offline | Swapped State |
|---|---:|---:|---:|---:|---:|
| 3 rellenos (828 tokens) | 87,50 % | 50,00 % | 50,00 % | 53,12 % | 12,50 % |
| 6 rellenos (1656 tokens) | 79,17 % | 50,00 % | 50,00 % | 50,00 % | 20,83 % |

HARE-Omni, streaming progresivo fMP4 con relleno real de Kinetics-Mini:

| Bytes recibidos | Tamano medio de prefijo | Elegibles | Stateless Reset | HARE-Omni Carry |
|---|---:|---:|---:|---:|
| 10 % | 16,9 KB | 0/12 | 50,00 % | 50,00 % |
| 25 % | 42,3 KB | 11/12 | 50,00 % | 81,25 % |
| 50 % | 84,6 KB | 12/12 | 50,00 % | 85,42 % |
| 100 % | 169,3 KB | 12/12 | 50,00 % | 85,42 % |

## Requisitos de hardware

- HARE v2 (191M parametros): inferencia en FP32 en torno a 1 GB de VRAM por copia del modelo; en FP16/BF16 aproximadamente la mitad. La RAM adicional por flujo de streaming es de 2,8 MB para texto y 2,6 MB para multimodal, independiente de la longitud del documento.
- HARE-Omni: 740M de backbone congelado mas 26,44M de adaptadores (50,5 MiB); el backbone domina el consumo de memoria.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 4090, RTX 3090 o inferiores con 8-12 GB de VRAM para HARE v2; HARE-Omni requiere algo mas de margen pero sigue siendo viable en consumer.
- No se especifican GPU de datacenter recomendadas en la informacion disponible.
- Opciones de despliegue: transformers con AutoModel y trust_remote_code=True; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el requisito de codigo personalizado (custom_code) limita los servidores de inferencia que lo soportan de serie.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / protocolo | LongEmbed media | Licencia |
|---|---|---|---|---|
| HARE v2 | 0,19B | Streaming sin limite (32K evaluado) | 86,22 (32K stream MaxSim) / 76,41 (8K matched) | Apache 2.0 |
| GTE-ModernBERT-base | 0,15B | 8K, sin estado | 75,38 (8K token MaxSim) / 71,47 (CLS indep) | Apache 2.0 |
| dewey_en_beta | 0,40B | Offline span / single vector | 86,59 / 77,98 | no disponible |
| inf-retriever-v1 | 7,10B | Publicado | 73,19 | no disponible |
| voyage-multilingual-2 | API | Publicado | 79,17 | propietaria (API) |

HARE v2 iguala o supera a dewey_en_beta en protocolo 32K con menos de la mitad de parametros (0,19B frente a 0,40B) y supera a inf-retriever-v1 (7,10B) en la mayoria de tareas LongEmbed. Frente a su propio backbone, GTE-ModernBERT-base, la mejora en protocolo comparable (8K matched) es de 76,41 frente a 75,38, y de 86,22 frente a 75,38 cuando se aprovecha el streaming a 32K.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- En BEIR de contexto corto, HARE v2 (unwrapped) obtiene 19,27 en NFCorpus frente a 34,37 de GTE-ModernBERT-base (CLS), y 71,93 frente a 76,20 en SciFact; con el envoltorio CLS/SEP y mean de contenido recupera hasta 34,61 y 74,41, por lo que el formato de pooling afecta de forma critica.
- El beneficio del estado solo aparece en continuacion: en modo reset, HARE v2 queda por debajo del baseline GTE con solapamiento (78,24 frente a 77,74 de media, pero por debajo en GovReport y SummScreenFD).
- La diferencia entre streaming (80,97) y offline_late (95,05) en recuperacion causal dura es de 14 puntos de nDCG@10, por lo que el streaming no sustituye a un reencodificado completo cuando la precision es critica.
- El control con estado barajado obtiene 79,14 frente a 80,97 de stream_carry, lo que indica que parte de la senal proviene del propio mecanismo y no solo de la informacion transportada; conviene validar en el dominio propio.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero los embeddings no verifican la veracidad del contenido recuperado.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del autor del modelo en el entorno de produccion.
- El modelo y el repo son muy recientes (creado en marzo de 2026) y con muy poca adopcion (41 descargas, 2 likes); no hay evidencia de despliegue en produccion a escala.
- No se documentan tipos de cuantizacion ni soporte en servidores de inferencia estandar, lo que puede complicar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SixOpen/HARE
- Demo en Spaces: https://huggingface.co/spaces/SixOpen/HARE
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Backbone de HARE-Omni: https://huggingface.co/google/embeddinggemma-2
