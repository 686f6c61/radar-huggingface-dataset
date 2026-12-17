# NoxNotreve/real-esrgan-x4v3-litert

## Resumen

Real-ESRGAN General x4v3 — LiteRT es una reescritura del modelo de superresolucion de imagen realesr-general-x4v3 (arquitectura SRVGGNetCompact, aproximadamente 1,2 millones de parametros) en un archivo `.tflite` nativo para GPU, generado mediante la ruta oficial litert_torch. El autor de la ficha en Hugging Face es NoxNotreve, pero los pesos originales pertenecen a los autores de Real-ESRGAN y se distribuyen bajo licencia BSD-3-Clause. El modelo realiza superresolucion x4 sobre imagenes del mundo real: recibe un parche de 128x128 pixeles y devuelve una salida de 512x512.

Su relevancia radica en que la conversion estandar de esta arquitectura no es compatible con el delegado GPU de LiteRT: PReLU se traduce a operaciones GREATER, SELECT y MUL, y PixelShuffle genera tensores de mas de cuatro dimensiones, ambos rechazados por la GPU. Esta version reescribe esas operaciones (PReLU como combinacion de RELU, MUL y SUB; PixelShuffle como ConvTranspose con nucleo one-hot) para lograr residencia completa en GPU (211 de 211 nodos en una sola particion) con una correlacion de 1,000000 respecto al original. El archivo pesa 3,5 MB en FP16 y esta pensado para inferencia en dispositivo (Android, GPU y NPU Hexagon).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (CNN pura con PReLU y PixelShuffle reescritos) |
| Parametros totales | ~1,2 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen) |
| Tipos de cuantizacion | FP16 (sin cuantizacion int8; el archivo corre en NPU sin cuantizar) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | LiteRT `.tflite` (GPU-native, tambien ejecutable en NPU Hexagon) |
| Entrada | `[1, 128, 128, 3]` NHWC, RGB, float en rango 0-1, sin media ni desviacion estandar |
| Salida | `[1, 3, 512, 512]` NCHW, RGB, float en rango 0-1 (escalar x4) |
| Tamano del archivo | 3,5 MB |
| Libreria | litert |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

El modelo original realesr-general-x4v3 emplea SRVGGNetCompact, una red convolucional pura de aproximadamente 1,2 millones de parametros disenada para superresolucion de imagenes del mundo real. Fue entrenado por los autores de Real-ESRGAN sobre conjuntos publicos de superresolucion (DIV2K, Flickr2K, OST) junto con un pipeline sintetico de degradacion de alto orden, que simula artefactos reales de compresion, ruido y reescalado. No se usaron datos adicionales ni privados: los pesos son la release oficial y solo se reescribio el grafo de operaciones para hacerlo compatible con GPU.

La innovacion tecnica de esta version es la reescritura de operaciones para evitar las restricciones del delegado GPU de LiteRT. PReLU se sustituye por la identidad exacta `relu(x) - a * relu(-x)` con `a` por canal, que solo usa RELU, MUL y SUB. PixelShuffle(4) se sustituye por una ConvTranspose con stride 4 y nucleo one-hot (ZeroStuffConvT: zero-stuff nearest seguido de Conv2d), exacta y sin tensores de mas de cuatro dimensiones. El resultado elimina GATHER, SELECT, TopK y Cast, y permite residencia completa en GPU (211/211 nodos, 1 particion). La correlacion con el modelo original es 1,000000 y con la referencia CPU/PyTorch es aproximadamente 0,995.

## Capacidades

