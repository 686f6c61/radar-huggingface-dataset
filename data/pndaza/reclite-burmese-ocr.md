# pndaza/reclite-burmese-ocr

## Resumen

RecLite Burmese OCR es un modelo ligero de reconocimiento de líneas de texto (text-line recognition) para birmano y para textos en pali escritos con alfabeto birmano, desarrollado por el usuario pndaza. Se trata de un reconocedor especializado: recibe un recorte (crop) de una sola línea de texto y devuelve la transcripción, por lo que para leer una página completa debe combinarse con un detector o segmentador de líneas externo (en la demo se usa datalab-to/indra-tiny).

El modelo tiene 2,16 millones de parámetros, emplea una cabeza CTC y se distribuye en formato ONNX, lo que permite ejecutarlo incluso en el navegador mediante WebGPU o WASM. Su relevancia radica en la relación precisión/tamaño: con una fracción de los parámetros de alternativas como OpenOCRv2 Burmese CTC (17 M) obtiene un CER comparable (0,282 %) sobre un conjunto de evaluación de 10 páginas escaneadas con 253 líneas y 13 824 caracteres.

La arquitectura es un diseño propio entrenado desde cero (sin destilación de un modelo profesor), con un tallo convolucional, bloques 2D de estilo LCNet, pooling de altura por atención de filas y un cuello con Transformer de 3 capas. Está pensado para digitalización de libros birmanos y de textos pali/nissaya escaneados en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + pooling por atención de filas + Transformer x3 + cabeza CTC (diseño propio, sin destilación) |
| Parametros totales | 2,16 M (2.16M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto; entrada `[B, 1, 48, W]` en escala de grises) |
| Tipos de cuantizacion | no disponible (distribución en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | birmano (my); incluye pali escrito en alfabeto birmano |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (se incluye definición PyTorch en `model.py` y `config.json`) |

## Arquitectura y entrenamiento

El modelo procesa un recorte de línea en escala de grises de tamaño `[B, 1, 48, W]`, normalizado a [-1, 1], con un paso horizontal (stride) de 4. La primera etapa es un tallo convolucional con stride 4x2 que reduce la altura a 12 y la anchura a W/2. A continuación aplica bloques 2D de estilo LCNet (convolución depthwise 3x3 con squeeze-excite como mezclador de tokens y convolución 1x1 como mezclador de canales) con anchuras 56/112/160 y profundidades 3/6/10. La clave del diseño es el "late squeeze": se conserva la estructura 2D hasta 6 filas de características para codificar correctamente los conjuntos apilados y los diacríticos superiores e inferiores antes de aplicar el pooling de altura.

El pooling de altura se realiza mediante atención de filas aprendida, con proyección a 192 dimensiones. Después, un cuello con convolución depthwise 1x7 (skip local) seguido de un Transformer de 3 capas y 6 cabezas produce la secuencia final, que se decodifica con una cabeza CTC de 182 clases (birmano, latino, dígitos y puntuación; blank = 0). El diseño toma referencias de PP-OCRv6/PPLCNetV4, del cuello LightSVTR y del principio de preservación 2D de OpenOCRv2.

El entrenamiento se realizó sobre 1 411 530 recortes de línea durante 2 épocas, combinando pndaza/burmese-ocr-1m (711 530 líneas) y el subconjunto estándar de htoomyattun/burvision-burmese-ocr-lines-2m (700 000 líneas). Las etiquetas se normalizaron a NFC y se aplicaron aumentos de datos como jitter de altura, degradación downscale-upscale, desenfoque, artefactos JPEG, desvanecimiento de tinta y binarización de Otsu ocasional. El entrenamiento se llevó a cabo en una Apple M5 Pro (MPS), con unas 2 horas por época y aproximadamente 4 horas en total. En validación (8 250 líneas retenidas) se obtuvo un CER del 0,694 % y un 90,2 % de líneas exactas.

## Capacidades

- Reconocimiento de texto (OCR) de líneas en birmano y en pali con alfabeto birmano.
- Decodificación CTC greedy con vocabulario de 182 clases que incluye caracteres birmanos, latinos, dígitos y puntuación.
- Modelo de imagen a texto (pipeline `image-to-text`) especializado en recortes de una sola línea.
- Ejecución en navegador mediante ONNX Runtime Web (WebGPU/WASM) y en CPU/GPU con ONNX Runtime o PyTorch.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo de lenguaje).
- No dispone de modo de visión general ni de audio: la entrada es exclusivamente una imagen de línea en escala de grises.
- Capacidad multilingüe limitada al birmano y al pali en escritura birmana.

## Casos de uso

