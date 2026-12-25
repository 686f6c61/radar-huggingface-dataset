# Remidesbois/poneglyph-mlateon-v2-retrieval-fr

## Resumen
Poneglyph · mLateOn v2 es un modelo de recuperación (retrieval) multilingüe de tipo ColBERT (multi-vector, late-interaction) en francés, desarrollado por el usuario Remidesbois, especializado en localizar páginas del manga One Piece a partir de la descripción textual de una escena que un lector recuerda. No trabaja sobre imágenes, sino sobre descripciones textuales de páginas: codifica consultas y documentos por separado en un vector de 128 dimensiones por token y puntúa con MaxSim, de modo que los vectores de página pueden calcularse una sola vez y almacenarse, reduciendo el coste en tiempo de búsqueda.

Se trata de una segunda versión (v2) del modelo `poneglyph-mlateon-retrieval-fr`, obtenida por destilación listwise sobre un conjunto de entrenamiento mayor y afinada de nuevo desde `lightonai/mLateOn` (mmBERT-base, 311,8 M de parámetros). El checkpoint pesa 306.941.184 parámetros según los metadatos del Hub, ocupa 2,1 GB en el repositorio y se distribuye bajo licencia Apache 2.0. Es relevante porque ejemplifica un caso de uso muy específico: búsqueda semántica de escenas en corpus de manga en francés con un modelo de late-interaction ligero y desplegable en CPU mediante ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base) con proyecciones densas 1_Dense, 2_Dense, 3_Dense; esquema ColBERT multi-vector con late-interaction (MaxSim) |
| Parametros totales | 306.941.184 (metadatos del Hub); 311,8 M según la model card para el modelo base mmBERT-base |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Consultas truncadas a 64 tokens y documentos a 600 tokens (`config_sentence_transformers.json`) |
| Tipos de cuantizacion | No se documentan cuantizaciones GGUF; se incluye un encoder de consulta en ONNX fp32 y un archivo de embeddings en fp16 (`onnx/embeddings_fp16.npy`) |
| Idiomas soportados | Francés (fr); los documentos de entrenamiento incluyen una frase corta de búsqueda en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, modelo principal) y ONNX (onnx/query_fp32.onnx) |

## Arquitectura y entrenamiento
El modelo sigue la familia de arquitecturas ColBERT: un encoder tipo transformer (mmBERT-base, 311,8 M de parámetros) seguido de tres cabezas lineales de proyección (`1_Dense`, `2_Dense`, `3_Dense`) que reducen cada token a un vector de 128 dimensiones. La puntuación se realiza mediante MaxSim, es decir, la suma sobre los tokens de la consulta del máximo producto escalar contra los tokens del documento. Esta interacción tardía permite precomputar los vectores de documento y almacenarlos en un índice, de modo que en tiempo de búsqueda solo se codifica la consulta.

