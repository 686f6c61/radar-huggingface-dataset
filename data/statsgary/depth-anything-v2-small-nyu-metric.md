# StatsGary/depth-anything-v2-small-nyu-metric

## Resumen

`StatsGary/depth-anything-v2-small-nyu-metric` es un modelo de estimación de profundidad métrica para interiores, obtenido mediante ajuste fino del modelo base Depth Anything V2 Metric Indoor Small (desarrollado por el equipo de Depth Anything, Yang et al., 2024) sobre el conjunto de datos NYU Depth V2. Lo publica el usuario StatsGary como parte de la serie de tutoriales hug-and-tune (cuaderno 23). El modelo recibe una única fotografía RGB de interior y devuelve un mapa de profundidad expresado en metros.

La relevancia de este modelo radica en que demuestra cómo un ajuste fino ligero (36 minutos en una Tesla T4) sobre datos reales de interior puede transformar un modelo entrenado en entornos sintéticos (Hypersim) en un estimador métrico competitivo en escenas reales. Con 24,78 millones de parámetros y licencia Apache 2.0, es un modelo pequeño, desplegable en GPU de consumo, pensado como material didáctico y como punto de partida para tareas de reconstrucción 3D, robótica de interior o realidad aumentada.

Es importante señalar que el propio autor lo describe como un "modelo docente" (teaching model): la profundidad estimada a partir de una sola foto es una conjetura aprendida y puede fallar en espejos, cristales y habitaciones atípicas, por lo que no debe emplearse en aplicaciones donde un error de distancia pueda causar daños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depth Anything V2 (encoder-decoder tipo DPT con backbone ViT-S) |
| Parametros totales | 24.785.089 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen) |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Depth Anything V2, un transformer de visión con backbone ViT-Small y cabecera de estimación de profundidad de tipo DPT (Dense Prediction Transformer), que produce un mapa de profundidad denso a partir de una imagen RGB. El modelo base, Depth Anything V2 Metric Indoor Small, fue entrenado con datos sintéticos de Hypersim (habitaciones interiores generadas) y predice profundidad métrica en metros.

El ajuste fino se realizó con entrenamiento completo (full fine-tuning) usando la pérdida logarítmica invariante a escala (scale-invariant log loss) con λ = 0,5, optimizador AdamW, learning rate de 5e-06 para el encoder y 5e-05 para el decoder, programación coseno, precisión fp16 y volteos horizontales como aumento de datos. Se usó un tamaño de lote de 4 durante 8 épocas, seleccionando la mejor época (la 6) por AbsRel sobre 298 fotogramas de validación reservados como bloque. El conjunto de entrenamiento consta de 2.682 fotogramas de NYU Depth V2. Una auditoría con hash perceptual confirmó que ningún fotograma de test tenía una imagen de entrenamiento casi idéntica. El entrenamiento completo llevó 36 minutos en una Tesla T4.

## Capacidades

- Estimación de profundidad métrica densa a partir de una sola imagen RGB de interior, con salida en metros.
- Generación de mapas de profundidad por píxel (tensor `predicted_depth`).
- Integración directa con la librería `transformers` mediante el pipeline `depth-estimation`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni agentes: es exclusivamente un modelo de visión para profundidad.
- No soporta múltiples idiomas ni entrada de texto; su única modalidad de entrada es imagen.

## Casos de uso

- Reconstrucción 3D de interiores: a partir de una foto de una habitación, el modelo genera un mapa de profundidad métrico que puede proyectarse a una nube de puntos para reconstruir la geometría de la escena, útil en visores de realidad aumentada o gemelos digitales de viviendas.
- Robótica móvil de interior: un robot con una cámara monocular puede estimar distancias a obstáculos y paredes en metros para planificación de trayectorias en pasillos y habitaciones, aprovechando que el modelo cabe en GPU de consumo.
- Realidad aumentada en dispositivos: la profundidad métrica permite colocar objetos virtuales a distancias físicamente coherentes en escenas interiores capturadas con una sola cámara.
- Medición aproximada de espacios: estimación de distancias a muebles y paredes en fotografías de inmuebles para inventario o tasación preliminar, siempre con validación humana dada la naturaleza aproximada de la predicción.
- Automatización de interiores y diseño: segmentación de planos de profundidad para separar primer plano y fondo en composiciones fotográficas o para generar efectos de desenfoque realistas.
- Material didáctico y formación: el modelo sirve como ejemplo reproducible de ajuste fino de un modelo de profundidad en `transformers`, con código y resultados documentados, para cursos de visión por computador.
- Investigación en estimación monocular de profundidad: punto de partida para experimentos de fine-tuning sobre otros datasets de interior o para comparar estrategias de entrenamiento (pérdidas, aumentos, selección de época).

## Benchmarks y rendimiento

Resultados sobre el conjunto de test oficial de NYU Depth V2 (654 fotos), píxeles Kinect válidos entre 0,001 y 10 m dentro del recorte Eigen estándar, evaluados con el mismo código para todos los modelos, con intervalos de confianza del 95 % por bootstrap sobre fotos:

