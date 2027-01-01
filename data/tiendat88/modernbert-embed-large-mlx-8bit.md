# Tiendat88/modernbert-embed-large-mlx-8bit

## Resumen
`Tiendat88/modernbert-embed-large-mlx-8bit` es una conversion comunitaria a 8 bits en formato MLX del modelo de embeddings `lightonai/modernbert-embed-large`, realizada por el usuario Tiendat88 y publicada en Hugging Face. Su proposito es ejecutar busqueda semantica y calculo de similitud entre frases sobre chips de Apple (Apple silicon) mediante la libreria `mlx-embeddings`, reduciendo el peso del modelo original de 1,58 GB a 444 MB.

El modelo resuelve el problema de desplegar un encoder de recuperacion de alta calidad en portatiles Mac y equipos con memoria unificada limitada, sin depender de CUDA ni de GPUs dedicadas. La reduccion a 8 bits mantiene practicamente intactas las metricas del original en los dos conjuntos evaluados por el autor (XQuAD en y SciFact), con una similitud coseno de 0,9996 respecto a los embeddings del modelo sin cuantizar.

Es relevante porque permite prototipar y ejecutar pipelines de RAG, busqueda documental y deduplicacion semantica en local sobre hardware Apple, con una licencia permisiva (Apache 2.0) heredada del modelo base. No es un modelo generativo: es un encoder de frases que produce vectores normalizados a partir de textos en ingles, con truncado a 512 tokens en los ejemplos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer de frases; detalles de capas no disponibles en la informacion) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible de forma oficial; los ejemplos y evaluaciones del autor truncan a 512 tokens |
| Tipos de cuantizacion | 8-bit (version MLX); el autor publica tambien una version de 6-bit |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion a 8 bits de `lightonai/modernbert-embed-large`, un encoder basado en la familia ModernBERT orientado a generar embeddings de frases para similitud semantica. La conversion se ha realizado en el formato MLX para Apple silicon y se consume a traves de la libreria `mlx-embeddings`, que aplica el pooling por media de tokens de forma interna: el usuario solo necesita tokenizar, pasar `input_ids` y `attention_mask`, y normalizar el vector resultante.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo tecnicas de RLHF, DPO o fine-tuning contrastivo especifico. El autor indica explicitamente que la tarjeta del modelo base (`lightonai/modernbert-embed-large`) contiene los detalles de entrenamiento, limitaciones y citacion, y que esta version es una conversion comunitaria no afiliada a los autores originales. Tampoco se documenta ninguna innovacion tecnica adicional mas alla de la cuantizacion MLX y el pooling por media.

## Capacidades
- Generacion de embeddings de frases y documentos en ingles para similitud semantica y recuperacion de informacion (pipeline `sentence-similarity`).
- Busqueda semantica con prefijos de instruccion del tipo `search_query:` y `search_document:`, tal como se muestra en la tarjeta del modelo.
- Similitud coseno entre consultas y documentos tras normalizacion L2 de los vectores.
- Ejecucion local en Apple silicon mediante `mlx-embeddings` y `mlx.core`.
- Pooling por media de tokens aplicado automaticamente por la libreria.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: es exclusivamente un encoder de representaciones.
- Capacidad multilingue limitada al ingles; el autor solo ha medido y declarado ingles.

## Casos de uso
- **Busqueda semantica en aplicaciones de escritorio para Mac**: el modelo genera embeddings de consultas y documentos con `mlx-embeddings` en hardware Apple, permitiendo indexar y consultar corpus locales sin GPU dedicada y con un peso de solo 444 MB.
- **RAG local en portatiles**: como recuperador de fragmentos documentales antes de pasar el contexto a un LLM generativo; el truncado a 512 tokens encaja con fragmentacion de documentos en trozos pequenos y la similitud coseno normalizada simplifica el ranking.
- **Deduplicacion semantica de conjuntos de datos en ingles**: calcular embeddings de registros y agrupar por similitud coseno por encima de un umbral para eliminar duplicados casi identicos en tareas de limpieza de corpus.
- **Clasificacion y clustering no supervisado de textos cortos**: generar vectores de resenas, tickets o titulares y aplicar clustering (k-means, HDBSCAN) para descubrir temas sin etiquetar.
- **Sistemas de recomendacion de contenido textual**: representar articulos o notas y recomendar los mas cercanos a lo que el usuario ha leido, aprovechando la ejecucion local en Apple silicon para proteger la privacidad del historial.
- **Evaluacion rapida de calidad de recuperacion en desarrollo**: el autor documenta el uso de XQuAD en y SciFact para comparar variantes cuantizadas (8-bit frente a 6-bit y frente al original) con nDCG@10, util como banco de pruebas en un entorno Mac antes de desplegar en produccion.