Fue afinado por destilación listwise sobre un conjunto de entrenamiento más amplio que el de la versión v1, partiendo del checkpoint `lightonai/mLateOn`. Los documentos de entrenamiento siguen el formato denominado *focus*: dos títulos cortos de evento al inicio (uno en francés y otro como frase de búsqueda en inglés), seguidos opcionalmente de una línea `Scène`, una línea `Page : One Piece — Histoire`, el arco (`Arc`), los personajes (`Personnages`) y una descripción de la página en francés. Existe un segundo formato llamado *timeline*, que sustituye la línea `Scène` por los títulos de las páginas vecinas (`Avant`/`Après`), pero el modelo no fue entrenado con ese formato. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades
- Recuperación semántica de páginas de manga One Piece en francés a partir de descripciones textuales de escenas.
- Reranking de candidatos devueltos por un retriever de primera etapa (modelo denso complementario `poneglyph-dense-v2-retrieval-fr`).
- Búsqueda directa sobre una colección ya indexada (vectores de documento precomputados).
- Codificación separada de consultas y documentos con 128 dimensiones por token y puntuación MaxSim.
- Soporte de inferencia sin PyTorch mediante el encoder de consulta ONNX en CPU.
- Truncado configurable: 64 tokens para consultas y 600 tokens para documentos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso
- Buscador de escenas de One Piece para lectores: el usuario escribe en francés cómo recuerda una escena y el modelo devuelve las páginas más probables, gracias al esquema late-interaction y a los vectores precomputados de las 600 tokens por documento.
- Reranking en un sistema de búsqueda en dos etapas: el modelo denso `poneglyph-dense-v2-retrieval-fr` recupera candidatos y este modelo ColBERT los reordena con MaxSim, mejorando la precisión sobre las características específicas de las descripciones (personajes, arcos, títulos de evento).
- Despliegue en CPU sin PyTorch: el encoder ONNX fp32 permite servir consultas desde un backend ligero, clave si el índice de vectores de página está precomputado y solo se codifica la consulta.
- Construcción de índices temáticos de manga en francés: al codificar documentos una sola vez, los vectores pueden almacenarse y reutilizarse en múltiples consultas, adecuado para catálogos estáticos.
- Integración con Sentence Transformers / PyLate en aplicaciones de extracción de características y similitud semántica dentro de pipelines de Python existentes.
- Investigación sobre destilación listwise y modelos multi-vector aplicados a dominios especializados en francés, con un checkpoint abierto bajo Apache 2.0 para experimentación académica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; un modelo de 306,9 M de parámetros en fp32 ronda los 1,2 GB de pesos, y en fp16 unos 0,6 GB, más el coste de memoria de activaciones y del índice multi-vector.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabe en GPUs consumer como RTX 4090, RTX 3090 o RTX 4070.
- Cabe en GPU consumer: sí, según el tamaño de los pesos; no se publica una tabla de requisitos específica.
- Opciones de despliegue: PyLate 1.6.0 con Sentence Transformers 5.3.0 y Transformers 5.3.0, además de servicio en CPU mediante el encoder ONNX incluido (`onnx/query_fp32.onnx`). Las etiquetas del Hub sugieren compatibilidad con `text-embeddings-inference` y `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto (consulta/documento) | Esquema | Licencia |
|---|---|---|---|---|
| Poneglyph · mLateOn v2 (este modelo) | 306,9 M (311,8 M base) | 64 / 600 tokens | ColBERT multi-vector, MaxSim | Apache 2.0 |
| Poneglyph · mLateOn v1 (`poneglyph-mlateon-retrieval-fr`) | 311,8 M base | 64 / 600 tokens | ColBERT multi-vector | Apache 2.0 |
| Poneglyph dense v2 (`poneglyph-dense-v2-retrieval-fr`) | no disponible | no disponible | Retriever denso de primera etapa | Apache 2.0 |
| Poneglyph f2llm v2 160M (`poneglyph-f2llm-v2-160m-retrieval`) | ~160 M (según nombre) | no disponible | no disponible | no disponible |

Nota: la comparativa se basa en la información del propio repositorio; no se dispone de resultados de benchmarks comparativos.

## Limitaciones y advertencias
- Uso restringido a la recuperación sobre descripciones textuales de páginas de One Piece; no procesa imágenes.
- El modelo no fue entrenado con el formato *timeline* (títulos de páginas vecinas), por lo que su rendimiento en ese formato no está garantizado.
- Los vectores de página y de consulta deben proceder de la misma versión: un índice construido con la primera versión requiere re-codificación.
- Los scores son sumas brutas de MaxSim, no probabilidades; crecen con el número de tokens de la consulta y solo son comparables entre documentos de la misma consulta.
- Las consultas se truncan a 64 tokens y los documentos a 600 tokens, lo que limita descripciones muy largas.
- Idioma principal francés; el inglés solo aparece como frase corta dentro de documentos de entrenamiento.
- No se han publicado datos de sesgos, riesgo de alucinación ni métricas de evaluación.
- Licencia Apache 2.0: permite uso comercial, pero se deben revisar los ficheros `LICENSE` y `NOTICE` del repositorio.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria pública.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-mlateon-v2-retrieval-fr
- Pesos safetensors: https://huggingface.co/Remidesbois/poneglyph-mlateon-v2-retrieval-fr/blob/main/model.safetensors
- Encoder ONNX: https://huggingface.co/Remidesbois/poneglyph-mlateon-v2-retrieval-fr/blob/main/onnx/query_fp32.onnx
- Embeddings fp16: https://huggingface.co/Remidesbois/poneglyph-mlateon-v2-retrieval-fr/blob/main/onnx/embeddings_fp16.npy
- Modelo base: https://huggingface.co/lightonai/mLateOn
- Primera versión: https://huggingface.co/Remidesbois/poneglyph-mlateon-retrieval-fr
- Retriever denso complementario: https://huggingface.co/Remidesbois/poneglyph-dense-v2-retrieval-fr
- Modelo f2llm v2 160M: https://huggingface.co/Remidesbois/poneglyph-f2llm-v2-160m-retrieval
- Modelo OCR de páginas: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-page-fr