- Digitalización de libros birmanos escaneados: se segmenta cada página en líneas con un detector (por ejemplo, datalab-to/indra-tiny) y se pasa cada recorte al reconocedor; el modelo está entrenado específicamente con recortes de líneas de libros escaneados, incluyendo degradaciones por escaneo.
- Preservación de textos pali y nissaya: el vocabulario de 182 clases cubre los caracteres birmanos usados en pali y en anotaciones nissaya, lo que permite transcribir manuscritos y ediciones impresas de este corpus.
- OCR en el navegador sin servidor: gracias al formato ONNX y al tamaño de 2,16 M de parámetros, puede ejecutarse con WebGPU/WASM en el cliente, útil para aplicaciones web de consulta de archivos sin enviar imágenes a un backend.
- Procesamiento por lotes en CPU: con 11,2 ms por línea en PyTorch CPU (Apple M5 Pro, batch 1, línea de ~972 px de ancho), es viable procesar miles de páginas en hardware modesto.
- Integración en pipelines de archivo y bibliotecas digitales: al ser un reconocedor de línea, se puede encadenar con cualquier segmentador y almacenar las transcripciones normalizadas en NFC para búsqueda posterior.
- Aplicaciones móviles o de bajo consumo: el reducido tamaño del modelo y la inferencia en milisegundos permiten desplegarlo en dispositivos con recursos limitados para lectura asistida de documentos birmanos.
- Evaluación y anotación de corpus: puede usarse como primer paso de transcripción automática para acelerar la creación de conjuntos de datos etiquetados de birmano.

## Benchmarks y rendimiento

Evaluación sobre 10 páginas escaneadas con ground truth (253 líneas de cuerpo, 13 824 caracteres, sin cabeceras, sin espacios, normalizado a NFC):

| Modelo | Parametros | CER | Lineas exactas |
|---|---:|---:|---:|
| RecLite (este modelo) | 2,16 M | 0,282 % | 89,7 % |
| Kraken (fine-tuned) | 4,04 M | 0,340 % | 88,9 % |
| OpenOCRv2 Burmese CTC | 17 M | 0,282 % | 92,1 % |

Con el detector Indra Tiny para leer una página completa: CER del 0,333 % y 90,1 % de líneas exactas.

Velocidad (Apple M5 Pro, batch 1, línea de ~972 px de ancho):

| Entorno | Rendimiento |
|---|---|
| PyTorch CPU | 11,2 ms/línea |
| PyTorch MPS | 3,1 ms/línea |
| Demo en navegador (WebGPU) | ~0,24 s por página (29 líneas) |

Validación interna (8 250 líneas retenidas): CER del 0,694 % y 90,2 % de líneas exactas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,16 M de parámetros el modelo ocupa del orden de decenas de MB en memoria, aunque no se publica una cifra exacta de VRAM.
- GPU recomendadas: no se especifican; el autor reporta tiempos en Apple M5 Pro (MPS y CPU) y en navegador con WebGPU.
- Cabe en cualquier GPU de consumo e incluso en CPU; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), ONNX Runtime Web con WebGPU o WASM, y PyTorch mediante `model.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de OCR).
- Latencia y throughput: 11,2 ms/línea en CPU y 3,1 ms/línea en MPS (Apple M5 Pro); ~0,24 s por página de 29 líneas en la demo WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER / líneas exactas) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| RecLite Burmese OCR | 2,16 M | no disponible (entrada de línea `[1, 48, W]`) | 0,282 % / 89,7 % | CC-BY-SA-4.0 | Hugging Face, ONNX |
| Kraken (fine-tuned) | 4,04 M | no disponible | 0,340 % / 88,9 % | no disponible en la información | no disponible en la información |
| OpenOCRv2 Burmese CTC | 17 M | no disponible | 0,282 % / 92,1 % | no disponible en la información | no disponible en la información |

## Limitaciones y advertencias

- Resolución muy baja: en escaneos con altura de línea inferior a ~25 px aumentan los errores en caracteres difíciles de distinguir, como ိ/ီ.
- Es solo un reconocedor de líneas: no detecta ni segmenta líneas; para páginas completas necesita un detector externo, y el rendimiento de página depende de la calidad de esa segmentación.
- Restricción de anchura en el serving: debe servirse con la anchura exacta de la línea; no se deben rellenar líneas cortas con padding blanco dentro de un lote más ancho, ya que pueden aparecer caracteres espurios. Los lotes deben agrupar líneas de anchura similar.
- Riesgo de alucinación en el sentido de inserciones de caracteres: el decodificado CTC greedy puede producir caracteres extra en entradas con padding o recortes mal ajustados.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obligación de compartir igual; hay que revisar el cumplimiento de share-alike si se integra en productos derivados.
- Sesgos: el entrenamiento se basa en dos conjuntos de líneas de libros escaneados; el rendimiento puede degradarse en dominios distintos (manuscritos, tipografías no vistas, documentos modernos).
- Idiomas: limitado a birmano y pali en alfabeto birmano; no cubre otras lenguas de Myanmar ni escrituras distintas.
- Datos no disponibles: no se documentan variantes cuantizadas, requisitos exactos de VRAM ni métricas de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pndaza/reclite-burmese-ocr
- Demo en navegador (WebGPU/WASM): https://pndaza.github.io/reclite-wasm-demo/
- Detector de líneas usado en la demo: https://huggingface.co/datalab-to/indra-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/pndaza/burmese-ocr-1m
- Dataset de entrenamiento: https://huggingface.co/datasets/htoomyattun/burvision-burmese-ocr-lines-2m
- Muse AI (colaboración en diseño, entrenamiento y evaluación): https://muse.ai
