# StatsGary/depth-anything-v2-base-nyu-metric

## Resumen

El modelo `depth-anything-v2-base-nyu-metric`, publicado por StatsGary, es un ajuste fino de Depth Anything V2 Metric Indoor Base orientado a estimación de profundidad métrica en interiores. Parte del modelo base de Depth Anything (entrenado sobre entornos sintéticos de Hypersim) y lo refina con imágenes reales de NYU Depth V2 para que la salida de profundidad venga expresada directamente en metros.

Con 97,47 millones de parámetros y un tamaño de repositorio de 0,4 GB, el modelo está pensado como material didáctico dentro de la serie hug-and-tune (cuaderno 23). Su relevancia radica en que, pese a su tamaño moderado, mejora en AbsRel a referencias como ZoeDepth NYU y Depth Pro en el conjunto de test oficial de NYU Depth V2 (654 fotos), lo que lo convierte en una opción práctica para prototipos de percepción de profundidad en interiores.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, y es compatible con la librería transformers mediante el pipeline `depth-estimation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depth Anything V2 (encoder-decoder tipo DPT con backbone ViT; detalles internos exactos no disponibles) |
| Parametros totales | 97.470.785 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no textual) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp16; otras cuantizaciones no documentadas) |
| Idiomas soportados | No disponible (modelo de visión, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Depth Anything V2 Metric Indoor Base: una red de estimación de profundidad monocular con backbone ViT y cabecera de decodificación multi-escala, inicializada desde un modelo entrenado en datos sintéticos de interiores (Hypersim). No se dispone de detalle adicional sobre capas, atención o innovaciones internas en la información proporcionada.

El ajuste fino se realizó sobre NYU Depth V2 (`train-org/nyu-depth-v2-small`, 2.682 fotogramas de entrenamiento y 298 de validación reservados en bloque). Se usó ajuste completo con pérdida logarítmica invariante a escala (λ = 0,5), AdamW con tasa de aprendizaje 5e-06 para el encoder y 5e-05 para el decoder, planificación coseno, precisión fp16 y volteo horizontal. Batch de 4 y 8 épocas, eligiendo la época 7 por AbsRel en validación. Una auditoría de hash perceptual confirmó que ninguna foto de test tenía un fotograma de entrenamiento casi idéntico. El entrenamiento duró 33 minutos en una NVIDIA L4. No se menciona uso de RLHF ni DPO (no aplica a esta tarea).

## Capacidades

- Estimación de profundidad métrica monocular a partir de una sola imagen de interior, con salida en metros.
- Funciona mediante el pipeline `depth-estimation` de transformers, que devuelve un tensor de profundidades (`predicted_depth`).
- Rendimiento validado en el conjunto de test oficial de NYU Depth V2 (654 fotos) con métricas estándar (AbsRel, RMSE, δ < 1,25).
- Buen comportamiento por rangos de distancia: AbsRel de 0,084 entre 1-2 m, 0,060 entre 2-3 m, 0,066 entre 3-5 m y 0,099 entre 5-10 m (frente a 0,153 en 0-1 m).
- No se documentan capacidades de tool calling, agentes, generación de texto ni multilingüismo (no aplican a un modelo de visión).

## Casos de uso

- Reconstrucción 3D de interiores a partir de capturas por vídeo: el modelo predice profundidad en metros por fotograma, lo que permite fusionar mapas de profundidad y obtener nubes de puntos a escala real para visorización de viviendas o gemelos digitales.
- Robótica móvil de interior: el rango métrico (validado entre 0,001 y 10 m) permite a un robot estimar distancias a obstáculos cercanos y planificar la navegación sin calibración adicional de escala.
- Aplicaciones de accesibilidad para invidentes: a partir de una foto tomada con el móvil, el modelo devuelve distancias en metros que un sistema de avisos puede convertir en alertas ("obstáculo a 1,5 m").
- Realidad aumentada y colocación de muebles virtuales: la profundidad métrica permite situar objetos virtuales a escala coherente en una fotografía de una habitación.
- Medición aproximada de espacios para tasaciones o inventario inmobiliario: con una única imagen y la salida en metros, se pueden preestimar dimensiones de paredes u objetos.
- Prototipado e investigación educativa: el modelo sirve como ejemplo reproducible de ajuste fino de estimación de profundidad métrica (cuaderno hug-and-tune 23), útil en docencia y experimentación con datasets propio de tamaño reducido.
- Generación de mapas de profundidad para edición de imagen: filtros de desenfoque selectivo (bokeh) o efectos de profundidad de campo con control métrico real.

## Benchmarks y rendimiento

Resultados en el test oficial NYU Depth V2 (654 fotos), píxeles Kinect válidos entre 0,001 y 10 m dentro del recorte estándar Eigen:

| Modelo | AbsRel (menor mejor) | IC 95% | RMSE (m) | δ < 1,25 |
|---|---|---|---|---|
| Depth Anything V2 Metric Indoor Base ajustado en NYU (este modelo) | 0,074 | 0,071 a 0,077 | 0,295 | 0,955 |
| ZoeDepth NYU | 0,083 | 0,079 a 0,086 | 0,328 | 0,939 |
| ZoeDepth NYU + KITTI | 0,084 | 0,081 a 0,088 | 0,332 | 0,936 |
| Small ajustado en NYU (cuaderno 23, primera versión) | 0,086 | 0,083 a 0,090 | 0,326 | 0,934 |
| Depth Pro (Apple) | 0,099 | 0,095 a 0,103 | 0,388 | 0,918 |
| GLPN NYU | 0,105 | 0,100 a 0,109 | 0,390 | 0,901 |
| Depth Anything V2 Metric Indoor Large | 0,213 | 0,205 a 0,221 | 0,653 | 0,685 |
| Depth Anything V2 Metric Indoor Small | 0,218 | 0,208 a 0,228 | 0,650 | 0,669 |
| Depth Anything V2 Metric Indoor Base (punto de partida) | 0,220 | 0,211 a 0,229 | 0,660 | 0,663 |
| Mapa de profundidad medio (sin modelo) | 0,395 | 0,377 a 0,415 | 1,092 | 0,427 |

Desglose de AbsRel por distancia real (punto de partida frente a este modelo):

| Distancia | Porcentaje de píxeles | Punto de partida | Ours |
|---|---|---|---|
| 0-1 m | 3% | 0,386 | 0,153 |
| 1-2 m | 29% | 0,267 | 0,084 |
| 2-3 m | 35% | 0,193 | 0,060 |
| 3-5 m | 27% | 0,194 | 0,066 |
| 5-10 m | 7% | 0,188 | 0,099 |

Nota del autor: ZoeDepth y GLPN se entrenaron con NYU; los modelos métricos de Depth Anything y Depth Pro no.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 97,47 millones de parámetros en fp16 y tamaño de repo de 0,4 GB, el modelo cabe cómodamente en GPU de consumo (estimación orientativa de 2 a 4 GB en fp16 incluyendo activaciones, no confirmada en la información).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento se realizó en una NVIDIA L4 (33 minutos).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070 o superiores (inferencia; no se indican requisitos de cuantización).
- Opciones de despliegue: transformers (pipeline `depth-estimation`), safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no indicados para modelos de visión de esta arquitectura).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AbsRel NYU (menor mejor) | δ < 1,25 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Base ajustado NYU) | 97,47 M | No aplica (visión) | 0,074 | 0,955 | Apache 2.0 | Hub, transformers |
| ZoeDepth NYU | No disponible | No aplica (visión) | 0,083 | 0,939 | No disponible | Hub |
| Depth Pro (Apple) | No disponible | No aplica (visión) | 0,099 | 0,918 | No disponible | Hub |
| Depth Anything V2 Metric Indoor Base (original) | No disponible | No aplica (visión) | 0,220 | 0,663 | Apache 2.0 | Hub |

## Limitaciones y advertencias

- Modelo didáctico: el autor lo describe explícitamente como "teaching model"; la profundidad estimada es una inferencia aprendida, no una medición.
- Riesgo de errores en superficies reflectantes, cristales y habitaciones atípicas; no debe usarse en aplicaciones donde un error de distancia pueda causar daños.
- Rendimiento notablemente peor en el rango 0-1 m (AbsRel 0,153) frente a los rangos intermedios (0,060-0,084).
- No hay datos sobre sesgos conocidos ni sobre sesgo de dominio (entrenado en interiores tipo NYU; rendimiento en exteriores no documentado).
- Licencia Apache 2.0 permite uso comercial, pero el dataset base (NYU Depth V2 vía `train-org/nyu-depth-v2-small`) también es Apache 2.0 según la model card.
- No es un modelo multimodal: no procesa texto ni muestra capacidades lingüísticas; el campo de idiomas no es aplicable.
- No se documentan resultados fuera de NYU Depth V2; la generalización a otros sensores o cámaras no está validada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/StatsGary/depth-anything-v2-base-nyu-metric
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Indoor-Base-hf
- Dataset: https://huggingface.co/datasets/train-org/nyu-depth-v2-small
- Repositorio de la serie de tutoriales: https://github.com/StatsGary/hug-and-tune
- Referencia NYU Depth V2: Silberman et al., *Indoor Segmentation and Support Inference from RGBD Images*, ECCV 2012
- Referencia Depth Anything V2: Yang et al., 2024
