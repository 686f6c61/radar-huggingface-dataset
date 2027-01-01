# QuincySx/pp-ocrv6-medium-coreml

## Resumen

pp-ocrv6-medium-coreml es una conversión a Core ML del par de modelos PP-OCRv6 en variante Medium de PaddleOCR: un detector de texto (DB, Differentiable Binarization) y un reconocedor CTC con un diccionario de 18.708 entradas. Lo publica el usuario QuincySx en Hugging Face y deriva de los grafos ONNX oficiales `PaddlePaddle/PP-OCRv6_medium_det_onnx` y `PaddlePaddle/PP-OCRv6_medium_rec_onnx`, por lo que no hay entrenamiento ni ajuste adicional: es una portabilidad de inferencia orientada a hardware Apple.

El objetivo es ejecutar OCR de forma local en macOS 14+ e iOS 17+ sin depender de servicios en la nube ni de PyTorch en tiempo de ejecución. Los bundles incluyen ML Programs precompilados y se distribuyen en tres variantes (FP16, INT8 e Hybrid9), con tamaños de archivo entre 20,44 MB y 46,41 MB por variante. Es relevante ahora porque PP-OCRv6 Medium ofrece mejor precisión que la variante Small y porque la conversión elimina la dependencia de ONNX Runtime en aplicaciones Swift y en el ecosistema Apple Silicon.

El modelo cubre detección de regiones de texto y reconocimiento de líneas en tres idiomas declarados (chino, inglés y japonés) mediante un único alfabeto compartido. El repositorio ocupa 0,2 GB e incluye scripts de reconocimiento, validación y conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes: detector DB (Differentiable Binarization) y reconocedor CTC con convoluciones; grafo PP-OCRv6 Medium convertido a Core ML MIL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada del detector 1152x864, 864x1152 o 960x960; reconocedor con altura 48 y anchos 160, 320, 640, 960 o 1536 |
| Tipos de cuantizacion | FP16, INT8 simetrico per-channel con activaciones FP16, e Hybrid9 (detector INT8 + reconocedor mixto con 9 convoluciones pointwise adicionales en FP16) |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc precompilado), empaquetado en .tar.gz; grafos fuente ONNX |
| Vocabulario | 18.708 entradas (alfabeto `[""] + caracteres + [" "]`, espacio en indice 18709); salida del reconocedor con 18.710 clases |
| Entradas/salidas | Detector: tensor NCHW en orden BGR, salida `prob_map` 1x1xHxW; reconocedor: 1x3x48xW, salida `logits` 1xTx18710 con softmax ya aplicado |
| Tamano de artefactos | Hybrid9: 26,55 MB comprimido / 41,54 MB compilado; FP16: 46,41 MB / 69,60 MB; INT8: 20,44 MB / 35,47 MB |
| Libreria | coreml (coremltools 9.0 recomendado para la conversion) |

## Arquitectura y entrenamiento

El repositorio no entrena nada: parte de los grafos ONNX oficiales de PaddleOCR PP-OCRv6 Medium, verifica su SHA-256 y baja ONNX a Core ML MIL sin pasar por PyTorch. La conversion sustituye una operacion `reshape` de ONNX ensamblada dinamicamente por una expansion equivalente con eje singleton para que Core ML pueda compilarla. Los tres bundles comparten el mismo numero de capas en ejecucion y el mismo diccionario de 18.708 entradas.

La variante Hybrid9 mantiene el detector en INT8 y en el reconocedor conserva las nueve convoluciones pointwise finales en FP16, dejando 39 tensores de peso comprimidos a INT8. La variante INT8 aplica compresion simetrica per-channel de pesos con activaciones FP16; la documentacion advierte de que puede alterar predicciones, incluidos mayusculas y espacios. El postprocesado sigue los valores por defecto de DB: umbral binario 0,20, umbral de caja 0,45 y ratio de unclip 1,4. La decodificacion del reconocedor es CTC voraz: argmax, colapso de indices duplicados consecutivos y eliminacion del indice blank 0.

