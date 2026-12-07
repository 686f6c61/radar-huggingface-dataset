# Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit

## Resumen

Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal de embeddings ibm-granite/granite-embedding-748m-vision-r2, desarrollado originalmente por IBM. El modelo resuelve tareas de recuperacion de informacion sobre documentos, combinando texto e imagenes en un mismo espacio de embeddings: convierte consultas en lenguaje natural y paginas de documento renderizadas en vectores comparables mediante similitud coseno o MaxSim multi-vector.

La relevancia de esta version concreta es practica: reduce el checkpoint original de 1,497 GB en bfloat16 a 1,022 GB, manteniendo una similitud coseno de 0,990224 frente al modelo bf16 en texto y 0,988740 en imagen, con una coincidencia Top-1 del 100 % en recuperacion de texto e imagen sobre el conjunto de evaluacion del autor. Es, por tanto, una opcion viable para ejecutar recuperacion multimodal en hardware Apple Silicon con memoria unificada limitada.

El modelo base emplea la arquitectura modernvbertr2_granite_naflex_qformer con 748.282.224 parametros totales, orientada a feature-extraction y document-retrieval. La cuantizacion la firma Xylolabs mediante cuantizacion afin de grupo 64 (bits=4, group_size=64), conservando las normas de vision y embedding en bfloat16. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernvbertr2_granite_naflex_qformer (transformer + Q-Former multimodal) |
| Parametros totales | 748.282.224 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, cuantizacion afin de grupo 64 (bits=4, group_size=64); normas de vision y embedding en bfloat16 |
| Idiomas soportados | no disponible (la evaluacion del autor usa 12 consultas multilingues) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-vlm |

## Arquitectura y entrenamiento

El modelo base combina un encoder de texto tipo ModernBERT (variante modernvbertr2) con un modulo Q-Former que alinea representaciones visuales y textuales en un espacio comun. Genera dos tipos de embedding: un vector unico CLS de 768 dimensiones para recuperacion densa clasica y un conjunto de embeddings por token de 128 dimensiones para puntuacion MaxSim multi-vector, lo que permite un reranking mas fino sobre documentos.

Esta version es una conversion cuantizada, no un reentrenamiento: Xylolabs aplica cuantizacion afin de 4 bits con grupo de 64 sobre el checkpoint ibm-granite/granite-embedding-748m-vision-r2 (commit 7998c8b63ecc), manteniendo en bfloat16 las capas de normalizacion de vision y embedding para preservar estabilidad numerica. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO; la model card remite al modelo upstream de IBM para esos detalles.

## Capacidades

- Generacion de embeddings de texto para recuperacion densa (feature-extraction).
- Generacion de embeddings de imagen de documentos renderizados (paginas completas).
- Recuperacion multimodal texto-a-imagen y imagen-a-texto en un espacio vectorial compartido.
- Embeddings de vector unico CLS de 768 dimensiones para busqueda por similitud coseno.
- Embeddings multi-vector de 128 dimensiones por token para puntuacion MaxSim y reranking.
- Soporte multilingue en la evaluacion del autor (12 consultas multilingues), aunque la lista oficial de idiomas no esta publicada.
- Servidor compatible con la API OpenAI `/v1/embeddings` mediante `mlx_vlm.server`.
- No incluye tool calling, agentes ni modo thinking: es un modelo de embeddings, no generativo.

## Casos de uso

