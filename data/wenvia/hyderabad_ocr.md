# Wenvia/Hyderabad_OCR

## Resumen

Arjuna-OCR [Te&En] es un sistema de OCR para documentos impresos en telugu e ingles, publicado por Wenvia bajo el identificador `Wenvia/Hyderabad_OCR`. No es un unico modelo, sino un conjunto de tres modelos ONNX que cubren el pipeline completo de lectura de documentos: un modelo de layout (15 clases), un detector de texto de la estirpe PP-OCRv6 y un reconocedor CTC de 206 clases especifico para telugu e ingles. El reconocedor es trabajo original del autor; el layout y el detector se reutilizan sin cambios del proyecto Kannada `anandkaman/arjuna-ocr-kn-en`.

La relevancia del modelo esta en su enfoque de eficiencia: todo el pipeline funciona en CPU, sin GPU y sin modelo de lenguaje auxiliar, con un repositorio de solo 0,2 GB. El reconocedor es un SVTRv2-B (arquitectura de reconocimiento de texto basada en vision transformer) con adaptadores LoRA/ConvLoRA fusionados y una cabeza CTC de 206 clases, entrenado sobre un corpus sintetico de aproximadamente 398 000 lineas con 53 tipografias, mezclado con lineas reales de libros etiquetadas en proporcion 0,85/0,15.

El dato diferencial es la validacion: el autor publica una evaluacion sobre 200 recortes de linea reales procedentes de 12 libros no vistos en entrenamiento, con un CER global de 3,67 y una precision de caracter del 96,33 %. La ficha detalla tambien las debilidades medidas, algo poco habitual en model cards de OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 3 modelos: layout (DocLayout-YOLO), detector de texto (PP-OCRv6) y reconocedor SVTRv2-B con LoRA/ConvLoRA fusionados y cabeza CTC de 206 clases |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por linea, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX, sin variantes cuantizadas publicadas) |
| Idiomas soportados | telugu (te) e ingles (en) |
| Licencia | Apache-2.0 para reconocedor y `predict_te.py`; el modelo de layout es AGPL-3.0 |
| Formato de pesos | ONNX (ejecutado con onnxruntime); incluye `MANIFEST.json` con sha256 de cada fichero |
| Tamano del repositorio | 0,2 GB |
| Entrada | recortes de linea de texto normalizados a 32 px de alto |
| Salida | texto con 206 clases CTC; normalizacion a 150 DPI de referencia |

## Arquitectura y entrenamiento

El reconocedor es un SVTRv2-B (Scene Text Recognition with a Single Visual Model, variante B) con adaptadores LoRA y ConvLoRA fusionados en los pesos base y una cabeza CTC de 206 clases. El pipeline completo encadena un modelo de layout de 15 clases para segmentar la pagina, un detector de texto de la linea PP-OCRv6 para localizar lineas y el reconocedor para transcribirlas. La inferencia es enteramente CPU mediante onnxruntime, sin dependencia de GPU ni de modelo de lenguaje.

El entrenamiento del reconocedor uso un corpus sintetico de telugu e ingles de aproximadamente 398 000 lineas generadas con 53 tipografias, mezclado con lineas reales de libros etiquetadas en una proporcion 0,85/0,15. Las imagenes se renderizan desde un punto de vista de 150 DPI y se normalizan a 32 px de alto. La version v2 corrige dos defectos de etiquetado detectados ampliando los recortes a 5-7x: la omision de la vocal arasunna (ఁ) en el gold y la emision de U+200C (ZWNJ) en decodificacion, que se elimina ahora en `predict_te.py` porque no aparece en ninguna linea real etiquetada.

## Capacidades

