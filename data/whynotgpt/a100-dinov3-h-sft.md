# WhynotGPT/A100-Dinov3-H-SFT

## Resumen

A100-Dinov3-H-SFT es un modelo de estimación de pose de manos en primera persona (egocentric hand pose estimation) desarrollado por WhynotGPT. Se construye mediante fine-tuning supervisado (SFT) del encoder de DINOv3 ViT-H/16+ preentrenado por Meta, y produce joints 3D, vértices y parámetros MANO de ambas manos en coordenadas de cámara, a partir de secuencias RGB y, opcionalmente, profundidad alineada.

El modelo resuelve el problema de reconstruir la pose de las manos del usuario en vídeo egocéntrico (grabado desde la perspectiva del propio usuario, típico en gafas inteligentes y cámaras corporales), una tarea crítica para interfaces gestuales, realidad aumentada y análisis de actividad manual. Combina un backbone DINOv3 ViT-H/16+ con módulos de proyección, mezcla temporal (MoT), cabezas de predicción y un head de presencia, entrenados sobre un dataset propio (WhynotGPT/SFT) y evaluados en tres benchmarks egocéntricos: H2O, ARCTIC y EgoRenderer.

El repositorio es inusualmente grande (369,3 GB) porque contiene múltiples checkpoints completos de SFT (50K, 72.250, 90K y 100K pasos, más un histórico de 30K), cada uno con su propio paquete de inferencia. Se distribuye como pesos PyTorch, sin licencia declarada en la model card, y está orientado a inferencia offline por lotes con ventanas temporales de 8 frames (T=8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT (DINOv3 ViT-H/16+) con cabezas de proyección, MoT temporal, heads de pose y presence head |
| Parametros totales | no disponible (el repo contiene 900 tensores por checkpoint; no se declara el recuento total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal fija de T=8 frames; no es contexto de texto) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades linguisticas) |
| Licencia | no disponible (la model card remite a las condiciones de DINOv3 y MANO) |
| Formato de pesos | PyTorch (checkpoints completos por paso; cada paquete ~3,53 GB) |

## Arquitectura y entrenamiento

El modelo parte del encoder de DINOv3 ViT-H/16+ (`facebook/dinov3-vith16plus-pretrain-lvd1689m`) y solo transfiere `encoder.backbone`. El resto de componentes (proyección SFT, MoT temporal, heads de pose y presence head) se inicializan desde cero y se entrenan sobre el dataset WhynotGPT/SFT. La entrada es una secuencia de N=1..8 imágenes RGB (uint8, [N,H,W,3]) redimensionadas a 512×896 manteniendo la relación de aspecto, con matriz intrínseca pinhole opcional y mapa de profundidad Z alineado al eje óptico (uint16 mm o float m). No se aplica un segundo recorte de manos; la inferencia es bidireccional sobre la ventana T=8.

El entrenamiento se realizó por etapas hasta al menos 120K pasos, con checkpoints guardados en 5K, 30K, 50K, 72.250, 90K y 100K. La evaluación se hizo sobre un panel fijo de 72 clips (24 por cada uno de los tres datasets: H2O, ARCTIC y EgoRenderer) con T=8, comparando 18 pesos guardados entre 5K y 100K. Las métricas se reportan en milímetros y de forma separada por métrica (Abs MPJPE, Root MPJPE, PA-MPJPE, MPVPE), sin agregarlas en un único score. Los pesos de inferencia omiten optimizer y RNG, por lo que no permiten reanudar el entrenamiento AdamW tal cual.

## Capacidades

- Estimación de pose 3D de ambas manos en coordenadas de cámara, en metros.
- Predicción de joints y vértices de la malla MANO, junto con rotaciones MANO y parámetros de forma.
- Detección de presencia por mano (presence head) con umbrales calibrados por modalidad y por checkpoint.
- Procesamiento multimodal: RGB solo, RGB + intrínsecos K, y RGB + K + profundidad (solo H2O dispone de depth en la evaluación).
- Inferencia temporal sobre ventanas de hasta 8 frames con atención bidireccional.
- Soporte de secuencias de 1 a 8 imágenes por llamada.
- No dispone de generación de texto, tool calling, capacidades de agente, visión general ni audio.

## Casos de uso

- Interacción gestual en gafas inteligentes: el modelo reconstruye la pose de las manos del usuario a partir del flujo RGB de la cámara frontal, permitiendo reconocer gestos de pinza, agarre o señalamiento con joints 3D en metros y sin necesidad de marcadores.
- Captura de movimiento manual para animación: a partir de clips egocéntricos se obtienen rotaciones MANO y shape parameters directamente utilizables en pipelines de rigging, lo que evita el post-procesado de retargeting desde joints.
- Análisis de actividad en primera persona (cocina, montaje, cirugía): la combinación de pose de manos y presencia permite segmentar cuándo las manos están activas y qué manipulaciones se realizan, útil para etiquetado automático de datasets de egocentric video.
- Teleoperación de robots con demostraciones humanas: los joints en coordenadas de cámara y los parámetros MANO sirven como señal de retargeting para manos robóticas, con la ventaja de que el modelo funciona con una sola cámara RGB.
- Realidad aumentada y mixta: la estimación de pose de manos en tiempo de clip (ventanas de 8 frames, inferencia bidireccional offline) permite superponer objetos virtuales anclados a la mano del usuario en aplicaciones de visualización pregrabada o de baja latencia.
- Evaluación de ergonomía y rehabilitación: el modelo cuantifica la posición y orientación de las manos en grabaciones egocéntricas de tareas repetitivas, aportando métricas en milímetros comparables entre sesiones.
- Investigación en visión egocéntrica: sirve como baseline reproducible sobre H2O, ARCTIC y EgoRenderer, con checkpoints públicos y scripts de verificación que permiten replicar las métricas reportadas.