- Superresolucion de imagen x4 sobre imagenes del mundo real (fotografias, capturas, contenido comprimido).
- Procesamiento por parches: la entrada debe ser de 128x128; imagenes mayores se dividen en teselas de ese tamano.
- Inferencia en dispositivo en Android mediante LiteRT `CompiledModel` con acelerador GPU.
- Ejecucion en NPU Qualcomm Hexagon (v81) sin conversion ni cuantizacion adicional; LiteRT compila en el dispositivo y cachea el resultado.
- Ejecucion en CPU mediante XNNPACK (4 hilos) como alternativa de referencia.
- Salida en formato NCHW RGB en rango 0-1, lista para conversion a imagen.
- No realiza deteccion, reconocimiento ni generacion de rostros, identidades u otros atributos personales: solo escala pixeles.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Mejora de fotos en aplicaciones moviles: el modelo escala capturas de baja resolucion a x4 en aproximadamente 1 ms en GPU LiteRT o 10 ms en NPU Hexagon, adecuado para previsualizacion en tiempo real dentro de una app Android.
- Restauracion de imagenes comprimidas o antiguas: el entrenamiento con pipeline de degradacion de alto orden permite recuperar detalle en imagenes con artefactos de compresion JPEG o reescalado previo.
- Procesamiento por lotes en servidor de escritorio: mediante el interprete Python de ai_edge_litert se pueden teselar imagenes grandes en parches de 128x128 y reconstruir la salida x4, util para pipelines de mejora de catalogo o archivo.
- Aumento de resolucion de miniaturas y avatares: el bajo consumo de memoria (3,5 MB de pesos) y la latencia de milisegundos permiten integrarlo en flujos de subida de imagenes en movil sin depender de la nube.
- Mejora de fotogramas en aplicaciones de video o camara: la inferencia en NPU a 10 ms por parche hace viable el escalado de fotogramas individuales o regiones de interes en tiempo casi real.
- Superresolucion en dispositivos sin GPU dedicada: la ruta CPU con XNNPACK (532 ms por parche en Pixel 8a) sirve como respaldo funcional en dispositivos de gama baja o entornos de verificacion.
- Verificacion y benchmarking en escritorio: el script Python permite comparar la salida del `.tflite` con la referencia PyTorch antes de desplegar en Android.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Pixel 8a (Tensor G3, Android 16) con la herramienta `benchmark_model` de TFLite (10 ejecuciones de calentamiento y 50 cronometradas, media de la herramienta):

| Runtime | Backend | Grafo en GPU | Latencia |
|---|---|---|---|
| LiteRT `CompiledModel` (LITERT_CL) | GPU | 211 / 211 | ~1 ms |
| TFLite `benchmark_model` (TfLiteGpuDelegateV2) | GPU (OpenCL) | 210 / 210 | 40,4 ms |
| TFLite `benchmark_model` | CPU (XNNPACK, 4 hilos) | — | 532,1 ms |

Rendimiento en Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5 / SM8850, Hexagon v81) con LiteRT `CompiledModel` 2.2.0 (5 ejecuciones de calentamiento y 50 cronometradas, estado termico `NONE`):

| Unidad de computo | Inferencia (mediana / minimo) | Carga | Start headroom |
|---|---|---|---|
| NPU (Hexagon) — primer lanzamiento | 10,12 ms / 10,04 ms | 2906 ms | 0,58 |
| NPU (Hexagon) — cacheado | 10,26 ms / 10,07 ms | 102 ms | 0,59 |
| GPU (Adreno) | 14,07 ms / 13,59 ms | 407 ms | 0,59 |

