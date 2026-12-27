# Tbs4y/MediaPipe-People-ONNX

## Resumen

MediaPipe-People-ONNX es un repositorio de conversión publicado por el usuario Tbs4y que redistribuye tres modelos pequeños de Google MediaPipe en formato ONNX: detección de rostros BlazeFace (rango corto), landmarks faciales de 478 puntos y segmentación multiclase de personas tipo Selfie. Los modelos originales proceden de los ficheros TFLite oficiales de MediaPipe, con licencia Apache-2.0, y se han reescrito capa a capa mediante el script `conversion/tflite_to_onnx.py`; el autor indica que los resultados coinciden con los originales hasta el cuarto decimal.

El interés práctico está en llevar a ONNX un pipeline de visión por computador ligero para ejecución en el borde (detección de cara, malla facial y segmentación de partes del cuerpo) sin depender del runtime de MediaPipe ni de TensorFlow Lite. El repositorio no aporta pesos en el momento de la consulta (tamaño de repo 0,0 GB), descargas ni valoraciones, y no especifica número de parámetros, contexto ni idiomas, ya que son modelos de visión sin componente lingüístico.

Los dos ficheros más pesados se empaquetan con extensión `.lpq.zst`: contienen el modelo ONNX con los pesos grandes en entero de 8 bits (una escala por bloque de 64) y compresión Zstandard, y se descomprimen con `conversion/pack-int8.py --unpack <in.lpq.zst> <out.onnx>` para obtener un ONNX estándar con pesos de 32 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ligera de detección y segmentación (BlazeFace para detección; red de landmarks y red de segmentación multiclase para rostro y cuerpo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión, sin ventana de texto) |
| Tipos de cuantizacion | Pesos grandes en int8 con una escala por bloque de 64 en los ficheros `.lpq.zst`; soporte int8 opcional de ONNX Runtime no confirmado en la información disponible |
| Idiomas soportados | no disponible (sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ficheros `.lpq.zst` empaquetados en int8 + Zstandard; salida `.onnx` en fp32 tras `--unpack`) |

Entradas y salidas por fichero, según la model card:

| Fichero | Modelo MediaPipe | Entrada `image` (RGB) | Salidas |
|---|---|---|---|
| `face-finder.onnx` | BlazeFace, rango corto | 1 x 3 x 128 x 128, rango -1 a 1 | `regressors`, `classificators` |
| `face-points.lpq.zst` | Landmarks faciales (478 puntos) | 1 x 3 x 256 x 256, rango 0 a 1 | `Identity` (puntos), `Identity_1` (puntuación de cara) |
| `people-parts.lpq.zst` | Segmentación multiclase Selfie | 1 x 3 x 256 x 256, rango 0 a 1 | `Identity` 1 x 256 x 256 x 6 (fondo, pelo, piel del cuerpo, piel de la cara, ropa, otros) |

## Arquitectura y entrenamiento

Los tres modelos son redes convolucionales ligeras diseñadas por Google para MediaPipe. La detección de rostros corresponde a BlazeFace en configuración de rango corto, que predice regi bounding (`regressors`) y puntuaciones (`classificators`) a partir de una entrada de 128 x 128 píxeles normalizada en [-1, 1]. El estimador de landmarks devuelve 478 puntos faciales más una puntuación de confianza facial sobre una entrada de 256 x 256 normalizada en [0, 1]. El segmentador Selfie produce un mapa de 6 clases con 256 x 256 de resolución de salida sobre la misma entrada.

No hay información en el repositorio sobre el conjunto de datos de entrenamiento original, el número de tokens (no aplica), ni sobre etapas de ajuste tipo RLHF/DPO (no aplicables a modelos de visión). La innovación técnica del repositorio es de ingeniería de despliegue: la reescritura capa por capa desde TFLite a ONNX con equivalencia numérica hasta el cuarto decimal, y un esquema propio de empaquetado int8 por bloques más compresión Zstandard para reducir el tamaño de los ficheros de landmarks y segmentación.

## Capacidades

- Detección de rostros en imágenes RGB (regiones y confianza) mediante `face-finder.onnx`.
- Localización de 478 landmarks faciales con puntuación de detección mediante `face-points.lpq.zst`.
- Segmentación multiclase de personas en 6 categorías (fondo, pelo, piel del cuerpo, piel de la cara, ropa, otros) mediante `people-parts.lpq.zst`.
- Ejecución portable sobre ONNX Runtime en CPU, GPU o dispositivos de borde.
- Inferencia sobre entradas fijas de 128 x 128 o 256 x 256 píxeles, apta para pipelines de baja latencia.
- No se documenta soporte de tool calling, agentes, generación de texto ni capacidades multilingües, por tratarse de modelos de visión.

## Casos de uso

