# software-mansion/BlazeFace-Short-ExecuTorch

## Resumen

BlazeFace Short es un detector de rostros y puntos clave faciales (keypoint detection) desarrollado originalmente por Google dentro del ecosistema MediaPipe y empaquetado por Software Mansion como programa ExecuTorch `.pte` para su uso en dispositivos móviles a través de la librería React Native ExecuTorch. El modelo está especializado en la detección de rostros en primer plano, como los que aparecen en selfies y videollamadas, y devuelve cajas delimitadoras, puntuaciones de confianza y seis puntos clave faciales por detección.

La relevancia de esta publicación radica en que ofrece una versión lista para producción en formato ExecuTorch v1.6.0 con backend XNNPACK en fp32, lo que permite ejecutar la inferencia completamente en el dispositivo (on-device) sin depender de servicios en la nube. El artefacto ocupa apenas 465 kB, lo que lo hace adecuado para aplicaciones móviles con restricciones severas de almacenamiento y cómputo. No se trata de un modelo de lenguaje, sino de una red convolucional ligera de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional ligera tipo BlazeFace (front-camera), con decodificacion de anchors y sigmoid integrados en el grafo exportado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 128x128) |
| Tipos de cuantizacion | fp32 (variante XNNPACK); el modelo upstream de MediaPipe esta en fp16 |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (xnnpack/blazeface_short_xnnpack_fp32.pte, 465 kB) |

## Arquitectura y entrenamiento

BlazeFace es una red convolucional diseñada por Google para deteccion de rostros de baja latencia en dispositivos moviles. La variante "Short" emplea la arquitectura de camara frontal (front-camera) de BlazeFace-PyTorch, orientada a rostros grandes y cercanos en el encuadre. La entrada es un tensor RGB de dimensiones `[1, 3, 128, 128]` normalizado como `v / 127.5 - 1`, y la salida comprende `boxes [896, 4]` en formato xyxy en unidades de pixel de entrada, `scores [896]` con probabilidades de rostro y `keypoints [896, 6, 3]` con seis landmarks faciales en orden MediaPipe BlazeFace (cada uno como `x, y, confidence`, con confianza constante 1).

Software Mansion convirtio los pesos originales de MediaPipe (FP16, version 1) incluyendo en el grafo exportado la decodificacion de anchors y la funcion sigmoid. El Non-Maximum Suppression (NMS) queda a cargo del llamador. React Native ExecuTorch aplica letterboxing, un umbral de confianza de 0.5 y NMS ponderado con IoU de 0.3. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens (no aplica) ni detalles de RLHF/DPO (no aplica a un modelo de vision).

## Capacidades

