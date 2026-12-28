# Rivok/paddleocr-hebrew

## Resumen

paddleocr-hebrew es un conjunto de modelos ONNX para reconocimiento optico de caracteres (OCR) en hebreo, con soporte para texto latino mezclado (hebreo e ingles). Lo desarrolla Rivok Labs, un estudio centrado en herramientas para lenguas de escritura derecha a izquierda mal cubiertas por el tooling convencional. El modelo resuelve un problema concreto: extraer texto hebreo de documentos reales como recibos, menus, facturas, formularios y paginas escaneadas, ademas de lineas que combinan hebreo con palabras en ingles y numeros.

El repositorio no contiene un unico modelo, sino varios reconocedores y detectores con roles distintos: `server-svtrv2` (reconocedor principal, SVTRv2 con decodificacion CTC y atencion NRTR), `light-svtrv2small` (estudiante destilado para CPU y edge), `server-v5` (PPHGNetV2-B4), `server-v6` (PPLCNetV4), `mobile-word` (PPLCNetV3, 7,4 MB), y los detectores de palabra y de linea (DBNet mobile, 4,6 MB). Todo se ejecuta solo con ONNX Runtime, sin dependencia de PaddlePaddle, en CPU, CUDA o Jetson.

Su relevancia practica esta en el rendimiento publicado: en 71 paginas reales de su propio conjunto de prueba el pipeline por defecto obtuvo un 7,56 % de CER frente al 14,20 % de Tesseract, es decir, aproximadamente la mitad de errores por caracter. La licencia Apache-2.0 cubre tanto codigo como pesos, lo que facilita su integracion en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SVTRv2 (reconocedor principal, cabezas CTC y NRTR), PPHGNetV2-B4, PPLCNetV4, PPLCNetV3 (destilado), DBNet mobile (deteccion) |
| Parametros totales | no disponible (solo se publican tamanos de fichero ONNX: 77 MB `ctc.onnx`, 20 MB `ctc.int8.onnx`, 72 MB `nrtr-encoder.onnx`, 27 MB `nrtr-decstep.onnx`, 28 MB `light` encoder, 73 MB `server-v5`, 60 MB `server-v6`, 7,4 MB `mobile-word`, 4,6 MB detectores) |
| Parametros activos | no aplica (no son modelos MoE) |
| Longitud de contexto | no disponible (el reconocimiento opera por palabra o linea recortada; documento gestionado por el pipeline de deteccion) |
| Tipos de cuantizacion | INT8 disponible para la cabeza CTC (`ctc.int8.onnx`, 20 MB, diferencia inferior a 0,2 puntos de CER frente a `ctc.onnx` en 1.861 recortes de linea reales: 10,39 % frente a 10,42 %) |
| Idiomas soportados | hebreo (he) y latin (en); juegos de caracteres compartido de 120 caracteres (`charset_v2f.txt`, md5 `e17ce22e7b4ab8224a3dad9e4c85b6ae`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (hasta 0,4 GB de repositorio; descarga tipica de unos 190 MB para `word-det` + `server-svtrv2` + `config.json` + charset) |
| Libreria | onnxruntime |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

El reconocedor principal es un SVTRv2 con dos cabezas de decodificacion sobre un unico juego de caracteres: una cabeza CTC y una ruta de atencion NRTR. La ruta NRTR esta partida en dos ficheros ONNX (`nrtr-encoder.onnx` y `nrtr-decstep.onnx`) porque el bucle de decodificacion por atencion se ejecuta en el host, simulando el paso a paso de la decodificacion autoregresiva con llamadas sucesivas al ejecutor ONNX. El repositorio incluye tambien `config.json`, que describe de forma legible por maquina los ficheros de cada modelo, su formato de entrada y su decodificacion.

Los modelos secundarios cubren otros compromisos de arquitectura: `server-v5` usa PPHGNetV2-B4 y `server-v6` PPLCNetV4, ambos como reconocedores por palabra; `mobile-word` es un PPLCNetV3 destilado para movil; `light-svtrv2small` es un estudiante NRTR destilado para CPU y edge. La deteccion corre con DBNet mobile en dos variantes, una por palabra y otra por linea. No se han publicado los datos de entrenamiento: numero de tokens o imagenes, composicion del dataset, ni si hubo fases de ajuste con refuerzo o preferencias. Tampoco se publican los pesos de entrenamiento en Paddle, solo los ONNX de inferencia, de modo que no es posible reentrenar sin contactar con el autor.

Una particularidad importante del diseno, documentada por el autor, es que la salida se entrega en orden logico Unicode y no visual: en hebreo, que es RTL, aplicar `python-bidi` `get_display()` solo en el momento de renderizar, nunca antes de almacenar o puntuar. El `config.json` y el codigo del pipeline (repositorio GitHub, Apache-2.0) implementan esa separacion.

## Capacidades

- Reconocimiento de texto hebreo en orden logico Unicode, con deteccion de lineas y palabras en imagenes y PDF escaneados.
- Manejo de texto bilingue hebreo-latino en una misma linea, incluidos numeros intercalados.
- Dos modos de decodificacion para el reconocedor principal: CTC (mas rapido, con version INT8 de 20 MB) y NRTR con atencion (mayor precision en lineas limpias).
- Deteccion previa de palabras y de lineas mediante DBNet mobile, para localizar los recortes que se pasan al reconocedor.
- Ejecucion en ONNX Runtime sobre CPU, CUDA y Jetson, sin instalar PaddlePaddle.
- Integracion como motor de OCR en OCRmyPDF (via `ocrmypdf-hebrew`) y en Docling (via `docling-hebrew-ocr`).
- Uso en herramientas de terceros ya publicadas: LumineCapture (capturas Wayland) y pdf-to-csv-table-extractor (extraccion de tablas a CSV).
- No dispone de capacidades de generacion de texto, razonamiento, agente ni tool calling: es un modelo puramente de image-to-text.

## Casos de uso

- Digitalizacion de archivo administrativo: escaneo de expedientes y actas con texto hebreo mayoritariamente puro. Para este escenario el autor publica un CER del 0,35 % con SVTRv2 NRTR frente al 1,34 % de Tesseract sobre hebreo puro limpio, lo que reduce la revision manual posterior.
- Facturas y recibos en formato mixto: documentos reales donde el importe aparece en cifras, la cabecera en hebreo y el nombre del proveedor en ingles. La linea bilingue es precisamente el caso fuerte, con un CER del 2,33 % frente al 16,14 % de Tesseract en el subconjunto bilingue de 233 lineas.
- Menus y carteles fotografiados: el pipeline con `word-det` + SVTRv2 tolera deformacion y ruido de fotografia; el caso de uso edgel se cubre con `mobile-word` (7,4 MB) o `light-svtrv2small`.
- Incorporacion de capa de texto buscable a PDF escaneados: mediante el plugin `ocrmypdf-hebrew` (`pip install ocrmypdf-hebrew`), que sustituye a Tesseract con `-l heb` y descarga estos modelos en el primer uso.
- Extraccion de tablas a CSV: el proyecto `pdf-to-csv-table-extractor` usa uno de estos modelos como lector hebreo integrado, lo que permite convertir tablas impresas en estructuras de columna.
- Digitalizacion en movil o dispositivos embebidos: Jetson y CPU sin GPU son objetivos declarados; con `mobile-word` y `word-det` el conjunto de modelos ocupa apenas 12 MB en disco, apto para aplicaciones de escritorio como LumineCapture.
- Enriquecimiento de pipelines de recuperacion documental: Docling puede usar `docling-hebrew-ocr` como motor para extraer texto de PDFs en hebreo dentro de un flujo RAG o de indexacion, manteniendo el orden logico correcto.

## Benchmarks y rendimiento

| Conjunto | Modelo / pipeline | CER | Referencia Tesseract |
|---|---|---|---|
| Hebreo puro limpio (GT perfecto) | SVTRv2 NRTR | 0,35 % | 1,34 % |
| Bilingue hebreo+latin (n=233) | Cascada / NRTR | 2,33 % | 16,14 % |
| Paginas completas (71 paginas GCV) | `word-det` + SVTRv2 | 7,56 % | 14,20 % |
| Recortes reales de linea (n=1.861) | `ctc.onnx` | 10,42 % | no disponible |
| Recortes reales de linea (n=1.861) | `ctc.int8.onnx` | 10,39 % | no disponible |

Los resultados provienen del articulo y del repositorio de Rivok Labs, no de un tercero independiente. La comparativa detallada "11 free engines compared" esta publicada en su blog.

## Requisitos de hardware

- Inferencia en CPU viable: el autor ejecuta el pipeline completo en un runtime gratuito de Colab sin GPU. El reconocedor `ctc.int8.onnx` (20 MB) reduce memoria y latencia.
- Opciones de GPU: CUDA (cualquier NVIDIA compatible con ONNX Runtime GPU) y Jetson. No se especifican modelos concretos de GPU ni VRAM minima publicada.
- Ajuste en GPU de consumo: dado el tamano de los ficheros (77 MB el reconocedor principal, 4,6 MB el detector), en principio cabe en cualquier GPU de consumo con CUDA, incluso en placas integradas; no hay cifras de VRAM medidas en la informacion disponible.
- Despliegue: ONNX Runtime en cualquiera de sus variantes (CPU, CUDA, Jetson). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles como cifras publicadas; la model card solo dota de cifras de error, no de rendimiento por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| paddleocr-hebrew (SVTRv2) | OCR RTL/bilingue | 77 MB + 4,6 MB det.; INT8 20 MB | he, en | Apache-2.0 | CER 7,56 % por pagina; Tesseract 14,20 % |
| Tesseract | OCR clasico | no aplica (motor) | amplio | Apache-2.0 | CER 14,20 % (mismo conjunto) |
| PaddleOCR estandar | OCR multiidioma | no disponible | amplio, sin hebreo nativo | Apache-2.0 | no disponible |
| `light-svtrv2small` (mismo repo) | OCR destilado edge | 28 + 27 MB | he, en | Apache-2.0 | no disponible |

La comparativa de 11 motores gratuitos esta publicada en el blog de Rivok Labs. PaddleOCR estandar no incorpora un modelo de reconocimiento en hebreo que cubra el bilingue hebreo-latin, razon por la que existe esta variante.

## Limitaciones y advertencias

- Solo se publican pesos ONNX de inferencia; no hay pesos de entrenamiento en Paddle ni configuraciones, por lo que el reentrenamiento requiere contactar con el autor.
- El orden de salida es logico, no visual: si se aplica `python-bidi` `get_display()` antes de almacenar o puntuar se obtienen resultados corruptos. Es el error numero uno advertido por el autor.
- El idioma cubierto es hebreo con latin; no se documenta soporte para arabe, yiddish ni otros idiomas RTL.
- Los benchmarks son propios y no han sido reproducidos por terceros independientes segun la informacion disponible.
- El conjunto de caracteres es fijo de 120 caracteres (`charset_v2f.txt`); simbolos fuera de ese juego no se reconocen.
- La decodificacion NRTR esta partida en dos ficheros y requiere ejecutar el bucle de atencion en el host, lo que anade complejidad de integracion frente a un modelo ONNX de extremo a extremo.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero conviene revisar si los modelos derivados de arquitecturas Paddle y los datos de entrenamiento no publicados cargan alguna obligacion adicional en el caso de los modelos `server-v5`, `server-v6` o los destilados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rivok/paddleocr-hebrew
- Codigo y documentacion: https://github.com/RivoksLab/paddleocr-hebrew
- Articulo y benchmarks: https://rivoklabs.com/research/hebrew-ocr?ref=hf
- Comparativa de 11 motores de OCR hebreo: https://rivoklabs.com/research/hebrew-ocr-benchmark?ref=hf
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/RivoksLab/paddleocr-hebrew/blob/main/examples/colab_quickstart.ipynb
- Plugin OCRmyPDF: https://github.com/RivoksLab/ocrmypdf-hebrew
- Integracion con Docling: https://github.com/RivoksLab/docling-hebrew-ocr
- LumineCapture: https://github.com/Netflate/LumineCapture
- pdf-to-csv-table-extractor: https://github.com/vitali84/pdf-to-csv-table-extactor
- Rivok Labs: https://rivoklabs.com/?ref=hf
- Contacto: ronen@rivoklabs.com
