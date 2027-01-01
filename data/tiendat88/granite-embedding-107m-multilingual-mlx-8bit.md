# Tiendat88/granite-embedding-107m-multilingual-mlx-8bit

## Resumen

`Tiendat88/granite-embedding-107m-multilingual-mlx-8bit` es una cuantización de 8 bits en formato MLX del modelo de embeddings `ibm-granite/granite-embedding-107m-multilingual` de IBM, preparada por un tercero de la comunidad (Tiendat88) para ejecutar búsqueda semántica en Apple Silicon mediante la librería `mlx-embeddings`. No es un modelo generativo: es un codificador de frases que produce vectores normalizados de 384 dimensiones a partir de texto, orientado a recuperación de información y similitud semántica.

El modelo base es un XLM-RoBERTa de ~107 millones de parámetros con soporte para 12 idiomas (inglés, árabe, checo, alemán, español, francés, italiano, japonés, coreano, neerlandés, portugués y chino). Esta conversión reduce el peso de 214 MB a 114 MB manteniendo, según la model card del autor, métricas casi idénticas a la versión original en los tests que midió.

Es relevante porque permite desplegar búsqueda semántica multilingüe completamente en local en un Mac, sin GPU dedicada ni conexión a servicios externos, con una huella de memoria mínima y licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | ~107 millones (heredados del modelo base; alcance del recuento sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (longitud de truncado usada en los ejemplos y evaluaciones de la model card; el máximo del base no se especifica en la información disponible) |
| Tipos de cuantizacion | 8 bits MLX (se referencia una variante de 6 bits en otro repo del mismo autor) |
| Idiomas soportados | en, ar, cs, de, es, fr, it, ja, ko, nl, pt, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería `mlx` / `mlx-embeddings`) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del codificador `ibm-granite/granite-embedding-107m-multilingual`, basado en XLM-RoBERTa. Produce un embedding tomando el estado oculto del token CLS (`last_hidden_state[:, 0]`) y normalizándolo L2, según indica explícitamente la model card. Esto implica que no debe usarse `text_embeds` de la librería, que aplica mean-pooling y produce vectores distintos.

Los detalles de entrenamiento del modelo base (número de tokens, composición del corpus, uso de datos de pares de similitud o fine-tuning contrastivo) no se describen en la información proporcionada; la model card remite al repositorio de IBM para esos datos. No se menciona RLHF, DPO ni técnicas de decodificación especulativa (no aplican a un modelo de embeddings).

## Capacidades

- Generación de embeddings de texto de 384 dimensiones (derivados del base) para similitud semántica y búsqueda por similitud.
- Recuperación semántica multilingüe en 12 idiomas.
- Búsqueda cross-lingual (consulta en un idioma, documentos en otro) gracias al entrenamiento multilingüe del modelo base.
- Uso local en Apple Silicon mediante MLX, sin dependencia de CUDA.
- Integración con pipelines de `sentence-similarity` y reproducción de los vectores del modelo original con alta fidelidad (coseno 0.9999 respecto al original según la model card).
- No ofrece generación de texto, razonamiento, tool calling ni capacidades de agente: es exclusivamente un encoder de embeddings.

## Casos de uso

- Búsqueda semántica local en aplicaciones de escritorio para macOS: indexar notas, documentos o correos en un Mac y recuperar fragmentos por significado usando MLX, aprovechando que el modelo cabe en 114 MB de memoria.
- RAG ligero en portátiles: generar embeddings de chunks de documentación multilingüe y almacenarlos en una base vectorial local; la ventana de 512 tokens permite chunking estándar y el tamaño reducido hace viable procesar miles de documentos en CPU/GPU integrada.
- Sistemas de preguntas y respuestas sobre corpus multilingües: indexar documentos en español, inglés, francés o japonés y permitir consultas en cualquiera de los 12 idiomas sin traducir previamente.
- Recomendación de contenido por similitud de texto: deduplicación o clustering de artículos, soporte tickets o productos usando embeddings normalizados y distancia coseno.
- Búsqueda en herramientas de desarrollo: indización de documentación interna o código comentado (en el idioma soportado) para autocompletado de búsqueda semántica en IDEs o wikis internas.
- Moderación o agrupación de feedback de usuario multilingüe: clasificar y agrupar consultas o comentarios por semántica para enrutamiento automático.
- Evaluación de calidad de traducciones o parafraseo: comparar embeddings de oraciones equivalentes en distintos idiomas mediante similitud coseno.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card del autor de la conversión, medidos solo en inglés y con corpus reducidos muestreados (por lo que no son comparables con leaderboards):