- Deteccion de rostros en primer plano con 896 candidatos por anchor decodificados en el grafo.
- Prediccion de 6 puntos clave faciales (landmarks) por deteccion, en orden MediaPipe BlazeFace.
- Salida de cajas delimitadoras en formato xyxy en unidades de pixel de entrada.
- Puntuaciones de probabilidad de rostro por deteccion.
- Ejecucion on-device mediante ExecuTorch con backend XNNPACK.
- Integracion con React Native ExecuTorch a traves de `useKeypointDetector` y la constante `models.keypointDetection.BLAZEFACE_SHORT.DEFAULT`.
- Inferencia en fp32 sobre CPU movil; el modelo upstream esta en fp16.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Selfies y filtros de realidad aumentada en aplicaciones moviles: el modelo detecta rostros cercanos y devuelve seis landmarks faciales, lo que permite anclar efectos, gafas virtuales o maquillaje digital sobre ojos, nariz y boca con latencia baja en dispositivo.
- Videollamadas con seguimiento facial: al ejecutarse en el dispositivo con ExecuTorch y XNNPACK, se puede recortar o centrar automaticamente la cara del usuario en tiempo real sin enviar video a la nube.
- Autenticacion y verificacion de presencia local: la deteccion de un rostro en primer plano con umbral de confianza 0.5 y NMS a 0.3 IoU sirve como paso previo en flujos de liveness o desbloqueo facial en apps React Native.
- Aplicaciones de fotografia con recorte automatico: las cajas xyxy permiten generar miniaturas centradas en el rostro para galerias o avatares de perfil.
- Analisis de expresiones y gestos basicos: los seis landmarks (ojos, nariz, boca, orejas) permiten estimar orientacion de la cabeza o apertura de boca en apps de accesibilidad o entretenimiento.
- Pipelines de vision en edge con React Native: al distribuirse como `.pte` de 465 kB, se integra en apps moviles sin dependencias de servidor, util para entornos con conectividad limitada o requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU dedicada; el modelo esta pensado para CPU movil. El artefacto `.pte` ocupa 465 kB y la entrada es de 128x128x3 en fp32.
- GPU recomendadas: no aplica; el backend publicado es XNNPACK (CPU). No se distribuye variante GPU en este repositorio.
- Cabe en cualquier dispositivo movil moderno (Android e iOS) con runtime ExecuTorch v1.6.0; tambien puede ejecutarse en CPU de escritorio mediante el runtime de ExecuTorch.
- Opciones de despliegue: React Native ExecuTorch (flujo principal), runtime ExecuTorch v1.6.0 en C++/Python, y conversiones propias si se necesita otro backend.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlazeFace Short (este) | Deteccion de rostros + 6 landmarks | 128x128 RGB | boxes, scores, keypoints | Apache 2.0 | ExecuTorch `.pte` (XNNPACK fp32) |
| BlazeFace 256x256 (software-mansion/BlazeFace-ExecuTorch) | Deteccion de rostros | 256x256 RGB | boxes, scores | Apache 2.0 | ExecuTorch `.pte` |
| MediaPipe BlazeFace Short Range (upstream Google) | Deteccion de rostros + 6 landmarks | 128x128 RGB | boxes, scores, keypoints | Apache 2.0 | `.tflite` fp16 |

El modelo de este repositorio se diferencia del BlazeFace 256x256 en que esta optimizado para rostros grandes y cercanos (selfies, videollamadas) y anade keypoints, mientras que la variante 256x256 esta pensada para rostros mas pequenos en el encuadre. Frente al `.tflite` original de MediaPipe, la version ExecuTorch permite integracion directa en React Native sin runtime TFLite.

## Limitaciones y advertencias

- Especializado en rostros cercanos: para rostros pequenos o lejanos en el encuadre se recomienda la variante BlazeFace 256x256.
- El NMS no esta incluido en el grafo; el llamador debe implementarlo (React Native ExecuTorch usa NMS ponderado a 0.3 IoU y umbral de confianza 0.5).
- La confianza de los keypoints es constante 1, por lo que no aporta informacion de incertidumbre por landmark.
- Compatibilidad limitada a ExecuTorch v1.6.0: el runtime no garantiza compatibilidad hacia adelante y versiones anteriores pueden fallar al cargar el `.pte`.
- Solo se publica variante fp32 con backend XNNPACK; no hay versiones cuantizadas ni aceleradas por GPU en este repositorio.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- Riesgo de sesgo en la deteccion facial heredado del modelo original de MediaPipe; no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo upstream de MediaPipe antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/BlazeFace-Short-ExecuTorch
- Modelo upstream MediaPipe BlazeFace Short Range: https://storage.googleapis.com/mediapipe-models/face_detector/blaze_face_short_range/float16/1/blaze_face_short_range.tflite
- Variante 256x256: https://huggingface.co/software-mansion/BlazeFace-ExecuTorch
- Libreria React Native ExecuTorch: https://www.npmjs.com/package/react-native-executorch
- Documentacion de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
- Implementacion de referencia BlazeFace-PyTorch: https://github.com/hollance/BlazeFace-PyTorch
