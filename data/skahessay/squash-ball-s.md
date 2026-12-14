# skahessay/squash-ball-s

## Resumen

squash-ball-s es un modelo de visión por computador de tamano muy reducido (0,34 millones de parámetros, aproximadamente 1,4 MB) disenado para detectar una pelota de squash de 40 mm en vídeo de partidos grabado desde detrás de la pared trasera. Lo desarrolla el autor skahessay como parte del proyecto RallyIQ y se distribuye con licencia Apache-2.0. El modelo resuelve un problema concreto: en grabaciones a 1080p desde el cristal trasero, la pelota ocupa entre 3 y 8 píxeles y suele aparecer como una estela borrosa, lo que dificulta distinguirla de zapatillas, bisagras o marcas en la pared.

La innovación clave es el uso de tres fotogramas consecutivos (t-1, t, t+1) como entrada, lo que permite separar el movimiento de la pelota del fondo estático. La arquitectura es una red de tipo encoder-decoder con encoder de residuales invertidos hasta stride 32 y decoder de pirámide de características hasta stride 2, que produce un mapa de calor de probabilidades. Se exporta a Core ML (iOS 17+, macOS, float16), ONNX Runtime (opset 17, float32) y PyTorch (safetensors).

Es relevante ahora porque demuestra que un modelo de menos de 1,5 MB puede realizar seguimiento de objetos pequenos y rápidos en condiciones difíciles con precisión subpíxel (error mediano de 1,1 píxeles en cancha no vista), habilitando análisis de partidos en dispositivo sin conexión. No obstante, el desarrollo se ha trasladado al modelo SquashKit y esta página se mantiene solo por compatibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con residuales invertidos (inverted-residual) y pirámide de características; entrada temporal de 3 fotogramas |
| Parametros totales | 347.601 (0,34 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | float16 (Core ML), float32 (ONNX); no se documentan otras |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (opset 17), Core ML (.mlpackage) |

## Arquitectura y entrenamiento

El modelo es una red convolucional encoder-decoder. El encoder emplea bloques de residuales invertidos y reduce la resolución hasta stride 32; el decoder, con estructura de pirámide de características, recupera hasta stride 2 y genera un mapa de calor de una sola canal con probabilidades en el rango 0-1. La entrada son tres fotogramas RGB consecutivos concatenados por el eje de canales en ONNX/PyTorch ([N, 9, 544, 960]) o tres imágenes RGB independientes en Core ML. La salida es un heatmap de [N, 1, 272, 480].

El entrenamiento se realizó desde cero (clean-room, sin pesos preentrenados ni modelos de terceros) con pérdida Quality Focal Loss de objetivo continuo y normalización por pico (neg_weight=2.0). Los datos de entrenamiento son pelotas de squash sintéticas de 40 mm simuladas en coordenadas 3D de la cancha (gravedad, resistencia del aire, rebotes en pared y suelo, desenfoque de movimiento por exposición, neblina del cristal y desenfoque de lente), proyectadas mediante la cámara calibrada de cada grabación sobre fotogramas reales de 7 grabaciones de partidos. Las pelotas reales no etiquetadas en los fotogramas de fondo se detectan mediante candidatos de movimiento temporal y se enmascaran en la pérdida para no ensenarlas ni como fondo ni como pseudoetiquetas. No se distribuyen imágenes ni etiquetas con el modelo.

La decodificación emplea un ajuste de log-parábola a través de las celdas vecinas en cada eje para refinar la posición del pico, y luego mapea de píxeles de lienzo a píxeles de pantalla. La confianza es el valor del pico del mapa (umbral por defecto 0,5, o 0,6 para menor tasa de falsos positivos).

## Capacidades

- Detección de posición de pelota de squash en vídeo de partidos con cámara fija detrás de la pared trasera (a través del cristal o desde arriba) a 30-60 fps.
- Entrada temporal de tres fotogramas que permite distinguir la pelota en movimiento de elementos estáticos del fondo.
- Salida de mapa de calor con confianza y posición refinada subpíxel (error mediano de 1,0-1,1 píxeles en 1080p).
- Manejo de estelas borrosas por movimiento (90,0% recall@5 en fase de estela borrosa).
- Detección en fases específicas: vuelo, pared frontal, pared lateral, rebote en suelo y contacto con la raqueta.
- Exportación multiplataforma: Core ML para iOS/macOS, ONNX Runtime para Android, web, Windows y Linux, y PyTorch standalone.
- No detecta ni identifica personas; solo la pelota.
- No soporta tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Análisis de partidos en dispositivo iOS: el paquete Core ML (float16, 6 ms/fotograma en Apple Silicon) permite procesar vídeo de squash directamente en el iPhone o Mac sin conexión, generando estadísticas de trayectoria de la pelota en tiempo casi real.
- Seguimiento de la pelota en vídeo grabado: combinado con el modelo de keypoints de cancha (skahessay/squash-court-keypoint-s), permite reconstruir la trayectoria 3D de la pelota y calcular dónde bota, a qué velocidad viaja y si impacta en pared frontal o lateral.
- Arbitraje asistido y revisión de jugadas: la detección de rebotes en suelo (70% recall@5) y contactos con raqueta (50% recall@5) puede alimentar un sistema de revisión automática de puntos dudosos, aunque con las limitaciones de recall en esas fases.
- Entrenamiento deportivo: los entrenadores pueden extraer mapas de calor de posiciones de la pelota para analizar patrones de juego, zonas de mayor actividad y eficacia de golpes, usando el modelo como paso previo de un pipeline de analítica.
- Investigación en visión por computador: sirve como caso de estudio de detección de objetos pequenos (3-8 píxeles) con entrada temporal mínima y modelo de 0,34 M de parámetros, útil para comparar técnicas de detección de objetos diminutos.
- Despliegue en Android y web: la exportación ONNX (opset 17, float32) permite integrar la detección en aplicaciones Android, web o Windows/Linux mediante ONNX Runtime, con verificación de que la salida coincide con PyTorch a 0,00 px.
- Generación de datasets de seguimiento: el modelo puede usarse para preetiquetar fotogramas de partidos y acelerar la anotación manual de trayectorias de pelota, con revisión humana posterior.

## Benchmarks y rendimiento

Evaluación sobre 183 fotogramas puntuados (92 con pelota visible, 91 sin pelota/ocluida; 91 fotogramas inciertos excluidos) en 5 grabaciones de 5 canchas. Distancias en píxeles equivalentes a 1080p.

| Split | Umbral | Recall@5 | Precision@5 | Tasa de falsos positivos | Error mediano |
|---|---|---|---|---|---|
| Cancha no vista (held-out) | 0,50 | 71,4% | 83,3% | 7,5% | 1,1 px |
| Cancha no vista (held-out) | 0,60 | 71,4% | 88,2% | 4,5% | 1,1 px |
| Canchas vistas (ventanas temporales held-out) | 0,50 | 94,0% | 95,9% | 4,2% | 1,0 px |
| Canchas vistas (ventanas temporales held-out) | 0,60 | 92,0% | 97,9% | 0,0% | 1,0 px |

Rendimiento por fase de rally (todos los fotogramas puntuados, umbral 0,50):

| Fase | Recall@5 | Precision@5 | Recall@10 px | Precision@10 px |
|---|---|---|---|---|
| Vuelo | 88,1% | 97,4% | 89,3% | 98,7% |
| Estelas borrosas | 90,0% | 94,7% | 95,0% | 100% |
| Pared frontal / lateral | 100% | 100% | no disponible | no disponible |
| Rebote en suelo | 70,0% | 100% | no disponible | no disponible |
| Contacto con raqueta | 50,0% | 100% | no disponible | no disponible |

Precisión de exportación: ONNX coincide con PyTorch a 0,00 px (diferencia máxima de heatmap 3e-6); Core ML (float16) coincide a 0,01 píxeles de lienzo, con 6 ms/fotograma en Apple Silicon.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32; el modelo pesa aproximadamente 1,4 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; en Apple Silicon (Core ML) se obtienen 6 ms/fotograma. En GPU NVIDIA, incluso las de gama baja procesan el modelo sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU y en dispositivos móviles (iOS 17+ vía Core ML).
- Opciones de despliegue: Core ML (iOS 17+, macOS), ONNX Runtime (Android, web, Windows, Linux), PyTorch standalone (ball_net.py sin importaciones del repositorio).
- Latencia y throughput: 6 ms/fotograma en Apple Silicon con Core ML float16; no se documentan cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| squash-ball-s | 0,34 M | 3 fotogramas RGB 544x960 | Detección de pelota de squash | Apache-2.0 | Hugging Face |
| squash-court-keypoint-s (skahessay) | no disponible | no disponible | Keypoints de cancha de squash | no disponible | Hugging Face |
| SquashKit (skahessay) | no disponible | no disponible | Pipeline completo de seguimiento | no disponible | Hugging Face |
| Detectores genéricos de objetos (p. ej. YOLO) | millones | 1 fotograma | Detección de objetos genéricos | varía | varía |

No se dispone de datos de benchmarks comparativos con otros modelos de detección de pelota de squash en la información proporcionada. La comparativa con detectores genéricos es cualitativa: squash-ball-s está especializado en objetos de 3-8 píxeles con entrada temporal, mientras que los detectores genéricos no están optimizados para ese régimen.

## Limitaciones y advertencias

- Disenado para cámaras fijas detrás de la pared trasera (a través del cristal o desde arriba) a 30-60 fps; cámaras en mano o en movimiento provocan falsos positivos por movimiento del fondo.
- Las pelotas muertas estacionarias o que ruedan muy despacio en el suelo no se detectan bien (la información se corta en este punto en la model card).
- Recall limitado en contacto con raqueta (50%) y rebote en suelo (70%), lo que puede perder eventos clave en análisis automático.
- En canchas no vistas durante el entrenamiento, el recall@5 baja al 71,4% y la tasa de falsos positivos sube al 7,5% (umbral 0,5).
- No detecta ni identifica personas; su uso para vigilancia o identificación requeriría otros modelos.
- No se distribuyen imágenes ni etiquetas de entrenamiento, lo que limita la reproducibilidad completa del dataset.
- El desarrollo se ha trasladado a SquashKit; esta página se mantiene por compatibilidad y podría no recibir actualizaciones.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al squash grabado desde la pared trasera.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto), pero sí existe riesgo de falsos positivos en fondos con movimiento.

## Enlaces

- Hugging Face: https://huggingface.co/skahessay/squash-ball-s
- SquashKit (desarrollo actual): https://huggingface.co/skahessay/squashkit
- Modelo de keypoints de cancha: https://huggingface.co/skahessay/squash-court-keypoint-s
- Repositorio RallyIQ: https://github.com/samuelkahessay/rallyiq
