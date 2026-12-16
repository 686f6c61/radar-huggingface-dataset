# xaphdev/chanpaai-lao-ocr

## Resumen

chanpaai-lao-ocr es un modelo OCR especializado en texto laosiano desarrollado por xaphdev. Se trata de una red neuronal ligera de 4,5 millones de parametros que combina convoluciones, una LSTM bidireccional y decodificacion CTC para convertir imagenes de lineas de texto en cadenas de caracteres. Su principal valor diferencial es que funciona en CPU y en navegador sin necesidad de GPU, con un fichero ONNX cuantizado en int8 de apenas 9 MB.

El modelo resuelve la extraccion de texto laosiano de documentos escaneados, fotos de movil y carteles, un idioma con recursos limitados en herramientas OCR convencionales. En la comparativa publicada por el autor frente a Tesseract 5 con tessdata_best (lao+eng), reduce el error de caracteres del 14,2% al 5,6% sobre un conjunto de 37 imagenes de prueba.

Su relevancia actual radica en que permite desplegar OCR de un idioma de bajos recursos en entornos sin GPU, incluidos navegadores web, con una huella de memoria minima y licencia permisiva CC BY 4.0 para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + LSTM bidireccional + CTC |
| Parametros totales | 4,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: linea de texto en escala de grises de 48 px de alto y ancho variable) |
| Tipos de cuantizacion | int8 (reader.int8.onnx) y precision completa (reader.onnx) |
| Idiomas soportados | lao (caracteres laosianos, letras latinas y digitos) |
| Licencia | CC BY 4.0 (pesos), Apache 2.0 (codigo) |
| Formato de pesos | ONNX (reader.int8.onnx, reader.onnx) y PyTorch (reader.pt) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de lineas de texto (text line recognition) que procesa cada linea de forma independiente. La arquitectura combina capas convolucionales para extraer caracteristicas visuales, una LSTM bidireccional para modelar dependencias secuenciales y decodificacion CTC para alinear la salida con la secuencia de caracteres. El vocabulario se define en `chars.json`, donde el indice 0 corresponde al blank de CTC. La entrada es una linea en escala de grises de 48 pixeles de alto y ancho arbitrario, con la mediana restada.

El pipeline completo requiere un detector de lineas previo: el autor emplea el detector PaddleOCR PP-OCRv4, que segmenta la imagen en lineas antes de pasarlas al reconocedor. El entrenamiento se realizo desde cero sobre lineas de texto generadas sinteticamente por ordenador, con apariencia de documentos, carteles y papel rayado, incluyendo degradaciones de camara y escaneo, usando texto y fuentes con licencias abiertas. No se emplearon fotografias reales ni escritura manuscrita durante el entrenamiento.

## Capacidades

- Reconocimiento de texto laosiano impreso en documentos escaneados, fotos de paginas y carteles.
- Reconocimiento de letras latinas y digitos junto al texto laosiano.
- Ejecucion en CPU sin GPU y en navegador web (demo online con procesamiento local).
- Procesamiento de lineas de texto de ancho variable a 48 px de alto en escala de grises.
- Integracion con detector de lineas PaddleOCR PP-OCRv4 para imagenes completas.
- No soporta escritura manuscrita (aproximadamente 80% de caracteres erroneos segun el autor).
- No dispone de tool calling, modo thinking, vision general ni capacidades de agente.

## Casos de uso

- Digitalizacion de documentos gubernamentales y escolares escaneados: el modelo alcanza un CER del 3,9% en documentos escaneados, por lo que es adecuado para pipelines de archivo y conversion a texto de formularios y expedientes impresos en lao.
- Extraccion de texto de fotos de movil de paginas: con un CER del 3,0% en fotos de paginas, sirve para aplicaciones moviles o web que digitalizan apuntes y libros sin requerir GPU en el dispositivo.
- Lectura de carteles y posters en aplicaciones de traduccion o accesibilidad: aunque el CER sube al 16,9% en carteles, sigue siendo muy superior a Tesseract (47,8%) y puede usarse como primera pasada con revision humana.
- OCR en navegador con privacidad local: el fichero int8 de 9 MB y la ejecucion via ONNX Runtime permiten procesar imagenes en el cliente sin enviar datos a servidores, como demuestra la demo del autor.
- Procesamiento por lotes en servidores sin GPU: al no necesitar torch ni CUDA, puede desplegarse en contenedores ligeros con onnxruntime para digitalizar grandes volumenes de documentos laosianos.
- Integracion en sistemas de gestion documental de administraciones publicas de Laos: la licencia CC BY 4.0 permite uso comercial y adaptacion, con la obligacion de mantener la atribucion indicada en ATTRIBUTION.md.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER, menor es mejor) sobre 37 imagenes de material impreso real transcritas manualmente:

| Categoria | Imagenes | Este modelo | Tesseract 5 (tessdata_best, lao+eng) |
|---|---|---|---|
| Documentos escaneados | 12 | 3,9% | 6,5% |
| Fotos de movil de paginas | 12 | 3,0% | 8,8% |
| Carteles y posters | 13 | 16,9% | 47,8% |
| Total | 37 | 5,6% | 14,2% |

Advertencias del autor sobre estas cifras: el conjunto de prueba es pequeno, privado y propio, por lo que no es reproducible por terceros; esta compuesto mayoritariamente por texto gubernamental y escolar; los carteles fueron recortados a mano de sus fotos; se ignoran espacios y saltos de linea; Tesseract recibio la imagen completa con su propio detector de lineas; y algunas de las 37 imagenes se usaron tambien para ajustar la configuracion del detector de lineas.

## Requisitos de hardware

- VRAM estimada: 0 GB (ejecucion en CPU); el fichero int8 ocupa 9 MB y el de precision completa es algo mayor.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna.
- Cabe en cualquier dispositivo consumer, incluidos navegadores web y moviles, gracias al modelo int8 de 9 MB.
- Opciones de despliegue: ONNX Runtime (onnxruntime), rapidocr-onnxruntime para el pipeline con detector, y pesos PyTorch (reader.pt) con el codigo de model.py.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CER (total, 37 imagenes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chanpaai-lao-ocr | 4,5 M | Linea de 48 px de alto, ancho variable | 5,6% | CC BY 4.0 (pesos), Apache 2.0 (codigo) | Hugging Face, demo web |
| Tesseract 5 (tessdata_best, lao+eng) | no disponible | Imagen completa con detector propio | 14,2% | Apache 2.0 | Codigo abierto, ampliamente distribuido |
| Otros OCR para lao | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La escritura manuscrita no funciona: aproximadamente el 80% de los caracteres resultan erroneos porque el modelo nunca se entreno con manuscrito real.
- Se omiten ocasionalmente marcas de tono y se confunden vocales similares.
- El lettering decorativo y pintado a mano rinde mucho peor que el texto impreso.
- Fragmentos de lineas vecinas pueden introducir caracteres espurios si el detector de lineas no segmenta con precision.
- El conjunto de evaluacion es pequeno (37 imagenes), privado y no reproducible, con posible sesgo hacia texto gubernamental y escolar.
- No debe usarse en aplicaciones donde un error no revisado tenga consecuencias criticas.
- La licencia CC BY 4.0 de los pesos permite uso comercial, pero exige mantener la atribucion de las fuentes recogidas en ATTRIBUTION.md.
- El repo figura con 0 descargas y 0 likes, y un tamano de 0.0 GB en los metadatos, lo que sugiere un modelo muy reciente o poco difundido; conviene verificar la integridad de los ficheros antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/xaphdev/chanpaai-lao-ocr
- Demo en navegador: https://laoocr.champaai.com
