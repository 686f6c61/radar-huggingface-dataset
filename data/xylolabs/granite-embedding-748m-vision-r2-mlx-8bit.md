# Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit

## Resumen

`Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit` es una cuantización de 8 bits (afín, grupo 64) del modelo multimodal de embeddings `ibm-granite/granite-embedding-748m-vision-r2` de IBM Granite, convertida al formato MLX para su ejecución en Apple Silicon mediante la librería `mlx-vlm`. El modelo original resuelve la tarea de recuperación de documentos multimodales: genera representaciones vectoriales tanto de texto como de imágenes de páginas de documento, permitiendo búsqueda semántica y recuperación de tipo ColBERT sobre corpus que mezclan texto e imágenes.

La conversión mantiene el codificador de visión SigLIP2, los embeddings de posición y adicionales, y las normalizaciones en BF16, mientras que el codificador de texto, el conector Q-Former y las matrices de proyección se cuantizan a 8 bits. El resultado es un repositorio de 1,2 GB que, según las mediciones del autor en un Apple M4 con `mlx-vlm` 0.8.5, conserva una similitud coseno de 0,9998 frente al modelo BF16 en texto e imagen, con un 100 % de acierto top-1 en las pruebas realizadas.

Es relevante ahora porque permite desplegar un modelo de embeddings de 748 millones de parámetros con capacidad de visión directamente en portátiles y equipos Apple Silicon, sin depender de GPU dedicadas, y porque expone un servidor compatible con el endpoint `/v1/embeddings` de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `modernvbertr2_granite_naflex_qformer` (codificador de texto ModernVBERT + codificador visual SigLIP2 + conector Q-Former) |
| Parametros totales | ~748 M (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit afín, grupo 64 (text encoder, Q-Former y proyecciones); codificador SigLIP2, embeddings de posición/aditionales y normas en BF16 |
| Idiomas soportados | no disponible en la ficha (la evaluación del autor menciona 18 consultas multilingües) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Dimensiones de embedding | 768 (vector único CLS) y 128 (multi-vector ColBERT MaxSim) |
| Libreria | mlx-vlm |
| Pipeline | feature-extraction |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-embedding-748m-vision-r2`, con arquitectura `modernvbertr2_granite_naflex_qformer`: un codificador de texto ModernVBERT (variante de ModernBERT con atención de ventana deslizante y pooling CLS), un codificador visual SigLIP2 y un conector Q-Former que alinea las representaciones visuales con el espacio semántico del texto. El modelo produce dos tipos de representación: un embedding denso único de 768 dimensiones (vector CLS) para recuperación sencilla, y embeddings multi-vector de 128 dimensiones por token aptos para puntuación ColBERT MaxSim, lo que permite recuperación tardía más precisa sobre documentos largos.

Los datos de entrenamiento, la composición del dataset y si hubo RLHF o DPO no se detallan en la ficha de esta cuantización; la model card remite a la model card original de IBM para esos detalles y para la evaluación en ViDoRe. La conversión de Xylolabs cuantiza a 8 bits el codificador de texto, el Q-Former y las matrices de proyección, dejando en BF16 el codificador visual SigLIP2 y las normalizaciones y embeddings posicionales para preservar fidelidad en la rama de imagen. La cuantización se implementa con pesos MLX afines de grupo 64.

## Capacidades

- Generación de embeddings de texto para recuperación semántica y similitud coseno.
- Generación de embeddings de imagen de página de documento (páginas renderizadas en PNG).
- Recuperación multimodal texto-a-imagen y imagen-a-texto en un espacio vectorial compartido.
- Representaciones multi-vector ColBERT (`score_multi_vector`) para puntuación MaxSim.
- Recuperación de documentos a nivel de pasaje y de página, orientada a corpus técnicos y financieros.
- Capacidad multilingüe (el autor reporta evaluación con 18 consultas multilingües).
- Servidor compatible con el endpoint `/v1/embeddings` de OpenAI mediante `mlx_vlm.server`.

## Casos de uso

- Búsqueda semántica sobre documentación interna: indexar manuales y guías en PDF renderizadas y recuperar los pasajes relevantes para consultas en lenguaje natural, usando el embedding CLS de 768 dimensiones como vector principal y MaxSim para reordenar.
- Recuperación de informes financieros: indexar páginas escaneadas de informes trimestrales y responder preguntas como "¿cuánto creció el ingreso en el tercer trimestre?", combinando la señal textual y visual para no perder tablas ni gráficos.
- Asistente de atención al cliente con base de conocimiento multimodal: construir un índice vectorial de fichas de producto con imágenes y devolver las más cercanas a la consulta, aprovechando la coherencia entre modalidades.
- Motor RAG para agentes de código: integrar el endpoint `/v1/embeddings` en un pipeline RAG para recuperar fragmentos de documentación técnica y código a partir de capturas o diagramas.
- Detección de duplicados y clustering de corpus documental: calcular embeddings de páginas y agrupar documentos por similitud coseno para deduplicar archivos o clasificar expedientes.
- Búsqueda visual en catálogos: consultar un catálogo de imágenes de producto con texto y recuperar las fichas visualmente más similares para soporte de ventas.
- Evaluación y prototipado en portátiles Apple: validar pipelines de recuperación en un Mac sin GPU antes de escalar a infraestructura de servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, ViDoRe, etc.) en la información disponible. La ficha del autor incluye únicamente mediciones de fidelidad de la cuantización frente a BF16 en Apple M4 con `mlx-vlm` 0.8.5, sobre 18 consultas multilingües, 18 documentos de texto y 12 páginas renderizadas:

| Variante | Tamaño | Coseno texto | Coseno imagen | Top-1 texto | Top-1 MaxSim | MAE MaxSim |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,187 GB | 0,999876 | 0,999849 | 100,0 % | 100,0 % | 0,0085 |
| Xylolabs MLX 6-bit | 1,104 GB | 0,999223 | 0,998960 | 100,0 % | 100,0 % | 0,0271 |
| Xylolabs MLX 5-bit | 1,063 GB | 0,997098 | 0,996270 | 100,0 % | 100,0 % | 0,0504 |
| Xylolabs MLX 4-bit | 1,022 GB | 0,989382 | 0,982670 | 100,0 % | 100,0 % | 0,1061 |

Los resultados de calidad aguas abajo (ViDoRe y similares) están referenciados a la model card upstream de IBM.

## Requisitos de hardware

- Requiere Apple Silicon con MLX; no está pensado para CUDA ni CPUs x86.
- Repositorio de 1,2 GB en disco; con pesos en memoria el consumo se sitúa en el entorno de 1,2–1,5 GB más overhead de MLX (estimación orientativa, no medida en la ficha).
- Cabe en cualquier Mac con Apple Silicon (M1 en adelante) con al menos 8 GB de memoria unificada; con 16 GB o más hay margen amplio para cargar también la versión BF16 si hiciera falta.
- No cabe en GPU consumidoras tipo RTX 4090 porque no hay backend CUDA para este formato de pesos; el modelo equivalente BF16 puede usarse con otras librerías (por ejemplo, Transformers) en GPU con ~1,5–2 GB de VRAM para inferencia en fp16/bf16 (estimación, no disponible en la ficha).
- Despliegue: `mlx-vlm` en local o `python -m mlx_vlm.server --embedding-model Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit` para servir un endpoint OpenAI-compatible.
- Latencia y throughput: no disponibles; las mediciones del autor se hicieron en Apple M4 pero no se reportan tiempos por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Formato | Licencia |
|---|---:|---|---|---|---|
| Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit | ~748 M | no disponible | Texto + imagen | MLX 8-bit | Apache 2.0 |
| Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit | ~748 M | no disponible | Texto + imagen | MLX 4-bit | Apache 2.0 |
| ibm-granite/granite-embedding-748m-vision-r2 | ~748 M | no disponible | Texto + imagen | safetensors BF16 | Apache 2.0 |
| `mlx-embeddings` de `mlx-community` (no verificado) | no disponible | no disponible | no disponible | MLX | Apache 2.0 |

No se dispone de datos verificados de otros modelos de embedding multimodal comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de terceros (Xylolabs) del modelo de IBM; la exactitud aguas abajo debe validarse en el corpus propio antes de llevarla a producción.
- La cuantización solo afecta al codificador de texto, Q-Former y proyecciones; las métricas de fidelidad reportadas provienen de un conjunto pequeño (18 consultas, 18 documentos, 12 páginas) y no garantizan el mismo comportamiento en todos los dominios.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La evaluación de idiomas no está publicada; si bien se mencionan consultas multilingües, no hay lista oficial de idiomas soportados.
- Riesgo de alucinación: los modelos de embedding no generan texto, pero una recuperación deficiente puede llevar a respuestas incorrectas en sistemas RAG; conviene combinar con reordenadores y umbrales de similitud.
- Sesgos heredados del modelo base y de los corpus de entrenamiento de IBM; no hay documentación en esta ficha.
- Dependencia exclusiva del ecosistema Apple MLX; no soporta CUDA, ROCm ni inferencia en CPU estándar sin conversión.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE y citar la atribución del modelo base de IBM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Variante 6-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit
- Variante 5-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/granite-embedding-748m-vision-r2-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de la cuantización: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit/blob/main/BENCHMARKS.md
- Datos de precisión por tamaño: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit/blob/main/LICENSE
- Atribución de conversión: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit/blob/main/NOTICE
