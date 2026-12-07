# nokkela-ai/MiniMax-M2.7-AWQ-4bit

## Resumen

MiniMax-M2.7-AWQ-4bit es una cuantización de 4 bits del modelo MiniMax-M2.7, publicada por el usuario nokkela-ai como fork independiente de la versión original de cyankiwi. El modelo base, MiniMax-M2.7, está desarrollado por MiniMax-AI y se distribuye con licencia "other" (no estándar), lo que obliga a revisar los términos del repositorio oficial antes de cualquier uso comercial. Esta variante AWQ (Activation-aware Weight Quantization) reduce el peso del modelo a 130,5 GB mediante compresión a 4 bits, manteniendo los 36.811 millones de parámetros del original.

El interés de esta ficha reside en que permite desplegar un modelo de ~36,8B parámetros en infraestructura más modesta que la versión en precisión completa, usando el formato compressed-tensors y compatibilidad con transformers y endpoints. La cuantización se generó con llm-compressor y se calibró con el dataset nvidia/Llama-Nemotron-Post-Training-Dataset, un detalle relevante para evaluar la fidelidad de la compresión en tareas de instrucción.

No obstante, la información pública disponible es muy limitada: la model card no documenta arquitectura interna, longitud de contexto, idiomas soportados ni resultados de benchmarks. Esta ficha recoge únicamente los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no puede confirmarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta minimax_m2; requiere custom_code) |
| Parámetros totales | 36.811.839.984 (~36,8B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | AWQ 4 bits (compressed-tensors); repo de 130,5 GB |
| Idiomas soportados | no disponible |
| Licencia | other (license_link al repositorio oficial de MiniMax-M2.7) |
| Formato de pesos | safetensors (compressed-tensors), transformers |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. La etiqueta `minimax_m2` y la dependencia de `custom_code` indican que transformers requiere código personalizado del repositorio para cargar el modelo, algo habitual en arquitecturas no estándar (posiblemente variantes con atención lineal o mezcla de expertos, aunque esto no se confirma en la información disponible). Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: se generó con llm-compressor aplicando AWQ a 4 bits, usando nvidia/Llama-Nemotron-Post-Training-Dataset como conjunto de calibración. Este dataset está orientado a post-entrenamiento de instrucciones, lo que sugiere que la calibración buscó preservar el comportamiento en tareas conversacionales y de seguimiento de instrucciones. El resultado es un checkpoint de 130,5 GB en safetensors con tensores comprimidos, pensado para inferencia eficiente en memoria.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue en plataformas de inferencia gestionada.
- Carga mediante transformers con código personalizado (`custom_code`), no como un transformer estándar.
- Capacidades específicas de razonamiento, código, matemáticas o tool calling: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue de inferencia en memoria reducida: la versión AWQ 4 bits ocupa 130,5 GB, lo que permite servir el modelo en nodos con 8 GPU de 24 GB o configuraciones equivalentes, algo inviable con el checkpoint en precisión completa.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad de AWQ 4 bits frente al modelo base MiniMax-M2.7 en tareas de instrucción, usando el mismo dataset de calibración documentado.
- Servicio de chat conversacional en producción: el tag conversational y la compatibilidad con endpoints permiten integrarlo en backends de atención al cliente o asistentes internos, siempre que se validen previamente las capacidades reales del modelo base.
- Pipelines de generación de texto por lotes: al ser compatible con transformers, puede integrarse en procesos offline de resumen, clasificación o extracción sobre grandes volúmenes de documentos.
- Investigación sobre compresión de modelos: sirve como caso de estudio de AWQ aplicado a un modelo de ~36,8B con calibración en un dataset de post-entrenamiento específico.
- Prototipado en entornos con GPU de gama alta para consumo: aunque el tamaño sigue siendo elevado, la cuantización facilita pruebas en estaciones con varias RTX 4090 o A6000 antes de escalar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 130,5 GB, por lo que se necesita al menos ~131 GB de VRAM para cargarlo en 4 bits, más overhead de activaciones y KV cache.
- GPU recomendadas: configuraciones multi-GPU como 8x RTX 4090 (192 GB), 4x A100 80 GB (320 GB) o 2x H100 80 GB (160 GB, ajustado).
- GPU de consumo: no cabe en una sola GPU consumer; requiere al menos 6-8 GPU de 24 GB en paralelo.
- Opciones de despliegue: transformers con custom_code (requerido), vLLM si soporta la arquitectura y el formato compressed-tensors, y plataformas compatibles con endpoints. llama.cpp y Ollama no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M2.7-AWQ-4bit (este) | ~36,8B | no disponible | AWQ 4 bits | other | Hugging Face (fork nokkela-ai) |
| MiniMax-M2.7 (base) | ~36,8B | no disponible | BF16/FP16 | other | Hugging Face (MiniMaxAI) |
| cyankiwi/MiniMax-M2.7-AWQ-4bit | ~36,8B | no disponible | AWQ 4 bits | other | Hugging Face (original) |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo base y con la cuantización original de cyankiwi, de la que este repositorio es un fork. No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos, comportamientos de alucinación ni evaluaciones de seguridad del modelo base.
- La cuantización AWQ 4 bits puede introducir degradación de calidad respecto al modelo en precisión completa; no se han publicado métricas que cuantifiquen esa pérdida.
- Longitud de contexto e idiomas soportados no están documentados, lo que impide garantizar su idoneidad para casos con contexto largo o requisitos multilingües.
- La licencia "other" remite al repositorio oficial de MiniMax-M2.7; es imprescindible revisar los términos antes de uso comercial, ya que pueden incluir restricciones adicionales.
- El repositorio es un fork con 61 descargas y 0 likes, sin validación comunitaria amplia; conviene contrastar su comportamiento con la versión original de cyankiwi.
- Requiere `custom_code` de transformers, lo que puede complicar la integración con herramientas de inferencia que no soporten arquitecturas personalizadas.
- El tamaño de 130,5 GB sigue exigiendo infraestructura multi-GPU, por lo que no es apto para despliegues en una única GPU de consumo.

## Enlaces

- [nokkela-ai/MiniMax-M2.7-AWQ-4bit en Hugging Face](https://huggingface.co/nokkela-ai/MiniMax-M2.7-AWQ-4bit)
- [cyankiwi/MiniMax-M2.7-AWQ-4bit (modelo original del fork)](https://huggingface.co/cyankiwi/MiniMax-M2.7-AWQ-4bit)
- [MiniMaxAI/MiniMax-M2.7 (modelo base)](https://huggingface.co/MiniMaxAI/MiniMax-M2.7)
- [Licencia del modelo base](https://github.com/MiniMax-AI/MiniMax-M2.7/blob/main/LICENSE)
- [llm-compressor (herramienta de cuantización)](https://github.com/vllm-project/llm-compressor)
- [Dataset de calibración nvidia/Llama-Nemotron-Post-Training-Dataset](https://huggingface.co/datasets/nvidia/Llama-Nemotron-Post-Training-Dataset)
- [Sitio web de cyankiwi](https://cyan.kiwi/)