- Filtros y efectos en cámara en tiempo real: el pipeline encadena `face-finder.onnx` para localizar la cara y `face-points.lpq.zst` para obtener los 478 puntos, lo que permite superponer filtros, gafas o maquillaje digital con entradas de 128 y 256 píxeles y latencia baja en dispositivo.
- Videollamadas con reemplazo o desenfoque de fondo: `people-parts.lpq.zst` genera la máscara de 6 clases a 256 x 256, y la clase "fondo" separa a la persona del entorno para componer el fondo virtual.
- Preprocesamiento en sistemas biométricos anónimos: detectar rostro y obtener la malla facial para recorte, alineación y control de calidad de imagen antes de pasarla a un modelo de reconocimiento posterior.
- Análisis de ocupación y encuadre en aplicaciones de vídeo: la segmentación de personas permite contar individuos presentes en el encuadre o comprobar si el usuario está correctamente encuadrado.
- Control de calidad de imagen en aplicaciones móviles: la puntuación de cara de `face-points.lpq.zst` (`Identity_1`) sirve de umbral para rechazar capturas mal encuadradas o con oclusión antes de almacenarlas.
- Portabilidad a infraestructuras sin TFLite: al estar en ONNX, los tres modelos se integran en servicios escritos en Python, C# o C++ con ONNX Runtime, o en despliegues sobre dispositivos que no dispongan del runtime de MediaPipe.
- Investigación en visión por computador de bajo coste: servir de referencia reproducible para comparar cuantizaciones propias o validar pipelines de segmentación sin entrenar un modelo desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato cualitativo de fidelidad numérica es la afirmación del autor de que los resultados coinciden con los modelos TFLite originales hasta el cuarto decimal.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por la naturaleza de los modelos (entradas de 128 x 128 y 256 x 256 y redes ligeras de MediaPipe) se trata de modelos que cabe holgadamente en cualquier GPU de consumo actual, aunque el repositorio no publica el tamaño de los pesos al haberse vaciado el contenido.
- GPU recomendadas: no aplica ninguna gama concreta; por tamaño, cualquier GPU NVIDIA o AMD con ONNX Runtime CUDA/DirectML es suficiente, y también es viable la ejecución en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU integrada o dedicada reciente; no hay cifras oficiales.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML, NNAPI) como opción principal; los ficheros `.lpq.zst` requieren el paso previo de desempaquetado con `conversion/pack-int8.py --unpack`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos de visión de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MediaPipe-People-ONNX (este repo) | Conversión ONNX de 3 modelos MediaPipe | 128x128 y 256x256 | Detección de cara, 478 landmarks, segmentación Selfie 6 clases | Apache-2.0 | Repositorio Hugging Face vacío (0,0 GB, 0 descargas) en el momento de la consulta |
| MediaPipe Selfie Segmentation (TFLite, Google) | Modelo original en TFLite | 256x256 | Máscara de segmentación de persona | Apache-2.0 | Disponible en la documentación de MediaPipe |
| MediaPipe Face Detection (BlazeFace, TFLite, Google) | Modelo original en TFLite | 128x128 | Cajas de rostro y confianza | Apache-2.0 | Disponible en la documentación de MediaPipe |
| MediaPipe Face Landmarker (TFLite, Google) | Modelo original con 468/478 puntos | 192x192 o 256x256 según configuración | Malla facial y blendshapes | Apache-2.0 | Disponible en la documentación de MediaPipe |

La ventaja de este repositorio frente a los originales es el formato ONNX y el empaquetado int8 con compresión Zstandard; la desventaja, que el contenido no está completo en la versión consultada y no hay métricas ni descargas que permitan validar su calidad.

## Limitaciones y advertencias

- El repositorio declara un tamaño de 0,0 GB y 0 descargas: los ficheros `.onnx` y `.lpq.zst` pueden no estar presentes o estar incompletos, por lo que conviene verificar la integridad antes de usar en producción.
- No hay información sobre sesgos: los modelos originales de MediaPipe están entrenados con datos propietarios y el repositorio no publica análisis de sesgo por tono de piel, edad o género.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existen errores de detección falsa o falsos negativos en caras ocluidas, mal iluminadas o en poses extremas, sin métricas publicadas en este repo.
- Limitaciones de entrada: resolución fija de 128 x 128 y 256 x 256 píxeles, con normalización específica (-1 a 1 para BlazeFace, 0 a 1 para landmarks y segmentación); cualquier desviación en el preprocesamiento degrada las salidas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de atribución a Google y al autor de la conversión.
- El empaquetado `.lpq.zst` no es un formato ONNX estándar: requiere el script de desempaquetado antes de cargarlo en ONNX Runtime, y su cuantización int8 por bloques puede introducir ligeras diferencias numéricas respecto al modelo en fp32.
- No hay idiomas, contexto ni tool calling: no usar en tareas de lenguaje, solo en visión.
- No se publican benchmarks, por lo que no hay base cuantitativa para afirmar equivalencia de rendimiento con los TFLite originales más allá de la afirmación cualitativa del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tbs4y/MediaPipe-People-ONNX
- Guía de soluciones MediaPipe (Google): https://ai.google.dev/edge/mediapipe/solutions/guide