- Recuperacion de documentos escaneados: indexar paginas renderizadas como imagenes y recuperarlas mediante consultas de texto, usando los embeddings visuales del modelo para evitar pipelines OCR previos.
- Busqueda semantica en bases documentales corporativas: generar embeddings CLS de 768 dimensiones de cada fragmento y almacenarlos en un indice vectorial para busqueda por similitud coseno en produccion.
- Reranking de resultados de busqueda: emplear la puntuacion MaxSim multi-vector sobre los embeddings por token para reordenar los candidatos devueltos por un primer recuperador denso.
- Preguntas sobre informes financieros o tablas: la model card usa como ejemplo una consulta sobre crecimiento de ingresos en el tercer trimestre frente a paginas de documento, escenario tipico de extraccion de datos de PDFs.
- Sistemas RAG multimodales en local: desplegar el modelo cuantizado en un Mac con Apple Silicon para alimentar un pipeline de generacion aumentada sin depender de servicios en la nube.
- Clasificacion y deduplicacion de documentos: comparar embeddings de paginas para detectar duplicados o agrupar documentos similares por similitud vectorial.
- Prototipado rapido en entornos de investigacion: el checkpoint de 1,022 GB y la integracion con mlx-vlm permiten iterar sobre tecnicas de recuperacion multimodal con requisitos de memoria modestos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en mlx-vlm contra el checkpoint bf16 de Xylolabs sobre 12 consultas multilingues, 12 documentos de texto y 6 paginas renderizadas:

| Release | Tamano (GB) | Coseno texto vs BF16 | Coseno imagen vs BF16 | Top-1 texto | Top-1 imagen | Top-1 MaxSim |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs bf16 | 1,497 | 1,000000 | 1,000000 | 100,0 % | 100,0 % | 100,0 % |
| Xylolabs 8bit | 1,187 | 0,999888 | 0,999879 | 100,0 % | 91,7 % | 100,0 % |
| Xylolabs 4bit | 1,022 | 0,990224 | 0,988740 | 100,0 % | 100,0 % | 83,3 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings. Para metricas ViDoRe del modelo original, la model card remite al repositorio upstream de IBM.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,0-1,2 GB para los pesos cuantizados a 4 bits, mas overhead de activaciones y del procesador de imagenes.
- Hardware objetivo: Apple Silicon con MLX (M1, M2, M3, M4 y variantes Pro/Max/Ultra); la libreria mlx-vlm no soporta CUDA de forma nativa.
- Cabe en cualquier Mac con 8 GB de memoria unificada o superior; el modelo bf16 original requiere unos 1,5 GB solo en pesos.
- Despliegue: `mlx_vlm` en Python y servidor `mlx_vlm.server` con endpoint compatible con OpenAI `/v1/embeddings`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este checkpoint, al estar en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit | 748 M | no disponible | MLX safetensors 4 bits | Apache 2.0 | Cuantizado, 1,022 GB, solo Apple Silicon |
| ibm-granite/granite-embedding-748m-vision-r2 | 748 M | no disponible | safetensors bf16 | Apache 2.0 | Modelo original, 1,497 GB, multiplataforma |
| Xylolabs 8bit (misma familia) | 748 M | no disponible | MLX safetensors 8 bits | Apache 2.0 | 1,187 GB, mejor Top-1 MaxSim (100 %) que la version 4 bits |

No se dispone de datos de benchmarks comparativos frente a otros modelos de embeddings multimodales (por ejemplo, CLIP o ColPali) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la puntuacion MaxSim: el Top-1 cae al 83,3 % frente al 100 % del bf16 y del 8 bits, por lo que no es recomendable para reranking multi-vector de alta precision.
- La evaluacion del autor es reducida (12 consultas, 12 documentos, 6 paginas) y no constituye una validacion estadisticamente robusta.
- Solo funciona en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni compatibilidad con CUDA, vLLM o TGI.
- Al ser un modelo de embeddings, no genera texto: no admite tool calling, razonamiento multi-paso ni modo thinking.
- Riesgo de alucinacion no aplica directamente, pero la recuperacion puede devolver documentos irrelevantes si el dominio difiere del entrenamiento original.
- La lista oficial de idiomas soportados no esta publicada; el soporte multilingue solo esta sugerido por el conjunto de evaluacion.
- La longitud de contexto no esta documentada, lo que dificulta planificar el troceado de documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo upstream de IBM y citar adecuadamente la autoria.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Modelo base de IBM: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas completas del autor: BENCHMARKS.md y accuracy-by-size.csv en el repositorio del modelo
- Libreria mlx-vlm: no disponible en la informacion proporcionada