## Benchmarks y rendimiento

Resultados sobre el panel fijo de 72 clips (24 por dataset, T=8), en milímetros, menores es mejor. Media de los tres datasets:

| Checkpoint | Abs MPJPE | Root MPJPE | PA-MPJPE | MPVPE |
|---|---:|---:|---:|---:|
| 72.25K | 26.215 | 16.771 | 7.991 | 25.989 |
| 100K | 27.567 | 16.725 | 7.967 | 27.333 |
| 90K | 26.844 | 16.668 | 7.990 | 26.624 |
| 50K | 26.269 | 17.207 | 8.074 | 26.059 |

Desglose del checkpoint 100K por dataset:

| Dataset | Abs MPJPE | Root MPJPE | PA-MPJPE | MPVPE |
|---|---:|---:|---:|---:|
| H2O | 18.872 | 12.373 | 5.291 | 18.729 |
| ARCTIC | 30.363 | 19.778 | 10.245 | 29.975 |
| EgoRenderer | 33.466 | 18.024 | 8.364 | 33.295 |

El autor advierte que estos resultados provienen de un panel de desarrollo compartido y no constituyen un benchmark independiente; el entrenamiento continuaba hasta 120K en el momento de publicación.

## Requisitos de hardware

- Cada paquete de inferencia ocupa aproximadamente 3,53 GB en disco; el repo completo son 369,3 GB, por lo que conviene descargar solo el checkpoint deseado con `allow_patterns`.
- El backbone es un ViT-H/16+, por lo que se recomienda GPU con al menos 16-24 GB de VRAM para inferencia en fp32/fp16 sobre ventanas de 8 frames a 512×896; no se publican cifras exactas de VRAM.
- GPU recomendadas: A100 o H100 para lotes grandes y evaluación; RTX 4090 viable para inferencia de un único clip. No se documenta comportamiento en GPUs de gama media o consumer de menor VRAM.
- Despliegue: el paquete incluye `inference.py`, `smoke_test.py`, `requirements.txt` y configuración de modelo; requiere Python 3.11 y una build de PyTorch con CUDA acorde al driver. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto / ventana | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| A100-Dinov3-H-SFT | DINOv3 ViT-H/16+ | no disponible | T=8 frames | RGB, RGB+K, RGB+K+Depth | no disponible | Hugging Face (repo propio) |
| Modelos MANO egocéntricos tipo H2O baseline | no disponible | no disponible | variable | RGB / RGB-D | según paper original | research code |
| Otros fine-tunes de DINOv3 para pose | DINOv3 | no disponible | variable | RGB | según DINOv3 | Hugging Face |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El autor indica explícitamente que los resultados provienen de un panel de desarrollo compartido y no de un benchmark independiente; no deben interpretarse como rendimiento en test ciego.
- No se ha evaluado la generalización a cámaras con lente ojo de pez; el modelo asume intrínsecos pinhole de primera generación.
- Solo H2O incluye profundidad en la evaluación; el rendimiento con depth en otros dominios no está caracterizado.
- El head de presencia está calibrado sobre el mismo panel de desarrollo, con riesgo de sobreajuste del umbral.
- Los pesos publicados omiten optimizer y RNG, por lo que no permiten reanudar el entrenamiento AdamW original.
- La licencia no está declarada en la model card; el uso comercial queda sujeto a las condiciones de DINOv3 (Meta) y MANO, que el autor remite como aplicables.
- El repositorio es muy grande (369,3 GB); descargar el repo completo es costoso y no necesario para inferencia.
- No hay información sobre sesgos demográficos, de tono de piel o de condiciones de iluminación en el dataset de entrenamiento.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí de predicciones de pose plausibles pero incorrectas en oclusiones o manos fuera de cuadro, mitigado parcialmente por el head de presencia.
- No soporta texto, tool calling ni agentes; cualquier uso en pipelines conversacionales requiere un modelo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WhynotGPT/A100-Dinov3-H-SFT
- Modelo base DINOv3: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Dataset de SFT: https://huggingface.co/datasets/WhynotGPT/SFT
- Checkpoint 72.25K: https://huggingface.co/WhynotGPT/A100-Dinov3-H-SFT/tree/main/checkpoints/step_0072250
- Checkpoint 100K: https://huggingface.co/WhynotGPT/A100-Dinov3-H-SFT/tree/main/checkpoints/step_0100000
- Checkpoint 90K: https://huggingface.co/WhynotGPT/A100-Dinov3-H-SFT/tree/main/checkpoints/step_0090000
- Checkpoint 50K: https://huggingface.co/WhynotGPT/A100-Dinov3-H-SFT/tree/main/checkpoints/step_0050000
- Notas del checkpoint histórico 30K: https://huggingface.co/WhynotGPT/A100-Dinov3-H-SFT/blob/main/historical_30K.md
- Métricas completas (CSV): https://huggingface.co/WhynotGPT/A100-Dinov3-H-SFT/blob/main/evaluation/20261030/metrics.csv
- Resumen JSON: https://huggingface.co/WhynotGPT/A100-Dinov3-H-SFT/blob/main/evaluation/20261030/summary.json
- Resumen en chino: https://huggingface.co/WhynotGPT/A100-Dinov3-H-SFT/blob/main/evaluation/20261030/README_ZH.md
- Curvas de entrenamiento (PNG): https://huggingface.co/WhynotGPT/A100-Dinov3-H-SFT/blob/main/evaluation/20261030/trends.png
- Curvas de entrenamiento (PDF): https://huggingface.co/WhynotGPT/A100-Dinov3-H-SFT/blob/main/evaluation/20261030/trends.pdf
