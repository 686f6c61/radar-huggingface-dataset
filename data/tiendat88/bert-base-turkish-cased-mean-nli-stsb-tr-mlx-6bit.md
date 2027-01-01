# Tiendat88/bert-base-turkish-cased-mean-nli-stsb-tr-mlx-6bit

## Resumen
`Tiendat88/bert-base-turkish-cased-mean-nli-stsb-tr-mlx-6bit` es una cuantizacion de 6 bits en formato MLX del modelo de embeddings `emrecan/bert-base-turkish-cased-mean-nli-stsb-tr`, desarrollado por la comunidad (Tiendat88) y no por los autores originales. Resuelve un problema concreto: ejecutar busqueda semantica en turco sobre hardware de Apple Silicon (Mac con chip M), aprovechando el ecosistema MLX y la libreria `mlx-embeddings`.

Se trata de un BERT base en variante `cased` entrenado por el autor original con pares NLI y STS-B en turco (`mean-nli-stsb-tr`), del que la model card indica un limite de 75 tokens en el modelo original y un uso de pooling por media de tokens. El repositorio pesa 0,1 GB (aprox. 90 MB segun la model card) frente a los 442 MB del modelo original, lo que reduce aproximadamente un 80% el espacio en disco manteniendo una similitud coseno de 0,9979 respecto al original.

Su relevancia es practica: permite desplegar un buscador semantico turco de bajo coste en Mac sin depender de servidores externos, con resultados medidos en XQuAD tr (nDCG@10 de 84,6) y TurHistQuad (nDCG@10 de 37,7) a 512 tokens, aunque las cifras exactas solo se han verificado en turco.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder), pooling por media de tokens |
| Parametros totales | no disponible (recuento sin verificar; no se debe inferir tamano) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en evaluacion; el modelo original fija un limite de 75 tokens |
| Tipos de cuantizacion | 6-bit (MLX); existe tambien variante de 8-bit del mismo autor |
| Idiomas soportados | Turco (tr); solo se han medido resultados en turco |
| Licencia | Apache 2.0 (heredada del modelo original) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo es un BERT base con vocabulario en turco y las mayusculas preservadas (`cased`), ajustado por `emrecan` con una cabeza de embeddings mediante pooling por media de tokens para generar vectores de frase. El entrenamiento original corresponde al dataset combinado NLI y STS-B en turco, segun se deduce del nombre del modelo y de la model card; los detalles de volumen de tokens, composicion exacta y si hubo entrenamiento contrastivo adicional no estan disponibles en la informacion proporcionada.

El aporte de Tiendat88 es una conversion y cuantizacion a 6 bits para el runtime MLX de Apple, distribuida como repositorio de 0,1 GB con pesos en `safetensors`. No hay innovaciones arquitectonicas propias: la cuantizacion reduce el tamano pero conserva la geometria del espacio de embeddings con una similitud coseno de 0,9979 frente al original. La model card advierte que el modelo original fija un limite de 75 tokens, por lo que las puntuaciones publicadas se midieron a 512 tokens y el uso mas adecuado son comparaciones de frases cortas.

## Capacidades
- Generacion de embeddings de frases en turco para tareas de similitud semantica (`pipeline: sentence-similarity`).
- Busqueda semantica sobre documentos mediante similitud coseno entre consulta y pasajes.
- Pooling por media de tokens con normalizacion L2 en el ejemplo de uso proporcionado.
- Inferencia en hardware de Apple (Apple Silicon) a traves de `mlx` y `mlx-embeddings`.
- Compatible con `AutoTokenizer` de `transformers` para el preprocesado.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni vision: es un encoder de embeddings.
- No se declara soporte de tool calling ni de agentes.

## Casos de uso
- Busqueda semantica local en turco: usar el embedding de la consulta y el coseno frente a los pasajes indexados para recuperar los documentos mas cercanos; adecuado para corpus moderados y entornos sin servidor.
- Indexacion y Q&A sobre documentacion corporativa turca: construir indices vectoriales de manuales o politicas y consultarlos por significado en lugar de por palabras clave.
- Deduplicacion de registros turcos: generar embeddings de titulos o descripciones y agrupar por cercania para detectar duplicados o variantes.
- Recomendacion de contenido turco: comparar embeddings de titulos de noticias, productos o articulos para sugerir elementos afines.
- Clasificacion zero-shot de texto turco: usar prototipos textuales por clase y asignar cada documento a la clase con mayor similitud coseno.
- RAG ligero en Mac: usar el modelo como recuperador en un pipeline local de preguntas y respuestas sobre documentos turcos, con la limitacion de que el original restringe el contexto a 75 tokens.
- Filtrado de comentarios cortos: analizar frases breves en turco para moderacion semanticamente asistida, aprovechando la baja latencia del modelo cuantizado.

## Benchmarks y rendimiento
Los datos proporcionados comparan el modelo cuantizado con el original en turco, a 512 tokens y con textos truncados:

| Modelo | Tamano | XQuAD tr nDCG@10 | TurHistQuad nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 442 MB | 84,4 | 37,4 | – |
| 8-bit | 118 MB | 84,4 | 37,3 | 0,9999 |
| 6-bit | 90 MB | 84,6 | 37,7 | 0,9979 |

XQuAD tr: 600 consultas sobre 240 documentos. TurHistQuad: 400 consultas sobre 1.213 documentos. Solo se ha medido turco.

## Requisitos de hardware
- VRAM: no disponible; el repo pesa 0,1 GB (aprox. 90 MB), por lo que la huella en memoria es muy reducida, pero no se especifica un valor de VRAM.
- GPU recomendadas: Apple Silicon (Mac con chip M), por ser un modelo MLX; GPUs CUDA no aplican en este formato.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se proporcionan datos de otras GPUs.
- Opciones de despliegue: `mlx` con `mlx-embeddings` en Apple Silicon. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tamano | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/bert-base-turkish-cased-mean-nli-stsb-tr-mlx-6bit | 90 MB | 512 tokens (original limita a 75 tokens) | XQuAD tr 84,6; TurHistQuad 37,7 | Apache 2.0 | Hugging Face (0 descargas) |
| Tiendat88/bert-base-turkish-cased-mean-nli-stsb-tr-mlx-8bit | 118 MB | 512 tokens (original limita a 75 tokens) | XQuAD tr 84,4; TurHistQuad 37,3 | Apache 2.0 | Hugging Face |
| emrecan/bert-base-turkish-cased-mean-nli-stsb-tr | 442 MB | 512 tokens (original limita a 75 tokens) | XQuAD tr 84,4; TurHistQuad 37,4 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- La model card indica que el modelo original fija un limite de 75 tokens, por lo que los resultados con textos largos pueden degradarse; las puntuaciones publicadas se midieron a 512 tokens.
- Solo se ha evaluado en turco; no hay garantia de rendimiento en otros idiomas.
- Es una conversion comunitaria no afiliada a los autores originales; el autor original es `emrecan`.
- Al ser un encoder de embeddings, no genera texto ni soporta razonamiento o tool calling.
- No se han publicado datos de sesgos, latencia ni de rendimiento fuera del benchmark turco.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia, pero la model card remite a la del modelo original para informacion de entrenamiento, limitaciones y citacion.

## Enlaces
- Hugging Face: https://huggingface.co/Tiendat88/bert-base-turkish-cased-mean-nli-stsb-tr-mlx-6bit
- Modelo original: https://huggingface.co/emrecan/bert-base-turkish-cased-mean-nli-stsb-tr
- Variante 8-bit: https://huggingface.co/Tiendat88/bert-base-turkish-cased-mean-nli-stsb-tr-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
