# StereoMaker/SHARP-litert-android

## Resumen

SHARP LiteRT for Android es una derivación no oficial del modelo SHARP de Apple, publicada por StereoMaker, que convierte una única fotografía en una escena de 3D Gaussian Splatting (3DGS) ejecutándose íntegramente en un teléfono Android en un tiempo aproximado de 30 a 70 segundos. El paquete redistribuye los pesos de Apple en nueve modelos `.tflite` encadenados (encoder ViT, particiones del transformer de parches, módulo de fusión, decoder de profundidad, cabeza de disparidad y decoder gaussiano), empaquetados en un ZIP de 483 MB (579 MB descomprimido) y acompañados de un script de referencia en Python (`run_sharp.py`) que reproduce la inferencia completa de foto a fichero PLY.

El interés de esta versión radica en que traslada un pipeline de reconstrucción 3D por imagen que normalmente exige GPU de escritorio a LiteRT con aceleración GPU (fp16 con acumulación fp32) y respaldo por CPU, sin dependencias más allá de `ai-edge-litert`, NumPy y Pillow. El modelo base es `apple/Sharp` y la licencia heredada es Apple Machine Learning Research Model License (apple-amlr), que restringe su uso a investigación y a fines no comerciales. Las etiquetas de idiomas no están disponibles y la ficha se apoya en la documentación técnica del repositorio y en los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de 3D Gaussian Splatting por imagen única: encoder ViT de 24 bloques (los pesos se dividen en `encoder` y 4 particiones de 6 capas), fusionador multi-escala, decoder de profundidad, cabeza de disparidad y decoder gaussiano; 9 modelos TFLite encadenados |
| Parámetros totales | No disponible (el repo ocupa 0,5 GB; el ZIP pesa 483 MB y 579 MB descomprimido) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 1536 × 1536 píxeles troceada en 21 parches de 384 × 384 (16 en la imagen completa, 4 a 1/2 y 1 a 1/4). Salida de N = 1.179.648 gaussianas (2 capas de 768 × 768) |
| Tipos de cuantización | Pesos `.tflite` convertidos constituyen la cuantización derivada del modelo base; ejecución GPU en fp16 con acumulación fp32 y fallback a CPU. No se detallan otros esquemas (int8, etc.) |
| Idiomas soportados | No disponibles |
| Licencia | apple-amlr (Apple Machine Learning Research Model License) |
| Formato de pesos | LiteRT / TFLite (`.tflite`, tensores float32 en NHWC), empaquetados en `sharp_litert_v1.zip`; salida en PLY estándar de 3DGS |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de `apple/Sharp` (relación `quantized` con respecto al modelo base). La inferencia, documentada en `run_sharp.py`, consta de cuatro fases. En el preprocesamiento, la fotografía se reorienta según EXIF, se redimensiona por estirado a 1536 × 1536, se calcula `disparity_factor = focal_px / width` y se extraen 21 parches de 384 × 384 sin solapamiento a tres escalas. A continuación se ejecutan los nueve modelos en orden: `encoder` procesa el parche 20 (imagen completa) en CPU y produce `[1,577,1024]`; `part0_6` se ejecuta una vez por parche (GPU o CPU); `part6_12`, `part12_18` y `part18_24` procesan los tokens restantes; `merge` combina y sobremuestrea los mapas de características en CPU (48²×1024, 96²×1024, 192²×512 y dos de 384²×256); `decoder` y `head` se ejecutan en GPU y este último por teselas de 128 × 128 con 4 píxeles de solapamiento; finalmente `finish`, también en GPU, decodifica las gaussianas.

Las entradas de `decoder` y `head` se escalan por 64 y las de `finish` por 16, dividiendo las salidas por el mismo factor, un recurso documentado para preservar la precisión de valores pequeños en fp16 sobre algunas GPU. La disparidad se normaliza para que el punto más cercano tenga profundidad 1 antes de entrar en `finish`. En la composición, las dos salidas de `finish` son diferencias respecto a gaussianas iniciales colocadas sobre la rejilla de píxeles, y `compose()` genera las 1.179.648 gaussianas con `mean_vectors`, `singular_values`, `quaternions` (w, x, y, z, sin normalizar), `colors` en RGB lineal y `opacities`. El postprocesado normaliza cuaterniones, proyecta a espacio de cámara con `S = diag(width/(2·focal_px), height/(2·focal_px), 1)` y obtiene escala y rotación mediante eigendescomposición de la covarianza. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO, ya que esta publicación solo redistribuye pesos convertidos y código de inferencia.

