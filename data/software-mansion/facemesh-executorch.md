# software-mansion/FaceMesh-ExecuTorch

## Resumen

FaceMesh-ExecuTorch es la exportación a formato ExecuTorch (`.pte`) del modelo Face Mesh de MediaPipe, portado a PyTorch y empaquetado por Software Mansion para su uso con la librería React Native ExecuTorch. No es un modelo de lenguaje, sino un regresor de landmarks faciales: a partir de un recorte de imagen de 192x192 píxeles que contiene una cara, predice 468 puntos clave en 3D (x, y, confianza y profundidad relativa z) y una puntuación de presencia de cara.

El modelo está pensado para ejecutarse en dispositivo (on-device) en aplicaciones móviles React Native, con dos variantes de backend: XNNPACK en fp32 y Core ML en fp16. Su relevancia radica en que permite animación facial, filtros AR, seguimiento de gestos y análisis de expresiones sin enviar imágenes a un servidor, con un tamaño de artefacto de entre 1,6 MB y 2,5 MB.

Es importante señalar que el modelo no detecta caras por sí mismo: requiere un recorte previo proporcionado por un detector como BlazeFace. La salida sigue el orden canónico de landmarks de MediaPipe Face Mesh, por lo que cualquier índice publicado para ese modelo (labios, ojos, óvalo facial) es aplicable directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de regresión de landmarks faciales (MediaPipe Face Mesh portado a PyTorch); detalles internos de capas no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32 (backend XNNPACK) y fp16 (backend Core ML); se descartó int8 por ser más lento y menos preciso |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (variantes `xnnpack/facemesh_xnnpack_fp32.pte` y `coreml/facemesh_coreml_fp16.pte`) |

## Arquitectura y entrenamiento

El modelo es un regresor de 468 landmarks faciales en 3D derivado de MediaPipe Face Mesh, portado a PyTorch por el repositorio `tiqq111/mediapipe_pytorch` y exportado a ExecuTorch por Software Mansion. La entrada es un tensor `[1, 3, 192, 192]` en formato RGB, channels-first, normalizado como `v / 127.5 - 1`. La salida es una tupla con `boxes [1, 4]` (envolvente xyxy de la malla en unidades de píxel de entrada), `scores [1]` (probabilidad de presencia de cara) y `keypoints [1, 468, 4]` (x, y, confianza y z).

No se dispone de información sobre el conjunto de entrenamiento, número de tokens o imágenes, ni sobre técnicas de ajuste fino o regularización. La profundidad `z` es relativa y está en la misma escala que `x`, con valores negativos hacia la cámara. La columna de confianza por landmark es constante a 1, ya que la malla no produce confianza individual por punto. El orden de los landmarks es el canónico de MediaPipe Face Mesh.

Una decisión técnica destacable es el uso deliberado de fp32 en XNNPACK: según la model card, una build int8 resultó 0,78 veces más rápida en un Galaxy S26 Ultra y 0,80 veces más rápida en un iPhone 16 Pro, con una deriva de hasta 6,3 píxeles, por lo que se descartó.

## Capacidades

- Regresión de 468 landmarks faciales en 3D sobre un recorte de cara de 192x192 píxeles.
- Estimación de profundidad relativa por landmark (eje z).
- Puntuación de confianza de presencia de cara (salida `scores`).
- Caja envolvente xyxy de la malla en unidades de píxel de entrada.
- Compatibilidad con los índices canónicos de MediaPipe Face Mesh (labios, ojos, óvalo facial).
- Ejecución on-device en React Native mediante React Native ExecuTorch.
- Dos backends: XNNPACK (fp32, multiplataforma) y Core ML (fp16, Apple).
- No realiza detección de caras: requiere un recorte previo de un detector como BlazeFace.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica).

## Casos de uso

