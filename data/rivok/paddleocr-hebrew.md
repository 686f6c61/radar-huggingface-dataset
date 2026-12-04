# Rivok/paddleocr-hebrew

## Resumen

paddleocr-hebrew es un conjunto de modelos de reconocimiento óptico de caracteres (OCR) especializado en hebreo, desarrollado por Rivok Labs. El problema que aborda es concreto: el OCR de hebreo en herramientas generalistas como Tesseract rinde mal en documentos reales (tickets, facturas, menús, formularios) y especialmente en líneas que mezclan hebreo con palabras en inglés y números. El repositorio contiene únicamente los pesos en formato ONNX; la lógica de pipeline, la documentación y los resultados completos viven en el repositorio de GitHub del proyecto.

El modelo insignia es un reconocedor SVTRv2 con cabezas CTC y NRTR (atención), y se complementa con detectores de palabra y de línea basados en DBNet, además de variantes ligeras para CPU y móvil. Todo el conjunto se ejecuta sobre ONNX Runtime (CPU, CUDA o Jetson) sin necesidad de PaddlePaddle, lo que simplifica el despliegue. La licencia Apache-2.0 permite uso comercial.

La relevancia actual radica en que no existía un OCR hebreo de código abierto con licencia permisiva que funcionara bien en documentos reales. Según las cifras del autor, en 71 páginas hebreas reales el pipeline por defecto comete aproximadamente la mitad de errores de carácter que Tesseract (7,56 % frente a 14,20 % de CER).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SVTRv2 (reconocedor insignia) con cabezas CTC y NRTR; PPHGNetV2-B4 y PPLCNetV4/V3 en variantes alternativas; DBNet para detección |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no de contexto textual) |
| Tipos de cuantizacion | INT8 disponible para la cabeza CTC (`ctc.int8.onnx`, 20 MB); resto de modelos en FP32 |
| Idiomas soportados | hebreo (he), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`ctc.onnx`, `nrtr-encoder.onnx`, `nrtr-decstep.onnx`, `det.onnx`, `rec.onnx`) |

## Arquitectura y entrenamiento

El reconocedor principal emplea una arquitectura SVTRv2 con dos estrategias de decodificación: una cabeza CTC y un decodificador NRTR basado en atención. Los pares divididos de ONNX (`nrtr-encoder` + `nrtr-decstep`) constituyen un único modelo lógico, donde el bucle de decodificación por atención se ejecuta en el host. Todas las variantes de reconocimiento comparten un conjunto de caracteres idéntico de 120 caracteres (`charset_v2f.txt`, md5 `e17ce22e7b4ab8224a3dad9e4c85b6ae`), lo que facilita el intercambio entre modelos.

El repositorio incluye además un detector de palabras (DBNet móvil, 4,6 MB) y un detector de líneas situacional, así como variantes alternativas de reconocimiento: un modelo de nivel de palabra con PPHGNetV2-B4 (73 MB), otro con PPLCNetV4 (60 MB) y un modelo móvil con PPLCNetV3 destilado (7,4 MB). El modelo ligero `light-svtrv2small` es un estudiante NRTR-only destilado a partir del modelo insignia. No se publican los pesos de entrenamiento en Paddle ni las configuraciones, por lo que el ajuste fino no es posible directamente con los artefactos liberados. No se detalla el número de tokens de entrenamiento ni la composición del dataset.

Una innovación destacable es la gestión explícita de la dirección del texto: la salida se entrega en orden lógico Unicode, y solo debe aplicarse `python-bidi` `get_display()` en el momento de la representación visual, nunca antes de almacenar o puntuar. El autor señala este punto como la causa principal de resultados corruptos en integraciones.

## Capacidades

- Reconocimiento de texto hebreo en páginas escaneadas, fotografías y PDF.
- Manejo de líneas bilingües que mezclan hebreo con inglés y números.
- Detección de palabras y de líneas mediante modelos DBNet dedicados.
- Decodificación CTC y por atención (NRTR) sobre el mismo reconocedor.
- Salida en orden lógico Unicode compatible con texto RTL.
- Ejecución en ONNX Runtime sobre CPU, CUDA y Jetson sin dependencia de PaddlePaddle.
- Variantes optimizadas para CPU y dispositivos móviles (modelos de 7,4 MB y 4,6 MB).
- Integración con OCRmyPDF mediante el plugin `ocrmypdf-hebrew` y con Docling mediante `docling-hebrew-ocr`.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio o vídeo; es un modelo de imagen a texto.

## Casos de uso

