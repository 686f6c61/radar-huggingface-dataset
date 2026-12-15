# Neurips-2026-MLIntern-Repro/cs-clip-2602-23906-retrained

## Resumen

CS-CLIP (retrained) es un modelo vision-language de tipo CLIP basado en la arquitectura ViT-B/32 de OpenAI, publicado por el usuario Neurips-2026-MLIntern-Repro como parte de una reproducción del artículo arXiv:2602.23906. El modelo aborda un problema concreto de los CLIP estándar: su incapacidad para distinguir relaciones composicionales entre entidades y atributos en pares imagen-texto, lo que se manifiesta en los llamados "half-truths" (pares donde el texto es parcialmente correcto). La propuesta añade supervisión estructurada de entidades y relaciones sobre el entrenamiento contrastivo clásico.

El repositorio incluye tres checkpoints ViT-B/32 entrenados desde cero sobre COCO train2014 (82.783 imágenes, 410.340 registros estructurados) en GPUs NVIDIA L4 de Modal, con semilla 42, batch 128, learning rate 5e-6 y 3 épocas (9.609 pasos de optimizador). Los tres brazos de ablación aíslan el efecto de las negativas duras globales, la supervisión solo de entidades y la supervisión completa de entidades más relaciones. El checkpoint completo alcanza un 71,32% en COCO-Qwen All y un 52,46% en COR, frente al 33,99% del CLIP ViT-B/32 zero-shot.

