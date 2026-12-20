# Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit

## Resumen

`Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit` es una cuantización de 6 bits (afín, grupo 64) del modelo multimodal de embeddings `ibm-granite/granite-embedding-748m-vision-r2` de IBM Granite, convertida a formato MLX para su ejecución en Apple Silicon mediante la librería `mlx-vlm`. El modelo original resuelve recuperación de información multimodal (texto e imagen), orientado a document retrieval y tareas de feature extraction con embeddings densos de una sola vector o multi-vector estilo ColBERT.

La relevancia de esta variante es práctica: reduce el peso del repositorio a 1,1 GB manteniendo una fidelidad muy alta respecto al modelo en BF16 (coseno de 0,9992 en texto y 0,9990 en imagen, con top-1 del 100 % en las pruebas del autor), lo que permite desplegar un modelo de embeddings multimodal de 748 M de parámetros en portátiles y equipos Mac con memoria unificada limitada.

La conversión mantiene el codificador de visión SigLIP2, las embeddings de posición adicionales y las normas en BF16, y cuantiza a 6 bits el codificador de texto, el conector Q-Former y las matrices de proyección. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador de texto + codificador de visión SigLIP2 + conector Q-Former + proyecciones (tag `modernvbertr2_granite_naflex_qformer`) |
| Parametros totales | 748 M (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afín con grupo de 64 (MLX); el codificador de visión, las embeddings de posición y las normas permanecen en BF16 |
| Idiomas soportados | no disponible (el autor indica que las pruebas de precisión se hicieron con 18 consultas multilingües) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, librería `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base es un encoder multimodal de IBM Granite que combina un codificador de texto (familia ModernBERT con atención NAFlex, según el identificador de arquitectura `modernvbertr2_granite_naflex_qformer`) con un codificador de visión SigLIP2, unidos mediante un conector Q-Former y matrices de proyección. Produce embeddings de 768 dimensiones de vector único (CLS) y embeddings multi-vector de 128 dimensiones para puntuación ColBERT MaxSim.

Esta variante concreta no ha sido entrenada: es una conversión de cuantización del checkpoint `ibm-granite/granite-embedding-748m-vision-r2` (commit `7998c8b63ecc`) realizada por Xylolabs. La cuantización aplica 6 bits afín con grupo 64 al codificador de texto, al Q-Former y a las proyecciones, dejando en BF16 el codificador de visión SigLIP2, las embeddings de posición adicionales y las capas de normalización. Los detalles de datos de entrenamiento, número de tokens y posibles fases de ajuste (RLHF/DPO) no están disponibles en la información proporcionada y se remiten a la model card del modelo base.

## Capacidades

- Generación de embeddings de texto con pooling CLS de 768 dimensiones para búsqueda semántica y recuperación.
- Generación de embeddings de imagen y de páginas de documento renderizadas, alineadas en el mismo espacio que los embeddings de texto.
- Recuperación multimodal texto-a-imagen, imagen-a-texto y documento-a-consulta (document retrieval).
- Puntuación multi-vector estilo ColBERT (MaxSim) con embeddings por token de 128 dimensiones, además del modo de vector único.
- Soporte de consultas etiquetadas como `task="query"` frente a documentos, orientado a pipelines de búsqueda asimétrica.
- Multilingüe según el autor (pruebas con 18 consultas multilingües), aunque la lista oficial de idiomas no está disponible.
- No es un modelo generativo: no hace chat, tool calling ni razonamiento multi-paso; su salida son vectores.

## Casos de uso

- Búsqueda documental multimodal en local: indexar PDF escaneados y páginas renderizadas como imágenes y recuperar las páginas relevantes para una consulta en texto, usando el modo de vector único de 768 dimensiones para un índice ANN y el modo ColBERT para reranking.
- RAG sobre documentos corporativos en Mac: servir un endpoint compatible con OpenAI `/v1/embeddings` mediante `python -m mlx_vlm.server --embedding-model ...` e integrarlo en un pipeline de RAG que combine texto e imágenes sin salir del equipo.
- Recuperación de capturas de pantalla y UI: indexar capturas de aplicaciones o interfaces y localizar pantallas por descripción textual, aprovechando el codificador SigLIP2 y el alineamiento texto-imagen.
- Clasificación y clustering de documentos por similitud: calcular embeddings de lotes de páginas y agrupar por coseno para triaje, deduplicación o etiquetado temático en archivos históricos.
- Búsqueda en catálogos visuales: productos, fichas técnicas o material de archivo con imagen y texto, recuperando por consulta en lenguaje natural con puntuación MaxSim para mayor precisión.
- Prototipado y evaluación de sistemas de recuperación en portátil: con 1,1 GB de pesos y fidelidad de 0,999 frente a BF16, permite iterar sobre pipelines de retrieval multimodal en Apple Silicon antes de desplegar en servidor.
- Filtrado previo en pipelines de visión: usar los embeddings de imagen para descartar páginas irrelevantes antes de pasar documentos a un modelo generativo multimodal, reduciendo coste de inferencia.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo en BF16 medidas en Apple M4 con `mlx-vlm` 0.8.5, sobre 18 consultas multilingües, 18 documentos de texto y 12 páginas de documento renderizadas:

| Cuantizacion | Tamano | Coseno texto | Coseno imagen | Top-1 texto | Top-1 MaxSim | MAE MaxSim |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,187 GB | 0,999876 | 0,999849 | 100,0 % | 100,0 % | 0,0085 |
| MLX 6-bit (este) | 1,104 GB | 0,999223 | 0,998960 | 100,0 % | 100,0 % | 0,0271 |
| MLX 5-bit | 1,063 GB | 0,997098 | 0,996270 | 100,0 % | 100,0 % | 0,0504 |
| MLX 4-bit | 1,022 GB | 0,989382 | 0,982670 | 100,0 % | 100,0 % | 0,1061 |

No se han publicado en la información disponible resultados de benchmarks estándar del modelo base (por ejemplo, ViDoRe, MMLU o HumanEval); la model card remite a la del modelo de IBM para la evaluación ViDoRe.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 1,104 GB en disco; en ejecución hay que sumar activaciones y el codificador de visión en BF16, por lo que se recomienda al menos 3-4 GB de memoria unificada libre.
- GPU recomendadas: Apple Silicon exclusivamente (el formato MLX no se ejecuta en CUDA); probado por el autor en Apple M4.
- Cabe en cualquier Mac con chip de la serie M (M1 o posterior) con 8 GB o más de memoria unificada; no es ejecutable en GPU NVIDIA ni AMD con este formato.
- Opciones de despliegue: `mlx-vlm` en Python (API `load`), servidor integrado `python -m mlx_vlm.server --embedding-model ...` con endpoint compatible con OpenAI `/v1/embeddings`.
- Latencia y throughput: no disponibles; el autor solo indica que las mediciones se realizaron en Apple M4 sin publicar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Xylolabs granite-embedding-748m-vision-r2 MLX 6-bit | 748 M (base) | no disponible | Texto + imagen | Apache 2.0 | MLX (Apple Silicon) |
| ibm-granite/granite-embedding-748m-vision-r2 (BF16) | 748 M | no disponible | Texto + imagen | Apache 2.0 | safetensors (PyTorch/Transformers) |
| Xylolabs granite-embedding-748m-vision-r2 MLX 8-bit | 748 M (base) | no disponible | Texto + imagen | Apache 2.0 | MLX (Apple Silicon), 1,187 GB |
| Xylolabs granite-embedding-748m-vision-r2 MLX 4-bit | 748 M (base) | no disponible | Texto + imagen | Apache 2.0 | MLX (Apple Silicon), 1,022 GB |

Frente al modelo BF16 original, esta variante sacrifica 0,0008 de coseno en texto y 0,0009 en imagen a cambio de reducir el peso del repositorio y permitir ejecución nativa en Apple Silicon. Frente a la variante de 8 bits ahorra unos 83 MB con una caída mínima de fidelidad; frente a la de 4 bits gana precisión (MAE MaxSim 0,0271 frente a 0,1061) a costa de unos 82 MB adicionales. No se dispone de comparativas con otros modelos de embeddings multimodales en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento; cualquier expectativa de chat o agentes es incorrecta.
- La cuantización introduce degradación medible: el MAE de MaxSim sube de 0,0085 (8-bit) a 0,0271 (6-bit), lo que puede afectar al ranking fino en corpus grandes; para máxima precisión, usar la variante de 8 bits o el BF16 original.
- Las métricas publicadas proceden de un conjunto pequeño (18 consultas, 18 documentos, 12 páginas) en Apple M4; no garantizan el comportamiento en dominios o idiomas distintos.
- Exclusivo de Apple Silicon: no hay pesos GGUF ni safetensors estándar para PyTorch/CUDA en este repositorio; para servidores NVIDIA hay que usar el modelo base de IBM.
- La lista de idiomas soportados no está documentada; el soporte multilingüe se infiere de las pruebas del autor, no de una declaración oficial.
- Sesgos y riesgo de alucinación: al ser un encoder de recuperación, no alucina texto, pero hereda los sesgos de los datos de entrenamiento del modelo base, no detallados aquí.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos; el repositorio incluye un fichero NOTICE con la atribución de la conversión que debe mantenerse.
- Repositorio con 20 descargas y sin likes en el momento de la consulta: es una conversión de terceros, no oficial de IBM, por lo que conviene validar la reproducibilidad de la cuantización antes de usarla en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Variante MLX 5-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Métricas completas: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit/blob/main/BENCHMARKS.md
- Tabla de precisión por tamaño: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit/blob/main/NOTICE
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