## Capacidades

- Reconstrucción 3D a partir de una única imagen: genera una escena de 3D Gaussian Splatting completa con 1.179.648 gaussianas distribuidas en dos capas de 768 × 768.
- Estimación de profundidad y disparidad mediante el decoder de profundidad y la cabeza de disparidad (2 capas), con salida de `[1,544,544,2]` antes de remuestrear.
- Inferencia local en Android con LiteRT: las etapas pesadas se ejecutan en GPU (calcula en fp16 y acumula en fp32) y los mismos ficheros funcionan en CPU; no requiere servidores ni servicios en la nube.
- Ejecución de referencia en PC: `run_sharp.py` completa todo el pipeline foto a PLY sobre la CPU con `ai-edge-litert` 2.5.0, NumPy y Pillow (probado en Windows con Python 3.12).
- Exportación a PLY compatible con visores y pipelines de 3DGS estándar: campos `x y z`, `f_dc_*`, `opacity`, `scale_*` y `rot_*`, con color convertido a sRGB, opacidad en logit y escala en logaritmo natural.
- Gestión de orientación EXIF y longitud focal: acepta fotos con metadatos de orientación y permite indicar `focal_px`; si se desconoce, usa `focal_px = width`.
- Ejecución por etapas con carga individual de modelos para limitar la memoria residente: se mantiene un modelo en memoria a la vez.
- No se documentan capacidades de generación de texto, código, matemáticas, visión por lenguaje, tool calling, agentes ni audio: la tarea del modelo es exclusivamente `image-to-3d`.

## Casos de uso

- Captura 3D en el propio dispositivo: una aplicación Android de fotografía puede tomar una foto y generar un splash gaussiano en 30 a 70 segundos sin enviar la imagen a un servidor, lo que evita costes de red, latencia subida-bajada y problemas de privacidad del contenido.
- Revisión de inmuebles y espacios interiores en campo: técnicos que fotografían habitaciones o locales pueden obtener un PLY para inspeccionar la reconstrucción antes de abandonar la ubicación, ya que el pipeline no necesita conexión y los fallos de encuadre se detectan al instante.
- Prototipado de AR móvil: desarrolladores que experimentan con renderizado de splats en Android pueden generar activos de prueba con hardware real y licencia de investigación, sin depender de estaciones de escritorio ni de servicios gestionados.
- Investigación en reconstrucción monocular: para estudios de error de profundidad, artefactos de decodificación o consistencia de cuaterniones, la referencia en Python (`run_sharp.py`) permite ejecutar exactamente el mismo modelo en PC y comparar su comportamiento con la variante Android.
- Verificación en pipelines de CI: un test de integración puede ejecutar `run_sharp.py` sobre una foto fija y comprobar que la salida PLY conserva el número esperado de gaussianas y los campos requeridos, detectando roturas en conversiones de pesos o cambios de precisión antes de publicar artefactos.
- Demostraciones educativas en dispositivos: el repositorio incluye el SHA-256 del ZIP y la lista de dependencias mínimas (`ai-edge-litert`, `numpy`, `pillow`), lo que facilita reproducir el flujo en un aula o taller con teléfonos de gama alta actuales.
- Evaluación comparativa local frente a ONNX: el autor referencia `StereoMaker/SHARP-onnx-android` como alternativa CPU; con ambos artefactos se puede medir en el mismo teléfono la relación de velocidad (el agente indica que LiteRT es entre 2 y 4 veces más rápido) y el uso de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Únicamente consta el dato de latencia descrito por el autor: aproximadamente 30 a 70 segundos para generar una escena 3DGS completa en un teléfono Android, y una aceleración de entre 2 y 4 veces respecto a la variante ONNX Runtime documentada en `StereoMaker/SHARP-onnx-android`.

## Requisitos de hardware

