# rabitrabi/muse-glimmer-uav-spatial-qlora

## Resumen

Muse Glimmer UAV Spatial QLoRA es un adaptador LoRA (entrenado con QLoRA en 4 bits) publicado por rabitrabi sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, un VLM de 30B (LM denso más un codificador visual de aproximadamente 1.800 millones de parámetros). El adaptador enseña al modelo a razonar espacialmente sobre imágenes aéreas de drones (UAV): conteo de objetos, localización, profundidad y escala en vistas cenitales y oblicuas, donde los objetos son pequeños y la perspectiva está comprimida.

El problema que aborda es concreto: los VLM de propósito general se entrenan mayoritariamente con fotos a nivel de suelo y fallan en preguntas espaciales sobre imágenes nadir, justo las que importan para autonomía e inspección con drones. Para ello se ajusta sobre SpatialUAV, un benchmark de 10.000 preguntas de opción múltiple construido con imágenes aéreas reales que cubre nueve capacidades espaciales. Es relevante porque demuestra un flujo de fine-tuning eficiente en parámetros (un solo adaptador LoRA r=16, codificador visual congelado) que cabe en una GPU de 48 GB en cuantización 4-bit NF4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: LM denso + codificador visual de ~1,8B parámetros (modelo base Muse-Glimmer-1.5-30B); adaptador LoRA sobre capas lineales del LM |
| Parametros totales | 30B (modelo base); parámetros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantización, cómputo en bf16 (QLoRA) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors vía PEFT (adaptador LoRA); requiere el modelo base meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

El modelo base es un VLM de 30B con un LM denso y un codificador visual de aproximadamente 1.800 millones de parámetros. El adaptador aplica LoRA con r=16, alfa=32 y dropout 0,05 sobre todas las capas lineales del LM, manteniendo congelado el codificador visual. La cuantización es 4-bit NF4 con doble cuantización y cómputo en bf16.

El entrenamiento usa pérdida solo sobre los tokens de respuesta (prompt e imagen enmascarados), optimizador AdamW con lr 1e-4, schedule coseno, 3 % de warm-up y batch efectivo de 16. Las imágenes se recortan a un lado largo máximo de 896 px para acotar el número de tokens visuales. Como SpatialUAV solo trae split de test, se divide 85/15 por imagen (hash de sample_id) para garantizar que ninguna imagen aparezca en train y eval a la vez.

## Capacidades

- Razonamiento espacial sobre imágenes aéreas de UAV: conteo de objetos, posición y área, profundidad, posición 3D y escala.
- Respuesta a preguntas visuales de opción múltiple (VQA) sobre imágenes de dron.
- Razonamiento visual sobre vistas cenitales y oblicuas, donde los objetos son pequeños y la perspectiva está comprimida.
- Generación de texto e image-text-to-text mediante el pipeline del modelo base.
- Capacidades del modelo base (no detalladas en la información disponible): no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés (en).
- Capacidades especiales (modo thinking, visión, audio): visión; otras no disponibles.

## Casos de uso

- Inspección de infraestructuras con drones: el adaptador permite responder preguntas de conteo y localización sobre fotogramas aéreos (por ejemplo, cuántos vehículos hay o qué objeto está más cerca), útil para priorizar revisiones en campo.
- Autonomía de UAV: responder preguntas de posición y profundidad a partir de vistas nadir ayuda a la planificación de trayectorias y evitación de obstáculos en entornos con perspectiva comprimida.
- Análisis de imágenes de teledetección: evaluación de cambios y conteo de elementos en ortofotografías, donde los VLM genéricos fallan por el dominio aéreo.
- Sistemas de VQA para operadores: asistente que responde preguntas de opción múltiple sobre un fotograma capturado, con salida restringida a la etiqueta de opción para integrarse en pipelines automatizados.
- Evaluación comparativa de modelos: el repositorio incluye scripts (`evaluate.py`) para medir exact-match base frente a adaptador por capacidad espacial, útil para seleccionar modelos en proyectos de visión aérea.
- Demo local interactiva: `app.py` ofrece una demo Gradio para probar el adaptador con imágenes propias antes de desplegarlo.
- Fine-tuning reproducible: el pipeline (`train.py`, `common.py`) sirve como plantilla para adaptar otros VLM a dominios aéreos con un solo adaptador LoRA en 4 bits.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados con valores "TBD" (pendientes de medir): exact-match accuracy en el split held-out (disjunto por imagen) para el modelo base zero-shot y para el adaptador, desglosado en Overall, Counting, Position / area, Depth y 3D position & scale. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 30B en 4-bit requiere una GPU de clase 48 GB (L40S, A6000, A100) según la model card.
- GPU recomendadas: L40S, A6000 o A100 para el pipeline completo en 4-bit.
- En tarjetas de 16–24 GB: no cabe el 30B; la model card sugiere ejecutar el mismo pipeline con un VLM más pequeño (por ejemplo, `--base-model Qwen/Qwen3.5-4B`).
- Opciones de despliegue: transformers + PEFT + BitsAndBytes (según el código de uso); demo local con Gradio (`app.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer UAV Spatial QLoRA (este) | 30B base + adaptador LoRA | no disponible | UAV / imágenes aéreas | Apache 2.0 | Hugging Face (PEFT) |
| Muse Glimmer 1.5 30B (base) | 30B | no disponible | Generalista (VLM) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (sugerido en la card para GPUs pequeñas) | 4B | no disponible | Generalista (VLM) | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- La licencia del dataset SpatialUAV no está declarada en su card; verificar los términos antes de redistribuir pesos derivados.
- El fine-tuning puede alterar el comportamiento de seguridad del modelo base (según la card del base); evaluar antes de desplegar.
- La precisión de opción múltiple mide la selección de opción, no descripciones espaciales en formato libre.
- Solo inglés; sin soporte multilingüe declarado.
- Los resultados de benchmarks están pendientes (TBD); no hay evidencia numérica publicada del beneficio del adaptador.
- Riesgo de alucinación y sesgos: no documentados específicamente; aplican los del modelo base.
- El adaptador requiere el modelo base de 30B, por lo que no es autónomo para despliegue en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/rabitrabi/muse-glimmer-uav-spatial-qlora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset: https://huggingface.co/datasets/benchforge/SpatialUAV
