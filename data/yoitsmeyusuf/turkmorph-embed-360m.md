# yoitsmeyusuf/turkmorph-embed-360m

## Resumen

turkmorph-embed-360m es un modelo de embeddings de texto en turco orientado a recuperación de información (RAG), desarrollado por yoitsmeyusuf. Se construye sobre turkmorph-gpt-360m, un modelo de lenguage estilo GPT-2 de 364 millones de parámetros, y su rasgo diferencial es que opera sobre un tokenizador morfológico sin pérdida (turkmorph) en lugar de BPE: el texto se descompone en raíces, sufijos y marcas de mayúsculas, lo que permite una búsqueda léxica a nivel de raíz especialmente robusta ante la aglutinación del turco.

El modelo se distribuye con código auxiliar que incluye un BM25 a nivel de raíz y una búsqueda híbrida que fusiona puntuaciones léxicas y densas mediante z-scores. La propia model card es honesta sobre su rendimiento: el modelo denso por sí solo es inferior a multilingual-e5-small en recuperación de preguntas (0,853 frente a 0,945 en nDCG@10 sobre XQuAD-tr), pero la combinación con BM25 de raíces alcanza 0,963, superando a e5-small en solitario en esa tarea.

Es relevante ahora porque demuestra empíricamente que un tokenizador morfológico aporta ventajas medibles en turco: en un experimento controlado con dos modelos de 130M entrenados con la misma receta, la variante con tokens turkmorph supera a la BPE en las cuatro tareas de recuperación evaluadas. El modelo tiene 364,5 millones de parámetros, contexto efectivo de 512 tokens turkmorph (unos 1.400 caracteres) y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (24 capas, dimensión 1024), atención causal |
| Parametros totales | 364.484.608 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens turkmorph (aproximadamente 1.400 caracteres) |
| Tipos de cuantizacion | No disponible (pesos exportados en bf16) |
| Idiomas soportados | Turco (monolingüe; otros idiomas no soportados) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo base es turkmorph-gpt-360m: un transformer decoder-only de 24 capas y dimensión 1024 (364M parámetros), preentrenado con 1.000 millones de caracteres de Wikipedia en turco y FineWeb-2. Sobre él se aplica una receta de embeddings simétrica: pooling por media de los estados ocultos finales excluyendo el token BOS, manteniendo la atención causal sin añadir bidireccionalidad. La función de pérdida es InfoNCE simétrica con negativos en lote más un negativo duro minado por par, temperatura 0,05 y batch de 512 con GradCache.

Los pares de entrenamiento se construyeron a partir del dump de Wikipedia en turco del 20231101: 475.000 pares (título → párrafo inicial o de sección) y 931.000 pares sintéticos (pregunta o consulta → párrafo) generados por Qwen3-8B y filtrados para eliminar copias y preguntas de sí/no. En total se usaron 768.000 pares de los 1,4 millones construidos. La optimización empleó AdamW con lr 1e-4, 1.500 pasos, bf16 y una sola H100 durante 75 minutos.

La innovación técnica central es el tokenizador turkmorph, que segmenta el texto en raíces, sufijos y marcas de mayúsculas de forma reversible. Esto habilita un BM25 a nivel de raíz que reduce cualquier palabra a su raíz antes de indexar (por ejemplo, kitaplarımızdan → kitap), lo que mejora notablemente la robustez frente a variaciones morfológicas.

## Capacidades

- Generación de embeddings de texto en turco, normalizados L2, con dimensión de salida 1024.
- Recuperación densa (dense retrieval) para RAG y búsqueda semántica.
- Búsqueda léxica BM25 a nivel de raíz morfológica, sin necesidad de GPU.
- Búsqueda híbrida que fusiona BM25 de raíces y puntuaciones densas mediante z-scores por consulta.
- Robustez ante variación morfológica: consultas reducidas a raíces mantienen el rendimiento (0,956 en nDCG@10 con la configuración híbrida).
- Codificación simétrica de consultas y pasajes sin prefijos del tipo query:/passage:.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito; es un modelo de representación, no generativo en esta configuración.

## Casos de uso

- RAG sobre documentación en turco: indexar fragmentos de manuales o bases de conocimiento y recuperar los pasajes relevantes con la búsqueda híbrida, aprovechando que el BM25 de raíces captura variantes morfológicas que un BM25 de palabras pierde.
- Búsqueda empresarial interna en turco: desplegar RootBM25 sobre el corpus (sin GPU) y añadir la capa densa con el Embedder para consultas en lenguaje natural, fusionando ambas puntuaciones con z-scores.
- Atención al cliente con base de conocimiento: recuperar artículos de ayuda ante consultas de usuarios que conjugan y declinan términos de formas muy distintas, gracias a la reducción a raíz previa a la indexación.
- Búsqueda de títulos y secciones en repositorios tipo wiki: el modelo está entrenado con pares título → párrafo y título+encabezado → sección, por lo que encaja en la navegación de wikis y documentación estructurada.
- Filtrado y deduplicación semántica de corpus turcos: usar los embeddings normalizados para calcular similitud coseno entre pasajes y agrupar o descartar duplicados.
- Recuperación de preguntas frecuentes: el entrenamiento con 931.000 pares pregunta → párrafo sintéticos lo hace adecuado para emparejar preguntas de usuarios con respuestas ya redactadas.
- Sistemas híbridos con otro embedder: RootBM25 funciona con cualquier modelo de embeddings, de modo que se puede combinar con un denso ya desplegado (por ejemplo, e5-small) y obtener la mejora léxica sin cambiar la capa densa.

