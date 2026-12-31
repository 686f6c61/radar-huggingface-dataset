# Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit

## Resumen

Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit es una cuantización de 4 bits del modelo de embeddings multimodales ibm-granite/granite-embedding-748m-vision-r2 de IBM, preparada por Xylolabs para su uso con la librería mlx-vlm en hardware Apple Silicon. El modelo convierte texto, imágenes y páginas de documento a vectores de 768 dimensiones (single-vector CLS) y a representaciones multi-vector de 128 dimensiones compatibles con ColBERT MaxSim, lo que lo hace apto para recuperación de documentos (RAG) y búsqueda visual-textual.

La cuantización aplica formato affine de 4 bits con grupo de 64 a los pesos del codificador de texto, el conector Q-Former y las matrices de proyección, mientras que el codificador visual SigLIP2, los embeddings posicionales y las normalizaciones se mantienen en BF16. El resultado ocupa 1,022 GB en disco y reduce el coste de memoria e inferencia en equipos con memoria unificada (medido en un Apple M4), manteniendo una similitud coseno de 0,989 en texto y 0,983 en imagen frente a la versión BF16, con un 100 % de acierto top-1 en recuperación.

Es relevante porque permite ejecutar un modelo de embeddings multimodal de tamaño medio (etiqueta de 748M) en portátiles y equipos de sobremesa Apple sin GPU dedicada, algo útil para pipelines locales de RAG sobre documentos escaneados que combinan texto e imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernvbertr2_granite_naflex_qformer (codificador de texto transformer + SigLIP2 vision encoder + conector Q-Former) |
| Parametros totales | etiqueta 748M en el identificador del modelo base; recuento no verificado por Hugging Face |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits affine, grupo 64 (codificador de texto, Q-Former y proyecciones); BF16 para SigLIP2, embeddings posicionales y normalizaciones |
| Idiomas soportados | no disponible (la evaluación menciona 18 consultas multilingües) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx-vlm |
| Tamano del repo | 1,1 GB (archivo de pesos de 1,022 GB) |
| Pipeline | feature-extraction |
| Modelo base | ibm-granite/granite-embedding-748m-vision-r2 (commit 7998c8b63ecc) |
| Dimensionalidad de embeddings | 768 (single-vector CLS) y 128 (multi-vector ColBERT MaxSim) |

## Arquitectura y entrenamiento

El modelo base es ibm-granite/granite-embedding-748m-vision-r2, con arquitectura identificada en los tags como modernvbertr2_granite_naflex_qformer. Combina un codificador de texto de la familia ModernBERT con un codificador visual SigLIP2 y un conector Q-Former que proyecta las representaciones visuales y textuales a un espacio compartido, lo que permite comparar directamente embeddings de texto y de imagen. Produce dos tipos de representación: un vector único de 768 dimensiones (CLS) para recuperación rápida y una representación multi-vector de 128 dimensiones compatible con MaxSim estilo ColBERT para recuperación de mayor precisión.

Esta versión es una conversión cuantizada de Xylolabs: no se entrenó de nuevo, sino que se aplicó cuantización affine de 4 bits (grupo de 64) a la porción textual y al conector, manteniendo el codificador visual SigLIP2, los embeddings posicionales y las normalizaciones en BF16 para preservar la calidad visual. Los detalles de datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) y de evaluación ViDoRe se remiten a la model card del modelo base de IBM y no se proporcionan en la información disponible.

## Capacidades

- Generación de embeddings de texto, imagen y pares texto-imagen en un espacio compartido (pipeline feature-extraction).
- Recuperación de documentos (document-retrieval), con especial aptitud para páginas de documento renderizadas como imagen.
- Producción de embeddings single-vector (768 dimensiones, CLS) y multi-vector (128 dimensiones) para puntuación MaxSim tipo ColBERT.
- Búsqueda multimodal texto-a-imagen y pregunta-sobre-página visual (query sobre imagen de página).
- Soporte multilingüe parcial: la evaluación de precisión reportada emplea 18 consultas multilingües, aunque la lista oficial de idiomas no está disponible.
- Integración con agentes mediante mlx-vlm y servidor local compatible con OpenAI `/v1/embeddings`.
- No dispone de capacidad de generación de texto libre, tool calling ni razonamiento multi-paso: es un modelo de embeddings, no un modelo conversacional.

## Casos de uso

- RAG sobre documentos escaneados: el modelo convierte páginas completas (PDF renderizado a imagen) en embeddings y permite recuperar las páginas relevantes para una pregunta textual sin depender de OCR, gracias a que el codificador visual SigLIP2 está preservado en BF16.
- Búsqueda semántica de texto en corpus empresarial: con la emisión de embeddings single-vector de 768 dimensiones se indexan miles de fragmentos textuales y se recuperan los más similares coseno.
- Búsqueda visual de fotos de producto: las imágenes se embeben con SigLIP2 y se puntúan contra consultas textuales, útil en catálogos de comercio electrónico ejecutados en portátil Apple Silicon.
- Aplicación local de atención al cliente sobre manuales: el operador puede consultar tablas y figuras de un manual de producto desde un Mac con M4, sin GPU dedicada, gracias a que el peso total cuantizado es de 1,022 GB.
- Servidor de embeddings interno: el endpoint `python -m mlx_vlm.server --embedding-model ...` expone `/v1/embeddings` compatible con OpenAI, de modo que la propia aplicación puede delegar las llamadas de vectorización sin adaptar el cliente.
- Evaluación rápida comparada de cuantizaciones: las variantes 4/5/6/8 bits de Xylolabs permiten elegir el equilibrio entre precisión (coseno 0,989 con 4 bits frente a 0,9998 con 8 bits) y uso de memoria, con un pipeline de test reproducible en M4.
- Filtrado multimodal de formularios administrativos: se indexan formularios escaneados y se recuperan los más similares a una descripción textual para priorizar revisiones humanas.

