# stratus-labs/radiance-sen1floods11-v1

## Resumen

Radiance SEN1Floods11 v1 es un modelo de segmentación binaria de agua de inundación sobre imágenes SAR de Sentinel-1, desarrollado por Stratus Labs. Se obtiene por ajuste fino del backbone ViT-B/16 de Radiance MAE Base v1 (preentrenado con masked autoencoder sobre SSL4EO-S12) y una cabeza de upsampling convolucional ligera, sobre el split etiquetado manualmente de SEN1Floods11 v1.1. El modelo resuelve un problema operativo concreto: convertir pares VV+VH en dB de Sentinel-1 GRD en máscaras de agua por píxel, sin depender de Sentinel-2 ni de datos auxiliares.

La relevancia de esta versión (v2, publicada el 2026-09-06) es que sustituye a una v1 defectuosa cuyos pesos sufrían un bug de ordenación de parches antes de la cabeza de segmentación: el modelo v1 solo aprendía la fracción de inundación por recorte y producía mapas espacialmente planos con inferencia no determinista. La v2 corrige la cabeza, es determinista y reporta evaluaciones con distribuciones por chip en los splits de test y Bolivia.

El modelo es deliberadamente pequeño y especializado: ViT-B, 2 canales de entrada, recortes de 224 × 224, 252 chips de entrenamiento y licencia CC-BY-4.0. No compite en IoU con sistemas multimodales que fusionan Sentinel-1, Sentinel-2 y DEM, pero ofrece un punto de partida reproducible, ligero y desplegable en hardware modesto para cartografía de inundaciones basada solo en radar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (masked autoencoder) con cabeza de segmentacion ConvTranspose de 4 etapas |
| Parametros totales | no disponible (backbone ViT-B/16 mas cabeza de ~3,55 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 224 × 224 px, 2 canales (VV + VH) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no aplica (modelo de vision, sin salida de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`.pt`); repositorio de 0,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Radiance MAE Base v1, un ViT-B/16 preentrenado durante 100 épocas con masked autoencoder sobre SSL4EO-S12. Sobre ese backbone se añade una cabeza de upsampling de cuatro etapas ConvTranspose con reducción 768 → 256 → 128 → 64 → 32 → 1, unos 3,55 M de parámetros, que opera sobre tokens de parche en orden ráster. La entrada son dos canales de Sentinel-1 GRD (VV y VH) normalizados en dB y recortados a 224 × 224.

El ajuste fino usa el split etiquetado manualmente de SEN1Floods11 v1.1: 252 chips de entrenamiento y 89 de validación; los splits de test (90 chips) y Bolivia (15 chips) no se tocan hasta la evaluación. La v2 corrige el bug de la v1, en el que `random_masking` del MAE devolvía tokens desordenados incluso con `mask_ratio = 0` y la cabeza nunca los reordenaba, lo que degradaba el modelo a un clasificador de fracción de inundación por recorte. La inferencia es determinista (misma entrada dos veces: diferencia máxima 8e-5). No se documenta RLHF, DPO ni decodificación especulativa, por tratarse de un modelo de visión.

## Capacidades

- Segmentación binaria de agua de inundación por píxel a partir de pares Sentinel-1 VV+VH en dB.
- Funcionamiento exclusivo con radar: no requiere Sentinel-2, DEM ni datos ópticos, lo que permite operar de noche y con cobertura nubosa.
- Inferencia determinista, apta para pipelines reproducibles y auditoría.
- Evaluación documentada con ventana deslizante de tile completo (512 × 512, ventanas de 224 con stride 112, promediado de probabilidades) y con recorte central de 224 (protocolo histórico).
- Punto de operación recomendado con umbral 0,25, orientado a maximizar recall de inundaciones pequeñas bajo un presupuesto declarado de falsos positivos.
- Evaluación fuera de región en el split Bolivia, que indica cierta transferibilidad geográfica.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de segmentación.

## Casos de uso

- Cartografía operativa de inundaciones a escala regional: aplicar ventana deslizante sobre tiles Sentinel-1 de 512 × 512 y agregar las máscaras resultantes para generar mapas de extensión de agua en emergencias, con la ventaja de operar solo con radar y sin depender de la nubosidad.
- Monitorización de crecidas en cuencas con series temporales: procesar pasadas Sentinel-1 sucesivas y comparar máscaras para detectar expansión de agua, usando el umbral 0,25 si el coste de omitir una inundación supera el de un falso positivo pequeño.
- Triaje rápido en centros de emergencia: desplegar el modelo en GPU de consumo para preclasificar tiles y priorizar la revisión humana de las zonas con mayor superficie inundada detectada.
- Validación y control de calidad de productos de inundación existentes: usar las predicciones como referencia independiente basada en SAR para detectar discrepancias en mapas generados por otras fuentes.
- Investigación en teledetección: servir como baseline reproducible y ligero (ViT-B, 252 chips) para experimentos de segmentación SAR, con pesos y receta publicados y evaluación determinista.
- Evaluación de transferibilidad geográfica: emplear el split Bolivia y el análisis por fracción de inundación por chip para estudiar el comportamiento del modelo en regiones no vistas durante el entrenamiento.
- Docencia y prototipado: el tamaño reducido del repositorio (0,9 GB) y la licencia CC-BY-4.0 facilitan su uso en cursos y pruebas de concepto de segmentación semántica sobre imágenes radar.

## Benchmarks y rendimiento

Resultados del protocolo de recorte central de 224 × 224 (umbral 0,5, nodata enmascarado), IoU de la clase inundación agrupada por píxel:

| Split | Chips | Flood IoU | Precision | Recall | F1 |
|---|---|---|---|---|---|
| val (solo selección) | 89 | 0,615 | 0,79 | 0,73 | 0,76 |
| test | 90 | 0,598 | 0,80 | 0,71 | 0,75 |
| bolivia (fuera de región) | 15 | 0,651 | 0,82 | 0,76 | 0,79 |

Una segunda semilla de la misma receta da val 0,603 / test 0,594 / bolivia 0,618; el test es estable a ±0,005 y Bolivia, con 15 chips, debe leerse con la segunda cifra decimal como ruido.

Protocolo de ventana deslizante sobre tile completo (recomendado para operación):

| Test, tile completo | Flood IoU | Recall | Precision | Recall en agua pequeña | Área de falsos positivos en tiles sin agua |
|---|---|---|---|---|---|
| umbral 0,50 | 0,629 | 0,736 | 0,812 | 0,505 | 0,10 % |
| umbral 0,25 | 0,622 | 0,785 | 0,750 | 0,584 | 0,18 % |

IoU por chip según la fracción de inundación del recorte (test):

| Fracción de inundación | n | IoU mediana | IoU media |
|---|---|---|---|
| sin inundación | 17 | 0,00 | 0,00 |
| < 1 % | 23 | 0,00 | 0,03 |
| 1–10 % | 30 | 0,35 | 0,28 |
| 10–50 % | 9 | 0,66 | 0,59 |
| ≥ 50 % | 11 | 0,75 | 0,62 |

La mediana de IoU sobre los 51 chips de test con al menos un 1 % de inundación es 0,39. El autor sitúa el SOTA publicado en 0,60–0,75 de IoU con backbones mayores y fusión Sentinel-1 + Sentinel-2 + DEM, y reconoce que la brecha es real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del backbone (ViT-B/16) y la entrada de 224 × 224, la inferencia en FP32 debería caber holgadamente en GPUs de consumo, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo es lo bastante pequeño para GPUs de consumo tipo RTX 4090, pero no se documenta un mínimo oficial.
- Cabe en GPU de consumo: probablemente sí por tamaño de parámetros, si bien no hay confirmación del autor.
- Opciones de despliegue: pesos en PyTorch (`.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación visual. El despliegue requeriría un script de inferencia propio con ventana deslizante.
- Latencia y throughput: no disponibles. La inferencia es determinista, con diferencia máxima de 8e-5 entre dos ejecuciones de la misma entrada.

## Comparativa con modelos similares

| Modelo | Tarea | Backbone | Entradas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Radiance SEN1Floods11 v1 (este) | Segmentación de inundación | ViT-B/16 MAE + cabeza ConvTranspose | S1 VV+VH | 224 × 224 (ventana sobre tiles 512) | CC-BY-4.0 | Hugging Face |
| SOTA publicado citado por el autor | Segmentación de inundación | Backbones mayores | S1 + S2 + DEM | Tile completo | no disponible | no disponible |
| Alternativas concretas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor no identifica por nombre los sistemas SOTA con los que se compara; solo indica que reportan 0,60–0,75 de IoU con fusión multimodal y backbones mayores. No se dispone de una comparativa nominal con otros modelos de segmentación SAR en la información proporcionada.

## Limitaciones y advertencias

- Los pesos de la v1 publicados originalmente son defectuosos: solo se conservan en `legacy/v1_degenerate_best.pt` por reproducibilidad y no deben usarse. Hay que asegurarse de cargar la v2.
- El modelo segmenta bien inundaciones que cubren más de unos pocos puntos porcentuales del recorte y falla en la mayoría de las que ocupan menos del 1 %: la mediana de IoU en chips con menos del 1 % de agua es 0,00.
- En objetivos muy pequeños se degrada la precisión, lo que hunde el IoU por chip aunque el recall de píxeles de agua pequeña sea apreciable (0,584 con umbral 0,25).
- El protocolo de recorte central solo ve el 19 % de cada tile y subestima el modelo en unos tres puntos de IoU; para uso operativo debe emplearse ventana deslizante sobre tile completo.
- El umbral 0,5 no es óptimo para ningún caso: la validación alcanza su máximo de IoU en 0,40 y el punto recomendado para operación es 0,25.
- El split Bolivia tiene solo 15 chips; su segunda cifra decimal es ruido y no debe usarse para comparaciones finas.
- El modelo es solo Sentinel-1, sin fusión con Sentinel-2 ni DEM, y usa un backbone ViT-B con cabeza ligera y 252 chips de entrenamiento; la brecha frente al SOTA publicado es real.
- No se documentan sesgos demográficos ni sociales por tratarse de un modelo de teledetección, pero sí existe riesgo de error sistemático en regiones, tipos de cuerpo de agua o condiciones radar poco representadas en el conjunto de entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos de la licencia y citar adecuadamente el modelo y el dataset.
- Antes de usarlo en producción conviene declarar un presupuesto de falsos positivos y seleccionar el umbral en validación, tal como hace el autor, en lugar de asumir 0,5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stratus-labs/radiance-sen1floods11-v1
- Modelo base: https://huggingface.co/stratus-labs/radiance-mae-base-v1
- Dataset SEN1Floods11 (split etiquetado): https://github.com/cloudtostreet/Sen1Floods11
- Dataset en Hugging Face: https://huggingface.co/datasets/blumenstiel/Sen1Floods11
- Figura de chips de test: `test_chips.png` en el repositorio del modelo