Es relevante porque demuestra que la supervisión composicional explícita mejora drásticamente la precisión en relaciones (de 35,29% a 75,29% en Relation Half-Truths) con un coste de entrenamiento muy bajo (2,30 dólares en una sola L4), y porque libera los checkpoints y el pipeline de reproducción como artefacto abierto bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/32 (Vision Transformer, backbone de CLIP) |
| Parametros totales | no disponible (repo de 1,8 GB con tres checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de embedding imagen-texto, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints de `open_clip`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/clip-vit-base-patch32` y se reentrena con la librería `open_clip`. La innovación principal es la incorporación de supervisión estructurada a nivel de componente: además de la pérdida contrastiva global, se añaden términos que supervisan explícitamente las representaciones de entidades (`λ_entities = 0,5`) y de relaciones (`structured_relation_prob = 1,0` en el brazo completo). Esto se apoya en el dataset `kbora/CS-CLIP-Training` (registros estructurados sobre COCO) y se evalúa con `kbora/Half-Truths` (1.437 pares verificados).

El entrenamiento es idéntico en los tres brazos: 3 épocas sobre COCO train2014 con batch 128, learning rate 5e-6, warmup de 1 época, semilla 42 y 9.609 pasos de optimizador, ejecutado en GPUs NVIDIA L4 en Modal. La ablación demuestra causalmente que las negativas duras globales por sí solas reproducen el techo de NegCLIP (~52-54%), que la supervisión solo de entidades mejora la precisión de entidades (+7,09 pp) pero degrada la de relaciones (-5,49 pp), y que añadir unidades de relación produce un salto de +40,00 pp en Relation Half-Truths.

## Capacidades

- Codificación conjunta imagen-texto en el espacio latente de CLIP (ViT-B/32).
- Recuperación imagen-texto y text-image (zero-shot retrieval).
- Clasificación zero-shot mediante prompts textuales.
- Distinción de pares composicionales "half-truths" (entidad correcta con relación incorrecta o viceversa), gracias a la supervisión estructurada.
- Evaluación específica de precisión por componente: Entity Half-Truth, Relation Half-Truth y COR (Compositional Order/Relation).
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes.
- Capacidades multilingües: no disponible (los idiomas del backbone CLIP no se documentan en la ficha).

## Casos de uso

- Recuperación de imágenes por descripción relacional: el modelo puede usarse para buscar imágenes donde la relación entre entidades sea correcta (por ejemplo, "persona montando un caballo" frente a "caballo montando a una persona"), algo que CLIP estándar confunde.
- Filtrado de pares imagen-texto en pipelines de curación de datos: dado un dataset de captioning, CS-CLIP puntúa cada par y descarta aquellos que son half-truths, mejorando la calidad antes de entrenar modelos generativos.
- Evaluación de sesgos composicionales en modelos vision-language: el checkpoint sirve como referencia para medir si otros modelos distinguen entidades y relaciones.
- Sistemas de moderación de contenido basados en descripciones: detectar si una imagen coincide realmente con la descripción relacional reportada por un usuario.
- Búsqueda visual en catálogos de producto: emparejar consultas con relaciones ("zapato rojo sobre mesa de madera") frente a atributos simples, aprovechando la mejora en Relation Half-Truths (75,29%).
- Investigación en composicionalidad: los tres checkpoints de ablación permiten reproducir experimentos sobre el efecto de negativas duras frente a supervisión estructurada sin reentrenar.
- Clasificación zero-shot con prompts relacionales: sustituir el CLIP original en tareas donde las etiquetas describen relaciones entre objetos y no solo presencia de objetos.

## Benchmarks y rendimiento

Resultados sobre los 1.437 pares verificados de Half-Truths (COCO-Qwen):

| Modelo | COCO-Qwen All | Entity | Relation | COR | 3-Src Avg |
|---|---:|---:|---:|---:|---:|
| OpenAI CLIP ViT-B/32 zero-shot | 33,99% | 40,16% | 27,84% | no disponible | 32,90% |
| NegCLIP ViT-B/32 (Mertyg) | 53,83% | 62,20% | 45,49% | no disponible | 51,42% |
| Ablation global-only (3 ep, L4) | 52,26% | 63,78% | 40,78% | 33,60% | 49,64% |
| Ablation entity-only (3 ep, L4) | 53,05% | 70,87% | 35,29% | 35,76% | 51,87% |
| CS-CLIP full (3 ep, L4) | 71,32% | 67,32% | 75,29% | 52,46% | 65,02% |
| CS-CLIP oficial (25 ep, 8xA100) | 76,42% | 73,62% | 79,22% | no disponible | 69,95% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; por el tamaño del backbone ViT-B/32 (repo de 1,8 GB con tres checkpoints), cada checkpoint individual ocupa previsiblemente varios cientos de MB y cabe en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos ~4 GB de VRAM para inferencia en fp32; el entrenamiento se realizó en NVIDIA L4.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares (no se documenta VRAM exacta).
- Opciones de despliegue: `open_clip` con `torch.load` (carga directa documentada en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de embedding).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Contexto | COCO-Qwen All | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| CS-CLIP full (este repo) | ViT-B/32 | no aplica | 71,32% | MIT | Hugging Face |
| NegCLIP ViT-B/32 (Mertyg) | ViT-B/32 | no aplica | 53,83% | no disponible | Hugging Face |
| OpenAI CLIP ViT-B/32 | ViT-B/32 | no aplica | 33,99% | MIT (según repo base) | Hugging Face |
| CS-CLIP oficial (kbora) | ViT-B/32 | no aplica | 76,42% | no disponible | Hugging Face (`kbora/CS-CLIP`) |

## Limitaciones y advertencias

- El modelo es un encoder imagen-texto, no un modelo generativo: no produce texto ni responde instrucciones.
- Los resultados se evalúan sobre un conjunto específico (Half-Truths, 1.437 pares); no hay garantía de generalización a otros dominios composicionales.
- El checkpoint completo queda por debajo del CS-CLIP oficial (71,32% frente a 76,42%) por entrenar solo 3 épocas en una L4 frente a 25 épocas en 8xA100.
- Sesgos conocidos: hereda los sesgos del backbone CLIP y de los datos COCO; no se documenta análisis de sesgo.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede asignar puntuaciones altas a pares incorrectos fuera de la distribución de entrenamiento.
- Restricciones de licencia: MIT, permite uso comercial; el modelo base `openai/clip-vit-base-patch32` también es MIT según su repositorio.
- El repositorio incluye tres checkpoints con nombres distintos; es necesario seleccionar explícitamente cuál cargar. El código de carga elimina prefijos `module.`/`model.` y descarta la cabeza `head.`.
- No se documentan idiomas soportados ni cuantizaciones; el uso en producción con cuantización requeriría validación propia.
- Los tags incluyen `arxiv:2602.23906` y `neurips-2026`; conviene verificar la vigencia del artículo y del repositorio antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/cs-clip-2602-23906-retrained
- Artículo: https://arxiv.org/abs/2602.23906
- Repositorio del artículo: https://github.com/kargibora/CS-CLIP (commit `dcf79b9a`)
- Dataset de entrenamiento: https://huggingface.co/datasets/kbora/CS-CLIP-Training
- Dataset de evaluación: https://huggingface.co/datasets/kbora/Half-Truths
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch32
- CS-CLIP oficial: https://huggingface.co/kbora/CS-CLIP
