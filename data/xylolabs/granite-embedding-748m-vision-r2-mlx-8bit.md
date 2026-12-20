# Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit

## Resumen

`Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit` es una cuantización de 8 bits del modelo de embeddings multimodales `ibm-granite/granite-embedding-748m-vision-r2` de IBM, convertida al formato MLX para su ejecución en hardware Apple Silicon. El modelo original está diseñado para recuperación de documentos (document retrieval) multimodal, generando representaciones vectoriales conjuntas de texto e imágenes que permiten búsqueda semántica sobre páginas escaneadas, documentos con figuras y texto plano.

La versión de Xylolabs aplica cuantización afín de 8 bits (grupo de 64) al codificador de texto, al conector Q-Former y a las matrices de proyección, mientras mantiene el codificador visual SigLIP2, los embeddings posicionales y las capas de normalización en BF16. El resultado ocupa 1,187 GB en disco y conserva una similitud coseno de 0,999876 frente a la versión BF16 en texto y 0,999849 en imagen, según las mediciones del autor en Apple M4.

Es relevante porque permite desplegar un modelo de embeddings multimodales de 748 millones de parámetros en portátiles y equipos Apple Silicon con memoria unificada, algo inviable con los pesos BF16 completos. Soporta tanto embeddings de vector único (768 dimensiones, CLS) como representaciones multi-vector ColBERT (128 dimensiones, MaxSim), lo que cubre dos paradigmas habituales de recuperación documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `modernvbertr2_granite_naflex_qformer` (encoder de texto ModernBERT + encoder visual SigLIP2 + conector Q-Former) |
| Parametros totales | 748M (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64 (MLX); el codificador visual, embeddings posicionales y normas permanecen en BF16 |
| Idiomas soportados | no disponible (el autor menciona 18 consultas multilingües en su evaluación, sin listar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base combina tres componentes: un encoder de texto basado en ModernBERT (`modernvbertr2_granite_naflex`), un encoder visual SigLIP2 y un conector Q-Former que proyecta las representaciones visuales al espacio del texto. Esta arquitectura permite generar embeddings alineados de texto e imagen en un mismo espacio vectorial, habilitando recuperación cruzada entre modalidades. El modelo produce dos tipos de representación: un embedding de vector único de 768 dimensiones (token CLS) y embeddings multi-vector de 128 dimensiones por token para puntuación ColBERT con MaxSim.

La cuantización de Xylolabs afecta únicamente al codificador de texto, al Q-Former y a las matrices de proyección, dejando el encoder visual en BF16 para preservar la calidad de las representaciones de imagen. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; la model card remite a la ficha del modelo original de IBM para esos datos.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación documental.
- Generación de embeddings de imagen y de páginas de documento renderizadas.
- Recuperación multimodal cruzada (consulta en texto contra documentos en imagen y viceversa).
- Embeddings de vector único de 768 dimensiones (CLS) para búsqueda por similitud coseno.
- Embeddings multi-vector de 128 dimensiones con puntuación MaxSim (estilo ColBERT) para recuperación de mayor precisión.
- Procesamiento multilingüe (según la evaluación del autor con 18 consultas multilingües).
- Servidor compatible con la API `/v1/embeddings` de OpenAI mediante `mlx_vlm.server`.
- Ejecución nativa en Apple Silicon mediante MLX.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica sobre documentos escaneados: indexar páginas renderizadas como imágenes y recuperarlas mediante consultas en texto, usando los embeddings de 768 dimensiones para filtrado rápido y MaxSim para reordenación precisa.
- Recuperación aumentada (RAG) multimodal en local: integrar el modelo en un pipeline RAG que indexe PDFs con tablas, gráficos y texto, ejecutándose íntegramente en un Mac sin depender de APIs externas.
- Búsqueda de figuras y diagramas en repositorios técnicos: indexar imágenes de manuales o papers y localizarlas por descripción textual gracias al alineamiento SigLIP2 + Q-Former.
- Deduplicación y agrupación de documentos: calcular embeddings de páginas o fragmentos y agrupar por similitud coseno para detectar duplicados o near-duplicates en corpus grandes.
- Clasificación zero-shot de documentos: comparar el embedding de una página contra descripciones textuales de categorías para asignar etiquetas sin entrenamiento adicional.
- Prototipado de motores de búsqueda en portátiles Apple: desarrollar y validar pipelines de recuperación en un MacBook antes de escalar a infraestructura con la versión BF16.
- Servicio de embeddings compatible con OpenAI: desplegar `mlx_vlm.server` y exponer `/v1/embeddings` para que aplicaciones existentes consuman el modelo sin cambios de cliente.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16, medidas en Apple M4 con `mlx-vlm` 0.8.5 sobre 18 consultas multilingües, 18 documentos de texto y 12 páginas renderizadas:

| Cuantizacion | Tamano | Text cos | Image cos | Text top-1 | MaxSim top-1 | MaxSim MAE |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1.187 GB | 0.999876 | 0.999849 | 100.0% | 100.0% | 0.0085 |
| Xylolabs MLX 6-bit | 1.104 GB | 0.999223 | 0.998960 | 100.0% | 100.0% | 0.0271 |
| Xylolabs MLX 5-bit | 1.063 GB | 0.997098 | 0.996270 | 100.0% | 100.0% | 0.0504 |
| Xylolabs MLX 4-bit | 1.022 GB | 0.989382 | 0.982670 | 100.0% | 100.0% | 0.1061 |

No se han publicado resultados de benchmarks estándar (MMLU, ViDoRe, MTEB) en la información disponible; la model card remite a la ficha del modelo original de IBM para la evaluación ViDoRe.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,2 GB para los pesos en 8 bits, más overhead de activaciones y del encoder visual en BF16; en la práctica, entre 2 y 3 GB de memoria unificada en Apple Silicon.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Las mediciones del autor se realizaron en Apple M4.
- GPU CUDA: no aplica; el formato MLX está diseñado para Apple Silicon. Para GPUs NVIDIA sería necesario usar el modelo base de IBM en otro formato.
- Cabe en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada.
- Despliegue: librería `mlx-vlm` (Python) y servidor `mlx_vlm.server` con endpoint `/v1/embeddings` compatible con OpenAI.
- Latencia y throughput: no disponibles de forma explícita; el autor solo indica que las mediciones se hicieron en Apple M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit | 748M | no disponible | Texto + imagen | Apache 2.0 | Hugging Face (MLX) |
| ibm-granite/granite-embedding-748m-vision-r2 | 748M | no disponible | Texto + imagen | Apache 2.0 | Hugging Face (BF16) |
| Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit | 748M | no disponible | Texto + imagen | Apache 2.0 | Hugging Face (MLX, 1.022 GB) |
| Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit | 748M | no disponible | Texto + imagen | Apache 2.0 | Hugging Face (MLX, 1.104 GB) |

La comparativa principal es frente a la versión BF16 original de IBM: la variante 8-bit de Xylolabs reduce el tamaño a 1,187 GB con una pérdida de similitud coseno inferior a 0,0002 y sin degradación en top-1 en la evaluación del autor. Frente a las variantes 4-bit y 6-bit del mismo autor, la 8-bit ofrece el menor error MaxSim (MAE 0,0085 frente a 0,1061 en 4-bit) a cambio de un tamaño ligeramente mayor.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no responde preguntas ni genera texto; solo produce representaciones vectoriales.
- La evaluación de fidelidad del autor se limita a 18 consultas, 18 documentos y 12 páginas, una muestra pequeña que no garantiza el comportamiento en corpus reales de gran escala.
- El recuento de parámetros de 748M procede del nombre del modelo y está marcado como no verificado en Hugging Face.
- La cuantización introduce un error de MAE de 0,0085 en MaxSim; para aplicaciones sensibles a la precisión de reordenación puede ser preferible la versión BF16.
- El formato MLX solo es ejecutable en Apple Silicon; no hay soporte nativo para CUDA, ROCm ni CPU x86 sin conversión.
- La lista de idiomas soportados no está documentada; aunque la evaluación incluye consultas multilingües, no se especifica cobertura ni calidad por idioma.
- La longitud de contexto no está disponible; no se puede asumir una ventana concreta para documentos largos.
- Riesgo de sesgo y alucinación: no hay información sobre sesgos del modelo base en la documentación proporcionada; al ser un modelo de recuperación, los errores se manifiestan como falsos positivos o negativos en la búsqueda, no como texto inventado.
- Licencia Apache 2.0: permite uso comercial con atribución; deben conservarse los avisos de licencia y el archivo NOTICE de la conversión.
- La model card remite a la ficha del modelo original de IBM para datos de entrenamiento y evaluación ViDoRe, no incluidos aquí.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Variante 6-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit
- Variante 5-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/granite-embedding-748m-vision-r2-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de conversión Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Métricas completas: BENCHMARKS.md y accuracy-by-size.csv (referenciados en la model card del repositorio)
