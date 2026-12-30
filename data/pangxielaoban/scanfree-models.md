# Pangxielaoban/scanfree-models

## Resumen

`Pangxielaoban/scanfree-models` no es un modelo unico, sino un repositorio espejo que agrupa 8 grupos de pesos ONNX (2.048.964.528 bytes, aproximadamente 1954 MiB) empleados por la aplicacion ScanFree en PC/Web y Android. Lo mantiene el usuario Pangxielaoban y su funcion es servir como espejo de descarga bajo demanda (por ejemplo, desde `hf-mirror.com`), con verificacion de tamano y SHA-256 mediante un manifiesto. Las tareas cubren procesamiento de documentos e imagen: segmentacion de retrato para fotos de carnet (MODNet), segmentacion de trazos de escritura a mano (dehand, version propia v0.31), OCR de formulas LaTeX (rapid-latex-ocr), deteccion y conteo de objetos (YOLOv8n), borrado generativo (LaMa), traduccion chino-ingles (OPUS-MT), restauracion facial (GFPGAN 1.4) y colorizacion semantica (DDColor).

Es relevante porque ilustra un patron de despliegue en dispositivo (`on-device`) con pesos ONNX preexportados que no se empaquetan en el APK y se descargan bajo demanda. Salvo el modelo `dehand`, todos los archivos son copias sin modificar de pesos publicados por terceros, aunque la model card no identifica los commits concretos (solo la fecha de actualizacion: 30 de diciembre de 2026). No se aportan descargas ni valoraciones (0/0) ni informacion de idiomas, pipeline o benchmarks.

El valor practico del repositorio esta en la infraestructura de distribucion (manifiesto con hashes, rutas de descarga parametrizables por variables de entorno) mas que en aportaciones algoritmicas propias. Su principal caveat es la heterogeneidad de licencias, con al menos un componente restringido a uso no comercial.

## Especificaciones tecnicas

