# xaphdev/champaai-lao-ocr

## Resumen

champaai-lao-ocr es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto lao, desarrollado por xaphdev. Convierte imágenes de líneas de texto en cadenas de caracteres y está diseñado para funcionar en CPU o incluso en el navegador, sin necesidad de GPU. El modelo tiene 4,5 millones de parámetros y se distribuye como un archivo ONNX cuantizado a int8 de 9 MB.

La arquitectura combina convoluciones, una LSTM bidireccional y decodificación CTC, y se acompaña de un detector de líneas basado en PaddleOCR PP-OCRv4 que segmenta la imagen antes de la lectura. El modelo reconoce caracteres lao, letras latinas y dígitos, y se entrenó desde cero con líneas de texto generadas sintéticamente mediante ordenador, sin fotografías reales ni escritura manuscrita.

Su relevancia radica en ofrecer una alternativa ligera y de código abierto (Apache 2.0) para OCR en lao, un idioma con pocos recursos, con un rendimiento declarado por el autor superior a Tesseract 5 en el conjunto de prueba propio (5,6 % de CER frente a 14,2 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + LSTM bidireccional + CTC (reconocimiento de líneas) |
| Parametros totales | 4,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a texto; entrada de línea de 48 px de alto y ancho variable) |
| Tipos de cuantizacion | int8 (archivo `reader.int8.onnx`), precisión completa (`reader.onnx`) |
| Idiomas soportados | lao (incluye letras latinas y dígitos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`reader.int8.onnx`, `reader.onnx`) y PyTorch (`reader.pt`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas de texto que procesa una imagen en escala de grises de 48 píxeles de alto y ancho arbitrario, con la mediana restada como preprocesado. La red combina capas convolucionales, una LSTM bidireccional y una cabeza CTC para producir la secuencia de caracteres; el índice 0 de salida corresponde al token en blanco de CTC. El vocabulario se define en `chars.json`. La segmentación previa de líneas la realiza un detector PaddleOCR PP-OCRv4 externo.

El entrenamiento se realizó desde cero con líneas de texto generadas sintéticamente en tiempo de ejecución, simulando apariencia de documentos, carteles y papel rayado, con daños de cámara y escaneo, a partir de texto y fuentes con licencias abiertas. No se emplearon fotografías reales ni escritura manuscrita durante el entrenamiento. No se indica en la información disponible el número de tokens ni si hubo etapas de ajuste adicionales.

## Capacidades

- Reconocimiento de texto lao impreso en documentos escaneados, fotografías de páginas y carteles.
- Reconocimiento de letras latinas y dígitos junto con el texto lao.
- Ejecución en CPU y en navegador mediante ONNX Runtime, sin dependencia de PyTorch en inferencia.
- Segmentación automática de líneas mediante el detector PaddleOCR PP-OCRv4.
- Salida de índice de caracteres con token en blanco CTC para alineamiento.
- No soporta escritura manuscrita, tool calling, agentes ni razonamiento multi-paso (no es un modelo generativo).

## Casos de uso

- Digitalización de documentos gubernamentales y escolares escaneados: el modelo lee líneas de texto lao impreso con un CER declarado del 3,9 % en documentos escaneados, adecuado para pipelines de indexación y búsqueda de archivos administrativos.
- Extracción de texto de fotografías de páginas tomadas con móvil: con un CER del 3,0 % en fotos de páginas, puede integrarse en aplicaciones móviles o web para convertir capturas en texto editable.
- OCR en el navegador con privacidad local: al ejecutarse en ONNX Runtime y ofrecer una demo web donde la imagen no sale del dispositivo, sirve para aplicaciones donde no se permite enviar documentos a servidores externos.
- Procesamiento por lotes en servidores sin GPU: al requerir solo CPU y un archivo int8 de 9 MB, es viable en contenedores ligeros para digitalizar grandes volúmenes de imágenes.
- Lectura de carteles y rótulos en contexto controlado: aunque el CER en carteles es del 16,9 %, puede usarse como primera pasada con revisión humana en tareas de catalogación.
- Integración en aplicaciones de accesibilidad o traducción: combinado con un traductor lao-castellano, permite transcribir texto lao de imágenes en tiempo real en dispositivos de gama baja.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER, menor es mejor) sobre 37 imágenes de material impreso real, transcritas a mano por el autor:

| Categoría | Imágenes | Este modelo | Tesseract 5 (tessdata_best, lao+eng) |
|---|---|---|---|
| Documentos escaneados | 12 | 3,9 % | 6,5 % |
| Fotos de páginas con móvil | 12 | 3,0 % | 8,8 % |
| Carteles y pósters | 13 | 16,9 % | 47,8 % |
| Todas | 37 | 5,6 % | 14,2 % |

Advertencias del autor sobre estas cifras: el conjunto de prueba es pequeño, privado y propio (no reproducible por terceros), mayoritariamente texto gubernamental y escolar; los carteles se recortaron a mano; se ignoran espacios y saltos de línea; Tesseract recibió la imagen completa con su propia detección de líneas; y algunas de las 37 imágenes se usaron para ajustar la configuración del detector de líneas.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo int8 ocupa 9 MB y el modelo completo en precisión completa es también muy ligero.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU de gama baja o en navegador.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`, `rapidocr-onnxruntime`), con dependencias `pillow` y `numpy`; también hay pesos PyTorch (`reader.pt`) con `model.py`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (CER en prueba del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| champaai-lao-ocr | 4,5 M | Línea de 48 px de alto, ancho variable | 5,6 % (37 imágenes) | Apache 2.0 | ONNX y PyTorch en Hugging Face |
| Tesseract 5 (tessdata_best, lao+eng) | no disponible | Imagen completa | 14,2 % (mismas 37 imágenes) | Apache 2.0 | Motor OCR ampliamente distribuido |
| Otros modelos OCR en lao | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La escritura manuscrita no funciona: aproximadamente el 80 % de caracteres erróneos; no se entrenó con manuscritos reales.
- Los signos de tono se omiten a veces y se confunden vocales similares.
- La rotulación decorativa y pintada a mano rinde mucho peor que la impresa.
- Restos de líneas adyacentes pueden añadir caracteres espurios.
- El conjunto de evaluación es pequeño, privado y parcialmente usado para ajustar el detector, por lo que las cifras no son reproducibles de forma independiente.
- No debe usarse en aplicaciones donde un error no revisado tenga consecuencias importantes.
- Licencia Apache 2.0: uso comercial permitido sin coste, conservando el aviso de licencia; las fuentes se acreditan en `ATTRIBUTION.md`.

## Enlaces

- Hugging Face: https://huggingface.co/xaphdev/champaai-lao-ocr
- Demo en navegador: https://laoocr.champaai.com