| Modelo | AbsRel (menor es mejor) | IC 95 % | RMSE (m) | δ < 1,25 |
|---|---|---|---|---|
| ZoeDepth NYU | 0,083 | 0,079 a 0,086 | 0,328 | 0,939 |
| ZoeDepth NYU + KITTI | 0,084 | 0,081 a 0,088 | 0,332 | 0,936 |
| Depth Anything V2 Metric Indoor Small ajustado en NYU (este modelo) | 0,086 | 0,083 a 0,090 | 0,326 | 0,934 |
| Depth Pro (Apple) | 0,099 | 0,095 a 0,103 | 0,388 | 0,918 |
| GLPN NYU | 0,105 | 0,100 a 0,109 | 0,390 | 0,901 |
| Depth Anything V2 Metric Indoor Large | 0,213 | 0,205 a 0,221 | 0,653 | 0,685 |
| Depth Anything V2 Metric Indoor Small (punto de partida) | 0,218 | 0,208 a 0,228 | 0,650 | 0,669 |
| Depth Anything V2 Metric Indoor Base | 0,220 | 0,211 a 0,229 | 0,660 | 0,663 |
| Mapa de profundidad medio (sin modelo) | 0,395 | 0,377 a 0,415 | 1,092 | 0,427 |

AbsRel por distancia real:

| Distancia | Proporción de píxeles | Punto de partida | Este modelo |
|---|---|---|---|
| 0-1 m | 3 % | 0,472 | 0,210 |
| 1-2 m | 29 % | 0,279 | 0,102 |
| 2-3 m | 35 % | 0,179 | 0,069 |
| 3-5 m | 27 % | 0,180 | 0,072 |
| 5-10 m | 7 % | 0,195 | 0,109 |

Notas: no supera al mejor modelo del Hub evaluado (ZoeDepth NYU) en AbsRel (+0,003, IC 95 % +0,001 a +0,006). Frente a su punto de partida, mejora AbsRel en -0,132 (IC 95 % -0,141 a -0,123) y δ < 1,25 en +0,265 (IC 95 % +0,242 a +0,287). ZoeDepth y GLPN fueron entrenados en NYU; los modelos Depth Anything métricos y Depth Pro no.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB en safetensors (24,78 M de parámetros), por lo que la inferencia en fp16 requiere menos de 1 GB de VRAM; el pico real dependerá de la resolución de la imagen de entrada.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento se realizó en una Tesla T4, y la inferencia funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con al menos 2-4 GB de VRAM; también puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: pipeline `depth-estimation` de `transformers`, servidores compatibles con endpoints de Hugging Face; no se documentan despliegues con vLLM, llama.cpp ni Ollama (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | AbsRel en NYU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Depth Anything V2 Metric Indoor Small ajustado en NYU) | 24,78 M | Imagen RGB | 0,086 | Apache 2.0 | Hugging Face |
| Depth Anything V2 Metric Indoor Small (base) | no disponible | Imagen RGB | 0,218 | Apache 2.0 | Hugging Face |
| Depth Anything V2 Metric Indoor Large | no disponible | Imagen RGB | 0,213 | Apache 2.0 | Hugging Face |
| ZoeDepth NYU | no disponible | Imagen RGB | 0,083 | no disponible | Hugging Face |
| Depth Pro (Apple) | no disponible | Imagen RGB | 0,099 | no disponible | no disponible |
| GLPN NYU | no disponible | Imagen RGB | 0,105 | no disponible | Hugging Face |

El ajuste fino sobre NYU mejora drásticamente al modelo base (AbsRel de 0,218 a 0,086) y lo sitúa en el mismo orden que ZoeDepth NYU, aunque ligeramente por detrás en AbsRel y con un RMSE ligeramente mejor (0,326 frente a 0,328 m). Los modelos Depth Anything Large y Base sin ajuste en NYU rinden mucho peor en este benchmark.

## Limitaciones y advertencias

- Naturaleza aproximada: la profundidad a partir de una sola foto es una estimación aprendida; puede fallar en espejos, cristales, superficies reflectantes y habitaciones atípicas.
- Advertencia de seguridad explícita del autor: no usar en aplicaciones donde una distancia incorrecta pueda causar daño a personas.
- Sesgo de dominio: entrenado con datos de interior de NYU Depth V2; su rendimiento en exteriores o escenas no representativas no está garantizado.
- No supera al mejor modelo evaluado (ZoeDepth NYU) en AbsRel; conviene tenerlo en cuenta si la precisión es crítica.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Modelo de tutorial: el autor lo publica como material didáctico, sin garantías de robustez en producción.
- Sin soporte de texto ni multilingüe: es un modelo puramente visual.
- Riesgo de alucinación geométrica: puede generar estructuras de profundidad plausibles pero incorrectas en regiones ocluidas o con poca textura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/depth-anything-v2-small-nyu-metric
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Indoor-Small-hf
- Dataset de entrenamiento: https://huggingface.co/datasets/train-org/nyu-depth-v2-small
- Serie de tutoriales hug-and-tune: https://github.com/StatsGary/hug-and-tune
