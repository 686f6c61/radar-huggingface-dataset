# thetechgeekko/latent-android-models

## Resumen

LATENT Android models es un repositorio de artefactos de modelos convertidos y empaquetados específicamente para la aplicación de cámara LATENT en Android. No se trata de un modelo único entrenado desde cero, sino de una colección de conversiones a formato TFLite/LiteRT de modelos de percepción visual ya existentes: estimación de profundidad (Depth Anything 3 Small, MiDaS v2.1 Small), segmentación de objetos salientes (U2Netp d0), segmentación de personas e inpainting. El autor del repositorio es el usuario thetechgeekko, y las conversiones se atribuyen a Clearstate.

El artefacto principal es `da3_small_672x896_fp32.tflite`, una conversión de Depth Anything 3 Small (modelo base `depth-anything/DA3-SMALL`, de ByteDance-Seed) para una entrada Android fija de 3:4 con resolución 672 × 896 píxeles. El repositorio está pensado para integración en producción móvil: cada artefacto tiene su propio recuento de bytes inmutable, SHA-256, origen y licencia, y la aplicación fija un commit, tamaño y hash antes de empaquetar el modelo en el APK.

La relevancia de este repositorio es de ingeniería más que de investigación: documenta la procedencia, validación y empaquetado de modelos de visión para Android con LiteRT y MNN, incluyendo estados de admisión en CPU y bloqueos de promoción a producción pendientes de puertas de calidad, latencia, memoria y térmica en NPU. Es útil para desarrolladores que necesiten reproducir exactamente el mismo binario que usa una app comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Depth Anything 3 Small (transformer de estimación de profundidad monocular); U2Netp (U-Net); MiDaS v2.1 Small |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen fija) |
| Tipos de cuantización | FP32 (DA3 Small, MiDaS Small, latent-depth-v2/v3, person-v1); FP16 (U2Netp d0, variantes MNN) |
| Idiomas soportados | no disponible (no aplica, modelo de visión) |
| Licencia | Mixta: Apache-2.0 (DA3, U2Netp, MagicTouch, person/depth), MIT (MiDaS), mixed-apache-2.0-mit a nivel de repo |
| Formato de pesos | TFLite (LiteRT) y MNN; también `.task` de MediaPipe |

Detalle por artefacto:

| Artefacto | Tarea | Precisión | Entrada | Salida | Tamaño (bytes) | Licencia |
|---|---|---|---|---|---|---|
| `da3_small_672x896_fp32.tflite` | Profundidad | FP32 | float32 NCHW [1,3,896,672] | float32 [1,1,896,672] | 105.877.404 | Apache-2.0 |
| `u2netp_d0_320_fp16.tflite` | Saliencia | FP16 pesos, I/O float32 | float32 NHWC [1,320,320,3] | float32 NHWC [1,320,320,1] | 2.378.688 | Apache-2.0 |
| `midas_v2_1_small_256_fp32.tflite` | Profundidad relativa | FP32 | float32 NHWC [1,256,256,3] | [1,256,256] | 66.338.288 | MIT |
| `gesture_recognizer.task` | Gestos | float16 | no disponible | no disponible | 8.373.440 | MediaPipe bundle |
| `magic_touch.tflite` | Segmentación interactiva | float32 | no disponible | no disponible | 6.227.884 | Apache-2.0 |
| `latent-person-v1.tflite` / `.mnn` | Segmentación de personas | fp32 / fp16 | no disponible | no disponible | 16.371.837 / 8.313.124 | Apache-2.0 |
| `latent-depth-v2.tflite` / `.mnn` | Profundidad | fp32 / fp16 | no disponible | no disponible | 98.918.580 / 49.652.180 | Apache-2.0 / MIT |
| `latent-depth-v3.tflite` / `.mnn` | Profundidad | fp32 / fp16 | no disponible | no disponible | 105.877.404 / 95.823.644 | Apache-2.0 |
| `latent-heal-v1.tflite` | Inpainting | fp32 | no disponible | no disponible | 28.141.520 | no disponible (truncado en la model card) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye conversiones de modelos de terceros. Depth Anything 3 Small es un transformer de estimación de profundidad monocular de ByteDance-Seed; la conversión a LiteRT conserva el parámetro `align_corners=true` del modelo original, mantiene el embedding posicional de la cabeza y sustituye la construcción posicional por un "constant bake" separable en x/y verificado exactamente. La entrada es un tensor NCHW fijo de 3 canales y 896 × 672 píxeles, y la salida es un mapa de profundidad de un canal con la misma resolución espacial. El artefacto se declara explícitamente como FP32 y se advierte que no debe describirse como FP16.

