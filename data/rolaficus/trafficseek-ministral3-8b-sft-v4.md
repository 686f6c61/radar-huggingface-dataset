# Rolaficus/trafficseek-ministral3-8b-sft-v4

## Resumen

TrafficSeek Ministral-3-8B (SFT v4) es un ajuste fino supervisado (SFT) del modelo multimodal Ministral-3-8B-Instruct de Mistral AI, publicado por el usuario Rolaficus como participación en la competición White Circle Halo (pista `ft-mistral`). El modelo está especializado en la detección de infracciones de tráfico y en el razonamiento contrafactual sobre imágenes de vídeo, un dominio que requiere distinguir entre colisiones reales, casi-accidentes y conducción segura a partir de fotogramas de dashcam.

El entrenamiento se realizó mediante LoRA en BF16 sobre Ministral-3-8B-Instruct-2512-BF16, usando el framework Halo (`whitecircle/halo`) y un conjunto de datos que combina pares contrafactuales verificados físicamente en el simulador BeamNG con clips reales de infracciones de tráfico extraídos de YouTube. El resultado es un checkpoint fusionado en BF16 con licencia Apache 2.0.

La relevancia de este modelo es acotada pero concreta: demuestra que un ajuste fino de bajo rango sobre un VLM de 8B parámetros puede multiplicar por cuatro el F1 en detección de contacto en escenarios de simulación (de 0,1739 a 0,6981) y llevar el cumplimiento de formato JSON en clips reales al 100 %, con una retención de capacidades generales superior a la del modelo base. Es un caso de estudio útil para quienes abordan tareas de visión contrafactual con presupuesto de cómputo limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), derivada de Ministral-3-8B-Instruct |
| Parametros totales | 8B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, checkpoint fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer multimodal de Mistral AI que procesa imagen y texto. Sobre él se aplicó un ajuste fino supervisado con LoRA en precisión BF16, usando el framework Halo, y posteriormente se fusionaron los pesos adaptadores en el checkpoint final. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset más allá de la descripción cualitativa.

El corpus de entrenamiento combina dos fuentes: pares contrafactuales generados en el simulador BeamNG con verificación física de colisiones y casi-colisiones, y clips reales de infracciones de tráfico procedentes de dashcams de YouTube. Esta mezcla busca transferir el razonamiento contrafactual del dominio sintético al real. La model card menciona además una ablación con Vision-SMPO v4 que alcanzó mayor F1 en BeamNG (0,7218) pero peor consistencia contrafactual y retención general, por lo que se publica `sft-v4` como el checkpoint mejor equilibrado.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes de tráfico y dashcam.
- Detección y clasificación de infracciones de tráfico y colisiones a partir de fotogramas.
- Razonamiento contrafactual: comparar pares de escenarios para determinar qué variable marca la diferencia entre accidente y no accidente.
- Salida estructurada en JSON con cumplimiento estricto de reglas (alcanza el 100 % en el conjunto de evaluación YouTube NFR-SAFE-1).
- Respuesta a preguntas de dominio de conducción (DrivingVQA).
- Retención de capacidades generales del modelo base (0,95 en la métrica de retención general).
- Soporte de tool calling y function calling: heredado del modelo base, no verificado en este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis forense de siniestros: dado un par de fotogramas de un accidente y su contrafactual simulado, el modelo identifica qué factor (velocidad, ángulo, distancia) determina la colisión, útil para peritajes y reconstrucción de accidentes.
- Etiquetado automático de clips de dashcam: el modelo clasifica clips de YouTube en infracción, casi-accidente o conducción segura con salida JSON estructurada, lo que permite alimentar pipelines de anotación a gran escala.
- Auditoría de sistemas ADAS: comparar las predicciones del modelo sobre escenarios BeamNG contrafactuales sirve para validar la robustez de sistemas de asistencia a la conducción frente a variaciones mínimas de escena.
- Generación de datasets de entrenamiento: usar el modelo para preetiquetar grandes volúmenes de vídeo de tráfico y luego revisar manualmente solo los casos de baja confianza, reduciendo el coste de anotación.
- Investigación en visión contrafactual: el checkpoint sirve como línea base reproducible (semilla 42, H100) para experimentos sobre razonamiento causal en imágenes, con métricas de consistencia de pares ya definidas.
- Educación vial automatizada: analizar grabaciones de alumnos en simulador y generar explicaciones sobre por qué una maniobra deriva en colisión, apoyándose en la capacidad de razonamiento del modelo base.
- Moderación de contenido en plataformas de vídeo: detectar y clasificar infracciones de tráfico en clips subidos por usuarios antes de su publicación.