- VRAM/RAM: no disponible de forma explícita. Los 9 modelos TFLite descomprimidos ocupan 579 MB, por lo que se debe presupuestar memoria para un modelo cargado a la vez más los tensores intermedios (los mapas de características `merge` alcanzan 384²×256 y el estado del transformer llega a `[1,577,1024]`).
- GPU en Android: el pipeline está pensado para GPU móvil mediante LiteRT GPU 2.5.0 (`com.google.ai.edge.litert:litert-gpu`) y requiere declarar `libOpenCL.so` como `uses-native-library` opcional en el manifiesto. No se enumeran modelos concretos de smartphone ni de SoC probados.
- GPU de escritorio o portátil: no se documenta hardware probado para GPU; la ejecución de referencia en PC es por CPU.
- Consumidor: no hay datos de admisión en GPU de consumidor como RTX 4090; la referencia es un flujo móvil, no de servidor. Los modelos están en TFLite y no se ofrecen pesos en safetensors ni GGUF.
- Despliegue: LiteRT (Android y escritorio con `ai-edge-litert` 2.5.0), más un script Python de referencia. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta tarea.
- Latencia y throughput: entre 30 y 70 segundos por imagen en teléfono Android según el autor; sin datos de throughput por segundo ni de consumo energético. En PC con CPU solo se confirma que funciona, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Tarea | Formato / runtime | Estado de cuantización | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| StereoMaker/SHARP-litert-android | image-to-3d (3DGS por imagen única) | LiteRT/TFLite, GPU fp16 + CPU | Derivado cuantizado de `apple/Sharp` | apple-amlr (uso no comercial) | Hugging Face, ZIP de 483 MB + `run_sharp.py` | 21 parches, 9 modelos encadenados, 30-70 s en Android |
| StereoMaker/SHARP-onnx-android | image-to-3d (3DGS por imagen única) | ONNX Runtime, solo CPU | No detallado | No disponible en la información | Hugging Face, repositorio hermano citado por el autor | Según el autor, entre 2 y 4 veces más lento que la versión LiteRT |
| apple/Sharp | image-to-3d (3DGS por imagen única) | Modelo base original | No aplica | apple-amlr | Hugging Face | Modelo base del que derivan ambas conversiones; este paquete no lo describe en detalle |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Restricción de licencia: apple-amlr limita el uso a investigación y fines no comerciales. El autor lo repite explícitamente ("Research purposes only. Non-commercial"), por lo que integrar el modelo en aplicaciones comerciales de Google Play no está permitido sin permisos adicionales de Apple.
- Derivado no oficial: este repositorio no está afiliado ni respaldado por Apple; los problemas de conversión, precisión o rendimiento deben reportarse a StereoMaker, no a Apple.
- Precisión numérica dependiente del dispositivo: aunque se escala por 64 y 16 las entradas de `decoder`, `head` y `finish` y se usa fp16 con acumulación fp32 en GPU, no se documentan pruebas de validación numérica por modelo de teléfono ni comparación cuantitativa entre la salida de LiteRT y la del modelo original en todos los casos.
- Reconstrucción monocular: la escena se genera a partir de una sola foto y de dos capas de gaussianas; queda implícito el riesgo de pose, geometría oculta y profundidad ambigua en superficies sin textura o con reflexiones, y no se documenta ningún control de calidad de la salida.
- Dependencia de la focal: el resultado depende de `disparity_factor = focal_px / width`; si la cámara no proporciona focal, se asume `focal_px = width`, lo que puede distorsionar la escala y la geometría de la escena.
- Requisitos del manifiesto: en Android es necesario declarar `libOpenCL.so` como librería nativa opcional; su ausencia puede forzar la ejecución en CPU o impedir el arranque de la ruta GPU, no cubierta en detalle.
- Idiomas: no disponibles en los metadatos, aunque la tarea no es textual, por lo que no hay implicaciones lingüísticas conocidas.
- Sesgos: no se publica información sobre sesgos del modelo base ni sobre sesgos en la reconstrucción de rostros, cuerpos o entornos según datos de entrenamiento.
- Alucinación: no es aplicable en su sentido textual habitual, pero conviene advertir que el modelo infiere geometría no observable en la foto, por lo que las partes no visibles son reconstrucciones sintéticas y no mediciones.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, versión creada y actualizada el 2026-12-24; no hay historial de mantenimiento ni soporte de la comunidad que permita asumir estabilidad a largo plazo.
- Sin datos de benchmarks ni de pruebas de hardware: no es posible inferir el error absoluto de profundidad ni el comportamiento en gamas de teléfono bajas sin medirlo localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StereoMaker/SHARP-litert-android
- Modelo base: https://huggingface.co/apple/Sharp
- Variante ONNX Runtime para Android: https://huggingface.co/StereoMaker/SHARP-onnx-android
- Artículo asociado (etiqueta del repo): arxiv:2512.10685 (https://arxiv.org/abs/2512.10685)
- Ficheros del repositorio: `sharp_litert_v1.zip` (SHA-256 `4d6b750fc0a756a9e5515f845d07a065e16cb1aa8c0a6baedb607a28e2029c41`), `run_sharp.py` y `LICENSE`