Datos de entrenamiento: no disponibles en la informacion proporcionada. Tampoco se documentan fases de RLHF o DPO, que no aplican a un modelo de OCR.

## Capacidades

- Deteccion de texto en imagenes con mapas de probabilidad por pixel y umbrales configurables.
- Reconocimiento de lineas de texto mediante CTC voraz con confianza media por token.
- Devolucion de cajas delimitadoras en pixeles de la imagen original, medidas desde la esquina superior izquierda.
- Soporte multilingue para chino, ingles y japones en un unico alfabeto compartido.
- Ejecucion local en Apple Silicon, macOS 14+ e iOS 17+ con ML Programs precompilados.
- Despliegue sin PyTorch en tiempo de ejecucion, con pipeline de ejemplo en OpenCV, NumPy y Core ML.
- No incluye clasificacion de contenido sensible ni deteccion de caras.
- No realiza seleccion de idioma por peticion; no hay modo de razonamiento ni tool calling (no es un modelo generativo de lenguaje).

## Casos de uso

- Digitalizacion de capturas de pantalla mixtas chino-ingles: el pipeline de ejemplo procesa capturas horizontales de principio a fin con el diccionario embebido, y la variante Hybrid9 es la recomendada por el autor para este escenario por su equilibrio entre tamano y fidelidad de decodificacion.
- Extraccion de texto en aplicaciones Swift para macOS: los bundles `.mlmodelc` se cargan con Core ML pasando un multi-array Float32 llamado `x`, lo que permite integrar OCR en una app nativa sin dependencias de Python ni de ONNX Runtime.
- Automatizacion documental en servidores Apple Silicon: el detector admite tres resoluciones fijas (1152x864, 864x1152, 960x960), lo que encaja con paginas orientadas en vertical u horizontal y con recortes cuadrados.
- OCR en dispositivo iOS 17+: los ML Programs precompilados evitan el tiempo de compilacion en el primer arranque, util en apps de escaneo de documentos donde la latencia de inicializacion importa.
- Procesado previo a RAG sobre documentos en japones o chino: la salida incluye texto, confianza media por token y rectangulos, lo que permite filtrar lineas de baja confianza antes de indexar.
- Segmentacion de lineas de texto para pipelines propios: el `prob_map` 1x1xHxW a umbral 0,20 sirve como mascara de regiones, y el reconocedor acepta cinco anchos (160 a 1536) para ajustar el coste por linea.
- Verificacion de integraciones en CI: los scripts de validacion comparan cada variante compilada contra los grafos ONNX fijados en cinco anchos y dos configuraciones de computo, util para regresiones al actualizar coremltools.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comprobaciones de equivalencia frente a los grafos ONNX:

| Comprobacion | Hybrid9 | FP16 | INT8 |
|---|---|---|---|
| Texto decodificado identico en cinco anchos y dos configuraciones de computo | 10 / 10 | 10 / 10 | 10 / 10 |
| IoU minimo de mascara del detector en tres formas y dos configuraciones | 0,9854 | 0,9944 | 0,9854 |

Prueba de regresion en SmallPin con 96 capturas sinteticas chino-ingles (24 textos renderizados de cuatro formas, 6.924 caracteres): 46 ediciones de caracteres con Hybrid9, 56 con INT8 y 43 con FP16, medidas como distancia de Levenshtein sensible a mayusculas, incluidos signos, espacios y saltos de linea, antes de correccion con Vision. En 32 capturas adicionales renderizadas en navegador las tres variantes hicieron seis ediciones. El autor advierte de que estas muestras relacionadas sirvieron para elegir variante y no estiman la precision general.

## Requisitos de hardware

