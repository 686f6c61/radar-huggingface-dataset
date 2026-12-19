# Xylolabs/OmniEVIE-4B-GGUF

## Resumen

OmniEVIE-4B-GGUF es la version cuantizada en formato GGUF de OmniEVIE-4B, un modelo de recuperacion multimodal y multi-vector desarrollado originalmente por Tencent IMA Product Center y Tencent Youtu Lab. El modelo base es un sistema unificado de embeddings de 4.500 millones de parametros (4.210.996.224 segun los metadatos del Hub) que sirve tanto para recuperacion de texto como de imagen y documentos, y que alcanza el primer puesto en el MMEB-Leaderboard (excluyendo audio) en 190 tareas. Esta variante GGUF, publicada por Xylolabs, permite ejecutar el modelo con llama.cpp en hardware mas modesto mediante cuantizaciones de 8, 6, 5 y 4 bits.

La relevancia de esta ficha radica en que la cuantizacion reduce el peso de 4,49 GB (Q8_0) a 2,57 GB (Q4_K_S) con una perdida minima de calidad: el nDCG@10 en ViDoRe V3 CS pasa de 80,01 a 79,56 y el hit@1 en MSCOCO t2i se mantiene en torno a 80,2-80,8. El modelo emplea una arquitectura de interaccion tardia (late-interaction) con vectores de 2048 dimensiones por token y puntuacion MaxSim, lo que lo hace adecuado para recuperacion a escala de millones de registros con latencia de milisegundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas de atencion bidireccional completa (base Qwen3.5), proyeccion Prefix-MRL, clustering espacio-temporal Ward (ST-HAC) y puerta de saliencia de consulta aprendida (query_gate) |
| Parametros totales | 4.210.996.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S; torre de vision en BF16 o Q8_0 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con NOTICE de Tencent) |
| Formato de pesos | GGUF (llama.cpp); mmproj separado en BF16 o Q8_0 |

## Arquitectura y entrenamiento

El modelo base OmniEVIE-4B se construye sobre Qwen3.5 con capas de atencion bidireccional completa, lo que permite representaciones contextuales simetricas adecuadas para tareas de recuperacion. Incorpora tres innovaciones tecnicas destacables: una proyeccion Prefix-MRL que permite truncar la dimensionalidad de los embeddings, un esquema de clustering espacio-temporal Ward (ST-HAC) para la compresion de documentos, y una puerta de saliencia de consulta aprendida (`query_gate.safetensors`) que filtra los tokens mas relevantes de la consulta.

El modelo soporta dos modos de recuperacion: el modo Full, que conserva todos los tokens con precision no comprimida de 2048 dimensiones (puntuacion 60,68), y el modo Compressed, que destila cada documento en como maximo 128 vectores de 64 dimensiones en int8 (menos de 9.472 bytes por registro, 8,82 GiB por millon de registros). La cuantizacion GGUF de Xylolabs convierte los pesos a formato llama.cpp y mantiene la torre de vision como un mmproj BF16 separado, dejando fuera la entrada de video. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Recuperacion multimodal de texto, imagen y documentos mediante embeddings multi-vector con interaccion tardia.
- Puntuacion MaxSim sobre vectores normalizados de 2048 dimensiones por token (modo Full) o representaciones comprimidas de 128 x 64D int8 (modo Compressed).
- Extraccion de caracteristicas (feature-extraction) para pipelines de busqueda y ranking.
- Soporte de conversaciones multi-turno mediante plantilla de chat (`chat_template.jinja`) con marcador `<__media__>` para imagenes.
- Capacidad de procesar imagenes y documentos a traves de la torre de vision (mmproj BF16 o Q8_0).
- Entrada de video no incluida en esta cuantizacion GGUF.
- No se dispone de informacion sobre soporte de tool calling, agentes o modo de razonamiento.

## Casos de uso

- Recuperacion de documentos visuales a escala empresarial: el modelo puede indexar y recuperar paginas de documentos, tablas y figuras mediante embeddings multi-vector, con la opcion de comprimir cada documento a menos de 9,5 KB para manejar millones de registros en 8,82 GiB.
- Busqueda multimodal en comercio electronico: permite recuperar productos a partir de consultas en texto o imagen, usando la puntuacion MaxSim sobre los vectores de 2048 dimensiones para ordenar resultados con alta precision.
- Sistemas de preguntas y respuestas sobre documentacion tecnica: la capacidad de representar detalles finos (celdas de tablas, clausulas enterradas) lo hace adecuado para RAG sobre manuales y contratos.
- Indexacion de articulos cientificos y literatura: el rendimiento en ViDoRe V3 CS (nDCG@10 de 80,01 en Q8_0) lo posiciona para recuperacion de paginas academicas con figuras y ecuaciones.
- Motor de busqueda de imagenes por texto: con hit@1 de 80,2 en MSCOCO t2i, puede alimentar buscadores visuales que recuperan imagenes a partir de descripciones textuales.
- Clasificacion y deduplicacion de contenido multimodal: los embeddings normalizados permiten calcular similitud coseno entre documentos e imagenes para agrupar o filtrar contenido duplicado.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S (2,57 GB) permiten ejecutar el modelo en GPUs de consumo para prototipos y aplicaciones de recuperacion locales.