U2Netp d0 es una conversión de formato realizada por Clearstate del checkpoint U2Netp estándar (obtenido vía `danielgatis/rembg`), podado a la salida d0 y convertido de ONNX a TFLite el 19 de julio de 2026. No es el modelo `u2net_portrait`. MiDaS v2.1 Small es el fallback heredado de la app, sin modificaciones por parte de Clearstate. Los pares `latent-*-v1/v2/v3` son artefactos empaquetados para descarga en tiempo de ejecución por la app, en versiones LiteRT (FP32) y MNN 3.6.2 (FP16). No se dispone de información sobre datos de entrenamiento, número de tokens (no aplica) ni procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Estimación de profundidad monocular densa a resolución 896 × 672 (DA3 Small) y 256 × 256 (MiDaS Small).
- Segmentación de objetos salientes a 320 × 320 (U2Netp d0).
- Segmentación de personas (person_segmentation) en variantes LiteRT y MNN.
- Inpainting (latent-heal-v1).
- Segmentación interactiva por toque (MagicTouch de Google).
- Reconocimiento de gestos de mano (gesture_recognizer de MediaPipe).
- Inferencia en dispositivo en Android mediante LiteRT y MNN 3.6.2, con soporte previsto de aceleración NPU (estado de promoción bloqueado pendiente de validación).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües: es una colección de modelos de visión.

## Casos de uso

- Efectos de profundidad en tiempo real en una app de cámara: DA3 Small genera un mapa de profundidad denso a 896 × 672 que permite aplicar desenfoque de fondo selectivo o bokeh sintético sobre la imagen capturada, con una resolución suficiente para pantallas de móvil modernas.
- Segmentación de sujeto para retrato: `latent-person-v1` en variantes LiteRT (FP32) y MNN (FP16) permite recortar a la persona y sustituir el fondo; la variante MNN de 8,3 MB reduce el tamaño de descarga en dispositivos con almacenamiento limitado.
- Eliminación de objetos no deseados: `latent-heal-v1` (inpainting, 28,1 MB) combinado con la máscara de saliencia de U2Netp permite rellenar regiones seleccionadas por el usuario directamente en el dispositivo, sin subir la imagen a un servidor.
- Segmentación interactiva por toque: MagicTouch permite al usuario tocar una región y obtener una máscara precisa, útil para selecciones finas en edición fotográfica móvil.
- Control por gestos: `gesture_recognizer.task` de MediaPipe habilita disparadores de cámara sin contacto físico, útil en modo trípode o manos ocupadas.
- Reproducibilidad de builds en CI: el repositorio fija commit, tamaño y SHA-256 de cada artefacto antes de empaquetarlo en el APK, lo que permite a un equipo de ingeniería verificar que el binario descargado coincide byte a byte con el validado, integrable en pipelines de compilación.
- Evaluación de alternativas de profundidad: mantener MiDaS v2.1 Small como fallback y DA3 Small como opción principal permite comparar latencia y calidad en el mismo dispositivo antes de promover un modelo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta estados de admisión cualitativos: DA3 Small está "admitido en CPU de LiteRT" y su promoción a producción está bloqueada pendiente de las puertas de NPU, calidad, memoria, latencia y térmica. No se proporcionan cifras de latencia ni throughput.