## Benchmarks y rendimiento

nDCG@10 en recuperación, con pesos bf16 exportados y el código del repositorio:

| Sistema | XQuAD-tr | XQuAD-tr, consultas solo raíz | Título wiki → inicio | Título+encabezado → sección |
|---|---:|---:|---:|---:|
| BM25, palabras | 0,901 | 0,823 | 0,877 | 0,388 |
| BM25, raíces turkmorph | 0,953 | 0,940 | 0,868 | 0,427 |
| multilingual-e5-small (118M) | 0,945 | 0,920 | 0,851 | 0,544 |
| turkmorph-embed-360m (solo denso) | 0,853 | 0,826 | 0,855 | 0,484 |
| BM25 raíces + turkmorph-embed-360m (híbrido) | 0,963 | 0,956 | 0,859 | 0,475 |
| BM25 raíces + multilingual-e5-small (híbrido) | 0,969 | 0,963 | 0,855 | 0,471 |

Comparación de tokenizadores con la misma receta a 130M de parámetros (títulos de Wikipedia + 160.000 preguntas sintéticas):

| Tokenizador (130M) | XQuAD-tr | Solo raíz | Inicio | Sección |
|---|---:|---:|---:|---:|
| turkmorph | 0,824 | 0,792 | 0,858 | 0,490 |
| BPE | 0,776 | 0,735 | 0,837 | 0,445 |

XQuAD-tr contiene 1.190 preguntas sobre 240 párrafos. Las tareas wiki usan 3.000 consultas sobre un pool de 9.658 pasajes de artículos no vistos en entrenamiento. La fusión híbrida suma z-scores por consulta con peso igual, sin ajuste sobre los conjuntos de test.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 364M parámetros; en bf16 ocupa aproximadamente 0,7 GB de pesos, y con activaciones y overhead de runtime se puede ejecutar cómodamente por debajo de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o RTX 3090 sobran. Para lotes grandes, A100 o H100 aportan margen, aunque el modelo se entrenó en una sola H100 en 75 minutos.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: el paquete turkmorph (versión >=0.3,<0.4) con transformers y torch; el Embedder se carga desde el directorio local o el repo id. RootBM25 funciona sin GPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento de 1.500 pasos con 768.000 pares en una H100 tardó 75 minutos, lo que da una idea del coste de cómputo del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | XQuAD-tr (nDCG@10) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| turkmorph-embed-360m (híbrido con BM25 raíces) | 364M | 512 tokens turkmorph | 0,963 | Apache-2.0 | Hugging Face |
| turkmorph-embed-360m (solo denso) | 364M | 512 tokens turkmorph | 0,853 | Apache-2.0 | Hugging Face |
| multilingual-e5-small | 118M | No disponible en la información | 0,945 (denso) / 0,969 (híbrido) | No disponible en la información | Hugging Face |
| BM25 de raíces turkmorph (léxico) | No aplica | No aplica | 0,953 | Apache-2.0 (código turkmorph) | GitHub / Hugging Face |

El modelo denso aislado queda por debajo de e5-small en recuperación de preguntas, pero su combinación con BM25 de raíces lo supera. En la tarea de sección wiki, e5-small en solitario sigue siendo el mejor (0,544 frente a 0,484).

## Limitaciones y advertencias

- Solo se ha evaluado con texto de estilo Wikipedia y preguntas traducidas de SQuAD; conviene validarlo en el dominio propio antes de confiar en él en producción.
- Es monolingüe turco: otros idiomas caen en las piezas léxicas de turkmorph y no están soportados.
- Modelo de investigación entrenado una sola vez con una única semilla; no hay estimación de varianza para esta configuración de 360M.
- El modelo denso por sí solo es más débil que multilingual-e5-small en recuperación de preguntas; su valor está en la combinación híbrida.
- El contexto efectivo es de 512 tokens turkmorph (unos 1.400 caracteres), por lo que los documentos largos deben trocearse antes de codificar.
- El Embedder rechaza cargarse si el vocabulario turkmorph instalado difiere del usado en entrenamiento, lo que añade una dependencia estricta de versión.
- Riesgo de alucinación no aplica directamente al ser un modelo de representación, pero los sistemas RAG que lo usen heredan el riesgo de recuperar pasajes irrelevantes si el dominio difiere del corpus de entrenamiento.
- Sesgos conocidos: no se documentan en la información disponible; al entrenarse sobre Wikipedia en turco puede heredar los sesgos de esa fuente.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos sintéticos generados por Qwen3-8B (también Apache-2.0) deben verificarse en su propio contexto de cumplimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoitsmeyusuf/turkmorph-embed-360m
- Modelo base: https://huggingface.co/yoitsmeyusuf/turkmorph-gpt-360m
- Repositorio turkmorph: https://github.com/yoitsmeyusuf/turkmorph
- XQuAD (dataset): https://github.com/google-deepmind/xquad
- Wikipedia en turco (dataset): https://huggingface.co/datasets/wikimedia/wikipedia
