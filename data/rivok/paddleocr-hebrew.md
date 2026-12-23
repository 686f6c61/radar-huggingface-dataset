# Rivok/paddleocr-hebrew

## Resumen

paddleocr-hebrew es un conjunto de modelos de reconocimiento óptico de caracteres (OCR) especializado en hebreo, desarrollado por Rivok Labs. Resuelve un problema concreto y poco cubierto: extraer texto hebreo de documentos reales (recibos, menús, facturas, formularios) y de líneas que mezclan hebreo con palabras en inglés y números. El repositorio distribuye únicamente los modelos en formato ONNX, pensados para ejecutarse sobre ONNX Runtime (CPU, CUDA o Jetson) sin necesidad de PaddlePaddle.

La arquitectura se basa en SVTRv2 para la rama principal de reconocimiento, con cabezas CTC y NRTR (atención), y añade detectores de palabra y de línea basados en DBNet. El paquete incluye variantes para servidor y para dispositivos de borde, con tamaños que van desde 4,6 MB (detectores) hasta unos 176 MB (el reconocedor principal completo). Es relevante porque el hebreo es un idioma RTL con bidireccionalidad compleja, un caso históricamente mal resuelto por Tesseract: en la evaluación del autor sobre 71 páginas reales, el pipeline por defecto reduce el CER a 7,56 % frente al 14,20 % de Tesseract.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SVTRv2 (reconocedor principal) con cabezas CTC y NRTR; detectores DBNet; alternativas PPHGNetV2-B4 y PPLCNetV4/V3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision image-to-text) |
| Tipos de cuantizacion | INT8 disponible para la cabeza CTC (`ctc.int8.onnx`, 20 MB); resto en FP32 ONNX |
| Idiomas soportados | hebreo (he) e ingles (en), incluido texto bilingue mixto |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (inferencia con ONNX Runtime) |

## Arquitectura y entrenamiento

El reconocedor principal (`server-svtrv2/`) emplea SVTRv2, un reconocedor de texto basado en transformer con dos cabezas: una CTC (`ctc.onnx`, 77 MB) y una rama de atención NRTR dividida en dos ficheros (`nrtr-encoder.onnx` de 72 MB y `nrtr-decstep.onnx` de 27 MB), donde el bucle de decodificación por atención se ejecuta en el host. Todos los reconocedores comparten un conjunto de caracteres idéntico de 120 caracteres (`charset_v2f.txt`, md5 `e17ce22e7b4ab8224a3dad9e4c85b6ae`). El repositorio incluye además un estudiante destilado para CPU/borde (`light-svtrv2small/`, solo NRTR, 28 + 27 MB), dos reconocedores alternativos a nivel de palabra (`server-v5/` con PPHGNetV2-B4 de 73 MB y `server-v6/` con PPLCNetV4 de 60 MB), un reconocedor móvil (`mobile-word/`, PPLCNetV3 destilado, 7,4 MB) y dos detectores DBNet de 4,6 MB (`word-det/` y `line-det/`).

No se documenta el número de tokens de entrenamiento ni la composición del dataset; el autor indica explícitamente que los datos de entrenamiento de la serie 0.1.x no se registraron por completo y no puede listar todas las fuentes. No se menciona RLHF ni DPO. La innovación técnica destacable es el tratamiento explícito de la bidireccionalidad: la salida se entrega en orden lógico Unicode y la conversión visual con `python-bidi` `get_display()` debe aplicarse solo al renderizar, nunca antes de almacenar o evaluar. También se publica una variante INT8 de la cabeza CTC con una pérdida de precisión de 0,2 puntos de CER (10,39 % frente a 10,42 % sobre 1.861 recortes de línea reales).

## Capacidades

- Reconocimiento de texto hebreo impreso en páginas escaneadas, fotos y PDF.
- Manejo de líneas mixtas hebreo + latino + números (documentos bilingües).
- Detección de palabras y de líneas mediante DBNet.
- Salida en orden lógico Unicode, apta para almacenamiento, búsqueda e indexación.
- Ejecución en CPU, CUDA y Jetson con ONNX Runtime, sin dependencia de PaddlePaddle.
- Variantes optimizadas para servidor y para dispositivos de borde o móviles.
- Integración con herramientas de terceros: plugin de OCRmyPDF, motor para Docling, extractor de tablas PDF a CSV y capturas de pantalla en Wayland.
- No dispone de tool calling, modo de razonamiento ni capacidades de audio o visión general; es un modelo puramente de image-to-text.

## Casos de uso

