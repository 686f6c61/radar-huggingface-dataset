# skahessay/squash-ball-s

## Resumen

squash-ball-s es un modelo de visión por computador de dominio muy específico: la detección de la pelota de squash en vídeo de partidos grabado desde detrás del muro trasero. Lo desarrolla el autor independiente skahessay como componente del proyecto RallyIQ, un sistema de análisis de partidos en dispositivo. El modelo resuelve un problema concreto: en vídeo 1080p desde el cristal trasero, una pelota de squash de 40 mm ocupa tan solo entre 3 y 8 píxeles y a menudo aparece como una estela borrosa, lo que la hace indistinguible de zapatillas, bisagras o marcas en la pared si se analiza un único fotograma.

La propuesta técnica es un modelo temporal de tres fotogramas consecutivos (t-1, t, t+1) que explota el movimiento para separar la pelota del fondo estático. Con 0,34 millones de parámetros y aproximadamente 1,4 MB, es un modelo extremadamente ligero, pensado para inferencia en dispositivo (iOS vía Core ML, Android y web vía ONNX Runtime).

Es relevante para desarrolladores de analítica deportiva de bajo coste y para quienes necesitan un detector de objetos pequeños y móviles en vídeo con restricciones severas de cómputo. Se distribuye con licencia Apache-2.0 y pesos en safetensors, ONNX y Core ML, lo que facilita su integración en pipelines heterogéneos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN con encoder de bloques residuales invertidos (stride 32) y decoder de pirámide de características hasta stride 2; entrada temporal de 3 fotogramas RGB concatenados |
| Parámetros totales | 347.601 (0,34 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; ventana temporal de 3 fotogramas) |
| Tipos de cuantización | float16 (Core ML), float32 (ONNX y PyTorch); no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (opset 17), Core ML (.mlpackage) |

## Arquitectura y entrenamiento

La red (`ball_net.py`) es una CNN puramente convolucional de tipo encoder-decoder. El encoder usa bloques residuales invertidos que reducen la resolución hasta stride 32; el decoder es una pirámide de características que vuelve a stride 2 y produce un mapa de calor de una sola canal de `272 × 480` con probabilidades en `0…1`. La entrada es un tensor `[N, 9, 544, 960]` en float32 (tres fotogramas RGB concatenados por canal) o tres entradas de imagen separadas en Core ML. La decodificación aplica un ajuste de log-parábola sobre la celda pico y sus vecinas para obtener la posición subpíxel, con umbral de confianza por defecto de 0,5 (o 0,6 para reducir falsos positivos).

El entrenamiento es desde cero, sin pesos preentrenados ni modelos de terceros (clean-room, Apache-2.0). Se usó Quality Focal Loss con objetivo continuo y normalización por pico (`neg_weight=2.0`) sobre pelotas sintéticas de 40 mm simuladas en coordenadas 3D de la pista (gravedad, resistencia del aire, rebotes en pared y suelo, desenfoque de movimiento por exposición, neblina del cristal y desenfoque de lente), proyectadas mediante la cámara calibrada de cada grabación sobre fotogramas reales de 7 grabaciones de entrenamiento. Las pelotas reales no etiquetadas en los fotogramas de fondo se detectan como candidatos de movimiento temporal y se enmascaran en la pérdida, de modo que no se enseñan ni como fondo ni como pseudoetiquetas. No se distribuye material de vídeo ni etiquetas con el modelo.

## Capacidades

- Detección de la posición de la pelota de squash en vídeo de partido mediante mapa de calor por píxel.
- Discriminación de la pelota frente a elementos estáticos del fondo (zapatillas, bisagras, marcas) gracias a la información de movimiento de tres fotogramas.
- Manejo de estelas borrosas por movimiento y de la neblina del cristal trasero.
- Salida con confianza por detección y posición subpíxel refinada.
- Exportación a Core ML (iOS 17+, macOS), ONNX Runtime (Android, web, Windows, Linux) y PyTorch.
- Inferencia en dispositivo con latencia de aproximadamente 6 ms por fotograma en Apple Silicon (Core ML float16).
- No detecta ni identifica personas; se limita a la pelota.
- No dispone de tool calling, agentes, capacidades multilingües ni modo de razonamiento (no es un modelo de lenguaje).

## Casos de uso