- Filtros AR y efectos faciales en apps móviles React Native: el modelo devuelve 468 landmarks con profundidad relativa, suficientes para anclar máscaras, gafas virtuales o maquillaje digital sobre el rostro en tiempo real sin salir del dispositivo.
- Animación de avatares: los landmarks de ojos, boca y cejas permiten mapear expresiones faciales a un avatar 3D; el orden canónico de MediaPipe simplifica la integración con rigs existentes.
- Seguimiento de gestos y expresiones: la combinación de landmarks de labios y ojos permite detectar parpadeos, sonrisas o apertura de boca para control por gestos en apps de accesibilidad.
- Análisis de atención o fatiga en conducción: la posición de los ojos y la apertura palpebral derivadas de los landmarks permiten estimar somnolencia en un pipeline on-device con baja latencia.
- Verificación de calidad de captura en onboarding: la puntuación de presencia de cara y la envolvente de la malla permiten comprobar que el rostro está completo y centrado antes de enviar una foto a un servicio de verificación de identidad.
- Pruebas de realidad aumentada en comercio electrónico: probadores virtuales de gafas o sombreros que usan la malla facial para posicionar el producto sobre el rostro del usuario en el dispositivo.
- Extracción de características faciales para modelos posteriores: los 468 puntos pueden alimentar clasificadores de emoción o de dirección de mirada entrenados aparte, manteniendo la inferencia sensible en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una comparación interna de rendimiento entre precisiones: la build int8 de XNNPACK corrió a 0,78x la velocidad de fp32 en un Galaxy S26 Ultra y 0,80x en un iPhone 16 Pro, con una deriva de hasta 6,3 píxeles, motivo por el que se mantiene fp32.

## Requisitos de hardware

- VRAM estimada: no disponible; los artefactos pesan 2,5 MB (XNNPACK fp32) y 1,6 MB (Core ML fp16), por lo que la huella en memoria es mínima.
- GPU recomendadas: no aplica para servidor; el modelo está diseñado para ejecutarse en CPU/GPU/NPU de dispositivos móviles.
- Cabe en cualquier dispositivo móvil moderno; se ha probado en Galaxy S26 Ultra e iPhone 16 Pro según la model card.
- Opciones de despliegue: React Native ExecuTorch (vía `react-native-executorch`), o cualquier runtime ExecuTorch v1.4.1 compatible con los backends XNNPACK o Core ML.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisito de runtime: los ficheros se publican para ExecuTorch v1.4.1; no hay garantía de compatibilidad hacia adelante con versiones anteriores del runtime.

## Comparativa con modelos similares

| Modelo | Tipo | Landmarks | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FaceMesh-ExecuTorch (Software Mansion) | Regresor de landmarks faciales, ExecuTorch | 468 en 3D | Recorte 192x192 RGB | Apache 2.0 | Hugging Face, React Native ExecuTorch |
| MediaPipe Face Mesh (Google) | Regresor de landmarks faciales | 468 en 3D | Recorte de cara | Apache 2.0 | MediaPipe (C++/Python/Android/iOS) |
| BlazeFace (Software Mansion, React Native ExecuTorch) | Detector de caras | Cajas + puntos | Imagen completa | Apache 2.0 | Hugging Face, React Native ExecuTorch |
| MediaPipe Face Detection | Detector de caras | Cajas + 6 puntos | Imagen completa | Apache 2.0 | MediaPipe |

FaceMesh-ExecuTorch es funcionalmente equivalente a MediaPipe Face Mesh, pero empaquetado para el runtime ExecuTorch y la librería React Native ExecuTorch. BlazeFace es complementario, no alternativo: se usa como etapa previa de detección.

## Limitaciones y advertencias

- No detecta caras: si se le pasa una imagen completa sin recorte, la salida no será fiable; es obligatorio encadenarlo a un detector como BlazeFace.
- Solo procesa una cara por recorte (un único candidato en la salida).
- La confianza por landmark es constante a 1; no hay medida de incertidumbre por punto.
- La profundidad z es relativa y no está calibrada en unidades métricas.
- El modelo está exportado para ExecuTorch v1.4.1 y no hay garantía de compatibilidad con versiones anteriores del runtime.
- La variante Core ML (fp16) solo es utilizable en plataformas Apple; en Android debe usarse XNNPACK (fp32).
- No se han publicado datos de sesgo, robustez ante oclusiones, iluminación adversa ni diversidad demográfica.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo upstream de MediaPipe.
- No hay información sobre el dataset de entrenamiento ni sobre el rendimiento en condiciones reales de producción.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/FaceMesh-ExecuTorch
- React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentación de React Native ExecuTorch: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Modelo upstream (MediaPipe Face Mesh portado a PyTorch): https://github.com/tiqq111/mediapipe_pytorch
- BlazeFace en React Native ExecuTorch: https://huggingface.co/software-mansion/react-native-executorch-blazeface
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
