# WadePTCZ/AxiomOCR-E1-fullpage-ocr

## Resumen

AxiomOCR-E1-fullpage-ocr es el componente E1 de la pipeline AxiomOCR, un sistema de OCR y extracción de campos para documentos financieros taiwaneses (facturas, recibos, comprobantes de gastos) desarrollado por WadePTCZ. El modelo no introduce pesos nuevos: empaqueta los pesos oficiales de PaddleOCR PP-OCRv6_medium_det (detección de texto) y PP-OCRv6_medium_rec (reconocimiento de texto) sin modificaciones, y los expone como un repositorio autónomo listo para descargar.

El objetivo del componente E1 es realizar OCR de página completa: detectar todas las líneas de texto de una imagen o PDF y reconocer su contenido, devolviendo cada línea como un campo de texto independiente. Es el primer paso de una cadena de siete variantes (E1 a E6) que van añadiendo capas de análisis de layout, votación multi-pista, restricciones de conjunto de caracteres, resolución de restricciones de dominio y, opcionalmente, modelos de decisión o VLMs como segundo lector.

La relevancia del repositorio reside en su función como línea base reproducible: al fijar los pesos exactos de detección y reconocimiento con sumas SHA256, permite comparar el resto de variantes de la pipeline contra un punto de partida estable. Está pensado para el dominio de documentos taiwaneses con idiomas chino tradicional e inglés, con licencia Apache-2.0 en los pesos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas: deteccion (LCNetV4 + RepLKFPN + cabeza DB) y reconocimiento (LCNetV4 + EncoderWithLightSVTR + cabeza CTC) |
| Parametros totales | 15,5 M (deteccion) + 19 M (reconocimiento) = 34,5 M en total |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto; procesa lineas de texto individuales) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh, tradicional) e ingles (en) |
| Licencia | Apache-2.0 (pesos de terceros de PaddlePaddle) |
| Formato de pesos | Pesos PaddleOCR oficiales (carpetas `PP-OCRv6_medium_det/` y `PP-OCRv6_medium_rec/` con ficheros de sumas SHA256) |
| Tamano del repositorio | 0,1 GB (133 MB, 13 ficheros) |
| Libreria | paddleocr |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

El modelo es una pipeline clasica de OCR en dos etapas. La etapa de deteccion emplea una red LCNetV4 como backbone, un cuello RepLKFPN y una cabeza de tipo DB (Differentiable Binarization) para localizar cajas de texto. La etapa de reconocimiento usa tambien LCNetV4 como backbone, un encoder EncoderWithLightSVTR y una cabeza CTC; en inferencia se utiliza unicamente la salida CTC. La configuracion de E1 desactiva la clasificacion de orientacion de documento, la correccion de curvatura y la orientacion de linea de texto, por lo que se trata del flujo PaddleOCR por defecto simplificado.

No hay entrenamiento ni ajuste fino propio: el autor declara explicitamente que los pesos son las versiones oficiales preentrenadas de PaddlePaddle y que el proyecto no los ha modificado. La innovacion del repositorio no esta en el modelo sino en el empaquetado reproducible y en su integracion como primer eslabon de una pipeline mas amplia (E1 a E6) con formato de salida JSON comun. La referencia tecnica de los pesos es el paper arXiv 2606.13108 y la version de PaddleX 3.7.2.

## Capacidades

- Deteccion de texto en imagenes y PDF (una imagen por pagina) mediante PP-OCRv6_medium_det.
- Reconocimiento de texto linea a linea mediante PP-OCRv6_medium_rec con decodificacion CTC.
- Salida estructurada por pagina en JSON con `width`, `height`, `lines[]` (cada linea con `box`, `text` y `score`), `fields[]`, `cells[]`, `summary` y `schema`.
- Extraccion directa de campos fijos de documentos (fecha, total, vendedor, numero de identificacion fiscal) a partir de las lineas de texto reconocidas.
- Soporte de entrada de imagenes y documentos PDF multipagina.
- Capacidad de escalado previo de imagen (`upscale_image`) y lectura opcional de checkboxes y QR de factura electronica en la pipeline completa.
- Idiomas: chino tradicional e ingles.
- No incluye tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo puramente perceptivo de image-to-text.

## Casos de uso

- Digitalizacion de facturas y recibos taiwaneses: el modelo detecta y reconoce todas las lineas de una pagina, y la capa de esquema extrae campos fijos como fecha, total y numero de identificacion fiscal. Es adecuado como primer paso de un flujo de contabilidad automatizada.
- Linea base para evaluacion de pipelines OCR: al fijar pesos exactos con SHA256, sirve para medir la mejora de las variantes E1b a E6 sobre el mismo conjunto de documentos sin variabilidad de pesos.
- Procesamiento por lotes de archivos PDF escaneados: la funcion `load_document` devuelve una imagen por pagina, lo que permite recorrer documentos multipagina y generar un JSON por pagina con tiempos de ejecucion en `summary.timing`.
- Extraccion de texto para busqueda y archivo: las lineas reconocidas con su caja delimitadora permiten indexar contenido y conservar la posicion espacial para reconstruir el documento.
- Preprocesado para etapas posteriores de layout: la salida de E1 alimenta el analisis de layout y las variantes E2-E4, por lo que es util como etapa de captura en arquitecturas mas complejas.
- Prototipado rapido en local: el repositorio incluye una aplicacion web (`python webapp/app.py`) con demo en `http://127.0.0.1:8000/demo` para subir imagenes o PDF y comparar metodos, adecuada para validar la viabilidad de un caso de uso antes de integrar la pipeline completa.
- Verificacion de integridad de despliegues: las sumas SHA256 por carpeta permiten comprobar que los pesos desplegados coinciden con los oficiales en entornos de produccion regulados.