## Benchmarks y rendimiento

Resultados verificados con semilla 42 sobre una NVIDIA H100, según la model card:

| Metrica | Base (Ministral-3-8B) | SFT v4 |
|---|---:|---:|
| BeamNG Contact F1 (n=114) | 0,1739 | 0,6981 |
| BeamNG Contact Accuracy (n=114) | 0,5000 | 0,7193 |
| BeamNG Counterfactual Pair Consistency (n=34) | 0,0882 | 0,4706 |
| YouTube NFR-SAFE-1 JSON/Rule Compliance (n=106) | 0,5472 | 1,0000 |
| YouTube Violation Macro-F1 (n=106) | 0,2254 | 0,3369 |
| YouTube False-Positive Accuracy (n=106) | 0,3585 | 0,6038 |
| DrivingVQA Out-of-Domain Accuracy (n=200) | 0,4500 | 0,5250 |
| General Capability Retention (n=80) | 0,8750 | 0,9500 |

La ablación Vision-SMPO v4 alcanzó 0,7218 de F1 en BeamNG y 0,3854 de Macro-F1 en YouTube, pero con menor precisión (67,5 %), consistencia contrafactual (35,3 %), DrivingVQA (51,5 %) y retención general.

## Requisitos de hardware

- El repositorio ocupa 17,9 GB, coherente con pesos BF16 de un modelo de 8B parámetros; el alcance del recuento no está verificado por el autor.
- VRAM estimada para inferencia en BF16: aproximadamente 18-20 GB, incluyendo overhead de activaciones y del codificador visual.
- GPU recomendadas: NVIDIA H100 o A100 para BF16 sin cuantizar; RTX 4090 (24 GB) puede alojar el modelo en BF16 con margen ajustado.
- En GPUs de consumo con menos de 24 GB sería necesaria cuantización a 8 bits o 4 bits, no documentada por el autor.
- Opciones de despliegue: vLLM o TGI para servido en producción; llama.cpp u Ollama si se generan versiones GGUF (no publicadas).
- Latencia y throughput: no disponibles; la evaluación se realizó en una H100 pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrafficSeek Ministral-3-8B SFT v4 | 8B | no disponible | Infracciones de trafico, vision contrafactual | Apache 2.0 | Hugging Face (0 descargas) |
| Ministral-3-8B-Instruct (base) | 8B | no disponible | VLM generalista | Apache 2.0 | Hugging Face (Mistral AI) |
| Qwen2.5-VL-7B | 7B | 128K | VLM generalista | Apache 2.0 | Hugging Face |
| Llama-3.2-11B-Vision | 11B | 128K | VLM generalista | Llama 3.2 Community | Hugging Face |

La comparación directa con los VLM generalistas no es del todo justa: TrafficSeek está especializado en un dominio estrecho y sus métricas no son comparables con benchmarks generales como MMMU. Frente al modelo base, la mejora en las tareas de tráfico es sustancial, pero no se han publicado resultados en benchmarks estándar de visión y lenguaje.

## Limitaciones y advertencias

- Modelo de nicho: su rendimiento fuera del dominio de tráfico y dashcam no está evaluado; el 52,5 % en DrivingVQA out-of-domain sugiere margen de mejora en generalización.
- La consistencia contrafactual de pares (0,4706) sigue siendo baja: en más de la mitad de los pares el modelo no mantiene una decisión coherente al cambiar una variable de la escena.
- El Macro-F1 en clips reales de YouTube es de 0,3369, lo que indica dificultad para clasificar correctamente todas las categorías de infracción en vídeo real.
- Riesgo de alucinación inherente a los VLM: puede describir objetos o maniobras no presentes en la imagen, especialmente en escenas con poca luz o ángulos inusuales.
- El entrenamiento se apoya en datos sintéticos de BeamNG; puede existir una brecha de dominio respecto a condiciones reales de iluminación, clima y calidad de cámara.
- Sesgos conocidos: no documentados por el autor; cabe esperar sesgos geográficos y de composición de los clips de YouTube empleados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 0 likes, sin validación externa.
- No se han publicado requisitos de contexto, idiomas soportados ni instrucciones de prompt; la integración en producción requeriría validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rolaficus/trafficseek-ministral3-8b-sft-v4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Write-up público: https://huggingface.co/spaces/Rolaficus/trafficseek-vlm-writeup
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/Rolaficus/trafficseek-v4-halo
- Framework Halo: https://huggingface.co/whitecircle/halo
