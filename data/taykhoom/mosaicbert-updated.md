# Taykhoom/MosaicBERT-updated

## Resumen

MosaicBERT-updated es una reimplementación en Hugging Face Transformers del modelo MosaicBERT-Base original (Portes et al., NeurIPS 2023), publicada por el usuario Taykhoom. No contiene pesos: es exclusivamente código que corrige cuatro errores de la implementación de referencia de `mosaicml/mosaic-bert-base` y añade soporte completo para el despacho de `attn_implementation` (eager, SDPA y Flash Attention 2). El problema que resuelve es la incompatibilidad del kernel Triton original con versiones recientes de PyTorch y CUDA, que hacía fallar o degradar el rendimiento del modelo en entornos modernos.

Arquitectónicamente mantiene el macro-diseño de BERT-base (12 capas, 12 cabezas, dimensión 768) con cuatro modificaciones clave: atención Flash empaquetada, codificación posicional ALiBi en lugar de embeddings de posición, FFN con Gated Linear Units (GeGLU) y entrenamiento sin padding (unpadding). El resultado son 137,4 millones de parámetros, algo más que BERT-base por la matriz de compuerta del GLU.

Su relevancia actual reside en que permite seguir utilizando checkpoints MosaicBERT en pipelines de producción con PyTorch 2.7 y CUDA 12.9 sin recurrir a parches manuales, y sirve además como backend de código compartido para otros modelos derivados del autor (DNABERT2, DNABERT-S y mRNABERT). La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (post-LN) con Flash Attention, ALiBi y GeGLU |
| Parametros totales | 137,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | sin límite duro por ALiBi; asignación inicial de 512 tokens con crecimiento dinámico |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene código; la cuantización dependerá del checkpoint de pesos que se cargue) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica (repositorio solo de código); los pesos se cargan desde checkpoints MosaicBERT originales en safetensors/PyTorch |

## Arquitectura y entrenamiento

La arquitectura es un encoder Transformer post-LN con 12 capas, 12 cabezas de atención, dimensión de embedding 768 y dimensión oculta de FFN de 3.072, implementada con GeGLU (proyección de compuerta sin sesgo de 6.144 valores). El vocabulario es de 30.528 tokens (30.522 más padding hasta múltiplo de 64). La normalización es LayerNorm post-LN con epsilon 1e-12. La atención se realiza mediante Flash Attention con QKV empaquetado (`flash_attn_varlen_qkvpacked_func`), y las secuencias se procesan sin tokens de padding (unpadding), concatenando las secuencias del batch. La codificación posicional es ALiBi, sin embeddings de posición, con una asignación inicial de sesgo de 512 tokens que crece dinámicamente.

El entrenamiento original de MosaicBERT (no realizado por este repositorio, que solo porta el código) se describe en el paper de Portes et al. (NeurIPS 2023): preentrenamiento con objetivos de masked language modeling sobre secuencias de 128 tokens, con una composición de dataset orientada a eficiencia (C4, Wikipedia, Pile, entre otros, según el paper original). Este port no modifica el entrenamiento ni los pesos, solo la implementación de inferencia. La verificación de paridad reportada indica que los hidden states y logits son idénticos bit a bit (diferencia absoluta máxima de 0,00 en cada capa) a la ruta eager original de MosaicBERT en un batch de 4 frases con padding, y que SDPA frente a eager presenta una diferencia máxima de 2,77e-05.

## Capacidades

- Generación de representaciones contextuales de texto en inglés mediante masked language modeling (pipeline `fill-mask`).
- Extracción de embeddings para clasificación de secuencias, NER, question answering extractivo y similitud semántica (requiere añadir cabezas de tarea).
- Inferencia en precisión bfloat16 y float32 con las tres rutas de atención (eager, SDPA, Flash Attention 2).
- Procesamiento de secuencias largas sin límite duro gracias a ALiBi, con crecimiento dinámico de la matriz de sesgo.
- No soporta tool calling ni function calling (es un encoder, no un modelo generativo instruido).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de texto en producción: cargando un checkpoint MosaicBERT con este código se obtienen embeddings de 768 dimensiones para alimentar clasificadores de sentimiento, toxicidad o topic tagging, con la ventaja de que la ruta Flash Attention 2 acelera el throughput en GPU frente a eager.
- Extracción de entidades nombradas (NER): el encoder produce representaciones token a token adecuadas para un cabezal de etiquetado BIO; el unpadding reduce el coste computacional en batches con secuencias de longitud variable.
- Question answering extractivo: se puede añadir una cabeza de span prediction sobre los hidden states para tareas tipo SQuAD, aprovechando la ventana efectiva de 512 tokens del preentrenamiento.
- Búsqueda semántica y recuperación densa: los embeddings del token [CLS] o la media de hidden states sirven para indexar documentos y consultas en un motor vectorial; la licencia Apache 2.0 permite uso comercial sin restricciones.
- Backend de código para modelos derivados: DNABERT2, DNABERT-S y mRNABERT comparten esta implementación, por lo que equipos que trabajen con esos modelos bioinformáticos pueden beneficiarse de las mismas correcciones de dispatch y precisión.
- Migración de pipelines legacy: proyectos que usaban `mosaicml/mosaic-bert-base` con el kernel Triton y que han roto al actualizar PyTorch pueden sustituir la fuente de código por este repositorio sin cambiar los pesos ni el tokenizador.
- Evaluación comparativa de rutas de atención: investigadores pueden medir latencia y precisión de eager frente a SDPA y Flash Attention 2 sobre el mismo checkpoint, dado que la paridad está verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta verificaciones de paridad numérica (diferencia máxima de 0,00 entre eager y la implementación corregida; 2,77e-05 entre SDPA y eager), no métricas de tareas como MMLU, GLUE o SQuAD.

