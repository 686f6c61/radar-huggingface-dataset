# rubyu/Vivid-Arc-Page-Link-Classifier-BF16

## Resumen

Vivid-Arc-Page-Link-Classifier-BF16 es un modelo de clasificación de texto derivado de Qwen/Qwen3.5-9B mediante ajuste fino supervisado (SFT). Lo desarrolla el usuario rubyu y su propósito es clasificar páginas web y destinos de enlaces, una tarea típica de curación de contenido, filtrado de URLs y sistemas de recomendación. Se publica con licencia Apache-2.0 y pesos en bfloat16 de 8.953.803.264 parámetros (17,91 GB en safetensors).

El modelo parte de la arquitectura de Qwen3.5-9B (familia Qwen 3.5, transformer denso de 9B parámetros) y reutiliza su componente de texto, ajustando todos los pesos durante una época sobre 24.826 ejemplos (4.736 páginas y 20.090 enlaces). Es relevante porque demuestra que un ajuste fino pequeño y específico sobre un modelo generalista puede superar con claridad a modelos de referencia más grandes en una tarea acotada de clasificación, con una ventana de contexto heredada del modelo base.

La ficha se centra en el uso como clasificador de páginas y enlaces, aunque el pipeline declarado en Hugging Face es text-generation y la etiqueta secundaria es text-classification. El modelo está orientado al idioma japonés (ja) según los metadatos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B, componente de texto) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-9B, no especificada en la model card) |
| Tipos de cuantizacion | BF16 en este repo; existen variantes QAD-NVFP4 y QAD-NVFP4-GGUF del mismo autor |
| Idiomas soportados | ja (japonés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del componente de texto de Qwen/Qwen3.5-9B. Se actualizaron todos los pesos durante una única época, con 1.552 pasos de entrenamiento sobre 24.826 ejemplos: 4.736 páginas y 20.090 enlaces. No se documenta en la model card el uso de RLHF, DPO ni técnicas de alineación adicionales, ni la composición detallada del dataset más allá del recuento de ejemplos.

La innovación principal es el propio proceso de especialización: un modelo generalista de 9B se reconvierte en clasificador de páginas y enlaces con un coste de entrenamiento reducido. El autor publica además variantes cuantizadas (QAD-NVFP4 y QAD-NVFP4-GGUF) que mantienen el rendimiento con menor huella de memoria, lo que sugiere un flujo de cuantización consciente de la calidad (QAD).

## Capacidades

- Clasificación de páginas web (categorización de contenido de una página).
- Clasificación de destinos de enlaces (evaluación de URLs y su propósito).
- Generación de texto conversacional, heredada del modelo base Qwen3.5-9B.
- Razonamiento y comprensión de texto en japonés.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al japonés según los metadatos.
- Modo thinking, visión o audio: no documentados.

## Casos de uso

- Curación de contenido web: clasificar páginas por temática antes de indexarlas en un buscador o agregador, usando la precisión del 91,67% reportada en clasificación de páginas.
- Filtrado de enlaces en foros y redes: evaluar automáticamente los destinos de URLs publicadas por usuarios para detectar categorías no deseadas, con la precisión del 80,44% en clasificación de enlaces.
- Moderación de comentarios con enlaces: preclasificar los enlaces de una cola de moderación para priorizar la revisión humana de los casos dudosos.
- Sistemas de recomendación: etiquetar páginas y enlaces para alimentar un motor de recomendación con categorías consistentes.
- Enriquecimiento de bases de datos de marcadores: clasificar automáticamente colecciones de bookmarks o historiales de navegación en japonés.
- Detección de enlaces de spam o de bajo valor: usar la clasificación de enlaces como señal previa en un pipeline antispam, combinada con reglas heurísticas.
- Análisis de corpus de enlaces: procesar lotes de URLs de un corpus japonés para estudios de distribución temática.

## Benchmarks y rendimiento

Evaluación sobre 594 casos (144 de clasificación de páginas y 450 de clasificación de enlaces), según la model card:

| Modelo | Páginas (144) | Enlaces (450) | NLL páginas | NLL enlaces |
|---|---:|---:|---:|---:|
| Vivid-Arc-Page-Link-Classifier-BF16 | 91,67% (132/144) | 80,44% (362/450) | 0,243594 | 0,681092 |
| Vivid-Arc-Page-Link-Classifier-QAD-NVFP4 | 92,36% (133/144) | 80,44% (362/450) | 0,251590 | 0,677045 |
| Vivid-Arc-Page-Link-Classifier-QAD-NVFP4-GGUF | 92,36% (133/144) | 79,56% (358/450) | 0,272109 | 0,695882 |
| deepseek-ai/DeepSeek-V4-Flash-0731 | 65,97% (95/144) | 46,22% (208/450) | 1,218198 | 1,318459 |
| nvidia/GLM-5.3-Flash-FP4-Local | 82,64% (119/144) | 47,56% (214/450) | 1,341353 | 3,830291 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB, justo para BF16 con contexto corto) o RTX A6000.
- En GPU de consumo: cabe en RTX 4090/3090 (24 GB) en BF16 con contexto limitado; en GPUs de 16 GB o menos es necesario usar las variantes cuantizadas NVFP4 o GGUF.
- Opciones de despliegue: vLLM, TGI, llama.cpp (para la variante GGUF), Transformers con safetensors; Ollama si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión enlaces | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vivid-Arc-Page-Link-Classifier-BF16 | ~8,95B | no disponible | 80,44% | Apache-2.0 | Hugging Face |
| Vivid-Arc-Page-Link-Classifier-QAD-NVFP4 | ~8,95B | no disponible | 80,44% | Apache-2.0 | Hugging Face |
| deepseek-ai/DeepSeek-V4-Flash-0731 | no disponible | no disponible | 46,22% | no disponible | Hugging Face |
| nvidia/GLM-5.3-Flash-FP4-Local | no disponible | no disponible | 47,56% | no disponible | Hugging Face |

La comparativa se limita a los modelos evaluados por el autor en la model card; no se dispone de datos de otros clasificadores de páginas o enlaces para una comparación más amplia.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado para clasificar páginas y enlaces; su uso como generador de texto general no está validado y puede degradarse respecto al modelo base.
- Idioma: los metadatos indican solo japonés; el rendimiento en otros idiomas no está evaluado.
- Sesgos: no se documentan análisis de sesgos; al derivar de Qwen3.5-9B puede heredar sesgos del modelo base y del dataset de ajuste.
- Alucinación: como clasificador puede producir etiquetas incorrectas con alta confianza; la precisión del 80,44% en enlaces implica un 19,56% de error sobre la muestra evaluada.
- Contexto: la longitud de contexto no está especificada; para páginas largas conviene truncar o resumir antes de clasificar.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- Producción: el tamaño BF16 (17,91 GB) exige hardware con al menos 24 GB de VRAM; las variantes cuantizadas son preferibles para despliegues con recursos limitados.
- Evaluación limitada: solo 594 casos, sin intervalos de confianza ni evaluación en dominios externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rubyu/Vivid-Arc-Page-Link-Classifier-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia Apache-2.0: https://huggingface.co/rubyu/Vivid-Arc-Page-Link-Classifier-BF16/blob/main/LICENSE
