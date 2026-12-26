# Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit

## Resumen

`granite-embedding-748m-vision-r2-MLX-6bit` es una cuantización en 6 bits del modelo multimodal de recuperación de IBM `ibm-granite/granite-embedding-748m-vision-r2`, publicada por Xylolabs para su uso en Apple Silicon con la librería `mlx-vlm`. El modelo original está orientado a generación de embeddings multimodales para recuperación de documentos: convierte consultas de texto y páginas de documento en vectores comparables dentro de un mismo espacio semántico, facilitando búsqueda y ranking de documentos con contenido visual y textual. La versión MLX-6bit cuantifica el codificador de texto, el conector Q-Former y las matrices de proyección a 6 bits afines (grupo 64), manteniendo el codificador visual SigLIP2, embeddings adicionales y normas en BF16.

El checkpoint está diseñado para flujos de extracción de características y recuperación documental en dispositivos Apple, con un tamaño de repositorio de 1,1 GB. Incluye soporte para embeddings CLS de 768 dimensiones y representaciones multivecoriales ColBERT de 128 dimensiones, además de un servidor compatible con el endpoint OpenAI `/v1/embeddings`. Su interés actual radica en que permite ejecutar localmente un modelo de embedding multimodal de 748 millones de parámetros con una pérdida mínima de calidad frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `modernvbertr2_granite_naflex_qformer` con codificador visual SigLIP2, conector Q-Former y proyecciones cuantizadas |
| Parametros totales | no disponible (nombre del modelo indica 748m, dato no verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine, grupo 64; codificador visual, posiciones, embeddings adicionales y normas en BF16 |
| Idiomas soportados | no disponible (la model card menciona 18 consultas multilingües en la evaluación, pero no especifica la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo base combina un codificador de texto basado en ModernVBERT con un codificador visual SigLIP2, ambos unidos mediante un conector Q-Former y matrices de proyección que alinean texto e imagen en un espacio compartido de embeddings. La arquitectura está etiquetada como `modernvbertr2_granite_naflex_qformer` y admite dos tipos de representación: embeddings CLS de un solo vector (768 dimensiones) y embeddings por token para similitud multivecorial tipo ColBERT (128 dimensiones, puntuación MaxSim). En esta conversión, solo el codificador de texto, el conector Q-Former y las proyecciones están cuantizados a 6 bits; el codificador visual SigLIP2 se conserva en BF16 para reducir la degradación en imágenes.

La model card de esta conversión no documenta datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron RLHF o DPO. Esos detalles corresponden al modelo base upstream (`ibm-granite/granite-embedding-748m-vision-r2`) y no están disponibles en la información proporcionada. La conversión se realizó desde el commit `7998c8b63ecc` del modelo original.

## Capacidades

- Generación de embeddings de texto para consultas y documentos.
- Generación de embeddings de imagen y de páginas de documento renderizadas.
- Recuperación multimodal de documentos mediante comparación de embeddings de texto e imagen en un espacio común.
- Representación multivecorial (ColBERT-like) con puntuación MaxSim para ranking más fino.
- Extracción de características en pipelines de `feature-extraction`.
- Compatibilidad con `mlx-vlm` y servidor local con endpoint OpenAI `/v1/embeddings`.
- Ejecución local en Apple Silicon (evaluado en Apple M4 con `mlx-vlm` 0.8.5).

## Casos de uso

- Recuperación documental multimodal en local: indexar páginas de PDF renderizadas y consultar con lenguaje natural; el modelo produce embeddings de imagen y texto comparables para búsqueda semántica en Apple Silicon.
- Búsqueda semántica en corpus mixtos: combinar documentos de texto y páginas escaneadas en un único índice vectorial, con embeddings CLS de 768 dimensiones para aproximación rápida y ColBERT MaxSim para reordenación.
- Asistentes de consulta sobre documentación financiera: el ejemplo de la model card muestra consultas como 「How much did revenue grow in Q3?」, lo que lo hace adecuado para búsqueda sobre informes trimestrales.
- Sistemas RAG privados en macOS: servir `/v1/embeddings` mediante `mlx-vlm.server` y conectarlo a frameworks de recuperación compatibles con OpenAI sin salir del dispositivo.
- Clasificación y agrupamiento de documentos: usar los embeddings CLS para clustering y detección de duplicados en archivos escaneados y páginas renderizadas.
- Filtrado previo en pipelines de QA multimodal: reducir candidatos antes de pasar páginas relevantes a un VLM de mayor tamaño.
- Evaluación comparativa de cuantizaciones: los gráficos de precisión por tamaño permiten seleccionar 4, 5, 6 u 8 bits según presupuesto de memoria y tolerancia a degradación.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a BF16 medidas en Apple M4 con `mlx-vlm` 0.8.5 sobre 18 consultas multilingües, 18 documentos de texto y 12 páginas de documento renderizadas. No se incluyen resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparativas con modelos externos.

| Cuantización | Tamaño | Cos texto | Cos imagen | Top-1 texto | Top-1 MaxSim | MAE MaxSim |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,187 GB | 0,999876 | 0,999849 | 100,0 % | 100,0 % | 0,0085 |
| MLX 6-bit | 1,104 GB | 0,999223 | 0,998960 | 100,0 % | 100,0 % | 0,0271 |
| MLX 5-bit | 1,063 GB | 0,997098 | 0,996270 | 100,0 % | 100,0 % | 0,0504 |
| MLX 4-bit | 1,022 GB | 0,989382 | 0,982670 | 100,0 % | 100,0 % | 0,1061 |

## Requisitos de hardware

- Tamaño del repositorio: 1,1 GB; el checkpoint MLX-6bit ocupa 1,104 GB según la tabla de la model card.
- Diseñado para Apple Silicon; la evaluación se realizó en Apple M4.
- No se especifican requisitos de VRAM ni de memoria unificada; el dato no está disponible.
- Las métricas de latencia y throughput no están disponibles.
- Opciones de despliegue documentadas: librería `mlx-vlm` y servidor `python -m mlx_vlm.server --embedding-model` con endpoint `/v1/embeddings`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- El formato MLX limita el despliegue fuera de Apple Silicon; el dato de compatibilidad con GPUs CUDA no se indica.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | Cos texto | Cos imagen | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Xylolabs MLX 8-bit | 8-bit | 1,187 GB | 0,999876 | 0,999849 | Apache 2.0 | Hugging Face |
| **Xylolabs MLX 6-bit** | 6-bit | 1,104 GB | 0,999223 | 0,998960 | Apache 2.0 | Hugging Face |
| Xylolabs MLX 5-bit | 5-bit | 1,063 GB | 0,997098 | 0,996270 | Apache 2.0 | Hugging Face |
| Xylolabs MLX 4-bit | 4-bit | 1,022 GB | 0,989382 | 0,982670 | Apache 2.0 | Hugging Face |
| `ibm-granite/granite-embedding-748m-vision-r2` | BF16 | no disponible | referencia | referencia | Apache 2.0 | Hugging Face |

No se proporcionan comparativas con modelos de embeddings de otras familias (por ejemplo, CLIP, SigLIP o E5) en la información disponible.

## Limitaciones y advertencias

- La evaluación de precisión se limita a 18 consultas multilingües, 18 documentos de texto y 12 páginas renderizadas; es una muestra pequeña y no cubre dominios amplios.
- Los idiomas soportados no están documentados explícitamente; la model card solo menciona consultas multilingües sin listar idiomas.
- La cuantización introduce un MAE MaxSim de 0,0271 frente a BF16; la representación multivecorial pierde más precisión que la CLS.
- El checkpoint está empaquetado para `mlx-vlm` y Apple Silicon; no se garantiza su uso en otros runtimes sin reconversión.
- El recuento de parámetros del modelo no está verificado; el tamaño del repo (1,1 GB) no debe interpretarse como indicador del peso en memoria.
- El modelo es un extractor de embeddings, no un generador de texto; no debe usarse para tareas de generación o razonamiento conversacional.
- No hay datos sobre sesgos, alucinación o comportamiento fuera del dominio de recuperación documental.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo NOTICE de atribución de la conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/granite-embedding-748m-vision-r2-mlx-6bit/
- Repositorio `mlx-vlm` de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Cuantización MLX 8-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Cuantización MLX 5-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