| Modelo | Tamaño | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (granite-embedding-107m-multilingual) | 214 MB | 96.3 | 72.3 | – |
| Esta versión 8-bit MLX | 114 MB | 96.3 | 72.3 | 0.9999 |
| Versión 6-bit MLX (otro repo del autor) | 87 MB | 96.4 | 71.9 | 0.9986 |

Detalles de medida según la model card: XQuAD en con 600 consultas sobre 240 documentos; SciFact con 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183; textos truncados a 512 tokens; solo se midió inglés. Los corpus muestreados dan puntuaciones más altas que el corpus completo y no son comparables con tablas oficiales.

No se han publicado resultados de benchmarks adicionales (MMTEB, BEIR completo, MIRACL) en la información disponible.

## Requisitos de hardware

- Huella en disco y memoria: 114 MB en pesos de 8 bits; el repo ocupa 0,1 GB. La VRAM/unified memory necesaria es del orden de unos pocos cientos de MB incluyendo el tokenizador, activaciones y overhead del runtime de MLX, aunque no se publica una cifra exacta.
- Plataforma objetivo: Apple Silicon (M1/M2/M3/M4 en adelante) con la librería MLX. No está pensado para CUDA directamente; para GPUs NVIDIA habría que usar el modelo original en safetensors/PyTorch.
- GPU consumer: cabe holgadamente en cualquier Mac con Apple Silicon, desde el modelo base de gama; en GPUs NVIDIA también es viable usando la versión original (214 MB en fp32/bf16).
- Opciones de despliegue: `mlx-embeddings` (con `mlx`) para Apple Silicon; para el modelo base, librerías estándar de `sentence-transformers` / Hugging Face Transformers, y exportación a ONNX o llama.cpp no está confirmada en la información proporcionada.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/granite-embedding-107m-multilingual-mlx-8bit (este) | ~107 M | 512 tokens (truncado en pruebas) | 12 | Apache 2.0 | Hugging Face, MLX, 114 MB |
| ibm-granite/granite-embedding-107m-multilingual (base) | ~107 M | no disponible en la información | 12 | Apache 2.0 | Hugging Face, safetensors/PyTorch, 214 MB |
| Tiendat88/granite-embedding-107m-multilingual-mlx-6bit | ~107 M | 512 tokens (truncado en pruebas) | 12 | Apache 2.0 | Hugging Face, MLX, 87 MB |

Como alternativas de la misma categoría (encoders multilingües pequeños de ~100 M de parámetros) podrían citarse `multilingual-e5-small` (118 M, 512 tokens, licencia MIT) o `paraphrase-multilingual-MiniLM-L12-v2` (118 M, 512 tokens, Apache 2.0), pero no se han encontrado datos comparativos de rendimiento con este modelo en la información proporcionada, por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- La cuantización a 8 bits y, en especial, la de 6 bits, degradan ligeramente la similitud con los embeddings originales (coseno 0.9999 y 0.9986 respectivamente); en aplicaciones sensibles a la precisión conviene validar la calidad en el dominio propio antes de producción.
- Las métricas publicadas son exclusivamente en inglés y sobre corpus reducidos y muestreados; no hay evaluación publicada en el resto de los 11 idiomas ni en corpus completos (BEIR, MMTEB).
- El modelo debe usar el token CLS y normalización L2 en el vector final; usar `text_embeds` de la librería (mean-pooling) produce embeddings incompatibles con los del modelo original.
- Es un modelo comunitario, no oficial de IBM; la model card lo indica explícitamente. Para garantías de soporte y estabilidad conviene considerar la versión original.
- Ventana de contexto limitada a 512 tokens en los ejemplos y evaluaciones; documentos más largos deben trocearse, lo que puede degradar la recuperación cuando la información relevante está dispersa.
- Los idiomas soportados no incluyen, entre otros, catalán, gallego, euskera ni otros idiomas de España; para consultas en lenguas cooficiales distintas del español no hay cobertura confirmada y el rendimiento será previsiblemente inferior.
- Al ser un modelo de embeddings, no genera texto y no debe esperarse capacidad de razonamiento ni de responder preguntas; cualquier "alucinación" vendría del pipeline RAG construido encima.
- No se han detectado sesgos específicos documentados en la información proporcionada, pero los sesgos del corpus de entrenamiento del modelo base no son auditables con los datos disponibles.
- La licencia Apache 2.0 permite uso comercial, siempre que se cumpla con los requisitos de atribución y aviso de cambios respecto al modelo original.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Tiendat88/granite-embedding-107m-multilingual-mlx-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Variante 6-bit: https://huggingface.co/Tiendat88/granite-embedding-107m-multilingual-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- Repositorio del autor/organización en Hugging Face: https://huggingface.co/Tiendat88
