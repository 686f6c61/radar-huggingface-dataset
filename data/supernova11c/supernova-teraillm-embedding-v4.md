# Supernova11c/Supernova-teraillm-Embedding-V4

## Resumen

Supernova TeraLLM Embedding V4 es un modelo de embeddings de tipo feature-extraction desarrollado por Supernova11c (Supernova AI and Software Foundation), un proyecto de investigación centrado en recuperación semántica para nepalí e inglés. Con 3.635.328 parámetros, se posiciona como la variante ligera y de alta velocidad dentro de la familia Supernova TeraLLM Embedding, que incluye cuatro versiones con roles diferenciados (V1 retrieval equilibrado, V2 retrieval semántico reforzado, V3 arquitectura alternativa y V4 velocidad).

El modelo resuelve el problema de la recuperación semántica de bajo coste computacional en un idioma con escasa representación en el ecosistema de embeddings, el nepalí, complementado con inglés. Su relevancia radica en que la mayoría de modelos de embeddings multilingües de referencia tienen entre 100 y 500 millones de parámetros, mientras que este se mantiene por debajo de los 4 millones, lo que permite ejecutarlo en CPU y en dispositivos con recursos muy limitados.

La model card es escasa en detalles técnicos: no especifica la arquitectura interna más allá de la etiqueta "Supernova V4", no documenta el volumen ni la composición del corpus de entrenamiento, y no publica resultados numéricos de los benchmarks que menciona (Recall@1, Recall@3, Recall@5, MRR). El repositorio tiene un tamaño de 0.0 GB y 91 descargas, lo que sugiere un proyecto en fase temprana de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Supernova V4 (embedding ligero; detalles internos no disponibles) |
| Parametros totales | 3.635.328 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en pytorch_model.bin y safetensors) |
| Idiomas soportados | Nepalí (ne), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | pytorch_model.bin, safetensors |

## Arquitectura y entrenamiento

La model card describe la arquitectura únicamente como "Supernova V4", una arquitectura de embedding ligera diseñada para recuperación semántica rápida. No se especifica si se trata de un transformer encoder, de una variante destilada o de un diseño propio; tampoco se detalla el número de capas, la dimensión de los embeddings de salida ni el vocabulario del tokenizer. El modelo se distribuye como un `state_dict` de PyTorch que debe cargarse en una clase `SupernovaV4()` definida por el usuario, lo que implica que la implementación de la arquitectura no está incluida en el repositorio y debe obtenerse por separado.

En cuanto al entrenamiento, la información disponible indica que los modelos se entrenaron en el marco del proyecto de investigación de recuperación semántica Supernova, con un proceso de evaluación que incluye Recall@1, Recall@3, Recall@5, MRR, evaluación sobre datos no vistos, pruebas de velocidad y comparación contra Sentence Transformers. No se documentan el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas como atención lineal o decodificación especulativa. Los tags del repositorio incluyen `supernova_embedding` y `feature-extraction`, y la librería declarada es PyTorch.

## Capacidades

- Generación de embeddings de frases y documentos para búsqueda semántica y similitud vectorial.
- Recuperación de información (retrieval) en nepalí e inglés, con soporte declarado para ambos idiomas.
- Base para pipelines de retrieval-augmented generation (RAG) sobre corpus en nepalí.
- Coincidencia de documentos (document matching) mediante similitud entre embeddings.
- Experimentación ligera de embeddings con bajo coste computacional.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; es un modelo exclusivamente de extracción de características.

## Casos de uso

