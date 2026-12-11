# RoBorg/anime-face-hrnetv2-onnx

## Resumen

Anime face landmarks (HRNetV2, ONNX) es un detector de 28 puntos faciales especializado en rostros de estilo anime, distribuido como modelo ONNX listo para inferencia. No es un modelo generativo ni un LLM: es una cabeza de regresión de keypoints basada en la arquitectura HRNetV2, extraída del proyecto `hysts/anime-face-detector` y convertida a ONNX por el repositorio `ailia-models`. El autor de esta ficha (RoBorg) se limita a re-alojar el fichero sin modificarlo, con el objetivo de que pueda descargarse directamente desde un navegador, ya que la ubicación original no envía cabeceras CORS.

El modelo resuelve un problema muy concreto dentro del pipeline de procesamiento de imágenes anime: localizar con precisión 28 puntos de referencia (mandíbula, cejas, párpados, nariz y boca) sobre un recorte cuadrado de la cara. Es relevante para aplicaciones de edición, animación, retargeting facial o preprocesado de datasets, donde se necesita una detección ligera y ejecutable en el cliente (navegador vía ONNX Runtime Web) sin depender de un servidor.

La ficha técnica es breve porque la model card es mínima: se documentan la interfaz de entrada/salida, el checksum y el origen, pero no se publican detalles de entrenamiento, benchmarks ni parámetros del backbone. La licencia es MIT y el repositorio ocupa 0.0 GB según Hugging Face (tamaño no representativo del fichero real).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRNetV2 (cabeza de regresión de landmarks sobre backbone HRNet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no texto) |
| Tipos de cuantizacion | no disponible (fichero ONNX en precisión original; no se documentan variantes) |
| Idiomas soportados | no aplica (procesa imágenes, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`anime-face_hrnetv2.onnx`, sin modificar) |
| Entrada | float32 `[n, 3, 256, 256]`, RGB, normalizada con media/std de ImageNet, recorte cuadrado de la caja facial ampliada 1.25× |
| Salida | heatmap `[n, 28, 64, 64]`; landmark = argmax de su heatmap, confianza = valor máximo |
| Puntos | 0–4 mandíbula (sien → mentón → sien), 5–7 y 8–10 cejas, 11–16 y 17–22 ojos (párpado superior e inferior), 23 nariz, 24–27 boca (comisura izq., labio sup., comisura der., labio inf.) |
| SHA-256 | `bfee98eefbff86838e58b753849766498e77a0abf47cb6a6619620e2ed4137fb` |

## Arquitectura y entrenamiento

El modelo emplea HRNetV2, una familia de redes convolucionales diseñada para mantener representaciones de alta resolución a lo largo de todo el forward pass mediante ramas paralelas a distintas escalas que se fusionan repetidamente. En este caso, la red actúa como cabeza de detección de landmarks: recibe un recorte facial de 256×256 píxeles y produce 28 mapas de calor de 64×64, uno por punto, de los que se extrae la posición mediante argmax y la confianza mediante el valor máximo del heatmap.

No se dispone de información sobre el dataset de entrenamiento, el número de imágenes, las funciones de pérdida ni si hubo aumentos de datos específicos. La model card solo indica el origen: la implementación de `hysts/anime-face-detector` (MIT, 2021) y la conversión a ONNX realizada por `ailia-models`, que se distribuye sin modificaciones. No se documentan innovaciones técnicas adicionales más allá de la propia arquitectura HRNetV2 y del formato de salida por heatmaps.

## Capacidades