- Reconocimiento de texto impreso en telugu e ingles a nivel de linea, con cabeza CTC de 206 clases.
- Analisis de layout de pagina con 15 clases (bloques de texto, tablas, figuras, etc.).
- Deteccion de texto sobre pagina completa mediante el detector PP-OCRv6.
- Generacion de orden de lectura y salida en Markdown, hOCR y ALTO a traves del runtime `arjuna-ocr`.
- Ejecucion en CPU sin GPU y sin modelo de lenguaje, lo que reduce requisitos de despliegue.
- Inferencia por lotes mediante `predict_te.py` con salida JSON (`--json`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de vision puro.
- No soporta audio ni vision general; solo texto impreso en los dos idiomas indicados.

## Casos de uso

- Digitalizacion de libros en telugu: el pipeline completo (`arjuna-ocr`) segmenta paginas escaneadas, detecta lineas y transcribe con un CER medido de 3,83 en telugu, adecuado para corpus de investigacion linguistica y preservacion digital.
- Procesamiento de documentos administrativos bilingues te/en: el reconocedor maneja ambas escrituras en la misma linea, util en formularios y expedientes de la India con campos en ingles y contenido en telugu.
- Extraccion de texto para motores de busqueda internos: la salida hOCR/ALTO permite indexar documentos escaneados manteniendo coordenadas de cada linea.
- Pipelines de archivo sin GPU: al ejecutarse solo en CPU con onnxruntime, se puede desplegar en servidores modestos o en lotes nocturnos sin coste de GPU.
- Preprocesado para modelos de lenguaje: convertir paginas escaneadas a Markdown antes de alimentar un LLM o un sistema RAG, usando el runtime publicado para el orden de lectura.
- Validacion de calidad de escaneos: el detector y el layout permiten comprobar si una pagina esta correctamente digitalizada antes de pasarla al reconocedor.
- Investigacion en OCR de escrituras indias: el codigo de inferencia autocontenido y el manifiesto con sha256 facilitan reproducir la evaluacion publicada.

## Benchmarks y rendimiento

Evaluacion del reconocedor sobre 200 recortes de linea reales de 12 libros no vistos en entrenamiento:

| Particion | Lineas | CER | Precision de caracter | Lineas totalmente correctas |
|---|---|---|---|---|
| Global | 200 | 3,67 | 96,33 % | 46,5 % |
| Telugu | 168 | 3,83 | 96,17 % | 36,9 % |
| Ingles | 9 | 0,48 | 99,52 % | 88,9 % |
| 24-32 px | 81 | 3,04 | 96,96 % | 39,5 % |
| 32-48 px | 83 | 3,87 | 96,13 % | 53,0 % |
| 48+ px | 30 | 6,22 | 93,78 % | 46,7 % |

Comparativa v1 frente a v2 sobre los mismos recortes:

| Particion | v1 | v2 |
|---|---|---|
| Global | 3,93 | 3,67 |
| 48+ px | 6,51 | 6,22 |
| Palabras aisladas (n=39) | 8,91 | 7,89 |
| Lineas de 2-3 palabras (n=34) | 6,39 | 5,61 |
| Lineas de 4+ palabras (n=106) | 3,28 | 3,15 |

El CER en libros vistos en entrenamiento es de 0,30, frente a 3,67 en los 12 libros reservados; la diferencia se atribuye a generalizacion de tipografia. La cifra de ingles se basa en solo 9 lineas y 209 caracteres, por lo que el propio autor advierte que no sostiene una afirmacion de precision en ingles.

## Requisitos de hardware

- Inferencia exclusivamente en CPU mediante onnxruntime; no requiere GPU.
- VRAM: no aplica; memoria RAM estimada no disponible, pero el repositorio completo ocupa 0,2 GB, por lo que el modelo cabe holgadamente en cualquier equipo moderno.
- GPU recomendadas: ninguna necesaria. El pipeline no usa CUDA.
- Cabe en cualquier portatil consumer y en entornos sin acelerador; no se publican cifras de latencia ni throughput.
- Opciones de despliegue: `pip install arjuna-ocr` para el pipeline completo (layout, deteccion y reconocimiento) y `predict_te.py` para reconocimiento de recortes de linea. Dependencias: `onnxruntime` y `opencv-python-headless`.
- El modelo de layout requiere aceptar AGPL-3.0; si no es viable, el reconocedor y el detector funcionan sin el.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Arjuna-OCR [Te&En] (este) | no disponible | te, en | 3 modelos ONNX, CPU | Apache-2.0 (layout AGPL-3.0) | CER 3,67 en 12 libros reservados |
| anandkaman/arjuna-ocr-kn-en | no disponible | kn, en | Mismo pipeline, reconocedor kannada | Apache-2.0 / AGPL-3.0 | Origen del layout y detector reutilizados |
| Tesseract (telugu) | no disponible | multi | OCR clasico LSTM | Apache-2.0 | Sin evaluacion comparativa publicada en esta ficha |
| PaddleOCR | no disponible | multi | Detector + reconocedor | Apache-2.0 | Linaje PP-OCRv6 compartido con el detector |

No se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no se ofrece comparacion numerica.

## Limitaciones y advertencias

- Confusion de consonantes visualmente similares: el 32 % de todos los errores de caracter, con casos como ద/డ (11 errores en ambas direcciones), ట/ఱ (6), స/న (5) y వ/ప (3). Es la clase de error mas frecuente y no mejoro con mas corpus sintetico.
- Palabras aisladas: precision de caracter del 92,1 % frente al 96,9 % en lineas de 4+ palabras; un token aislado no da contexto al lector CTC.
- Tipografias no vistas: el CER pasa de 0,30 en libros vistos a 3,67 en los 12 libros reservados.
- Espaciado: el 15 % de los errores de caracter son solo de espaciado; algunas lineas se leen bien y aun asi puntuan error.
- Numeros telugu: una linea compuesta solo de digitos a veces se emite vacia (3 casos en el conjunto de prueba); los digitos ASCII tienen 98,5 % de precision sin omisiones.
- La cifra de ingles (0,48 de CER) se apoya en 9 lineas y 209 caracteres; no es concluyente.
- El modelo de layout es AGPL-3.0 (linaje DocLayout-YOLO), lo que puede impedir su uso en productos propietarios; el reconocedor y el detector son Apache-2.0 y funcionan sin el layout.
- El reconocedor trabaja sobre recortes de linea, no sobre paginas completas; para paginas hay que usar el runtime `arjuna-ocr`.
- Riesgo de alucinacion: no se documenta, pero al ser un modelo CTC de vision no genera texto libre; el riesgo principal es la sustitucion de caracteres, no la invencion de contenido.
- No se publican sesgos demograficos ni de dominio; la evaluacion se limita a libros impresos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wenvia/Hyderabad_OCR
- Modelo base reutilizado (kannada): https://huggingface.co/anandkaman/arjuna-ocr-kn-en
- Runtime del pipeline completo: `pip install arjuna-ocr`
- Contacto del autor: kamananand98@gmail.com
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