- Evaluado en un Apple M4 Pro con macOS 27.2.1 y Xcode 27.2, tanto con seleccion automatica de dispositivo de Core ML como en ejecucion solo CPU.
- Tamanos de artefacto: INT8 35,47 MB, Hybrid9 41,54 MB y FP16 69,60 MB compilados, por lo que cualquiera cabe con holgura en el almacenamiento y en memoria de dispositivos Apple actuales.
- No cabe plantear requisitos de VRAM de GPU dedicada: el destino son Apple Silicon, macOS 14+ e iOS 17+; no se documenta soporte CUDA ni de GPU NVIDIA.
- No hay datos de evaluacion en Mac con CPU Intel ni en dispositivos iOS; el autor indica explicitamente que no se usaron en la evaluacion y recomienda probar en el hardware objetivo.
- Opciones de despliegue: Core ML nativo (Swift, `MLModel`), coremltools 9.0 para conversion y carga, y pipeline Python con `huggingface_hub`, `coremltools==9.0`, `numpy` y `opencv-python-headless`.
- Latencia y throughput: no disponibles. La model card no publica tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| QuincySx/pp-ocrv6-medium-coreml | no disponible | Detector 1152x864, 864x1152, 960x960; reconocedor 48 x {160, 320, 640, 960, 1536} | Apache 2.0 | Repository en HF, 0 descargas, 1 like, 0,2 GB |
| QuincySx/pp-ocrv6-small-coreml (conversion previa) | no disponible | no disponible | Apache 2.0 | Disponible en HF; el autor mantiene la version Small por separado |
| PaddlePaddle/PP-OCRv6_medium_det_onnx (fuente ONNX) | no disponible | Grafo ONNX oficial, mismas formas de entrada | no disponible en la informacion proporcionada | Disponible en HF; requiere ONNX Runtime |
| PaddlePaddle/PP-OCRv6_medium_rec_onnx (fuente ONNX) | no disponible | Altura 48, anchos 160 a 1536 | no disponible en la informacion proporcionada | Disponible en HF; requiere ONNX Runtime |

## Limitaciones y advertencias

- La cuantizacion INT8 puede cambiar predicciones respecto al grafo original, incluido el uso de mayusculas y espacios; el autor recomienda FP16 si se busca la mayor fidelidad frente al ONNX fuente.
- La resolucion del detector esta fija a tres formas concretas, por lo que imagenes de otras relaciones de aspecto deben redimensionarse con relleno de ceros y descartar el padding al mapear las cajas.
- Los documentos rotados requieren un postprocesado de deteccion con cuadrilateros y rectificacion de cada recorte antes del reconocimiento.
- Las lineas de texto excepcionalmente largas deben dividirse, y el reconocedor solo admite cinco anchos predefinidos.
- No se evaluo en Macs con CPU Intel ni en dispositivos iOS, que el autor senala como casos a validar.
- Los resultados de regresion (46, 56 y 43 ediciones sobre 6.924 caracteres) provienen de capturas sinteticas y no estiman la precision general en produccion.
- No realiza clasificacion de contenido sensible ni deteccion de caras; no hay filtrado de contenido.
- El modelo no genera texto libre ni soporta tool calling, agentes o modo de razonamiento: es un pipeline de deteccion y reconocimiento.
- El idioma se limita a chino, ingles y japones con un unico alfabeto compartido; el comportamiento fuera de esos idiomas no esta documentado.
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones de la licencia (incluir aviso y licencia); los bundles incluyen un archivo de licencia y otro de aviso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/QuincySx/pp-ocrv6-medium-coreml
- Paquete Hybrid9: https://huggingface.co/QuincySx/pp-ocrv6-medium-coreml/resolve/main/ppocrv6-medium-coreml-hybrid9.tar.gz
- Paquete FP16: https://huggingface.co/QuincySx/pp-ocrv6-medium-coreml/resolve/main/ppocrv6-medium-coreml-fp16.tar.gz
- Paquete INT8: https://huggingface.co/QuincySx/pp-ocrv6-medium-coreml/resolve/main/ppocrv6-medium-coreml-int8.tar.gz
- Conversion Small previa: https://huggingface.co/QuincySx/pp-ocrv6-small-coreml
- Modelo base (detector ONNX): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det_onnx
- Modelo base (reconocedor ONNX): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_onnx
- Scripts incluidos en el repo: `recognize.py`, `validate-coreml.py`, `convert-ppocr-coreml.py` y `SHA256SUMS.txt`
