# OrbitLabsCo/embeddinggemma-300m-8bit

## Resumen

EmbeddingGemma 300m 8bit es una conversión al formato MLX del modelo de embeddings `google/embeddinggemma-300m-qat-q8_0-unquantized`, publicada por el usuario OrbitLabsCo (a partir del trabajo original de mlx-community). Se trata de un modelo derivado de la familia Gemma 3 (arquitectura `gemma3_text`) especializado en generar representaciones vectoriales densas para tareas de similitud semántica, recuperación de información y clustering. Con 307.581.696 parámetros, se sitúa en la gama de embeddings ligeros aptos para ejecución en hardware de Apple Silicon.

El modelo resuelve el problema de obtener embeddings de alta calidad con un coste computacional reducido, empleando cuantización de 8 bits sobre los pesos originales. Está pensado para integrarse en pipelines de búsqueda semántica, sistemas RAG y clasificación de texto mediante la librería `sentence-transformers` o, en su variante MLX, mediante `mlx-embeddings`. Su relevancia radica en la combinación de un tamaño contenido (0,4 GB de repositorio) con el respaldo arquitectónico de Gemma 3 y un esquema de prefijos de tarea que permite adaptar el mismo modelo a múltiples escenarios sin reentrenamiento.

La ficha se basa en la información disponible en Hugging Face y en la model card del autor; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma3_text` (encoder para embeddings) |
| Parametros totales | 307.581.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (q8_0, QAT) en formato MLX |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use de Google) |
| Formato de pesos | safetensors (MLX), cuantizacion 8-bit |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `gemma3_text`, un transformer encoder adaptado para producir embeddings de frase. La variante de origen (`embeddinggemma-300m-qat-q8_0-unquantized`) emplea cuantización consciente del entrenamiento (QAT) con esquema q8_0, lo que permite mantener la calidad de las representaciones tras la compresión a 8 bits. La conversión publicada aquí traslada esos pesos al formato MLX mediante `mlx-lm` versión 0.0.4, orientado a ejecución eficiente en Apple Silicon.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en la información proporcionada. La model card únicamente documenta el proceso de conversión y el uso mediante prefijos de tarea, que constituyen la innovación operativa más destacable: el modelo espera instrucciones explícitas como `task: search result | query:` o `title: none | text:` para adaptar el embedding al tipo de tarea (retrieval, clustering, clasificación, STS, etc.).

## Capacidades

- Generación de embeddings de texto normalizados para similitud semántica.
- Recuperación de información (retrieval) con prefijos específicos para consulta y documento.
- Clustering de textos mediante representaciones vectoriales.
- Clasificación y clasificación multietiqueta de textos.
- Reranking de resultados de búsqueda.
- Bitext mining y emparejamiento de frases entre idiomas.
- Sentence similarity (STS) y pair classification.
- Summarization como tarea de embedding (prefijo `task: summarization`).
- Soporte de prefijos de tarea por tipo de uso (13 prefijos documentados).
- Integración con `sentence-transformers` y con `mlx-embeddings` para Apple Silicon.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito; es un modelo de embeddings, no generativo conversacional.

## Casos de uso

- Búsqueda semántica en bases de conocimiento: se indexan documentos con el prefijo `title: none | text:` y se consultan con `task: search result | query:`, permitiendo recuperar pasajes relevantes en sistemas RAG.
- Deduplicación de contenido: se calculan embeddings de artículos o registros y se agrupan por similitud de coseno para eliminar duplicados en corpus grandes.
- Clustering de tickets de soporte: se agrupan incidencias por temática usando el prefijo `task: clustering | query:` para enrutar automáticamente a los equipos adecuados.
- Clasificación de documentos: se entrena un clasificador ligero sobre los embeddings generados con `task: classification | query:` para etiquetar correos, noticias o contratos.
- Reranking en motores de búsqueda: se reordenan los resultados de un primer recuperador léxico comparando la similitud entre consulta y candidatos con `task: search result | query:`.
- Detección de similitud entre pares de frases: se emplea `task: sentence similarity | query:` para tareas de paráfrasis, control de calidad de traducciones o comparación de respuestas.
- Ejecución local en Mac: al estar en formato MLX, permite desplegar un servicio de embeddings en Apple Silicon sin GPU dedicada, adecuado para prototipos y herramientas de escritorio.
- Bitext mining para corpus paralelos: se emparejan frases de distintos idiomas mediante similitud de embeddings con `task: search result | query:`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 307 M de parámetros en 8 bits, el peso ronda los 0,3-0,4 GB; la memoria total necesaria en inferencia es de aproximadamente 1-2 GB incluyendo activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; para lotes grandes se recomienda A100, H100 o RTX 4090 por throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `sentence-transformers` (formato safetensors), `mlx-embeddings` (formato MLX, objetivo principal de esta conversión), y potencialmente `llama.cpp`/`Ollama` si se generan pesos GGUF compatibles (no documentado en la información disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en lotes, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OrbitLabsCo/embeddinggemma-300m-8bit | 307,6 M | no disponible | gemma | safetensors (MLX, 8-bit) | Hugging Face |
| google/embeddinggemma-300m-qat-q8_0-unquantized | ~300 M | no disponible | gemma | safetensors | Hugging Face (acceso con gate) |
| mlx-community/embeddinggemma-300m-8bit | ~300 M | no disponible | gemma | MLX (8-bit) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre ellas es el formato de pesos y el mantenedor de la conversión, no la arquitectura subyacente.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no produce texto, solo representaciones vectoriales.
- No se documentan los idiomas soportados; el rendimiento multilingüe es incierto sin evaluación adicional.
- La licencia `gemma` impone las Condiciones de Uso de Gemma de Google, con requisitos de aceptación (gate) y restricciones para uso comercial que deben revisarse antes de producción.
- El acceso al modelo original en Hugging Face requiere aceptar la licencia de Google mediante un formulario de acceso restringido.
- Riesgo de sesgos heredados de los datos de entrenamiento de la familia Gemma, no cuantificados en la información disponible.
- La cuantización a 8 bits puede degradar ligeramente la calidad de los embeddings frente a la versión sin cuantizar; no se aportan métricas de esa degradación.
- La longitud de contexto no está documentada, lo que limita la planificación de pipelines con documentos largos.
- El formato MLX está orientado a Apple Silicon; para otros entornos conviene usar la versión original en safetensors con `sentence-transformers`.
- El uso correcto depende de aplicar los prefijos de tarea adecuados; omitirlos puede reducir la calidad de la similitud.
- Repositorio con muy pocas descargas y sin likes: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrbitLabsCo/embeddinggemma-300m-8bit
- Modelo de origen MLX: https://huggingface.co/mlx-community/embeddinggemma-300m-8bit
- Modelo base de Google: https://huggingface.co/google/embeddinggemma-300m-qat-q8_0-unquantized
- Librería mlx-embeddings: https://github.com/ml-explore/mlx-embeddings
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Librería sentence-transformers: https://www.sbert.net/