## Benchmarks y rendimiento

Datos de recuperacion en ViDoRe V3 computer science (1.360 paginas, 1.290 consultas) y MMEB MSCOCO_t2i y Wiki-SS-NQ (1.000 consultas cada uno), con MaxSim completo de 2048 dimensiones:

| Fichero | Tamano | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Coseno query-token vs fp32 | Coseno page-token vs fp32 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 4,49 GB | 80,01 | 80,2 | 85,2 | 0,9960 | 0,9706 |
| Xylolabs Q6_K | 3,47 GB | 79,84 | 79,9 | 85,5 | 0,9840 | 0,9655 |
| Xylolabs Q5_K_M | 3,10 GB | 79,91 | 80,3 | 85,5 | 0,9822 | 0,9551 |
| Xylolabs Q4_K_M | 2,74 GB | 79,55 | 80,8 | 85,5 | 0,9657 | 0,9258 |
| Xylolabs Q4_K_S | 2,57 GB | 79,56 | 80,2 | 85,8 | 0,9715 | 0,9202 |

La torre de vision se distribuye como `mmproj-OmniEVIE-4B-BF16.gguf` (0,68 GB) o `mmproj-OmniEVIE-4B-Q8_0.gguf` (0,37 GB). El modelo base reporta el primer puesto en MMEB-Leaderboard (excluyendo audio) con 84,70 en Visual Doc, 52,97 en Text y 54,14 en Agent.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,57 GB (Q4_K_S) y 4,49 GB (Q8_0) para los pesos, mas 0,37-0,68 GB del mmproj de vision y el overhead de contexto y activaciones.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para las cuantizaciones bajas; A100, H100 o RTX 4090 para mayor throughput y modo Full sin comprimir.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) con las cuantizaciones Q4 y Q5.
- Opciones de despliegue: llama.cpp con la rama `omnievie` de Xylolabs (requerida, ya que las builds estandar fallan con "wrong number of tensors; expected 380, got 378" por no cargar la proyeccion densa dense_2); el binario `llama-mtmd-embedding` realiza el embedding de texto e imagen en una sola pasada. No se indica soporte para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniEVIE-4B-GGUF (Xylolabs) | 4,21 B | no disponible | ViDoRe V3 CS nDCG@10 79,55-80,01; MSCOCO t2i hit@1 79,9-80,8 | Apache 2.0 | GGUF en Hugging Face |
| OmniEVIE-4B (Tencent, fp32) | 4,5 B | no disponible | ViDoRe V3 CS nDCG@10 80,01 (referencia); MMEB #1 no-audio | Apache 2.0 | Safetensors en Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La entrada de video queda excluida en esta cuantizacion GGUF, aunque el modelo base la contempla.
- Requiere una rama especifica de llama.cpp (`omnievie`, commit 1f190c83); las builds estandar fallan al cargar el modelo por la ausencia de la proyeccion densa dense_2.
- La cuantizacion introduce degradacion en la similitud de los vectores de pagina: el coseno frente a fp32 baja hasta 0,9202 en Q4_K_S, lo que puede afectar a tareas de recuperacion muy sensibles.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- La licencia Apache 2.0 permite uso comercial, pero incluye el NOTICE de Tencent que debe conservarse.
- El modelo esta orientado a extraccion de caracteristicas y recuperacion, no a generacion de texto conversacional; el pipeline declarado es feature-extraction.
- No se dispone de datos sobre longitud de contexto maxima ni sobre el comportamiento en consultas fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Repositorio GitHub de Tencent: https://github.com/Tencent/OmniEVIE
- Rama llama.cpp de Xylolabs: https://github.com/XylolabsInc/llama.cpp/tree/omnievie
- Paper arXiv: https://arxiv.org/abs/2611.32203
- MMEB-Leaderboard: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- Papers with Code MMEB-v3: https://paperswithcode.co/api/v1/papers/133834/leaderboard-badge-link?eval=50841
- Papers with Code ViDoRe V3: https://paperswithcode.co/api/v1/papers/133834/leaderboard-badge-link?eval=50842
