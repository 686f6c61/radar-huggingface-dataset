# steffen-negabo/ngnn-general-encoder-v2

## Resumen

NGNN general encoder v2 es un postprocesador de proyección densa (ridge projection) que reduce de 3072 a 512 dimensiones las representaciones generadas por el modelo propietario OpenAI text-embedding-3-large. Lo publica el usuario steffen-negabo bajo licencia MIT y no contiene pesos de un modelo de lenguaje: el repositorio distribuye únicamente la matriz de proyección (`projection.npy`, 12 MiB) y el código de inferencia local. El encoder base es propietario, requiere una cuenta de OpenAI facturada aparte y recibe el texto de entrada cuando se usa en línea.

La proyección se calcula como D (DᵀD + 1.01e-6 I)⁻¹ con D de forma 3072 × 512, obtenida a partir de 8.000 entradas de calibración de FineWeb (las mismas que la versión v1). La v2 conserva todas las magnitudes de los coeficientes ridge y elimina la normalización RMS singleton y la selección top-256 presentes en v1. La entrada debe ser el vector completo de 3072 dimensiones; solicitar las 512 dimensiones nativas del proveedor constituye una línea base distinta.

El modelo es experimental y está orientado a investigación de benchmarks en inglés. Su relevancia es acotada: no reduce el coste del proveedor (sigue siendo necesario obtener la respuesta completa de 3072 dimensiones) y los propios resultados publicados no demuestran una ventaja general frente a alternativas como PCA o las 512 dimensiones nativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal densa (ridge projection) sobre embeddings; no es un transformer |
| Parametros totales | No disponible (matriz de proyección de 3072 × 512 en float32, ~12 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como modelo propio; el adaptador de referencia trunca a 8.191 tokens cl100k_base del encoder base |
| Tipos de cuantizacion | No disponible (solo pesos float32 en `projection.npy`) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (solo del postprocesador; el encoder base es propietario) |
| Formato de pesos | NumPy `.npy` (projection.npy), float32 |

## Arquitectura y entrenamiento

No se trata de una red neuronal entrenada con descenso de gradiente, sino de una proyección ridge cerrada calculada analíticamente. La matriz D de dimensión 3072 × 512 se deriva de 8.000 pares de calibración de FineWeb, y el operador final es D (DᵀD + 1.01e-6 I)⁻¹. En inferencia se normaliza cada fila de embeddings base (L2) y se multiplica por la matriz de pesos en float32, produciendo vectores de 512 dimensiones.

La v2 se diferencia de la v1 en que conserva íntegramente las magnitudes de los coeficientes ridge y suprime dos pasos de la v1: la normalización RMS singleton y la selección de los 256 componentes principales. El modelo card indica que la v2 no necesita ningún paquete Python específico de NGNN (el paquete `ngnn-encoder 0.1.0` implementa solo la v1). No se documenta RLHF, DPO ni datos de entrenamiento adicionales más allá del conjunto de calibración citado.

## Capacidades

- Extracción de características (feature-extraction): transforma embeddings de 3072 dimensiones en vectores de 512 dimensiones.
- Reducción de dimensionalidad supervisada por ridge regression sobre datos de calibración.
- Comparación por similitud coseno entre textos (el modelo card recomienda explícitamente usar cosine similarity).
- Truncado de entradas a 8.191 tokens cl100k_base y mapeo de entradas en blanco a vector cero en el adaptador de referencia.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: es exclusivamente un postprocesador de embeddings en inglés.
- Verificación de integridad del artefacto mediante hash SHA-256 (`ce6f148e6c7c6241ccf7a2329042e8fbf8ed6716638a45f25770ac9af416627b`).

## Casos de uso

- Búsqueda semántica con almacenamiento reducido: usar la proyección para almacenar vectores de 512 dimensiones (2.048 bytes por float32) en lugar de los 3072 nativos, manteniendo una calidad de recuperación cercana a la línea base en tareas de similitud en inglés; útil cuando el coste de almacenamiento y el ancho de banda de la base vectorial son la restricción principal.
- Evaluación comparativa de métodos de reducción: emplear la proyección como una de las líneas base (junto con PCA 512 y las 512 dimensiones nativas) en experimentos reproducibles de recuperación de información, fijando la revisión del artefacto para garantizar reproducibilidad.
- Clasificación y agrupamiento de textos en inglés: alimentar un clasificador o un algoritmo de clustering (k-means, HDBSCAN) con los embeddings proyectados de 512 dimensiones, reduciendo memoria y tiempo de cómputo en la fase downstream.
- Deduplicación y detección de near-duplicates: comparar documentos de un corpus en inglés mediante similitud coseno sobre los vectores proyectados, con un umbral calibrado empíricamente sobre el dominio de interés.
- Investigación académica sobre dimensionalidad de embeddings: reproducir los resultados publicados en SICK-R y BIOSSES y extenderlos a otros conjuntos de pares de frases, usando los mismos pares de prueba para cada método.
- Prototipado de sistemas RAG en entornos con presupuesto de OpenAI: aunque no reduce el coste del proveedor (sigue requiriendo la respuesta completa de 3072 dimensiones), permite experimentar con almacenes vectoriales de menor tamaño antes de decidir la arquitectura final.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son dos tareas en inglés evaluadas sobre 6.259 textos distintos sin solapamiento exacto con la calibración ni con las cuatro tareas iniciales. Las métricas son correlaciones de Spearman sobre similitud coseno, con comparaciones emparejadas usando los mismos pares de prueba.

| Tarea | Pares | Full 3072 | Native 512 | PCA 512 | NGNN v2 |
|---|---:|---:|---:|---:|---:|
| SICK-R | 9.927 | 0,790023 | 0,795370 | 0,810412 | 0,802768 |
| BIOSSES | 100 | 0,845483 | 0,843706 | 0,869869 | 0,854218 |

Los intervalos de confianza al 95% por bootstrap emparejado (2.000 remuestreos, semilla 42) para la diferencia frente a native 512 son [0,00557; 0,00926] en SICK-R y [-0,01339; 0,03815] en BIOSSES. El modelo card advierte que PCA entrenado con la misma partición de calibración obtiene puntuaciones superiores en ambas tareas y que estos datos no establecen una ventaja general ni una reducción de costes del proveedor.

## Requisitos de hardware

- VRAM estimada para inferencia: insignificante; la matriz de proyección ocupa ~12 MiB en float32 y la operación es una multiplicación de matrices de tamaño N × 3072 por 3072 × 512.
- GPU recomendadas: cualquier GPU con soporte de NumPy/CUDA o incluso CPU; no requiere acelerador dedicado. El cuello de botella real es la llamada al encoder base propietario de OpenAI.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: inferencia local con NumPy y `huggingface_hub` (código de referencia en el model card); no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles. El coste dominante es la petición a la API de OpenAI para obtener los embeddings de 3072 dimensiones; la proyección local es una operación de álgebra lineal de coste despreciable frente a esa llamada.

## Comparativa con modelos similares

| Modelo / método | Dimensiones de salida | Requiere API OpenAI | Licencia | Coste de almacenamiento por vector (float32) |
|---|---|---|---|---|
| NGNN general encoder v2 | 512 (desde 3072) | Sí (respuesta completa 3072) | MIT (solo postprocesador) | 2.048 bytes + respuesta base completa |
| OpenAI text-embedding-3-large (nativo 512) | 512 | Sí (solicitud directa de 512) | Propietaria | 2.048 bytes |
| PCA 512 sobre calibración FineWeb | 512 (desde 3072) | Sí (respuesta completa 3072) | No disponible | 2.048 bytes + respuesta base completa |
| NGNN general encoder v1 | 256 (top-256 tras RMS) | Sí (respuesta completa 3072) | MIT (solo postprocesador) | No disponible en bytes; selecciona 256 componentes |

En las dos tareas publicadas, PCA 512 supera a NGNN v2 (0,810412 frente a 0,802768 en SICK-R; 0,869869 frente a 0,854218 en BIOSSES), y NGNN v2 supera a las 512 dimensiones nativas en ambas estimaciones puntuales. El modelo card no compara con otros modelos de embeddings de terceros (por ejemplo, sentence-transformers o E5), por lo que no hay datos disponibles para esa comparación.

## Limitaciones y advertencias

- El encoder base es propietario y requiere una cuenta de OpenAI facturada aparte; el alias del modelo base puede cambiar con el tiempo, lo que afecta a la reproducibilidad.
- Al usarse en línea, el texto de entrada se envía a OpenAI; no es un pipeline completamente local.
- El modelo card lo califica explícitamente como experimental; las cuatro tareas iniciales que informaron la elección de inferencia deben tratarse como exploratorias.
- Los datos publicados no demuestran una ventaja general frente a alternativas (PCA 512 obtiene mejores resultados en ambas tareas) ni una reducción de costes del proveedor.
- Solo soporta inglés; no hay evaluación multilingüe.
- La proyección debe aplicarse sobre el vector completo de 3072 dimensiones; usar las 512 dimensiones nativas del proveedor es una línea base distinta y no equivale a este método.
- El adaptador de referencia trunca a 8.191 tokens cl100k_base y mapea entradas en blanco a vector cero; entradas más largas pierden información.
- El paquete `ngnn-encoder 0.1.0` implementa solo la v1; la v2 no dispone de paquete Python específico.
- Riesgo de alucinación: no aplica directamente (no es un modelo generativo), pero la calidad de la recuperación depende de la calidad de los embeddings base y del dominio de calibración (FineWeb).
- Restricciones de licencia: MIT cubre únicamente el postprocesador; el uso del encoder base está sujeto a los términos de OpenAI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB declarado, lo que sugiere un artefacto muy pequeño y sin adopción verificada.

## Enlaces

- Hugging Face: https://huggingface.co/steffen-negabo/ngnn-general-encoder-v2
- Versión v1: https://huggingface.co/steffen-negabo/ngnn-general-encoder-v1/tree/bab7d30011438e52f22be540067c73ca37f462eb
- Paper, blog, repositorio de código o demo adicionales: no disponibles en la información proporcionada.
