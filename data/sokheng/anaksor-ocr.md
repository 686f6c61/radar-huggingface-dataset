# Sokheng/anaksor-ocr

## Resumen

anaksor-ocr es un sistema OCR de dos etapas para jemer (khmer) y latin, publicado por el desarrollador Sokheng. Combina un detector de lineas de texto (Mobile DBNet++ con backbone RepViT) y un reconocedor de texto (SVTRv2-B con cabeza CTC), que trabajan en cadena: el detector localiza las lineas y el reconocedor lee cada recorte. Es la base del paquete Python `anaksor-ocr` y de la demo alojada en ocr.sokhengdin.dev.

El modelo resuelve un nicho poco cubierto: el OCR de jemer, un alfabeto con clusters de caracteres, marcas diacriticas y orden de normalizacion complejo (UTN #61), que los OCR genericos suelen fallar. Se distribuye en dos formatos, ONNX y safetensors, junto con checkpoints de entrenamiento en `.pth` y ficheros de configuracion `.yml`.

La version actual es reconocimiento v4 y deteccion DBNet++ v1 (etiqueta `rec-v4-det-dbpp-v1`). El repositorio ocupa 0,4 GB y la licencia es Apache 2.0, lo que permite uso comercial. Es relevante para digitalizacion de documentos jemer, procesamiento de recibos y lectura de carteles en fotografia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion: Mobile DBNet++ (RepViT + RSEFPN + Adaptive Scale Fusion + DB head). Reconocimiento: SVTRv2-B encoder + cabeza CTC |
| Parametros totales | Detector: 3,15 M. Reconocedor: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; reconocedor limitado a 140 caracteres por linea |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y safetensors sin cuantizacion declarada) |
| Idiomas soportados | jemer (km) y latin/ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors`, `.onnx`, `.pth` (checkpoints de entrenamiento) y `.yml` (configuracion) |

## Arquitectura y entrenamiento

El detector es un Mobile DBNet++ (Liao et al., TPAMI 2022, arXiv:2202.10304) con backbone RepViT, modulo RSEFPN, bloque Adaptive Scale Fusion (que anade 21k parametros, hasta 3,15 M en total) y cabeza DB. Se inicializo desde la version de deteccion v3 y se afino durante 40 epocas sobre KhmerST, paginas sinteticas, recibos y carteles con fuentes latinas de display, y 3.000 imagenes de HierText; el texto jemer sin etiquetar de KhmerST se pseudoetiqueto cuando el reconocedor lo leia con alta confianza. La novedad de esta version es el aumento de datos en todos los angulos, que mejora la deteccion de texto rotado.

El reconocedor es un SVTRv2-B (arXiv:2205.00159) afinado desde el modelo preentrenado en chino de OpenOCR. El entrenamiento usa recortes de KhmerST (62k lineas impresas y 4,2k manuscritas), los conjuntos c_khmer_gemma_ocr_train y khmer-hanuman-100k, recortes de lineas en ingles de HierText y 300k lineas sinteticas renderizadas con HarfBuzz a partir del diccionario jemer y de Wikipedia. El 40% de los recortes reales recibe margenes aleatorios para imitar las cajas que produce un detector. El conjunto de caracteres tiene 211 simbolos mas espacio, la altura de entrada es 48 px y las lineas de mas de 20 veces su altura se leen como ventanas solapadas que se unen en clusters jemer completos. Etiquetas y predicciones pasan por el mismo normalizador jemer, que elimina ZWSP/ZWNJ y fija el orden de las marcas segun UTN #61.

## Capacidades

- Deteccion de lineas de texto en documentos, recibos, carteles y fotografias, incluido texto rotado en cualquier angulo.
- Reconocimiento de texto jemer impreso y, con menor precision, manuscrito.
- Reconocimiento de texto latin e ingles, tanto en documentos como en fotografia.
- Lectura de lineas mixtas jemer + latin en el mismo recorte.
- Procesamiento de lineas largas mediante ventanas solapadas unidas en clusters jemer completos.
- Inferencia en ONNX Runtime (sin PyTorch) o en PyTorch con CUDA y Apple MPS.
- Verificacion de integridad de pesos mediante SHA-256 y carga sin ejecucion de codigo.
- Normalizacion linguistica del jemer conforme a UTN #61 en etiquetas y predicciones.

## Casos de uso

- Digitalizacion de documentos administrativos jemer: el detector localiza las lineas en escaneos y el reconocedor las transcribe; el normalizador UTN #61 garantiza que los clusters y marcas queden en el orden canonico, lo que simplifica la indexacion posterior.
- Procesamiento de recibos y facturas: el modelo esta entrenado explicitamente con recibos y carteles, y su detector maneja texto en cualquier orientacion, habitual en tickets fotografiados con el movil.
- Lectura de carteles y rotulos en fotografia: la mejora de DBNet++ v1 en texto rotado (hmean 0,591 a 90 grados frente a 0,468 de v3) lo hace adecuado para senalizacion capturada en angulo.
- Extraccion de texto de capturas de pantalla y documentos mixtos jemer-ingles: el reconocedor alcanza 95,5% de precision de linea en lineas mixtas, util en interfaces y formularios bilingues.
- Digitalizacion de patrimonio cultural: el entrenamiento incluye el corpus khmer-hanuman-100k, orientado a textos historicos o literarios jemer.
- Pipeline de OCR en produccion sin GPU: la distribucion ONNX funciona con ONNX Runtime en CPU, lo que permite desplegar el sistema en servidores sin acelerador o en el borde.
- Preprocesado para motores de busqueda o RAG sobre corpus jemer: la salida de texto normalizado puede alimentar indices o bases vectoriales.

## Benchmarks y rendimiento

Reconocimiento v4 (precision de linea completa / tasa de error de caracter, tras normalizacion jemer):

| Conjunto | Lineas | v3 (anterior) | v4 |
|---|---|---|---|
| Validacion real, total | 3.878 | 84,8% / 1,83% | 86,7% / 1,38% |
| Jemer | 2.497 | 91,1% / 0,63% | 90,1% / 0,73% |
| Latin | 982 | 66,9% / 6,98% | 76,4% / 4,29% |
| Mixto jemer + latin | 331 | 96,4% / 0,24% | 95,5% / 0,34% |
| Lineas sinteticas largas | 3.000 | 97,8% / 0,45% | 98,3% / 0,39% |

Deteccion (precision / recall / hmean):

| Conjunto | Preentrenado chino | v3 (anterior) | DBNet++ v1 |
|---|---|---|---|
| KhmerST validacion (fotos) | 0,796 / 0,925 / 0,856 | 0,751 / 0,793 / 0,771 | 0,725 / 0,821 / 0,770 |
| HierText validacion (ingles en fotos) | 0,526 / 0,547 / 0,537 | 0,755 / 0,688 / 0,720 | 0,763 / 0,689 / 0,724 |
| Paginas sinteticas | 0,781 / 0,949 / 0,857 | 0,999 / 0,997 / 0,998 | 1,000 / 0,998 / 0,999 |

Deteccion con rotacion (hmean sobre 100 imagenes de validacion de HierText):

| Rotacion | 0° | 45° | 90° | 135° | 180° |
|---|---|---|---|---|---|
| v3 | 0,686 | 0,303 | 0,468 | 0,314 | 0,682 |
| DBNet++ v1 | 0,690 | 0,421 | 0,591 | 0,467 | 0,677 |

## Requisitos de hardware

- El detector tiene solo 3,15 M de parametros; el reconocedor SVTRv2-B es igualmente ligero, por lo que el conjunto cabe holgadamente en cualquier GPU de consumo.
- VRAM estimada: inferior a 2 GB en FP32 para el pipeline completo; no se han publicado cifras oficiales de consumo.
- GPU recomendadas: cualquier GPU con CUDA (RTX 3060 o superior) para el backend PyTorch; en CPU, ONNX Runtime es suficiente para volumenes moderados.
- Compatible con Apple Silicon mediante el backend MPS del paquete `anaksor-ocr[torch]`.
- Opciones de despliegue: paquete `anaksor-ocr` con ONNX Runtime o PyTorch; los grafos `.onnx` pueden servirse con cualquier runtime ONNX (por ejemplo, ONNX Runtime Server), y los `.safetensors` con PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Parametros | Licencia | Notas |
|---|---|---|---|---|---|
| anaksor-ocr | Deteccion + reconocimiento | jemer, latin | 3,15 M (detector) | Apache 2.0 | Especializado en jemer, formatos ONNX y safetensors |
| PaddleOCR (modelos jemer) | Deteccion + reconocimiento | multiidioma | no disponible | Apache 2.0 | Ecosistema maduro, pero sin entrenamiento especifico declarado en jemer |
| Tesseract | OCR clasico | multiidioma | no disponible | Apache 2.0 | Sin modelo neuronal especifico para jemer; menor precision en escrituras complejas |
| SVTRv2 (OpenOCR) | Reconocimiento | chino, latin | no disponible | Apache 2.0 | Modelo base del reconocedor; anaksor-ocr lo afina para jemer |

No se dispone de comparaciones directas publicadas con estos sistemas en los mismos conjuntos de evaluacion.

## Limitaciones y advertencias

- Entrenado principalmente con jemer impreso; el manuscrito y las fuentes decorativas rinden peor.
- El latin en fotografia es el caso mas debil: 76,4% de precision de linea completa.
- El reconocedor lee una linea por recorte; lineas de mas de 20 veces su altura requieren el troceado en ventanas que realiza el paquete.
- La puntuacion de KhmerST esta inflada para el modelo preentrenado en chino porque el texto sin etiquetar se marco como "don't care" usando sus propias detecciones; HierText es la comparacion mas justa.
- Riesgo de alucinacion en lineas con ruido, baja resolucion o fuentes no vistas; conviene validar la salida en produccion.
- La version v4 retrocede aproximadamente un punto en precision de linea jemer respecto a v3 (90,1% frente a 91,1%), aunque mejora en latin y en el total.
- Los ficheros `.pth` deben cargarse siempre con el `.yml` de la misma revision, ya que las configuraciones cambian entre versiones.
- No se han publicado datos de sesgos demograficos ni de rendimiento fuera de los conjuntos de validacion descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sokheng/anaksor-ocr
- Repositorio del paquete: https://github.com/SokhengDin/anaksor-ocr
- Demo: https://ocr.sokhengdin.dev
- Paper DBNet++ (Liao et al., TPAMI 2022): https://arxiv.org/abs/2202.10304
- Paper DBNet original: https://arxiv.org/abs/1911.08947
- Paper SVTRv2: https://arxiv.org/abs/2205.00159
- Paper adicional citado (arXiv:2411.15858): https://arxiv.org/abs/2411.15858
- Paper adicional citado (arXiv:2307.12270): https://arxiv.org/abs/2307.12270