## Benchmarks y rendimiento

Los datos de precisión publicados por el autor corresponden a una comparación frente a BF16 medida en Apple M4 con mlx-vlm 0.8.5 sobre 18 consultas multilingües, 18 documentos de texto y 12 páginas renderizadas:

| Cuantizacion | Tamano | Text cos | Image cos | Text top-1 | MaxSim top-1 | MaxSim MAE |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,187 GB | 0,999876 | 0,999849 | 100,0 % | 100,0 % | 0,0085 |
| Xylolabs MLX 6-bit | 1,104 GB | 0,999223 | 0,998960 | 100,0 % | 100,0 % | 0,0271 |
| Xylolabs MLX 5-bit | 1,063 GB | 0,997098 | 0,996270 | 100,0 % | 100,0 % | 0,0504 |
| Xylolabs MLX 4-bit | 1,022 GB | 0,989382 | 0,982670 | 100,0 % | 100,0 % | 0,1061 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K o ViDoRe) en la información proporcionada; la model card remite a la del modelo base para los detalles de ViDoRe.

## Requisitos de hardware

- Inferencia nativa MLX: requiere Apple Silicon (medido en M4). Todo el peso cuantizado ocupa 1,022 GB, por lo que cabe con holgura en 8 GB de memoria unificada.
- VRAM/RAM estimada: al menos 2 GB de memoria unificada para los pesos más overhead de activaciones; sin datos específicos de activaciones para contextos largos.
- No es un modelo CUDA: no se puede ejecutar con vLLM, TGI ni llama.cpp estándar. La opción recomendada es mlx-vlm en macOS.
- Despliegue: `mlx-vlm` en Python local y `python -m mlx_vlm.server --embedding-model Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit` para exponer `/v1/embeddings` compatible con OpenAI.
- Latencia y throughput: no disponibles de forma explícita; la model card sólo reporta mediciones de precisión, no tiempos.

## Comparativa con modelos similares

| Modelo | Parametros (etiqueta) | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit | 748M | no disponible | safetensors MLX 4-bit | Apache 2.0 | Hugging Face, 272 descargas |
| Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit | 748M | no disponible | safetensors MLX 8-bit | Apache 2.0 | Hugging Face (variante del mismo autor) |
| ibm-granite/granite-embedding-748m-vision-r2 | 748M | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face (modelo base de IBM) |

Los tres modelos comparten arquitectura y dimensión de embeddings; la diferencia es el formato de cuantización y la compatibilidad con Apple Silicon frente a la versión BF16 estándar. No se dispone de comparativas con otros modelos de embeddings multimodales en la información facilitada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no responde preguntas ni genera texto, sólo produce vectores. No admite tool calling ni razonamiento multi-paso.
- La cuantización de 4 bits introduce una degradación medible: la similitud coseno baja de 0,9998 (8 bits) a 0,989 en texto y de 0,9998 a 0,982 en imagen, y el MAE MaxSim asciende a 0,1061 frente a 0,0085 en 8 bits. Para escenarios con umbrales estrictos de recuperación puede ser mejor emplear 6 u 8 bits.
- Restringido en la práctica a Apple Silicon al estar empaquetado para mlx-vlm; en hardware NVIDIA o x86 sin Apple Silicon habrá que recurrir al modelo base BF16.
- La lista oficial de idiomas soportados no está disponible, aunque la evaluación menciona consultas multilingües; conviene validar en los idiomas objetivo antes de producción.
- El codificador visual y los embeddings posicionales se mantienen en BF16, por lo que la supuesta reducción a 4 bits no se aplica a toda la red; el ahorro total está acotado por esa parte.
- La licencia Apache 2.0 permite uso comercial, pero el NOTICE y la model card del modelo base de IBM deben conservarse y consultarse para atribución y detalles de datos de entrenamiento.
- La etiqueta de parámetros (748M) no está verificada por Hugging Face; no debe usarse para estimar memoria ni latencia.
- Riesgo de alucinación de similitud elevado en documentos con tablas escaneadas de baja resolución: el codificador SigLIP2 puede confundir cifras quirúrgicas, por lo que se recomienda validación humana en casos críticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Variante 8-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit
- Variante 5-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/granite-embedding-748m-vision-r2-mlx-4bit/
- Repositorio mlx-vlm (fork Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md y accuracy-by-size.csv en el repositorio del modelo
- Licencia y aviso: LICENSE y NOTICE en el repositorio del modelo
