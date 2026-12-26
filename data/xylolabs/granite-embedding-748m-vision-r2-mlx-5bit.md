# Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit

## Resumen

`Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit` es una conversión cuantizada a 5 bits (afín, grupo 64) del modelo multimodal de embeddings `ibm-granite/granite-embedding-748m-vision-r2` de IBM, publicada por Xylolabs para su uso con la librería `mlx-vlm` en hardware Apple Silicon. El modelo original combina un codificador de texto con un codificador visual SigLIP2 y un conector Q-Former, y está orientado a tareas de recuperación de documentos multimodales (texto y páginas renderizadas) mediante embeddings de tipo CLS y representaciones multi-vector tipo ColBERT.

La conversión mantiene en BF16 el codificador visual SigLIP2, los embeddings posicionales y adicionales y las capas de normalización, mientras que cuantiza a 5 bits el codificador de texto, el conector Q-Former y las matrices de proyección. El resultado ocupa aproximadamente 1,063 GB en disco, frente a 1,187 GB en la versión de 8 bits y 1,022 GB en la de 4 bits, con una pérdida de fidelidad mínima respecto al modelo en BF16 según las mediciones publicadas por el autor.

Es relevante porque permite ejecutar un modelo de embeddings multimodales de 748 millones de parámetros en portátiles y equipos Mac con memoria unificada, habilitando búsqueda semántica sobre documentos escaneados y páginas renderizadas sin necesidad de GPU dedicada, y exponiéndolo mediante un servidor compatible con `/v1/embeddings` de OpenAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `modernvbertr2_granite_naflex_qformer` (codificador de texto ModernBERT + codificador visual SigLIP2 + conector Q-Former) |
| Parámetros totales | 748M (según el nombre del modelo base; no verificado por el repositorio) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 5 bits afín con grupo de 64; codificador visual, embeddings y normas en BF16 |
| Idiomas soportados | No disponibles (el autor menciona 18 consultas multilingües en su evaluación) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, librería `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de tres componentes: un codificador de texto `modernvbertr2_granite_naflex`, un codificador visual SigLIP2 y un conector Q-Former que alinea ambos espacios. Produce dos tipos de representación: embeddings de vector único de 768 dimensiones (CLS) y embeddings multi-vector de 128 dimensiones evaluables mediante ColBERT MaxSim. La cuantización de Xylolabs aplica 5 bits afín con grupo de 64 al codificador de texto, al Q-Former y a las matrices de proyección, dejando el codificador de visión SigLIP2, los embeddings posicionales y adicionales y las normas en BF16 para preservar la fidelidad visual.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO, evaluación ViDoRe) no se detallan en la model card de esta conversión; el autor remite a la model card original de `ibm-granite/granite-embedding-748m-vision-r2` para esa información.

## Capacidades

- Generación de embeddings multimodales para texto y páginas de documento renderizadas como imagen.
- Embeddings de vector único de 768 dimensiones (CLS) para recuperación densa estándar.
- Embeddings multi-vector de 128 dimensiones evaluables con ColBERT MaxSim para recuperación de mayor granularidad.
- Recuperación de documentos (document retrieval) con consultas en lenguaje natural.
- Evaluación en consultas multilingües según la medición descrita por el autor (18 consultas multilingües).
- Servidor compatible con la ruta `/v1/embeddings` de OpenAI mediante `python -m mlx_vlm.server`.
- Uso desde Python con `mlx_vlm` en Apple Silicon.

## Casos de uso

- Búsqueda semántica sobre PDFs escaneados: el modelo genera embeddings tanto de las páginas renderizadas como de las consultas textuales, permitiendo localizar información en documentos sin extracción previa de texto (OCR aparte) mediante similitud coseno entre embeddings CLS.
- Recuperación híbrida texto-imagen en archivos corporativos: usando las representaciones multi-vector con ColBERT MaxSim se obtiene una granularidad por token que mejora la precisión en páginas densas con tablas y figuras.
- Asistentes de consulta sobre contratos o facturas: las consultas natural-language ("How much did revenue grow in Q3?") se comparan contra páginas renderizadas de informes financieros, adecuado para prototipos de razonamiento documental local.
- Ejecución local en Mac para protección de datos: al correr en Apple Silicon con `mlx-vlm` y cuantización de 5 bits (1,063 GB en disco), se puede desplegar recuperación semántica en portátiles sin enviar documentos a la nube.
- Servicio de embeddings compatible con OpenAI para pipelines existentes: el endpoint `/v1/embeddings` de `mlx_vlm.server` permite sustituir proveedores externos en aplicaciones que ya usan el formato OpenAI.
- Prototipado de RAG multimodal con bajo presupuesto de memoria: la versión de 5 bits sacrifica apenas 0,3% de similitud coseno frente a BF16 (0,997098 en texto y 0,996270 en imagen) manteniendo 100% de top-1 en las pruebas publicadas.
- Evaluación y benchmarking comparativo de cuantizaciones: el repositorio ofrece métricas detalladas frente a 8, 6 y 4 bits, útil para seleccionar el nivel de compresión en función de requisitos de memoria y precisión.

## Benchmarks y rendimiento

El autor publica comparaciones de cuantización frente al modelo base en BF16 sobre Apple M4 con `mlx-vlm` 0.8.5, utilizando 18 consultas multilingües, 18 documentos de texto y 12 páginas renderizadas. Los resultados son de fidelidad frente a BF16, no de comparación absoluta con otros modelos.

| Cuantización | Tamaño | Texto cos | Imagen cos | Texto top-1 | MaxSim top-1 | MaxSim MAE |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1.187 GB | 0.999876 | 0.999849 | 100.0% | 100.0% | 0.0085 |
| MLX 6-bit | 1.104 GB | 0.999223 | 0.998960 | 100.0% | 100.0% | 0.0271 |
| **MLX 5-bit** | 1.063 GB | 0.997098 | 0.996270 | 100.0% | 100.0% | 0.0504 |
| MLX 4-bit | 1.022 GB | 0.989382 | 0.982670 | 100.0% | 100.0% | 0.1061 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 1,063 GB (repo 1.1 GB), apto para Mac con memoria unificada de 16 GB o superior.
- Hardware de referencia: Apple M4 (mediciones de precisión realizadas por el autor en ese chip).
- VRAM estimada: no disponible explícitamente; al ser un modelo MLX, se ejecuta sobre memoria unificada de Apple Silicon y no sobre GPU dedicada.
- GPUs CUDA: no aplica en este formato; este checkpoint solo es utilizable con `mlx-vlm` en macOS con chip Apple Silicon.
- Despliegue: `mlx-vlm` (librería Python y servidor integrado con `/v1/embeddings`). No se menciona soporte para vLLM, llama.cpp ni TGI en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs MLX 5-bit (este) | 748M (base) | No disponible | 5 bits | Apache 2.0 | MLX safetensors |
| Xylolabs MLX 8-bit | 748M (base) | No disponible | 8 bits | Apache 2.0 | MLX safetensors |
| Xylolabs MLX 4-bit | 748M (base) | No disponible | 4 bits | Apache 2.0 | MLX safetensors |
| ibm-granite/granite-embedding-748m-vision-r2 | 748M | No disponible | BF16 | Apache 2.0 | Safetensors (original) |

## Limitaciones y advertencias

- Este checkpoint está específicamente formateado para `mlx-vlm` y requiere hardware Apple Silicon; no está pensado para GPUs NVIDIA ni CUDA.
- La cuantización a 5 bits introduce pequeñas desviaciones frente a BF16 (similitud coseno de 0,997 en texto y 0,996 en imagen); en casos extremos de recuperación fina podría cambiar un ranking aunque en la evaluación publicada el top-1 se mantiene en 100%.
- El `recuento de parámetros no está verificado` en el repositorio; el tamaño de 748M proviene del nombre del modelo base.
- No se detalla la lista de idiomas soportados oficialmente, aunque las pruebas mencionan consultas multilingües; para producción multilingüe conviene validar caso a caso.
- No disponible la longitud de contexto máxima del codificador de texto; documentos muy largos podrían requerir fragmentación.
- Como modelo de embeddings, no genera texto ni respuestas: solo produce representaciones para recuperación; el riesgo de alucinación aplica al sistema RAG que lo utilice, no al modelo en sí.
- Licencia Apache 2.0 permite uso comercial con las obligaciones habituales (incluida la atribución); se recomienda revisar también `NOTICE` para la atribución de la conversión.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit)
- [Modelo base ibm-granite/granite-embedding-748m-vision-r2](https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2)
- [Guía de ejecución en Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/granite-embedding-748m-vision-r2-mlx-5bit/)
- [Neywa-Labs/mlx-vlm (repositorio de la librería)](https://github.com/Neywa-Labs/mlx-vlm)
- [Xylolabs MLX 8-bit](https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit)
- [Xylolabs MLX 6-bit](https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit)
- [Xylolabs MLX 4-bit](https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit)