## Benchmarks y rendimiento

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (`lightonai/modernbert-embed-large`) | 1,58 GB | 97,1 | 80,5 | – |
| 8-bit (`Tiendat88/modernbert-embed-large-mlx-8bit`) | 444 MB | 97,2 | 80,5 | 0,9996 |
| 6-bit (`Tiendat88/modernbert-embed-large-mlx-6bit`) | 346 MB | 97,0 | 80,3 | 0,9941 |

Notas metodologicas del autor: XQuAD en comprende 600 consultas sobre 240 documentos; SciFact comprende 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. Al usar corpus muestreados, las puntuaciones son mas altas que sobre el corpus completo y no son comparables con tablas de leaderboards. Los textos se truncan a 512 tokens y solo se midio ingles. No hay otros benchmarks (MMLU, HumanEval, GSM8K, etc.) disponibles para este modelo.

## Requisitos de hardware
- **VRAM/memoria**: el repositorio ocupa 0,4 GB (444 MB segun el autor), por lo que la inferencia requiere del orden de 0,5-1 GB de memoria unificada en Apple silicon, incluyendo buffers de activacion. No hay cifras oficiales de consumo pico.
- **GPU recomendadas**: el modelo usa el backend MLX y esta pensado para chips Apple (series M); no esta orientado a GPUs NVIDIA/AMD. No se han publicado cifras especificas para A100, H100 ni RTX 4090, y el formato MLX no es directamente ejecutable en esas plataformas sin reconvertir el modelo.
- **Consumer GPU**: no aplica en el sentido convencional; si cabe sobradamente en cualquier Mac con Apple silicon, incluidos equipos con 8 GB de memoria unificada.
- **Opciones de despliegue**: `mlx-embeddings` sobre `mlx` (metodo documentado por el autor, con `pip install mlx-embeddings`). No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI para esta conversion concreta.
- **Latencia y throughput**: no disponible; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lightonai/modernbert-embed-large` (original) | 1,58 GB | no disponible (truncado a 512 en pruebas) | XQuAD en 97,1 / SciFact 80,5 | Apache 2.0 | Hugging Face |
| `Tiendat88/modernbert-embed-large-mlx-8bit` | 444 MB | no disponible (truncado a 512 en pruebas) | XQuAD en 97,2 / SciFact 80,5 | Apache 2.0 | Hugging Face (formato MLX) |
| `Tiendat88/modernbert-embed-large-mlx-6bit` | 346 MB | no disponible | XQuAD en 97,0 / SciFact 80,3 | Apache 2.0 | Hugging Face (formato MLX) |

La comparativa se limita a las tres variantes documentadas por el autor; no hay datos en la informacion disponible sobre otros modelos de embeddings comparables (por ejemplo, de otras familias) con metricas medibles en el mismo protocolo. Cualquier comparacion externa deberia hacerse con cuidado, dado que el autor advierte que sus puntuaciones emplean corpus muestreados no comparables con leaderboards.

## Limitaciones y advertencias
- **Solo ingles**: el autor declara `language: en` y solo ha medido ingles; el rendimiento en otros idiomas no esta evaluado y previsiblemente sera inferior.
- **Truncado a 512 tokens**: los ejemplos y evaluaciones truncan a `max_length=512`, por lo que documentos mas largos pierden informacion; la longitud de contexto oficial del modelo no figura en la informacion disponible.
- **Es un modelo de embeddings, no generativo**: no produce texto ni responde preguntas; no dispone de tool calling, agentes ni modo de razonamiento.
- **Conversion comunitaria**: no esta afiliada a los autores originales del modelo base; el autor recomienda acudir a la tarjeta de `lightonai/modernbert-embed-large` para detalles de entrenamiento, limitaciones y citacion.
- **Riesgo de sesgo y alucinacion**: no se documentan sesgos concretos; al ser un encoder no alucina texto, pero las metricas de similitud pueden heredar los sesgos del corpus de entrenamiento del modelo base, no analizados en la informacion disponible.
- **Dependencia de plataforma**: el formato MLX esta pensado para Apple silicon; para otros entornos habria que usar el modelo original o reconvertir la cuantizacion.
- **Licencia**: Apache 2.0, permisiva y apta para uso comercial, con las condiciones habituales de atribucion y avisos de licencia; no se anaden restricciones en la tarjeta.
- **Comparabilidad de benchmarks**: las puntuaciones XQuAD y SciFact proceden de corpus muestreados segun el propio autor, por lo que no deben compararse con leaderboards publicos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tiendat88/modernbert-embed-large-mlx-8bit
- Modelo base: https://huggingface.co/lightonai/modernbert-embed-large
- Version 6-bit del mismo autor: https://huggingface.co/Tiendat88/modernbert-embed-large-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