La NPU es 1,4 veces mas rapida en inferencia que la GPU Adreno (10,26 ms frente a 14,07 ms) y carga 4,0 veces mas rapido en lanzamientos cacheados (102 ms frente a 407 ms). El autor advierte que las dos filas GPU corresponden a runtimes distintos: la cifra de LITERT_CL es la registrada con el acelerador `CompiledModel` de LiteRT, mientras que TfLiteGpuDelegateV2 es el delegado OpenCL clasico y debe leerse como un suelo reproducible, no como la velocidad del modelo en LiteRT.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra explicita; el archivo de pesos ocupa 3,5 MB en FP16 y la salida es un tensor de 3x512x512 floats (aproximadamente 3 MB), por lo que el consumo de memoria es muy reducido.
- GPU recomendadas: no aplica el concepto de GPU de escritorio; el modelo esta orientado a GPU moviles (Adreno en Snapdragon, Mali en Tensor G3) y NPU Hexagon v81.
- Cabe en cualquier dispositivo Android moderno con delegado GPU o NPU; verificado en Pixel 8a y Samsung Galaxy S26.
- Opciones de despliegue: LiteRT `CompiledModel` con acelerador GPU o NPU en Android (Kotlin), interprete Python `ai_edge_litert` en escritorio, y `benchmark_model` de TFLite para medicion.
- Latencia: ~1 ms en Pixel 8a con LITERT_CL GPU; 40,4 ms con TfLiteGpuDelegateV2; 532,1 ms en CPU XNNPACK; 10,26 ms en NPU Hexagon y 14,07 ms en GPU Adreno en Galaxy S26.
- Para ejecutar en NPU se requieren las librerias `libLiteRtDispatch_Qualcomm.so` y `libLiteRtCompilerPlugin_Qualcomm.so` (release de google-ai-edge/LiteRT) y `libQnnHtp.so` y librerias asociadas del SDK de Qualcomm, colocadas en `jniLibs/arm64-v8a/`; ninguna se distribuye desde el repositorio del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Real-ESRGAN General x4v3 — LiteRT (este) | ~1,2 M | Parche 128x128 -> 512x512 | ~1 ms GPU LITERT_CL en Pixel 8a; 10,26 ms NPU Hexagon | BSD-3-Clause | Hugging Face, `.tflite` |
| realesr-general-x4v3 original (PyTorch) | ~1,2 M | Entrada flexible | No disponible en la informacion | BSD-3-Clause | Release oficial de Real-ESRGAN |
| Otros modelos Real-ESRGAN (RRDBNet) | Mayor (no disponible) | Entrada flexible | No disponible en la informacion | BSD-3-Clause | Repositorio Real-ESRGAN |

La comparativa se limita al modelo original y a la familia Real-ESRGAN, ya que la informacion proporcionada no incluye datos de benchmarks de alternativas. La ventaja diferencial de esta version es la compatibilidad GPU/NPU completa con latencias de milisegundos en movil.

## Limitaciones y advertencias

- Entrada fija de 128x128: las imagenes mayores deben teselarse manualmente en parches de ese tamano, lo que puede introducir costuras visibles si no se solapan los parches.
- Discrepancia de formato entre entrada y salida: la entrada es NHWC y la salida NCHW; es necesario transponer antes de guardar o mostrar la imagen.
- La salida esta en rango 0-1 y debe recortarse a [0,1] antes de convertir a 8 bits.
- No detecta ni genera rostros, identidades ni atributos personales; solo escala pixeles, por lo que no debe usarse para tareas de reconocimiento.
- Riesgo de alucinacion de detalle: como todo modelo de superresolucion generativa, puede inventar texturas o detalles inexistentes en imagenes muy degradadas.
- La ejecucion en NPU requiere librerias propietarias de Qualcomm no incluidas en el repositorio; sin ellas solo funcionan las rutas GPU y CPU.
- El primer lanzamiento en NPU paga una compilacion en dispositivo de 2906 ms; los lanzamientos posteriores cargan en 102 ms si la cache esta disponible.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; revisar los terminos exactos de la licencia antes de distribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad ni soporte garantizado.
- No dispone de datos de idiomas ni de capacidades de texto; no es adecuado para tareas linguisticas.

## Enlaces

- Hugging Face: https://huggingface.co/NoxNotreve/real-esrgan-x4v3-litert
- Repositorio de ejemplos LiteRT (app Android y script de conversion): https://github.com/google-ai-edge/litert-samples (ruta compiled_model_api/super_resolution)
- Releases de LiteRT (librerias NPU Qualcomm): https://github.com/google-ai-edge/LiteRT/releases
- Herramienta de medicion LiteRT/TFLite: https://ai.google.dev/edge/litert/models/measurement
- Repositorio original de Real-ESRGAN: no disponible en la informacion proporcionada.
