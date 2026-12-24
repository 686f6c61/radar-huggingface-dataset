# xaphdev/chanpaai-lao-ocr

## Resumen

champaai-lao-ocr es un modelo OCR especializado en texto en lao desarrollado por xaphdev (proyecto champaai). Convierte imágenes de documentos escaneados, fotografías de páginas y carteles en texto, y está diseñado para ejecutarse en CPU o incluso en el navegador sin necesidad de GPU: 4,5 millones de parámetros y un archivo ONNX int8 de 9 MB. Se publica bajo licencia Apache 2.0 y empareja un detector de líneas PaddleOCR PP-OCRv4 con un reconocedor CTC propio.

El modelo resulta relevante porque el lao es un idioma con poca cobertura en herramientas OCR maduras; frente a Tesseract 5 (tessdata_best, lao+eng), el autor reporta un CER del 5,6 % frente al 14,2 % en un conjunto propio de 37 imágenes, con mayor ventaja en carteles y fotos de móvil. La inferencia usa solo onnxruntime, sin PyTorch, y el formato int8 mantiene el peso en 9 MB, lo que lo hace apto para despliegues en dispositivos modestos.

Es una herramienta joven (repositorio creado en diciembre de 2026, sin descargas ni likes en el momento de la consulta) pensada para OCR de imprenta en lao con integración sencilla en Python o navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + BiLSTM bidireccional con decodificacion CTC (reconocedor de linea) |
| Parametros totales | 4,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de linea de 48 px de alto y anchura variable) |
| Tipos de cuantizacion | Int8 (reader.int8.onnx, 9 MB) y precision completa (reader.onnx) |
| Idiomas soportados | Lao, letras latinas y digitos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y FP), PyTorch (.pt), con diccionario chars.json |

## Arquitectura y entrenamiento

El pipeline tiene dos etapas: primero un detector de lineas (PaddleOCR PP-OCRv4) recorta la imagen en renglones; despues el reconocedor, compuesto por convoluciones, dos capas LSTM bidireccionales y cabeza CTC, lee cada linea. La entrada al reconocedor es una linea en escala de grises de 48 píxeles de alto, con anchura arbitraria y con la mediana restada. La salida se indexa sobre el diccionario `chars.json`, donde el indice 0 corresponde al token CTC blank.

El entrenamiento se realizo desde cero con lineas de texto generadas sinteticamente por ordenador, con apariencias de documento, cartel y papel rayado, y con degradaciones simuladas de escaneo y camara, usando textos y fuentes con licencias abiertas. No se emplearon fotografias reales ni escritura manual en el entrenamiento. La model card no menciona fases de RLHF, DPO ni ajuste fino supervisado posterior.

## Capacidades

- Reconocimiento de texto impreso en lao, con soporte ademas de letras latinas y digitos.
- Funcionamiento en CPU sin dependencias de PyTorch (solo onnxruntime y rapidocr-onnxruntime).
- Ejecucion en navegador (demo web) sin envio de imagenes a servidores.
- Deteccion automatica de lineas de texto en la imagen, incluyendo documentos, fotos de paginas y carteles.
- Distribucion en tres formatos: ONNX int8 (9 MB), ONNX de precision completa y pesos PyTorch.
- Lectura de lineas de altura fija (48 px) y anchura arbitraria, con normalizacion interna por mediana.
- No soporta tool calling, razonamiento, agentes ni modalidades de audio o video; es exclusivamente image-to-text.

## Casos de uso

- Digitalizacion de documentos administrativos en lao: el detector de lineas y el lector CTC convierten escaneos en texto plano, con un CER del 3,9 % reportado en escaneos segun el autor, adecuado para formularios y expedientes impresos.
- Lineas de produccion con OCR en servidor sin GPU: el int8 ONNX de 9 MB cabe en contenedores pequenos con onnxruntime y permite procesar lotes en CPU sin infraestructura GPU.
- OCR en el navegador con privacidad de datos: la demo publica procesa la imagen localmente (int8, 9 MB) sin subir el archivo, util para aplicaciones sanitarias o legales que no pueden enviar imagenes a la nube.
- Lectura de matriculas, numeros de serie y digitos en etiquetas: al estar entrenado con digitos y letras latinas ademas del lao, sirve para extraer identificadores alfanumericos en impresos.
- Transcripcion de fotografias de paginas de libros escolares: el CER reportado en fotos de movil es del 3,0 %, lo que permite digitalizar apuntes y fotocopias impresas a bajo coste.
- Extraccion de texto de senaletica y carteles: aunque el CER sube al 16,9 % en carteles, sigue superando a Tesseract (47,8 %) en un caso de uso de baja criticidad.
- Prototipado rapido de aplicaciones de OCR en lao: la instalacion solo requiere onnxruntime, rapidocr-onnxruntime, pillow y numpy, sin compilaciones de PyTorch.