## Requisitos de hardware

- VRAM estimada para inferencia: con 137,4 M de parámetros, en fp32 ocupa aproximadamente 550 MB; en bfloat16, unos 275 MB; en int8, alrededor de 140 MB (sin contar activaciones ni buffers de atención).
- GPU recomendadas: cualquier GPU con soporte de Flash Attention 2 (Ampere o superior: A100, H100, RTX 3090, RTX 4090, L4, L40S). Para la ruta eager o SDPA basta con GPU más antiguas (V100, T4).
- Cabe holgadamente en GPU de consumo: RTX 3060 (12 GB), RTX 4060 Ti, RTX 4090, e incluso en iGPU con suficiente memoria compartida para lotes pequeños.
- Opciones de despliegue: transformers con `attn_implementation="flash_attention_2"` o `"sdpa"`; también es posible exportar a ONNX o TorchScript para servir con Triton Inference Server. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama (son orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo indica que la ruta Flash Attention 2 requiere slopes en fp32 y que la verificación se hizo con PyTorch 2.7 / CUDA 12.9.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MosaicBERT-updated (este) | 137,4 M | Sin límite duro (ALiBi, inicial 512) | Apache 2.0 | Hugging Face (solo código) | Corrige bugs del original y soporta eager/SDPA/FA2 |
| mosaicml/mosaic-bert-base (original) | 137,4 M | Sin límite duro (ALiBi, inicial 512) | Apache 2.0 | Hugging Face (código y pesos) | Kernel Triton ligado a versión; falla con PyTorch reciente |
| bert-base-uncased | 110 M | 512 tokens fijos | Apache 2.0 | Hugging Face | Sin ALiBi ni unpadding; más lento en batches variables |
| RoBERTa-base | 125 M | 512 tokens fijos | MIT | Hugging Face | Entrenado con más datos; sin soporte ALiBi |

## Limitaciones y advertencias

- El repositorio no contiene pesos: es imprescindible cargar un checkpoint MosaicBERT original, lo que añade un paso de configuración y dependencia de un repositorio externo.
- Solo soporta inglés; no debe usarse para tareas multilingües sin un modelo alternativo.
- Es un encoder de masked language modeling, no un modelo generativo: no produce texto libre ni sigue instrucciones.
- Riesgo de alucinación inherente a los modelos de lenguaje enmascarado al predecir tokens, aunque menor que en modelos generativos; no es adecuado como fuente de verdad factual sin verificación.
- Sesgos conocidos: al entrenarse sobre corpus web en inglés (C4, Pile, Wikipedia según el paper original), puede reproducir sesgos de género, raza y ideología presentes en esos datos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre los pesos originales de MosaicBERT, que se rigen por su propia licencia.
- La paridad bit a bit solo se verificó en un batch de 4 frases con padding y en GPU con PyTorch 2.7 / CUDA 12.9; otros entornos pueden presentar diferencias numéricas menores.
- El soporte de Flash Attention 2 requiere GPU Ampere o superior y la librería `flash-attn` instalada; sin ella, debe usarse SDPA o eager.
- No hay benchmarks publicados que permitan comparar su rendimiento en tareas downstream frente a BERT-base o RoBERTa-base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Taykhoom/MosaicBERT-updated
- Checkpoint original de MosaicBERT: https://huggingface.co/mosaicml/mosaic-bert-base
- Paper de MosaicBERT (Portes et al., NeurIPS 2023): no disponible en la información proporcionada
- Colección BERT-updated: https://huggingface.co/collections/Taykhoom/bert-updated-6a8d1ade6c4c95327f2f293f
- BERT-updated (runtime compartido): https://huggingface.co/Taykhoom/BERT-updated
- DNABERT2: https://huggingface.co/Taykhoom/DNABERT2
- DNABERT-S: https://huggingface.co/Taykhoom/DNABERT-S
- mRNABERT: https://huggingface.co/Taykhoom/mRNABERT
