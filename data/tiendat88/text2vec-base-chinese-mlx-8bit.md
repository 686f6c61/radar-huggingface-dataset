# Tiendat88/text2vec-base-chinese-mlx-8bit

## Resumen
`Tiendat88/text2vec-base-chinese-mlx-8bit` es una cuantizacion de 8 bits en formato MLX del modelo de embeddings en chino `shibing624/text2vec-base-chinese`, publicada por el usuario Tiendat88 y destinada a busqueda semantica en Apple silicon mediante la libreria `mlx-embeddings`. Es una conversion comunitaria, no afiliada a los autores originales, con un peso de 109 MB en el repositorio (0,1 GB) frente a los 409 MB del modelo base.
La ficha del autor documenta la arquitectura como BERT (derivada del etiquetado `bert` y del modelo base), con pooling por media de tokens y normalizacion L2 de las representaciones, orientada a la tarea `sentence-similarity`. El modelo solo soporta chino (`zh`) y su utilidad principal es comparar frases cortas: el modelo original fija un limite de 128 tokens, aunque las mediciones del autor se realizaron con textos truncados a 512 tokens.
Su relevancia actual es acotada: pese a ser una publicacion muy reciente (creada y actualizada el 2027-01-01) y sin descargas ni likes registrados, muestra un caso concreto de reduccion de tamano de un encoder chino popular (de 409 MB a 109 MB, un 73 % menos) manteniendo una similitud coseno de 0,9999 con respecto a los embeddings originales y sin perdida apreciable en las metricas de recuperacion medidas por el autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder de tipo transformer; etiqueta `bert` en el repositorio) |
| Parametros totales | no disponible (el recuento de parametros no aparece; la informacion indica no inferirlo del tamano de pesos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128 tokens en el modelo original; el autor indica que las mediciones se realizaron con textos truncados a 512 tokens |
| Tipos de cuantizacion | 8 bits (formato MLX); el autor publica tambien una variante de 6 bits |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria `mlx` |

Otros datos disponibles: tamano del repositorio 0,1 GB (109 MB segun el autor), `pipeline_tag: sentence-similarity`, pooling mediante media de tokens con normalizacion L2, y `base_model_relation: quantized` respecto a `shibing624/text2vec-base-chinese`.

## Arquitectura y entrenamiento
El modelo es una cuantizacion de 8 bits, realizada con la libreria MLX para Apple silicon, del encoder BERT `shibing624/text2vec-base-chinese`. La conversion no reentrena el modelo: transforma los pesos del modelo base a precision de 8 bits para su ejecucion con `mlx-embeddings`. En la inferencia, la model card indica un pooling por media de todos los tokens validos (atendiendo a la mascara de atencion), seguido de normalizacion L2 para que la similitud coseno se calcule como producto escalar.
No se publica en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus, ni si el modelo base empleo RLHF o DPO. Tampoco hay innovaciones especificas mas alla de la propia cuantizacion; todos los detalles de entrenamiento, limitaciones y cita se remiten a la model card de `shibing624/text2vec-base-chinese`.

## Capacidades
- Generacion de embeddings de frases y parrafos en chino para similitud semantica y recuperacion de informacion.
- Busqueda semantica sobre indexos de frases cortas (comparacion consulta-documento mediante similitud coseno).
- Funcionamiento local en Apple silicon gracias a la libreria MLX, sin necesidad de GPU NVIDIA.
- Reduccion de huella de memoria y disco: 109 MB en 8 bits frente a 409 MB del modelo original.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- No se documenta soporte de tool calling, agentes, vision ni audio.
- Soporte multilingue: no; solo chino.

## Casos de uso
- Busqueda semantica de frases cortas en aplicaciones macOS nativas: el modelo se carga con `mlx-embeddings` y genera embeddings en local sin servidor externo; su tamano de 109 MB lo hace adecuado para aplicaciones de escritorio distribuidas.
- Deduplicacion y agrupacion de consultas o titulos cortos en un corpus chino: al fijar el limite de 128 tokens, es adecuado para comparar preguntas frecuentes, titulares o nombres de producto en lugar de documentos largos.
- Clasificacion por similitud con prototipos: se precomputan embeddings de etiquetas o ejemplos representativos y se clasifica una frase nueva por su vecino mas cercano.
- Recomendacion de contenido en chino basada en la descripcion corta: con un catalogo de 2.000 documentos el autor reporta un nDCG@10 de 73,0 en su conjunto Ecom, lo que indica utilidad en reordenacion sobre conjuntos moderados.
- Filtro previo en un pipeline RAG para seleccionar snippets chinos relevantes antes de enviar un contexto acotado a un modelo generativo.
- Prototipado y experimentacion en equipos con un Mac: permite iterar sobre pipelines de embeddings sin depender de instancias A100 o H100 y sin coste de API.
- Migracion de un sistema existente con `text2vec-base-chinese` a inferencia en Mac: la similitud coseno de 0,9999 con los embeddings originales permite reutilizar indices existentes con cambios minimos.

## Benchmarks y rendimiento
El autor publica resultados en dos conjuntos de recuperacion en chino, definidos y protocolizados por el propio autor (XQuAD zh: 600 consultas sobre 240 documentos; Ecom: 400 consultas sobre 2.000 documentos muestreados de un corpus de 100.902; textos truncados a 512 tokens; solo chino). El autor advierte que los corpus muestreados obtienen puntuaciones superiores a las del corpus completo y no son comparables con leaderboards.

| Modelo | Tamano | XQuAD zh nDCG@10 | Ecom nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 409 MB | 86,0 | 72,8 | - |
| 8 bits (este modelo) | 109 MB | 86,0 | 73,0 | 0,9999 |
| 6 bits | 83 MB | 85,7 | 72,3 | 0,9980 |

No hay datos de MMLU, HumanEval ni GSM8K porque el modelo no es generativo.

## Requisitos de hardware
- Repositorio de 0,1 GB (109 MB segun el autor); la memoria en ejecucion debe sumar los tensores en precision 8 bits mas las activaciones, pero el autor no publica una cifra de VRAM y no debe inferirse del tamano de pesos.
- Entorno objetivo: Apple silicon con el framework MLX (`pip install mlx-embeddings`); no se documenta ejecucion en GPU NVIDIA ni en CPU no Apple.
- No cabe plantear recomendaciones de tarjetas A100, H100 o RTX 4090: el formato MLX y la libreria estan orientados a chips de Apple.
- Opciones de despliegue: `mlx-embeddings` segun el ejemplo de la model card; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para esta variante, y el formato safetensors MLX no es GGUF.
- Latencia y throughput: no disponibles.
- La variante de 6 bits (83 MB) reduce aun mas el espacio a cambio de una similitud coseno de 0,9980 y un descenso de 0,3 puntos en XQuAD zh.

## Comparativa con modelos similares
| Modelo | Tamano | Contexto | Rendimiento medido por el autor | Licencia | Formato / entorno |
|---|---|---|---|---|---|
| `Tiendat88/text2vec-base-chinese-mlx-8bit` | 109 MB | original 128 tokens; medicion a 512 tokens | XQuAD zh 86,0; Ecom 73,0 | Apache 2.0 | safetensors MLX / Apple silicon |
| `Tiendat88/text2vec-base-chinese-mlx-6bit` | 83 MB | original 128 tokens; medicion a 512 tokens | XQuAD zh 85,7; Ecom 72,3 | Apache 2.0 | safetensors MLX / Apple silicon |
| `shibing624/text2vec-base-chinese` (original) | 409 MB | 128 tokens | XQuAD zh 86,0; Ecom 72,8 | Apache 2.0 | safetensors / transformers |

No se documentan comparaciones con otros modelos chinos de embeddings en la informacion disponible; las cifras de XQuAD zh y Ecom no son comparables con leaderboards segun el propio autor.

## Limitaciones y advertencias
- Solo chino: se declara idioma `zh` y no se han publicado mediciones para otros idiomas.
- Ventana efectiva corta: el modelo original impone un limite de 128 tokens, por lo que el uso en documentos largos no esta respaldado; las puntuaciones se midieron truncando a 512 tokens, lo que contradice en parte esa recomendacion.
- Riesgo de alucinacion: no aplica en sentido generativo (no produce texto), pero los embeddings pueden generar falsos positivos de similitud entre frases con solapamiento lexical y significado distinto.
- Sesgos: no disponibles; se remite a la model card del modelo original, que no ha sido suministrada en esta busqueda.
- Corpus muestreados: los resultados Ecom se evaluan sobre 2.000 documentos extraidos de 100.902, por lo que sobrestiman el rendimiento real sobre un corpus completo.
- Conversion comunitaria: no afiliada a los autores originales; sin revisión externa ni mecanismo de versionado documentado, con 0 descargas y 0 likes en el momento de la consulta.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial y modificacion con atribucion; conviene verificar las condiciones del modelo original.
- Formato cerrado a Apple silicon: no es ejecutable en infraestructura Linux/NVIDIA con los runners habituales (vLLM, TGI) sin reconversion.
- Para produccion, el recuento de parametros no esta verificado y no debe derivarse del tamano de los pesos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tiendat88/text2vec-base-chinese-mlx-8bit
- Modelo base: https://huggingface.co/shibing624/text2vec-base-chinese
- Variante de 6 bits: https://huggingface.co/Tiendat88/text2vec-base-chinese-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