## Requisitos de hardware

- El repositorio está orientado a Android en dispositivo; no se documentan requisitos de VRAM de escritorio.
- Tamaño de los artefactos como referencia de memoria: DA3 Small FP32 ~106 MB; MiDaS Small FP32 ~66 MB; `latent-depth-v2` FP32 ~99 MB / MNN FP16 ~50 MB; `latent-depth-v3` FP32 ~106 MB / MNN FP16 ~96 MB; U2Netp d0 ~2,4 MB; person-v1 ~16 MB / ~8 MB; heal-v1 ~28 MB.
- El repositorio de 1,3 GB incluye todos los artefactos y los scripts de procedencia; en el dispositivo solo se descarga el par necesario.
- Aceleración: LiteRT con CPU validada; NPU pendiente de validación. Se mencionan binarios de contexto QNN de Qualcomm como entradas de build específicas de dispositivo, no redistribuidas.
- Despliegue: LiteRT (TFLite) y MNN 3.6.2; modelos MediaPipe en formato `.task`. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a estos modelos de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Precisión | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DA3 Small (este repo, LiteRT) | Profundidad | 896 × 672 | FP32 | ~106 MB | Apache-2.0 | TFLite, Android |
| MiDaS v2.1 Small (este repo) | Profundidad | 256 × 256 | FP32 | ~66 MB | MIT | TFLite, fallback |
| `litert-community/Depth-Anything-3-Small` | Profundidad | no disponible | no disponible | no disponible | Apache-2.0 (upstream) | Conversión comunitaria de referencia |
| U2Netp d0 (este repo) | Saliencia | 320 × 320 | FP16 pesos | ~2,4 MB | Apache-2.0 | TFLite |

La comparativa se limita a los artefactos documentados en la propia model card; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- No es un modelo único ni un modelo entrenado por el autor: es una colección de conversiones con licencias heterogéneas; la licencia a nivel de repositorio no debe inferirse para un archivo distinto.
- La model card advierte explícitamente de que registra procedencia de ingeniería y no constituye una afirmación de calidad de producción ni una opinión legal.
- DA3 Small no está promovido a producción: bloqueado pendiente de validación en NPU, calidad, memoria, latencia y térmica.
- La conversión de DA3 Small no es el binario publicado por el repositorio comunitario y no debe describirse como FP16.
- U2Netp d0 no es el modelo `u2net_portrait` entrenado por separado; es una poda del U2Netp estándar.
- Los binarios de contexto QNN de Qualcomm no se redistribuyen por ser específicos de dispositivo y carecer de autorización para destino externo.
- La entrada de DA3 Small es fija (896 × 672, NCHW); no admite resoluciones arbitrarias sin reconversión.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe porque no aplican a modelos de visión de este tipo; no obstante, los modelos de profundidad y segmentación pueden fallar en escenas con poca luz, superficies reflectantes o geometrías ambiguas.
- La entrada de la model card referida a `latent-heal-v1` aparece truncada en la información disponible, por lo que su licencia no puede confirmarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thetechgeekko/latent-android-models
- Modelo base: https://huggingface.co/depth-anything/DA3-SMALL
- Repositorio fuente de Depth Anything 3: https://github.com/ByteDance-Seed/depth-anything-3
- Conversión comunitaria de referencia: https://huggingface.co/litert-community/Depth-Anything-3-Small
- U-2-Net (arquitectura upstream): https://github.com/xuebinqin/U-2-Net
- rembg (origen del checkpoint U2Netp): https://github.com/danielgatis/rembg
- Procedencia y manifiestos: `provenance/ADMISSION.json` y `provenance/MANIFEST.json` dentro del repositorio
- Licencia Apache-2.0: `LICENSE` en el repositorio; licencia MIT de MiDaS: `MIDAS_MIT.txt`; atribuciones: `NOTICE.md`