- Digitalización de archivos hebreos: procesar lotes de PDF escaneados con `ocrmypdf-hebrew` para añadir una capa de texto hebreo buscable, sustituyendo a Tesseract en el flujo de OCRmyPDF.
- Extracción de datos de recibos y facturas: usar el detector de palabras junto con el reconocedor SVTRv2 para obtener líneas de importes, fechas y nombres en documentos que mezclan hebreo, inglés y cifras.
- Digitalización de menús de restaurante: el modelo está pensado para documentos de una sola página con tipografías variadas y texto bilingüe, donde el CER de 2,33 % en líneas bilingües reales supera ampliamente a Tesseract (16,14 %).
- Extracción de tablas a CSV: integrar el modelo como lector hebreo en `pdf-to-csv-table-extractor` para convertir tablas de PDF e imágenes en ficheros CSV estructurados.
- OCR en dispositivo de borde: desplegar `mobile-word/` (7,4 MB) y `word-det/` (4,6 MB) en Jetson o en un portátil sin GPU para digitalizar formularios en local, manteniendo los datos sensibles fuera de la nube.
- Captura de pantalla con texto hebreo: usar los modelos en herramientas de escritorio tipo LumineCapture para reconocer texto hebreo en capturas y hacerlo copiable o buscable.
- Indexación y búsqueda documental: almacenar la salida en orden lógico Unicode para alimentar un índice de búsqueda o un sistema RAG sobre corpus en hebreo, aplicando `get_display()` solo en la interfaz de presentación.
- Procesamiento de formularios manuscritos o impresos en entornos regulados: al ejecutarse 100 % en local con ONNX Runtime, encaja en flujos con requisitos de residencia de datos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Prueba | Modelo | CER | Referencia (Tesseract) |
|---|---|---|---|
| Hebreo puro limpio (GT perfecto) | SVTRv2 NRTR | 0,35 % | 1,34 % |
| Líneas bilingües hebreo + latino reales (n=233) | Cascada / NRTR | 2,33 % | 16,14 % |
| Página completa, 71 páginas GCV | word-DET + SVTRv2 | 7,56 % | 14,20 % |
| 1.861 recortes de línea reales | `ctc.onnx` | 10,42 % | no disponible |
| 1.861 recortes de línea reales | `ctc.int8.onnx` | 10,39 % | no disponible |

No se han publicado resultados de benchmarks estándar tipo MMLU o HumanEval, ya que no aplican a un modelo de OCR. El autor enlaza tablas completas y metodología en su artículo y en el repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada: el pipeline por defecto (detector de palabras + SVTRv2) ocupa unos 190 MB en disco; la inferencia en CPU es viable y no requiere VRAM dedicada.
- GPU recomendadas: cualquier GPU compatible con CUDA; el autor menciona CPU, CUDA y Jetson como destinos soportados, sin modelos concretos.
- Cabe en GPU de consumo: sí, con margen amplio; el reconocedor principal completo ronda los 176 MB y la variante móvil menos de 15 MB en total con el detector.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, Jetson), paquete `paddleocr-hebrew`, plugin `ocrmypdf-hebrew`, motor `docling-hebrew-ocr` y notebook de Colab que funciona en CPU gratuita.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | CER en hebreo (según el autor) | Disponibilidad |
|---|---|---|---|---|---|
| paddleocr-hebrew (SVTRv2) | OCR especializado en hebreo, ONNX | he, en | Apache-2.0 | 7,56 % a nivel de página; 0,35 % en hebreo limpio | Hugging Face + GitHub |
| Tesseract | OCR generalista | múltiples, incluido hebreo | Apache-2.0 | 14,20 % a nivel de página; 1,34 % en hebreo limpio | Sistema estándar |
| PaddleOCR estándar | OCR generalista | múltiples | Apache-2.0 | no disponible | GitHub |
| EasyOCR | OCR generalista | múltiples | Apache-2.0 | no disponible | GitHub / PyPI |

El autor publica además una comparativa de 11 motores OCR gratuitos en su web, pero los resultados de los motores distintos de Tesseract no aparecen en la información disponible.

## Limitaciones y advertencias

- Los datos de entrenamiento de la serie 0.1.x no se registraron por completo, lo que dificulta auditar sesgos o cobertura por dominio.
- Solo se publican pesos en ONNX; no hay pesos de entrenamiento de Paddle ni configuraciones, por lo que el ajuste fino requiere contactar con el autor.
- La salida está en orden lógico Unicode: aplicar `get_display()` antes de almacenar o evaluar produce texto corrupto. Es el error más frecuente según el propio autor.
- El modelo cubre hebreo e inglés; otros idiomas o alfabetos no están soportados.
- Riesgo de alucinación en OCR: no se documentan tasas de error específicas en documentos degradados, manuscritos o con tipografías inusuales más allá de las pruebas publicadas.
- La cuantización INT8 solo está disponible para la cabeza CTC; el resto de variantes son FP32.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos de terceros que se integren en el mismo pipeline.
- No hay garantía de soporte ni de mantenimiento a largo plazo más allá de la actividad del repositorio de GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rivok/paddleocr-hebrew
- Repositorio de código: https://github.com/RivoksLab/paddleocr-hebrew
- Artículo y benchmarks: https://rivoklabs.com/research/hebrew-ocr
- Comparativa de 11 motores OCR gratuitos: https://rivoklabs.com/research/hebrew-ocr-benchmark
- Notebook de inicio rápido en Colab: https://colab.research.google.com/github/RivoksLab/paddleocr-hebrew/blob/main/examples/colab_quickstart.ipynb
- Plugin de OCRmyPDF: https://github.com/RivoksLab/ocrmypdf-hebrew
- Motor para Docling: https://github.com/RivoksLab/docling-hebrew-ocr
- LumineCapture (Netflate): https://github.com/Netflate/LumineCapture
- pdf-to-csv-table-extractor: https://github.com/vitali84/pdf-to-csv-table-extactor
- Contacto del autor: ronen@rivoklabs.com
