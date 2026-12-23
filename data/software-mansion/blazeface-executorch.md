# software-mansion/BlazeFace-ExecuTorch

## Resumen

BlazeFace-ExecuTorch es la exportación del detector facial BlazeFace a formato ExecuTorch (`.pte`), publicada por Software Mansion para su uso en la librería React Native ExecuTorch. El modelo original es la variante `blazefaceback` de 256x256 para cámara trasera, procedente de la implementación de referencia en PyTorch de hollance, y no el detector corto de 128x128 de MediaPipe.

Se trata de un modelo de detección de puntos clave faciales (keypoint detection) que devuelve, en una única pasada, cajas delimitadoras, puntuaciones de probabilidad de rostro y seis landmarks por candidato. Su relevancia radica en que está empaquetado y optimizado para inferencia en dispositivo (on-device) con el runtime de ExecuTorch v1.4.1, con dos backends (Vulkan en fp16 y XNNPACK en fp32) y un tamaño de artefacto muy reducido (364 kB y 635 kB respectivamente), lo que lo hace adecuado para aplicaciones móviles que necesitan detección facial en tiempo real sin conexión a servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BlazeFace (red convolucional ligera para detección facial); variante `blazefaceback` de 256x256 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (backend Vulkan) y fp32 (backend XNNPACK) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (programas compilados para el runtime ExecuTorch) |

## Arquitectura y entrenamiento

BlazeFace es una red neuronal convolucional diseñada específicamente para detección facial de baja latencia. La variante exportada aquí es la de cámara trasera (`blazefaceback`), que opera sobre entradas de 256x256 píxeles RGB normalizadas como `v / 127.5 - 1` con canales primero (`[1, 3, 256, 256]`). La salida del grafo incluye la decodificación de anchors ya resuelta: una candidata por anchor, con `boxes` en coordenadas xyxy en unidades de píxel de entrada, `scores` como probabilidades de rostro y `keypoints` con 6 landmarks en el orden de MediaPipe BlazeFace, cada uno con `x, y, confidence` (la confianza es una constante igual a 1). La supresión de no máximos (NMS) queda a cargo del consumidor.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o muestras, ni sobre si se aplicó ajuste fino con RLHF/DPO (no aplica a un detector). La exportación se realizó para el runtime ExecuTorch v1.4.1, sin garantía de compatibilidad hacia adelante con versiones anteriores del runtime. Se ofrecen dos artefactos: uno para el backend Vulkan en fp16 y otro para XNNPACK en fp32.

## Capacidades

- Detección de rostros en imágenes RGB de 256x256 con salida de cajas xyxy y puntuaciones de probabilidad.
- Detección de 6 puntos clave faciales por rostro (orden MediaPipe BlazeFace), cada uno con coordenadas y confianza.
- Inferencia en dispositivo (on-device) mediante el runtime ExecuTorch, sin necesidad de servidor.
- Ejecución en dos backends: Vulkan (fp16) y XNNPACK (fp32), lo que permite elegir según el hardware objetivo.
- Integración directa con la librería React Native ExecuTorch mediante su registro de modelos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- **Detección facial en aplicaciones móviles React Native**: el modelo se carga como programa `.pte` en el runtime ExecuTorch y se invoca desde el pipeline de keypoint detection de React Native ExecuTorch, permitiendo detección en tiempo real en el dispositivo sin enviar imágenes a un servidor.
- **Preprocesado para reconocimiento facial**: las cajas y los 6 landmarks permiten alinear y recortar rostros antes de pasarlos a un modelo de reconocimiento o verificación de identidad, todo en el mismo dispositivo.
- **Filtros y efectos de realidad aumentada**: los landmarks (ojos, nariz, boca, orejas según el orden MediaPipe) sirven para anclar máscaras, gafas virtuales o maquillaje digital en aplicaciones de cámara.
- **Control de acceso y autenticación local**: en aplicaciones que requieren verificar la presencia de un rostro antes de continuar, el modelo actúa como etapa de detección previa con coste computacional mínimo (artefacto de 364-635 kB).
- **Análisis de imágenes sin conexión**: aplicaciones de campo o entornos sin red que necesitan contar o localizar rostros en fotografías capturadas localmente, aprovechando que el modelo no requiere backend remoto.
- **Procesado por lotes en el dispositivo**: dado que la salida ya incluye la decodificación de anchors y deja el NMS al llamador, se puede integrar en pipelines propios que apliquen NMS y filtrado según los umbrales de la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no aplica en el sentido habitual; el modelo está pensado para inferencia en dispositivo. Los artefactos ocupan 364 kB (Vulkan fp16) y 635 kB (XNNPACK fp32), por lo que el consumo de memoria es muy reducido.
- **GPU recomendadas**: cualquier GPU móvil o de escritorio con soporte Vulkan para el artefacto fp16; para el artefacto fp32, CPU con XNNPACK (no requiere GPU).
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo e incluso en CPU; el modelo está diseñado para móviles.
- **Opciones de despliegue**: runtime ExecuTorch v1.4.1 (obligatorio para cargar los `.pte`), React Native ExecuTorch (vía registro de modelos de la librería), o un runtime ExecuTorch propio siguiendo la nota de compatibilidad del repositorio de PyTorch.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlazeFace-ExecuTorch (este) | Detector facial CNN (blazefaceback) | 256x256 RGB | cajas, scores, 6 keypoints | Apache-2.0 | Hugging Face, formato `.pte` para ExecuTorch |
| BlazeFace-PyTorch (hollance) | Detector facial CNN (referencia) | 128x128 / 256x256 | cajas, scores, keypoints | no disponible en la información | GitHub (código fuente) |
| MediaPipe BlazeFace short-range | Detector facial CNN | 128x128 | cajas, scores, keypoints | no disponible en la información | MediaPipe |

No se dispone de datos de benchmarks ni de parámetros para comparar el rendimiento numérico con estas alternativas.

## Limitaciones y advertencias

- **Compatibilidad de runtime**: los `.pte` están publicados para ExecuTorch v1.4.1 y el runtime no garantiza compatibilidad hacia adelante; versiones anteriores pueden fallar al cargar los archivos.
- **NMS no incluido**: la supresión de no máximos queda a cargo del llamador; sin ella se obtendrán múltiples candidatas solapadas por rostro.
- **Confianza de keypoints constante**: la confianza de cada landmark es una constante igual a 1, por lo que no debe usarse como medida de fiabilidad.
- **Variante concreta**: es el modelo de cámara trasera de 256x256 (`blazefaceback`), no el detector corto de 128x128 de MediaPipe; no es intercambiable sin ajustar el preprocesado.
- **Sesgos y alucinación**: no hay información sobre sesgos publicada; al ser un detector, no aplica el riesgo de alucinación de modelos generativos, pero sí posibles fallos de detección en condiciones de iluminación, oclusión o ángulos extremos, no documentados en la información disponible.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo original de BlazeFace y de la implementación de referencia.
- **Idiomas**: no aplica; el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/BlazeFace-ExecuTorch
- React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Implementación de referencia BlazeFace-PyTorch: https://github.com/hollance/BlazeFace-PyTorch
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