- Búsqueda semántica en sitios web nepalíes: indexar artículos, noticias o documentación en nepalí y recuperar los fragmentos más relevantes para una consulta en lenguaje natural, usando los embeddings del modelo como base vectorial; su tamaño reducido permite indexar grandes volúmenes en CPU.
- RAG para asistentes en nepalí: generar embeddings de fragmentos de un corpus local (por ejemplo, documentación administrativa o material educativo) y recuperar contexto para un LLM generador, aprovechando el soporte bilingüe nepalí-inglés para consultas mixtas.
- Deduplicación y agrupación de documentos: calcular similitud entre pares de textos para detectar duplicados o agrupar documentos temáticamente en un pipeline de procesamiento por lotes, donde el coste por documento es mínimo.
- Clasificación de textos por similitud con prototipos: construir embeddings de referencia por categoría y asignar etiquetas a textos nuevos mediante vecino más cercano, útil en moderación de contenido o triaje de tickets en nepalí.
- Búsqueda en aplicaciones móviles o de borde: al tener menos de 4 millones de parámetros, el modelo puede ejecutarse en dispositivos con CPU limitada o en navegador, permitiendo búsqueda semántica offline sin backend dedicado.
- Experimentación académica en PLN de bajos recursos: servir como línea base ligera para comparar técnicas de recuperación en nepalí frente a modelos multilingües de mayor tamaño, tal como el propio autor plantea con la comparación contra Sentence Transformers.
- Filtrado previo en pipelines de retrieval a dos etapas: usar este modelo como recuperador rápido de candidatos y un cross-encoder más pesado como reranker, reduciendo el coste total del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el proceso de evaluación incluye Recall@1, Recall@3, Recall@5, MRR, evaluación sobre datos no vistos y pruebas de velocidad, pero no presenta cifras concretas ni el conjunto de datos empleado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en precisión completa (3,6 millones de parámetros, aproximadamente 14,5 MB en fp32 y 7,3 MB en fp16). Cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es sobredimensionada para este modelo. Es viable en CPU y en dispositivos de borde.
- Cabe en consumer GPU: sí, en todas; también en Raspberry Pi y entornos sin acelerador.
- Opciones de despliegue: al ser un `state_dict` de PyTorch sin arquitectura empaquetada, requiere cargar la clase `SupernovaV4` definida por el usuario. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI; para servir embeddings sería necesario envolver el modelo en un servidor propio (por ejemplo, FastAPI) o adaptarlo a la interfaz de Sentence Transformers.
- Latencia y throughput estimados: no disponibles. La model card califica el modelo como de "alta velocidad", pero no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supernova TeraLLM Embedding V4 | 3,6 M | No disponible | ne, en | Apache 2.0 | Hugging Face |
| Supernova TeraLLM Embedding V2 | No disponible | No disponible | ne, en (presumible) | Apache 2.0 | Hugging Face (misma familia) |
| paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 128 tokens | Multilingüe (incluye ne) | Apache 2.0 | Hugging Face |
| multilingual-e5-small | ~118 M | 512 tokens | Multilingüe (incluye ne) | MIT | Hugging Face |

La comparación con modelos multilingües establecidos se basa en características públicas de esos modelos, no en evaluaciones directas frente a Supernova V4, ya que el autor no publica cifras comparativas. La ventaja principal de Supernova V4 es su tamaño (unas 32 veces menor que un MiniLM multilingüe), a costa de una capacidad semántica presumiblemente inferior y de una documentación mucho más limitada.

## Limitaciones y advertencias

- Modelo de investigación: el propio autor lo califica como tal, sin garantías de rendimiento en producción.
- Sin benchmarks publicados: no hay evidencia numérica de calidad de recuperación frente a alternativas, lo que impide evaluar su idoneidad sin pruebas propias.
- Documentación incompleta: no se especifica la arquitectura interna, el tokenizer, la dimensión de los embeddings ni la longitud máxima de entrada, lo que dificulta la integración.
- Dependencia de código externo: el repositorio no incluye la definición de `SupernovaV4()`, necesaria para cargar los pesos; sin ella, el `state_dict` no es utilizable directamente.
- Cobertura lingüística limitada: solo nepalí e inglés; no se declara soporte para castellano ni otras lenguas.
- Riesgo de sesgos y alucinación: no documentado. Al ser un modelo de embeddings, no genera texto, pero puede producir similitudes sesgadas según la distribución del corpus de entrenamiento, que no se detalla.
- Sensibilidad al dominio y al tokenizer: el autor advierte que el rendimiento varía según dataset, dominio, cobertura del tokenizer, distribución de candidatos y estilo de consulta.
- Licencia Apache 2.0: permite uso comercial y modificación, pero al no haber documentación sobre el origen de los datos de entrenamiento no puede verificarse la ausencia de obligaciones adicionales sobre el corpus.
- Madurez del proyecto: 91 descargas y 0 likes en el momento de la consulta; ecosistema y mantenimiento sin garantías.

## Enlaces

- Hugging Face: https://huggingface.co/Supernova11c/Supernova-teraillm-Embedding-V4
- Contacto del autor indicado en la model card: Supernova11c.np@gmail.com
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