- Digitalización de archivos de PDF escaneados: el plugin `ocrmypdf-hebrew` sustituye a Tesseract con `-l heb` y añade una capa de texto hebreo buscable, lo que permite indexar y buscar en documentos históricos o administrativos.
- Procesamiento de facturas y recibos: el detector de palabras más el reconocedor SVTRv2 extraen líneas con importes numéricos y texto hebreo mezclado, un escenario donde Tesseract falla con frecuencia según los benchmarks del autor.
- Extracción de datos de formularios: el modelo lee campos etiquetados en hebreo y valores alfanuméricos, adecuado para pipelines de automatización documental en back office.
- Digitalización de menús y cartas de restaurantes: fotografías de móvil con texto hebreo e inglés se procesan con el modelo móvil o el ligero, con latencia baja en CPU.
- Integración en herramientas de captura de pantalla: LumineCapture, desde su versión 0.5.0, emplea estos modelos para leer hebreo en capturas de Wayland, lo que demuestra su viabilidad en aplicaciones de escritorio.
- Procesamiento documental con Docling: el motor `docling-hebrew-ocr` permite incorporar OCR hebreo a pipelines de extracción de documentos estructurados, útil en investigación y análisis de corpus.
- Despliegue en dispositivos edge o Jetson: la variante `light-svtrv2small` (28 + 27 MB) y el modelo móvil de 7,4 MB permiten OCR hebreo en hardware con recursos limitados sin GPU dedicada.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Modelo | CER |
|---|---|---|
| Hebreo puro limpio (GT perfecto) | SVTRv2 NRTR | 0,35 % |
| Hebreo puro limpio (GT perfecto) | Tesseract | 1,34 % |
| Bilingüe hebreo+latino real (n=233) | Cascade / NRTR | 2,33 % |
| Bilingüe hebreo+latino real (n=233) | Tesseract | 16,14 % |
| Nivel de página (71 páginas GCV) | word-DET + SVTRv2 | 7,56 % |
| Nivel de página (71 páginas GCV) | Tesseract | 14,20 % |
| Recortes de línea reales (n=1.861) | CTC FP32 | 10,42 % |
| Recortes de línea reales (n=1.861) | CTC INT8 | 10,39 % |

La cuantización INT8 de la cabeza CTC mantiene la precisión dentro de 0,2 puntos de CER en todos los segmentos evaluados, con un tamaño de 20 MB frente a 77 MB.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los modelos son pequeños (el reconocedor insignia ocupa 77 MB en FP32 y 20 MB en INT8), por lo que la inferencia en GPU requiere muy poca memoria.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el autor menciona CPU, CUDA y Jetson como plataformas objetivo.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño reducido de los modelos.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, Jetson), paquete `paddleocr-hebrew` con `HebrewOCR`, plugin `ocrmypdf-hebrew`, motor `docling-hebrew-ocr`, y ejecución en Google Colab con runtime de CPU gratuito.
- Latencia y throughput: no disponible; el autor no publica cifras de latencia o throughput en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | CER en hebreo (página) |
|---|---|---|---|---|---|
| paddleocr-hebrew (Rivok) | OCR especializado hebreo | he, en | Apache-2.0 | ONNX | 7,56 % |
| Tesseract | OCR generalista | multilingüe | Apache-2.0 | binario/modelos propios | 14,20 % |
| PaddleOCR estándar | OCR generalista | multilingüe (hebreo limitado) | Apache-2.0 | Paddle/ONNX | no disponible |
| EasyOCR | OCR generalista | multilingüe (hebreo limitado) | Apache-2.0 | PyTorch | no disponible |

La comparativa se limita a Tesseract, único motor con cifras publicadas por el autor en el mismo conjunto de evaluación. El artículo del autor menciona una comparación de 11 motores OCR gratuitos, pero los resultados de los demás no se detallan en la información disponible.

## Limitaciones y advertencias

- Solo se publican pesos ONNX; no se distribuyen los pesos de entrenamiento en Paddle ni las configuraciones, por lo que el ajuste fino requiere contactar con el autor.
- El modelo está especializado en hebreo e inglés; no cubre otros idiomas ni escrituras.
- La salida debe tratarse en orden lógico Unicode; aplicar `get_display()` antes de almacenar o puntuar produce resultados corruptos, según advierte el autor.
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamiento en dominios muy alejados de los documentos de evaluación (tickets, facturas, menús, formularios).
- El conjunto de evaluación es propio del autor (71 páginas y 1.861 recortes de línea), lo que limita la comparabilidad con evaluaciones independientes.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto no ofrece garantías ni soporte formal; el autor solicita informes de fallos por correo o mediante issues en GitHub.
- El repositorio tiene un tamaño de 0,4 GB y 516 descargas en el momento de la consulta, con solo 2 likes, lo que indica una adopción todavía reducida.

## Enlaces

- Hugging Face: https://huggingface.co/Rivok/paddleocr-hebrew
- Repositorio GitHub: https://github.com/RivoksLab/paddleocr-hebrew
- Artículo y benchmarks: https://rivoklabs.com/research/hebrew-ocr
- Comparativa de 11 motores OCR gratuitos: https://rivoklabs.com/research/hebrew-ocr-benchmark
- Rivok Labs: https://rivoklabs.com/
- Plugin OCRmyPDF: https://github.com/RivoksLab/ocrmypdf-hebrew
- Motor para Docling: https://github.com/RivoksLab/docling-hebrew-ocr
- LumineCapture: https://github.com/Netflate/LumineCapture
- Notebook de inicio rápido en Colab: https://colab.research.google.com/github/RivoksLab/paddleocr-hebrew/blob/main/examples/colab_quickstart.ipynb
- Contacto: ronen@rivoklabs.com