- Analítica de partidos de squash en dispositivo: el modelo se ejecuta junto a `squash-court-keypoint-s` para reconstruir la trayectoria de la pelota y calcular estadísticas de rally en el propio iPhone o Mac, sin subir vídeo a la nube, gracias a sus 1,4 MB y 6 ms/fotograma.
- Etiquetado automático de vídeo de entrenamiento: procesar grabaciones de 30–60 fps desde el cristal trasero para generar trayectorias de pelota que alimenten visores de repetición o mapas de calor de posición.
- Detección de botes en el suelo y contactos con la raqueta: útil para segmentar rallies, aunque con recall limitado en esas fases (70 % y 50 % respectivamente), por lo que conviene combinarlo con heurísticas temporales.
- Aplicaciones móviles de arbitraje asistido o de análisis en directo: el formato Core ML permite integrarlo en una app iOS que muestre la posición de la pelota en tiempo real sobre el vídeo.
- Investigación en visión de objetos pequeños y móviles: el modelo sirve como referencia reproducible de detector temporal de 3 fotogramas entrenado con datos sintéticos, con pesos en safetensors y código de red independiente (`ball_net.py`).
- Despliegue en web o Android mediante ONNX Runtime: el `model.onnx` (opset 17, float32) permite análisis por lotes en servidores Linux o en el navegador, con coincidencia verificada de 0,00 px respecto a PyTorch.
- Control de calidad de retransmisiones: detectar si la pelota aparece o desaparece de forma anómala en un plano fijo para señalar posibles fallos de cámara o de iluminación.

## Benchmarks y rendimiento

Evaluación sobre 183 fotogramas puntuados (92 con pelota visible, 91 sin pelota u ocluida; 91 fotogramas inciertos excluidos) en 5 grabaciones y 5 pistas. Distancias en píxeles equivalentes a 1080p.

| Split | Umbral | Recall@5 | Precision@5 | Tasa de falsos positivos | Error mediano |
|---|---|---|---|---|---|
| Pista no vista en entrenamiento | 0,50 | 71,4 % | 83,3 % | 7,5 % | 1,1 px |
| Pista no vista en entrenamiento | 0,60 | 71,4 % | 88,2 % | 4,5 % | 1,1 px |
| Pistas vistas (ventanas temporales reservadas) | 0,50 | 94,0 % | 95,9 % | 4,2 % | 1,0 px |
| Pistas vistas (ventanas temporales reservadas) | 0,60 | 92,0 % | 97,9 % | 0,0 % | 1,0 px |

Por fase del rally (todos los fotogramas puntuados, umbral 0,50):

| Fase | Recall@5 | Precision@5 |
|---|---|---|
| Vuelo | 88,1 % | 97,4 % |
| Estelas borrosas | 90,0 % | 94,7 % |
| Pared frontal / lateral | 100 % | 100 % |
| Bote en el suelo | 70,0 % | 100 % |
| Contacto con raqueta | 50,0 % | 100 % |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 50 MB en float32 y alrededor de 25 MB en float16; el modelo de 0,34 M de parámetros ocupa aproximadamente 1,4 MB en disco.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en Neural Engine de Apple. En Apple Silicon, Core ML float16 reporta unos 6 ms por fotograma.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna; también en iPhone y iPad con iOS 17 o superior.
- Opciones de despliegue: Core ML (iOS 17+, macOS), ONNX Runtime (Android, web, Windows, Linux), PyTorch con safetensors.
- Latencia y throughput: 6 ms/fotograma en Apple Silicon vía Core ML; no se documentan cifras para ONNX Runtime ni para CPU x86.
- Memoria: al procesar lotes de tres fotogramas de 544 × 960 en float32, el tensor de entrada ocupa unos 6,3 MB por muestra.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros detectores de pelota de squash en la información proporcionada. Como referencia de categoría, se puede contrastar con detectores genéricos de objetos pequeños (por ejemplo, variantes de YOLO o TrackNet para tenis), pero no se han encontrado datos numéricos comparables en la documentación del modelo.

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| squash-ball-s | 0,34 M | 3 fotogramas 544 × 960 | Apache-2.0 | Hugging Face (Core ML, ONNX, safetensors) |
| Alternativas de detección de pelota | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Diseñado para cámaras fijas detrás del muro trasero (a través del cristal o desde arriba) a 30–60 fps; cámaras en mano o en movimiento provocan falsos positivos por movimiento del fondo.
- Las pelotas muertas o que ruedan muy despacio por el suelo suelen no detectarse, porque el modelo depende del movimiento entre tres fotogramas.
- La evaluación se hizo sobre un conjunto etiquetado pequeño (5 pistas); los números deben considerarse indicativos hasta probar en más instalaciones y condiciones de iluminación.
- Recall bajo en contacto con raqueta (50 %) y bote en el suelo (70 %), fases en las que conviene complementar con otras señales.
- No detecta ni identifica personas; no debe usarse para reconocimiento de individuos.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos en fondos con movimiento (por ejemplo, público o cortinas).
- Licencia Apache-2.0 permite uso comercial, pero el nombre e icono de RallyIQ no están cubiertos por la licencia.
- No se distribuyen vídeos, fotogramas ni etiquetas con el modelo, lo que limita la reproducibilidad exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skahessay/squash-ball-s
- Repositorio RallyIQ: https://github.com/samuelkahessay/rallyiq
- Modelo de keypoints de pista: https://huggingface.co/skahessay/squash-court-keypoint-s