## Benchmarks y rendimiento

El autor reporta un unico resultado en la model card: 91,20 % de acierto a nivel de campo sobre un conjunto sintetico de referencia de facturas taiwanesas (140 paginas, 3.340 campos), emparejando cada campo con la linea de texto de E1 mediante su caja delimitadora. No se especifica la metrica exacta (exact match, F1 por caracter o similitud) ni se aportan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo OCR.

| Benchmark | Resultado | Conjunto | Notas |
|---|---|---|---|
| Acierto a nivel de campo | 91,20 % | Conjunto sintetico taiwanes de facturas (140 paginas, 3.340 campos) | Emparejamiento campo-linea por caja; metodologia detallada en `findings.md` del repositorio GitHub |

No se han publicado resultados de benchmarks estandar en la informacion disponible. Los datos de desarrollo y test se etiquetan de forma explicita en el repositorio, segun el autor.

## Requisitos de hardware

- VRAM estimada: muy baja. Con 34,5 M de parametros en total y 133 MB de pesos, la inferencia cabe holgadamente en cualquier GPU consumer; en CPU es viable para volumenes moderados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no requiere A100 ni H100. Una RTX 3060 o superior ofrece margen suficiente para procesar lotes de paginas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: PaddleOCR y PaddleX 3.7.2 como via principal; la aplicacion web incluida (`webapp/app.py`, `start.bat`) y el runner de Python (`runner.Pipeline`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El JSON de salida incluye `summary.timing` por pagina, lo que permite medirla en cada despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| AxiomOCR-E1-fullpage-ocr | 34,5 M (15,5 M det + 19 M rec) | zh, en | No aplica | Apache-2.0 | Pesos oficiales PaddleOCR empaquetados; linea base de la pipeline AxiomOCR |
| AxiomOCR-E1b-roi-rec-once | No disponible | zh, en | No aplica | No disponible | Misma familia; reconoce cada campo una sola vez, descrito por el autor como la linea base OCR pura mas fuerte |
| AxiomOCR-E2-tta-multitrack-vote | No disponible | zh, en | No aplica | No disponible | Misma familia; anade votacion multi-pista con test-time augmentation sobre los mismos pesos PaddleOCR |
| PaddleOCR PP-OCRv6_medium (original) | 15,5 M + 19 M | zh, en | No aplica | Apache-2.0 | Modelo upstream sin empaquetar; E1 anade estructura JSON y esquema de campos |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un VLM: no realiza razonamiento, tool calling ni generacion libre; su unica funcion es deteccion y reconocimiento de texto.
- El resultado del 91,20 % procede de un conjunto sintetico; el rendimiento en documentos reales con ruido, sellos, rotaciones o calidades de escaneo diversas puede ser inferior.
- E1 desactiva la clasificacion de orientacion de documento, la correccion de curvatura y la orientacion de linea, por lo que documentos girados o curvados pueden degradar la deteccion.
- Idiomas limitados a chino tradicional e ingles; no se documenta soporte para otros idiomas.
- Riesgo de alucinacion bajo en el sentido generativo, pero el reconocimiento CTC puede producir sustituciones de caracteres en textos borrosos o de baja resolucion.
- La licencia Apache-2.0 cubre los pesos de terceros; el autor indica que los parametros propios de la pipeline (JSON de compuertas, parametros del solver, ranker `.pkl`, modelo LiLT de nombres de tienda) se reservan sus derechos y aun no tienen licencia seleccionada. El uso comercial de esos componentes adicionales queda por tanto sin definir.
- Los ficheros `.pkl` son pickles de scikit-learn y solo deben cargarse desde fuentes de confianza.
- El conjunto de datos de registro fiscal del Ministerio de Hacienda taiwanes usado en E4 esta bajo la licencia de datos abiertos del gobierno, version 1.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WadePTCZ/AxiomOCR-E1-fullpage-ocr
- Repositorio GitHub del proyecto: https://github.com/wadePTCZ/AxiomOCR
- Modelo base de deteccion: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det
- Modelo base de reconocimiento: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- Organizacion PaddlePaddle en Hugging Face: https://huggingface.co/PaddlePaddle
- Paper de referencia de los pesos: arXiv 2606.13108
- Variante E1b: https://huggingface.co/WadePTCZ/AxiomOCR-E1b-roi-rec-once
- Variante E2: https://huggingface.co/WadePTCZ/AxiomOCR-E2-tta-multitrack-vote
- Variante E3: https://huggingface.co/WadePTCZ/AxiomOCR-E3-charset-ctc-nbest
- Variante E4: https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver
- Variante E5: https://huggingface.co/WadePTCZ/AxiomOCR-E5-decider-h2o-lightning-4b
- Variante E6: https://huggingface.co/WadePTCZ/AxiomOCR-E6-dual-reader-ocria1
