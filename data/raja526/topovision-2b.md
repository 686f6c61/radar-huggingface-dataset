# Raja526/TopoVision-2B

## Resumen

TopoVision-2B es un ajuste fino (finetune) del modelo base unsloth/Qwen3.5-2B, desarrollado por el usuario Raja526 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, orientado a tareas de vision-lenguaje, construido sobre la arquitectura Qwen3.5 y con un total de 2.274.069.824 parametros segun los pesos en safetensors.

El modelo resuelve el problema de disponer de un sistema vision-lenguaje compacto (en torno a 2.300 millones de parametros) que pueda desplegarse en entornos con recursos limitados. Al derivar de la familia Qwen3.5, hereda las capacidades del modelo base, aunque la model card no documenta que datos de ajuste se han utilizado ni que tareas concretas se han optimizado.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: el autor no incluye detalles sobre el dataset de entrenamiento, los benchmarks ni las capacidades especificas del ajuste. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 6 de diciembre de 2026. Cualquier evaluacion en produccion deberia acompanarse de pruebas propias, dado que no hay evidencia publica de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5 |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como un finetune del checkpoint unsloth/Qwen3.5-2B, un modelo de la familia Qwen3.5 con arquitectura transformer y capacidad multimodal (procesa imagen y texto para generar texto). El autor indica que el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que sugiere un ajuste supervisado (SFT) o posiblemente DPO, aunque no se especifica la tecnica exacta ni el numero de tokens de entrenamiento.

No se dispone de informacion sobre la composicion del dataset de ajuste, el numero de pasos, la tasa de aprendizaje ni si se aplicaron tecnicas de alineacion adicionales. Tampoco se documentan innovaciones tecnicas propias del ajuste (por ejemplo, decodificacion especulativa o atencion lineal). La unica afirmacion tecnica de la model card es que el entrenamiento fue "2x mas rapido" gracias a Unsloth, lo cual es una caracteristica de la herramienta de entrenamiento, no del modelo resultante.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): el pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto y produce texto.
- Generacion de texto general: al derivar de Qwen3.5-2B, se espera capacidad de generacion de texto, aunque no hay documentacion especifica del ajuste.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: el modelo declara unicamente ingles (en); no se documenta soporte de otros idiomas.
- Capacidades especiales (thinking mode, vision, audio): vision si (pipeline image-text-to-text); thinking mode y audio no disponibles.

## Casos de uso

- Descripcion automatica de imagenes en ingles: el modelo puede recibir una imagen y generar una descripcion textual, adecuado para catalogacion de imagenes o accesibilidad en entornos de habla inglesa, dado su pipeline image-text-to-text.
- Respuesta a preguntas sobre imagenes (VQA) en ingles: util para asistentes que necesiten responder preguntas concretas sobre el contenido de una fotografia o captura, con la ventaja de su tamano reducido (2,3 B de parametros) para despliegue en edge.
- Prototipado rapido de aplicaciones vision-lenguaje: al ser un modelo de 2,3 B, permite iterar en local con una sola GPU consumer, lo que facilita la experimentacion antes de escalar a modelos mayores.
- Extraccion de texto o datos estructurados de imagenes simples: en escenarios de digitalizacion de documentos o tickets en ingles, el modelo puede generar la informacion extraida en formato textual, siempre con validacion posterior.
- Filtrado y moderacion de contenido visual: puede emplearse para generar etiquetas o descripciones de imagenes subidas por usuarios y alimentar un clasificador posterior, aunque requiere evaluacion propia por la falta de benchmarks.
- Base para ajuste fino adicional: al estar bajo licencia Apache 2.0 y en formato safetensors, sirve como punto de partida para tareas especificas de vision-lenguaje en ingles con Unsloth o TRL, reutilizando el pipeline ya establecido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4,5 GB solo para los pesos (2,27 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, en torno a 6-8 GB.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 2,3 GB para pesos, mas overhead; en torno a 4-5 GB.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 1,2 GB para pesos, mas overhead; en torno a 2,5-3,5 GB.
- GPU recomendadas: cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090; para despliegue en servidor, A100 o H100 son sobredimensionadas pero validas.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 8 GB o mas en fp16 y en GPUs con 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), vLLM, llama.cpp/Ollama mediante conversion a GGUF, y TGI.
- Latencia y throughput estimados: no disponibles (no hay datos publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| TopoVision-2B | 2,27 B | no disponible | Apache 2.0 | Si (image-text-to-text) | Hugging Face |
| Qwen3.5-2B (base) | ~2 B | no disponible | Apache 2.0 | Si (segun base) | Hugging Face (unsloth) |
| Qwen2.5-VL-3B | ~3 B | 32 K (segun documentacion publica de la familia) | Apache 2.0 | Si | Hugging Face |

La comparativa se limita a la familia de origen porque no se dispone de datos de rendimiento del ajuste. Qwen3.5-2B es el modelo base directo; Qwen2.5-VL-3B se incluye como referencia de modelo vision-lenguaje compacto de la misma familia, aunque sus cifras de contexto deben verificarse en su model card oficial. No se dispone de datos de benchmarks para comparar rendimiento real.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no se puede evaluar que sesgos puede haber introducido el ajuste.
- Riesgo de alucinacion: al ser un modelo de 2,3 B y sin benchmarks publicados, la fiabilidad en tareas de vision-lenguaje no esta verificada; se recomienda validacion humana en produccion.
- Limitacion de idioma: solo se declara ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones o documentos largos sin pruebas propias.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica "tal cual".
- Repositorio sin traccion: 0 descargas y 0 likes, sin issues ni discusion publica, lo que reduce la confianza en su calidad y mantenimiento.
- Sin informacion sobre tool calling ni capacidades de agente: no debe asumirse su disponibilidad en pipelines de agentes.
- El tag "endpoints_compatible" sugiere compatibilidad con Inference Endpoints, pero no hay evidencia de pruebas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raja526/TopoVision-2B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