## Benchmarks y rendimiento

El autor publica CER (menor es mejor) sobre 37 imagenes reales impresas transcritas a mano, comparado con Tesseract 5 (tessdata_best, lao+eng):

| Categoria | Imagenes | champaai-lao-ocr | Tesseract 5 |
|---|---|---|---|
| Documentos escaneados | 12 | 3,9 % | 6,5 % |
| Fotos de paginas con movil | 12 | 3,0 % | 8,8 % |
| Carteles y pósters | 13 | 16,9 % | 47,8 % |
| Total | 37 | 5,6 % | 14,2 % |

Advertencias del propio autor: el conjunto de prueba es pequeno, privado y propio; esta mayoritariamente compuesto por textos gubernamentales y escolares; los carteles se recortaron a mano; se ignoran espacios y saltos de linea; Tesseract recibio imagenes completas con su propia deteccion de lineas; y algunas imagenes se usaron tambien para ajustar parametros del detector.

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el archivo int8 (9 MB) y 4,5 M de parametros funcionan en CPU convencional con onnxruntime, sin GPU.
- VRAM estimada: despreciable; el modelo cabe en cualquier CPU y en memoria de servidor sin requerimientos GPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier GPU para aceleracion opcional, aunque no hay datos de rendimiento GPU.
- Consumer GPU: no es necesario; la demo oficial se ejecuta en navegador (solo la version int8).
- Opciones de despliegue: onnxruntime (Python), rapidocr-onnxruntime (para el detector), navegador web; no hay soporte documentado para vLLM, llama.cpp ni TGI (no aplican a un modelo OCR).
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | CER total (mismo set) | Licencia | Notas |
|---|---|---|---|---|---|---|
| champaai-lao-ocr | 4,5 M | ONNX int8/FP, .pt | Lao, latin, digitos | 5,6 % | Apache 2.0 | Demo en navegador, solo imprenta |
| Tesseract 5 (tessdata_best, lao+eng) | No disponible | Pesos propios | Lao e ingles | 14,2 % | Apache 2.0 | Deteccion de lineas propia |
| Otros OCR para lao | No disponible | No disponible | No disponible | No disponible | No disponible | No hay otros modelos comparables documentados en la informacion disponible |

La comparacion se basa en el conjunto de prueba del propio autor y debe interpretarse con cautela por su tamano y sesgo.

## Limitaciones y advertencias

- No reconoce escritura manual: el autor reporta aproximadamente un 80 % de caracteres incorrectos en caligrafia real, que nunca formo parte del entrenamiento.
- Se pierden ocasionalmente marcas de tono y se confunden vocales similares.
- Tipografia decorativa o pintada a mano tiene un rendimiento muy inferior a la imprenta (CER del 16,9 % en carteles).
- Los recortes de lineas colindantes pueden introducir caracteres espurios.
- El conjunto de evaluacion es pequeno, privado y no reproducible externamente.
- Advertencia del autor: no usarlo donde un error no verificado tenga consecuencias.
- Licencia Apache 2.0: uso comercial libre sin necesidad de solicitud, conservando el aviso de licencia en las copias distribuidas; las fuentes se acreditan en ATTRIBUTION.md.
- El modelo tiene datos de descarga y valoraciones nulos en el momento de la consulta (repositorio creado el 16 de diciembre de 2026), por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/xaphdev/chanpaai-lao-ocr
- Demo en navegador: https://laoocr.champaai.com
- Archivos del repositorio referenciados en la model card: `reader.int8.onnx`, `reader.onnx`, `reader.pt`, `chars.json`, `ocr.py`, `model.py`, `LICENSE`, `ATTRIBUTION.md`
- Papers y repositorios adicionales: no disponibles en la informacion proporcionada.