- Detección de 28 landmarks faciales en rostros de estilo anime (mandíbula, cejas, ojos con párpado superior e inferior, nariz y boca).
- Salida con confianza por punto (valor máximo del heatmap), útil para filtrar detecciones poco fiables.
- Inferencia por lotes: la dimensión `n` de entrada permite procesar varias caras a la vez.
- Ejecutable en navegador mediante ONNX Runtime Web, al estar re-alojado con cabeceras CORS adecuadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de una sola pasada.
- No incluye modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Edición facial en aplicaciones web: integrar el modelo con ONNX Runtime Web para detectar los 28 puntos y aplicar filtros, maquillaje virtual o deformaciones localizadas directamente en el cliente, sin enviar la imagen a un servidor.
- Animación y rigging 2D: usar los landmarks como esqueleto de control para animar personajes anime (parpadeo, habla, expresiones) en herramientas de Live2D o VTuber.
- Preprocesado de datasets: detectar y normalizar caras anime antes de entrenar modelos de reconocimiento facial, generación o segmentación, aprovechando la salida por lotes.
- Retargeting facial: transferir expresiones de un rostro anime detectado a otro personaje o a un modelo 3D, mapeando los puntos de ojos, cejas y boca.
- Control de calidad en pipelines de generación de imágenes: verificar que las caras generadas por modelos de difusión tienen geometría facial coherente comparando landmarks con los esperados.
- Herramientas de accesibilidad o interacción: usar la posición de ojos y boca para detectar parpadeos o apertura bucal en avatares anime interactivos.
- Automatización de pruebas en videojuegos o motores de render: validar que los sprites o modelos de personajes conservan proporciones faciales tras cambios de assets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño típico de un HRNetV2 para landmarks (decenas de MB en FP32), cabe holgadamente en cualquier GPU consumer, pero no se confirma el tamaño exacto del fichero.
- GPU recomendadas: cualquier GPU con soporte CUDA o DirectML; también CPU y WebGPU/WebGL vía ONNX Runtime Web.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1–2 GB de VRAM; incluso en iGPU y en el navegador.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web), ailia SDK, conversión a TensorRT o OpenVINO si se necesita aceleración específica.
- Latencia y throughput estimados: no disponibles; dependerán del backend y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Tipo | Puntos | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anime face landmarks (HRNetV2, ONNX) | HRNetV2 + heatmaps | 28 | ONNX | MIT | Hugging Face (este repo) |
| hysts/anime-face-detector (original) | HRNetV2 + detector | 28 | PyTorch | MIT | GitHub |
| ailia-models anime-face-detector | Conversión ONNX | 28 | ONNX | MIT | GitHub |
| MediaPipe Face Mesh | BlazeFace + mesh | 468 | TFLite | Apache 2.0 | Google |

La comparativa se limita a alternativas del mismo ecosistema, ya que no se dispone de datos de rendimiento para establecer comparaciones cuantitativas. MediaPipe Face Mesh está orientado a rostros reales y no a anime, por lo que no es directamente intercambiable.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en rostros de estilo anime; su rendimiento en rostros fotorrealistas no está documentado y probablemente sea deficiente.
- Requiere un recorte facial previo (caja ampliada 1.25×) y normalización ImageNet; no incluye detector de caras, por lo que hay que encadenarlo con un detector externo.
- No se documentan sesgos, dataset de entrenamiento ni métricas de error; la fiabilidad en poses extremas, oclusiones o estilos artísticos poco comunes es desconocida.
- Riesgo de landmarks erróneos cuando la confianza del heatmap es baja; conviene umbralizar la confianza máxima antes de usar los puntos en producción.
- La licencia MIT permite uso comercial, pero el autor de esta ficha no es el autor original del modelo; se recomienda conservar la atribución a hysts y a ailia-models.
- El repositorio figura con 0.0 GB y 0 descargas, lo que sugiere que el fichero podría no estar subido o que el tamaño no se ha calculado; verificar la integridad con el SHA-256 antes de usarlo.
- No hay información sobre versiones, changelog ni soporte; el mantenimiento del repositorio no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/RoBorg/anime-face-hrnetv2-onnx
- Repositorio original: https://github.com/hysts/anime-face-detector
- Conversión ONNX (ailia-models): https://github.com/axinc-ai/ailia-models/tree/master/face_recognition/anime-face-detector
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