Los datos disponibles son a nivel de repositorio y de archivo; no existen, en la informacion proporcionada, parametros de un modelo base unico, contexto ni idiomas declarados.

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo de 8 grupos de modelos ONNX: U-Net/IS-Net (dehand, MODNet), YOLOv8n (CNN detectora), encoder-decoder para OCR de formulas (rapidlatex), entre otros no detallados |
| Parametros totales | no disponible (la model card solo da tamano de archivo; no se declara recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica / no disponible (modelos de vision y un NMT encoder-decoder sin ventana de contexto declarada) |
| Tipos de cuantizacion | ONNX exportado; el `nmt_zh_en` usa un decoder ONNX cuantizado. No se detallan esquemas de cuantizacion (INT8, FP16, etc.) para el resto |
| Idiomas soportados | No declarados en metadatos. Funcionalmente: chino-ingles (`nmt_zh_en`) y LaTeX (`rapidlatex`); el resto no depende de idioma |
| Licencia | `license: other`, con `license_name: mixed-see-model-table`; licencias individuales en la tabla de modelos (Apache-2.0, MIT, CC BY 4.0, research-noncommercial, y componentos sin licencia declarada) |
| Formato de pesos | ONNX (`.onnx`) mas `tokenizer.json`, `vocab.json`, `config.json`, `generation_config.json` y `hub_manifest.json` |
| Tamano total del repositorio | 2.048.964.528 bytes (aproximadamente 1954.0 MiB) |
| Herramientas de integracion | `hub_manifest.json` con bytes y SHA-256 exactos; variables `SCANFREE_MODEL_HUB_MANIFEST`, `SCANFREE_IDPHOTO_ONNX`, `SCANFREE_COUNTCAM_ONNX`, `SCANFREE_FORMULA_MODEL_DIR`, `SCANFREE_DEHAND_ONNX`, `SCANFREE_INPAINT_ONNX`, `SCANFREE_NMT_MODEL`, `SCANFREE_RESTORE_ONNX`, `SCANFREE_COLORIZE_ONNX` |

Desglose por componentes:

| Model id | Funcion | Archivos y tamano | Licencia |
|---|---|---|---|
| `modnet` | Segmentacion de retrato | `modnet/modnet.onnx` 25.888.640 B | Apache-2.0 |
| `yolov8n` | Deteccion/conteo de objetos | `yolov8n/yolov8n.onnx` 12.851.145 B | No declarada en origen; serie YOLOv8 de Ultralytics (normalmente AGPL-3.0) |
| `rapidlatex` | OCR de formulas | `encoder.onnx` 89.008.136 B + `decoder.onnx` 50.952.726 B + `image_resizer.onnx` 38.967.751 B + `tokenizer.json` 24.174 B = 178.952.787 B | MIT |
| `dehand` | Eliminacion de escritura a mano | `dehand_seg_unet5_v31.onnx` 24.913.242 B | Estudio/no comercial (research-noncommercial) |
| `lama` | Borrado generativo (inpainting) | `lama_fp32.onnx` 208.044.816 B | Apache-2.0 |
| `nmt_zh_en` | Traduccion chino a ingles | encoder 209.938.220 B + decoder 59.842.102 B + tokenizer/vocab/config = 277.911.249 B | Apache-2.0 y CC BY 4.0 segun la model card de origen |
| `gfpgan` | Restauracion facial (GFPGAN 1.4) | `gfpgan_1.4.onnx` 340.299.087 B | No declarada en origen; consultar TencentARC/GFPGAN |
| `ddcolor` | Colorizacion semantica | `ddcolor.onnx` 980.103.562 B | No declarada en origen; consultar proyecto original |

## Arquitectura y entrenamiento

No hay un modelo entrenado de forma central. Los componentes son exportaciones ONNX de terceros, salvo `dehand`. `modnet` (segmentacion de mattes de retrato ligeros), `lama` (modelo de inpainting FFC/residual de alta resolucion), `gfpgan` 1.4 (red de restauracion facial con deteccion facial previa fuera del paquete) y `ddcolor` (colorizacion semantica) funcionan como modelos de imagen a imagen. `yolov8n` es una CNN ligera de deteccion con pesos COCO, orientada al conteo en la aplicacion CountCam. `rapidlatex` se compone de encoder de imagen, decoder autoregresivo, un `image_resizer` previo y un tokenizador, mientras que `nmt_zh_en` es un encoder-decoder de traduccion (OPUS-MT) con decoder cuantizado.

El unico entrenamiento propio declarado es `dehand` v0.31, una U-Net de segmentacion con 5 clases. Se entrenio con datos sinteticos v0.2/v0.3, un subconjunto de entrenamiento de ExamInk-Seg y etiquetado debil de un profesor de tipo smartphone (distilacion a partir de IS-Net v0.29). La version base era `guoguo27/handwriting-segmenter` (Apache-2.0, IS-Net de 4 clases, 176.174.239 B) y v0.32 no mejoro el rendimiento, por lo que no se adopto. No se informa del numero de tokens, epocas, dimensiones de entrada/salida ni metricas de validacion. Tampoco se indica si hubo RLHF, DPO o tecnicas de decodificacion especulativa, atencion lineal o mecanismos equivalentes.

## Capacidades

- Segmentacion de retrato en primer plano para fotos de carnet y cambio de fondo (`modnet`).
- Eliminacion de escritura a mano sobre documentos escaneados, con segmentacion en 5 clases (`dehand` v0.31).
- Reconocimiento local de formulas matematicas y conversion a LaTeX (`rapidlatex`).
- Deteccion y conteo de objetos tipo COCO, para la funcion CountCam (`yolov8n`).
- Relleno generativo de regiones borradas en imagenes (`lama`, FP32).
- Traduccion chino a ingles ejecutada en dispositivo (`nmt_zh_en`).
- Restauracion facial generativa en fotos antiguas (`gfpgan` 1.4).
- Colorizacion semantica de imagenes en gris o con color deteriorado (`ddcolor`).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo `thinking`, vision general o audio. Las etiquetas think no aparecen en la informacion.
- Capacidad multilingue limitada al par chino-ingles del modelo de traduccion; el resto de modelos procesa imagenes y no depende de un idioma concreto.

## Casos de uso

- Digitalizacion de apuntes o examenes resueltos: aplicar `dehand` v0.31 para separar el trazo manuscrito del contenido impreso; la U-Net de 5 clases y 24,9 MB permite ejecutar la segmentacion en un portatil o telefono sin GPU dedicada, siempre que el uso sea de investigacion o no comercial.
- Conversion de formulas a LaTeX en editor de documentos: `rapidlatex` recibe el recorte de formula, ejecuta el `image_resizer` y genera la secuencia LaTeX con el decoder; el MIT facilita su integracion en herramientas de escritura.
- Generacion de fotos de carnet con fondo uniforme: `modnet` genera el canal alfa y la aplicacion compone el color de fondo; su tamano (25,9 MB) y licencia Apache-2.0 lo hacen apto para refresco de fotos de carnet en aplicaciones.
- Limpieza de imagenes escaneadas con manchas o elementos indeseados: `lama` rellena la region seleccionada por el usuario; se usa en un flujo de "borrado generativo" sobre documentos o fotos y exige GPU para mantener latencia baja en resoluciones altas.
- Conteo automatico de objetos en fotografia (inventario, obra, agricultura): `yolov8n` detecta cajas COCO y la aplicacion cuenta instancias; el archivo es de 12,9 MB, adecuado para movil, pero hay que revisar la licencia de Ultralytics antes de embarcarlo.
- Traduccion de documentos chinos a ingles sin salida a la red: `nmt_zh_en` (278 MB en total) permite traducir texto reconocido por OCR o por el usuario en un equipo sin conexion; la licencia mixta Apache-2.0/CC BY 4.0 debe revisarse segun el uso.
- Restauracion y colorizacion de fotografia historica: `gfpgan` 1.4 corrige caras y `ddcolor` aplica color semantico; el flujo tarda mas por los 340 MB y 980 MB de pesos y no tiene licencia clara en origen, por lo que conviene validar el uso antes de distribuirlo.
- Canal de distribucion de modelos en intranet: usar `hub_manifest.json` con `SCANFREE_MODEL_HUB_MANIFEST` para sincronizar 8 modelos con verificacion de tamano y SHA-256, util en despliegues offline o en redes con acceso limitado a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo hay hashes SHA-256 y tamanos de archivo; no se reportan metricas de precision (mIoU, F1, BLEU, PSNR, LPIPS) ni latencias medidas.

## Requisitos de hardware

- VRAM para inferencia: no disponible como dato oficial; depende de cada componente y de la resolucion de entrada. Como referencia de los pesos: `ddcolor` 980 MB (FP32) y `gfpgan` 340 MB (FP32) son los mas pesados; `lama` 208 MB; `nmt_zh_en` 278 MB; `rapidlatex` 179 MB; `modnet` 25,9 MB; `yolov8n` 12,9 MB; `dehand` 24,9 MB.
- GPU recomendadas: no se especifican. Por tamano, `modnet`, `yolov8n` y `dehand` caben en CPU; `rapidlatex`, `nmt_zh_en` y `lama` funcionan en CPU con latencias mayores y en GPU consumer (por ejemplo, RTX 4090) sin problema de memoria; `gfpgan` y `ddcolor` se benefician claramente de GPU.
- GPU consumer: todos los componentes son compatibles con cuantizacion FP32 declarada al menos para `lama` (`lama_fp32.onnx`). No se da una lista de GPUs validadas ni VRAM minima por modelo.
- Despliegue: el runtime de referencia es ONNX Runtime via la aplicacion ScanFree; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y tipo de modelos. La descarga usa `tools/download_models.py --download <id> --check` y el manifiesto `hub_manifest.json`.
- Latencia y throughput: no disponibles; no hay mediciones publicadas en la model card.

## Comparativa con modelos similares

| Aspecto | `scanfree-models` (conjunto) | `Pangxielaoban/scanfree-dehand` | Modelos individuales de origen (`Xenova/modnet`, `Carve/LaMa-ONNX`, `Helsinki-NLP/opus-mt-zh-en`, etc.) |
|---|---|---|---|
| Naturaleza | Repositorio espejo con 8 grupos ONNX | Repositorio del modelo propio `dehand` | Un modelo por repositorio |
| Tamano | 1.954,0 MiB en total | No indicado (mismo archivo v0.31 de 24,9 MB citado) | Variable segun modelo |
| Parametros totales | No disponible | No disponible | No disponible en la informacion |
| Contexto | No aplica (vision/NMT) | No aplica | No aplica |
| Licencia | Mixta (`other`, `mixed-see-model-table`) | Research no comercial | Individual (Apache-2.0, MIT, CC BY 4.0, otras sin declarar) |
| Disponibilidad | Descarga directa con SHA-256 y espejo `hf-mirror.com` | Fuente de actualizacion para Android | Descarga desde repositorios originales o `Xenova` |

Comparativa con alternativas de la misma categoria: no disponible. La model card no menciona modelos competidores ni ofrece metricas comparativas.

## Limitaciones y advertencias

- Licencias heterogeneas: `yolov8n`, `gfpgan` y `ddcolor` no declaran licencia en sus repositorios de origen; la model card pide consultar Ultralytics (habitualmente AGPL-3.0), TencentARC/GFPGAN y el proyecto DDColor. No es seguro asumir uso comercial libre.
- `dehand` v0.31 es research-noncommercial: se entreno con un subconjunto de ExamInk-Seg, cuyos datos derivan de SCUT-EnsExam (CC BY-NC-ND 4.0), y con etiquetado debil de un profesor de tipo telefono (IS-Net v0.29). Para uso comercial hay que reentrenar con datos comerciales o conseguir autorizacion. La model card indica que el propietario acepta el riesgo y lo hospeda publicamente.
- `nmt_zh_en`: la model card de origen marca Apache-2.0 y CC BY 4.0; hay que revisar cual aplica y cumplir sus condiciones (atribucion, en el caso de CC BY).
- Al ser copias sin modificar de pesos de terceros, no hay compromiso de reproduccion de los resultados de sus papers originales, ni versionado de commit de origen, solo una fecha de actualizacion.
- Estado del repositorio: 0 descargas y 0 valoraciones publicas; no hay evidencia de validacion independiente.
- No se aportan metricas de precision, sesgos ni evaluaciones de robustez para ningun componente.
- Riesgo de alucinacion relevante en `rapidlatex` (generacion de LaTeX incorrecto en formulas complejas o mal recortadas) y en `nmt_zh_en` (traduccion inexacta en dominios tecnicos), aunque no se cuantifica.
- Depende de corroboracion de integridad: cada archivo debe validarse por tamano y SHA-256; la model card advierte de que la fuente de verdad completa es `hub_manifest.json` dentro del repositorio.
- Hasta la version v0.31, el archivo `dehand` anterior (176.174.239 B) queda sustituido; hay que evitar mezclar versiones.
- No hay informacion sobre idiomas, contexto ni requisitos de licencia expresa para redistribucion; tampoco se detalla que ocurre si un titular retira sus pesos (la model card solo remite a abrir un Issue).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pangxielaoban/scanfree-models
- Archivo de manifiesto: https://huggingface.co/Pangxielaoban/scanfree-models/resolve/main/hub_manifest.json
- Espejo alternativo: https://hf-mirror.com/Pangxielaoban/scanfree-models/resolve/main/
- Repositorio del modelo propio dehand: https://huggingface.co/Pangxielaoban/scanfree-dehand
- Origenes de los pesos:
  - https://huggingface.co/Xenova/modnet
  - https://huggingface.co/kshitijjjjjjjjjjjjjjjj/yolov8n-coco-onnx
  - https://huggingface.co/inYourOwnBrowser/rapid-latex-ocr-onnx
  - https://huggingface.co/guoguo27/handwriting-segmenter
  - https://huggingface.co/Carve/LaMa-ONNX
  - https://huggingface.co/Xenova/opus-mt-zh-en
  - https://huggingface.co/Helsinki-NLP/opus-mt-zh-en
  - https://huggingface.co/facefusion/models-3.0.0
- Papers, blogs, demos y repositorios de codigo: no disponibles en la informacion proporcionada.
