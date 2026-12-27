# WeiChow/CORAL

## Resumen

CORAL-v2 es un modelo de recuperación multimodal (multimodal retrieval) desarrollado por WeiChow dentro del proyecto MERIT (NeurIPS 2025). Se construye sobre el backbone Qwen2.5-VL-3B-Instruct (3.754 millones de parámetros) y convierte el modelo generativo original en un codificador de embeddings para consultas intercaladas de múltiples imágenes con condiciones textuales.

El problema que resuelve es el de la búsqueda semántica con consultas que combinan varias imágenes y texto (por ejemplo, "un sofá como este, pero en azul"), una tarea donde los modelos CLIP clásicos fallan al no poder procesar consultas intercaladas ni atributos condicionales finos. CORAL combina aprendizaje contrastivo global con reconstrucción enmascarada de embeddings en las dos modalidades (visión y lenguaje), preservando los atributos condicionales finos.

Su relevancia actual radica en que mejora de forma sustancial la versión original Bia/CORAL (R@1 en el pool objetivo pasa de 68,85 a 84,64), se libera bajo licencia Apache 2.0 y ofrece un checkpoint listo para producción ("main", etapa 2) con una interfaz de inferencia directa usando `transformers`. La arquitectura es la de Qwen2.5-VL: transformer multimodal con codificador visual ViT, proyector y modelo de lenguaje Qwen2.5 de 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2.5-VL (ViT + proyector + LLM Qwen2.5) |
| Parametros totales | 3.754.622.976 (~3,75B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del backbone Qwen2.5-VL-3B) |
| Tipos de cuantizacion | No disponible (se publican pesos BF16; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (el paper se titula "Multilingual Semantic Retrieval", pero no se desglosa la lista) |
| Licencia | Apache 2.0 (sujeta también a la licencia del backbone Qwen2.5-VL-3B-Instruct) |
| Formato de pesos | safetensors (libraría transformers) |

## Arquitectura y entrenamiento

CORAL reutiliza íntegramente el backbone `Qwen/Qwen2.5-VL-3B-Instruct`: un transformer multimodal con codificador visual ViT, proyector y un LLM de 3B de la familia Qwen2.5. En lugar de usar el modelo para generar texto, CORAL lo adapta como retriever: la consulta (imágenes intercaladas + texto) se codifica con un pooler de "last token" (`last`-token pooling) y la representación resultante se normaliza L2 para obtener un embedding de dimensión 2048 (indicado en el ejemplo de inferencia). La embedding de consulta se compara contra el catálogo de productos por similitud coseno.

El entrenamiento se realiza en dos etapas sobre el split de entrenamiento de MERIT:

- **Etapa 1 (`revision="stage1"`):** fine-tuning de un epoch a parámetros completos con el proyector visual descongelado y negativos duros explícitos.
- **Etapa 2 (`main`, recomendada):** fine-tuning con minería de negativos duros sobre el catálogo de entrenamiento, adaptación parcial de la torre de visión ("partial vision-tower adaptation") y promediado de checkpoints ("tail checkpoint averaging").

La innovación técnica es la combinación de aprendizaje contrastivo global con reconstrucción enmascarada de embeddings en dos modalidades (visión + lenguaje), lo que permite retener atributos condicionales finos en consultas con varias imágenes. La evaluación usa `max_image_token=576`, BF16, `add_generation_prompt=True` y `last`-token pooling.

## Capacidades

- Recuperación semántica multimodal: genera embeddings de consultas que combinan texto e imágenes intercaladas.
- Procesamiento de consultas multi-imagen con condiciones textuales (p. ej. varias imágenes de referencia y texto restrictivo).
- Recuperación multilingüe: el nombre del paper indica "Multilingual Semantic Retrieval", aunque la lista concreta de idiomas no está documentada en la model card.
- Búsqueda por similitud vectorial en catálogos de productos (feature-extraction para sistemas de recomendación y búsqueda visual).
- Interfaz compatible con `transformers` (clase `Qwen2_5_VLForConditionalGeneration`) y `flash_attention_2`.
- Inferencia en BF16 con `torch_dtype=torch.bfloat16`.
- No se documentan capacidades de generación de texto, tool calling ni modo de razonamiento; el pipeline es `feature-extraction`.

## Casos de uso

- **Búsqueda visual en e-commerce:** el modelo codifica una consulta que incluye una foto del producto deseado y texto con restricciones (color, marca, rango de precio) y devuelve los productos más similares del catálogo por similitud coseno. Su R@1 de 84,64 sobre un pool de 12.533 productos lo hace directamente utilizable como motor de búsqueda.
- **Recomendación basada en galería de imágenes intercaladas:** permite que el usuario componga una consulta con varias imágenes de referencia (por ejemplo, un sofá y una estantería) y texto para recuperar combinaciones coherentes.
- **Búsqueda y recuperación en catálogos multimodales de gran tamaño:** el modelo está evaluado en un pool de 51.177 entradas con R@10 de 93,36, por lo que es adecuado para galerías grandes tipo marketplace.
- **Asistentes de compra conversacionales:** integrado como etapa de retrieval dentro de un pipeline de agente, donde el LLM del agente formula la consulta y CORAL se encarga de la recuperación semántica; la salida es un embedding, no texto, lo que lo hace barato en tokens de salida.
- **Deduplicación y agrupación de productos:** los embeddings permiten clusterizar entradas de catálogo con atributos visuales y textuales, útil para detectar duplicados o variantes del mismo producto.
- **Recuperación en sistemas de consulta multilingüe:** el modelo está entrenado en el dataset MERIT con consultas multilingües, lo que permite usar consultas en distintos idiomas contra un catálogo con textos de otro idioma.
- **Feature extraction para búsqueda por similitud en bases vectoriales:** el formato de salida (embedding normalizado de 2048 dimensiones) es directamente compatible con bases de datos vectoriales (FAISS, Milvus, Qdrant) para búsqueda por ANN.

## Benchmarks y rendimiento

Evaluación sobre 10.000 consultas de test de MERIT (`max_image_token=576`, `last`-token pooling, `add_generation_prompt=True`, BF16):

| Modelo | Revision | Target Pool (12.533): R@1 / R@5 / R@10 / MRR@10 | Full Test Pool (51.177): R@1 / R@5 / R@10 / MRR@10 |
|---|---|---|---|
| CORAL Full FT (paper Table 3) | — | 69,68 / 89,26 / 93,08 / 78,33 | — |
| Bia/CORAL (v1) | `main` | 68,85 / 88,93 / 93,10 / 77,48 | 49,69 / 78,52 / 85,09 / 62,31 |
| CORAL-v2 (Stage 1) | `stage1` | 75,96 / 91,37 / 94,47 / 82,69 | 61,00 / 83,93 / 89,00 / 70,92 |
| CORAL-v2 (Stage 2) | `main` | 84,64 / 94,83 / 96,81 / 88,99 | 74,98 / 90,63 / 93,36 / 81,74 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es un retriever multimodal, no un modelo generativo generalista.

## Requisitos de hardware

- **VRAM estimada (inferencia):** con 3,75B parámetros en BF16 se requiere aproximadamente 7,5 GB solo para pesos; añadiendo overhead de activaciones con imágenes de `max_image_token=576`, se recomienda al menos 12-16 GB de VRAM en BF16. En FP16 equivalente, similar.
- **GPU recomendadas:** H100, A100 40/80 GB, L40S, RTX 6000 Ada, y en gama consumer RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen adecuado.
- **¿Cabe en consumer GPU?** Sí, en GPUs con 16 GB o más en BF16; con 12 GB podría requerir cuantización (no documentada por el autor).
- **Opciones de despliegue:** `transformers` (con `flash_attention_2`), descarga vía `huggingface_hub` (`hf download WeiChow/CORAL`). No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI; al ser un encoder con pooling custom, requiere pipeline propio (ver `coral_v2/scripts/eval_merit.py`).
- **Latencia y throughput:** no disponibles en la información proporcionada. La evaluación usa BF16 y `flash_attention_2`; el tamaño de imagen se fija a `max_image_token=576`, lo que determina el coste dominante.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Tipo | R@1 Target Pool | R@1 Full Test Pool | Licencia |
|---|---|---|---|---|---|---|
| WeiChow/CORAL (v2, Stage 2) | Qwen2.5-VL-3B | 3,75B | Multimodal retriever | 84,64 | 74,98 | Apache 2.0 |
| Bia/CORAL (v1) | Qwen2.5-VL-3B | 3,75B | Multimodal retriever | 68,85 | 49,69 | Apache 2.0 |
| CORAL Full FT (paper) | Qwen2.5-VL-3B | 3,75B | Multimodal retriever | 69,68 | — | — |
| Qwen2.5-VL-3B-Instruct (base) | — | 3,75B | VLM generativo | — | — | Apache 2.0 |

No se dispone de datos de comparación frente a otros retrievers multimodales (CLIP, SigLIP, etc.) en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos:** no se documentan sesgos específicos en la model card; al derivar de Qwen2.5-VL-3B-Instruct, heredará los sesgos del backbone y del dataset MERIT (catálogo de productos).
- **Riesgo de alucinación:** el modelo no genera texto, por lo que el riesgo de alucinación es bajo; el riesgo se traslada a la calidad de los embeddings (falsos positivos en recuperación cuando los productos son visualmente similares).
- **Idiomas:** aunque el dataset se denomina multilingüe, la model card no enumera los idiomas soportados; conviene validar el rendimiento en el idioma objetivo antes de desplegar.
- **Formato de consulta:** la inferencia requiere usar `last`-token pooling y `add_generation_prompt=True` con `max_image_token=576` para reproducir los resultados reportados; desviarse de esta configuración degrada el rendimiento.
- **Restricciones de licencia:** Apache 2.0 permite uso comercial, pero el usuario debe cumplir también la licencia del backbone (`Qwen/Qwen2.5-VL-3B-Instruct`).
- **No cuantización documentada:** el autor no publica pesos cuantizados (GGUF/INT8); para despliegue en GPUs de menor VRAM habría que cuantizar por cuenta propia con verificación de degradación.
- **Compatibilidad de librerías:** la model card indica compatibilidad con `transformers==4.52.4`; versiones más recientes pueden requerir ajustes.
- **Ratio de evaluación:** el checkpoint `main` mejora sustancialmente la v1, pero la diferencia se mide solo en MERIT; no hay garantías de generalización a otros catálogos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/WeiChow/CORAL
- Checkpoint v1 (Bia/CORAL): https://huggingface.co/Bia/CORAL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Dataset MERIT: https://huggingface.co/datasets/WeiChow/merit
- Paper (arXiv:2506.03144): https://arxiv.org/abs/2506.03144
- Código (GitHub): https://github.com/weichow23/merit
- Página del proyecto: https://merit-2025.github.io/
- Script de evaluación: https://github.com/weichow23/merit/blob/main/coral_v2/scripts/eval_merit.py
