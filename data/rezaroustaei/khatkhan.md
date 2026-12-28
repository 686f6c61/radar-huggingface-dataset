# RezaRoustaei/khatkhan

## Resumen

Khatkhan (خط‌خوان) es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto persa impreso, desarrollado por RezaRoustaei. Se trata de un fine-tuning del modelo de reconocimiento móvil PP-OCRv5 de PaddleOCR para escritura árabe, empaquetado en formato ONNX para ejecutarse en CPU sin conexión de red, tanto en local mediante ONNX Runtime como en navegador mediante onnxruntime-web. El repositorio incluye además un detector de líneas de texto (PP-OCRv6 small, sin reentrenar), un lector secundario de números, un lector específico para tipografía Nastaliq y ficheros léxicos derivados de Wikipedia en persa.

El modelo está pensado para digitalizar libros, cartas, formularios, tablas y periódicos en persa a partir de escaneos o fotografías de móvil, con marcas explícitas en la salida para señalar líneas o números dudosos que requieran revisión humana. La versión principal (`rec.onnx`, denominada khatkhan-k8) ocupa unos 8 MB, lo que permite despliegue en dispositivos modestos. La licencia es Apache-2.0 para los pesos y el código, con excepción de los ficheros léxicos (CC BY-SA 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto (fine-tuning de PaddleOCR PP-OCRv5 mobile rec para escritura árabe); exportada a ONNX |
| Parametros totales | No disponible (el fichero `rec.onnx` pesa 7.999.915 bytes; el detector `det/inference.onnx` pesa 9.880.512 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada por línea de texto) |
| Tipos de cuantizacion | No disponible (distribución en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Persa (fa); Dari y árabe mencionados en el entrenamiento pero sin conjunto de evaluación propio para Dari; árabe, urdu, pastún y kurdo no probados |
| Licencia | Apache-2.0 (pesos y código); ficheros léxicos `words.tsv.gz` y `lexicon.txt.gz` bajo CC BY-SA 4.0; fuentes en `fonts/` bajo OFL 1.1 |
| Formato de pesos | ONNX (`rec.onnx`, `numbers.onnx`, `det/inference.onnx`, `nastaliq/rec.onnx`, `nastaliq.onnx`) |

## Arquitectura y entrenamiento

El lector principal (`rec.onnx`, khatkhan-k8) deriva del modelo de reconocimiento móvil PP-OCRv5 de PaddleOCR para escritura árabe y se ha afinado en etapas sucesivas: primero un modelo previo del autor (j4) entrenado con líneas generadas en persa, dari y árabe; después las ejecuciones k1 a k5b sobre persa y dari únicamente; y finalmente k5c, k6, k7 (20.000 pasos) y k8 (16.000 pasos de 128 líneas cada uno). El conjunto de entrenamiento de k8 se compone en un 46 % de líneas generadas sintéticamente a partir de 60.000 frases de Wikipedia en persa (dump del 2023-11-01, CC BY-SA 4.0), nombres inventados, números, fechas, códigos y líneas de formulario, algunas con números de nota al pie elevados y otras en composición estrecha, dibujadas con 169 ficheros de fuentes y con daños simulados de impresión y de cámara de móvil. De esos 169 ficheros, 74 tienen licencias abiertas (OFL y similares) y 95 no las tienen o no está claro.

El pipeline completo combina varios componentes: el detector de líneas `det/inference.onnx` (PP-OCRv6 small, sin reentrenar), el lector principal `rec.onnx`, un lector secundario de números `numbers.onnx` que relee únicamente los números de la línea y distingue números de nota al pie elevados, un clasificador `nastaliq.onnx` (12.000 pesos) que identifica líneas en tipografía Nastaliq, y un lector específico `nastaliq/rec.onnx` (khatkhan-nastaliq-f) que solo se activa bajo petición (`--nastaliq`). Además, el código del proyecto aplica correcciones y marcas sobre la salida del lector: signos sin tinta debajo, números de forma imposible, discrepancias entre los dos lectores y posición de los números de nota al pie. El modelo también emplea ficheros léxicos (`words.tsv.gz`, `lexicon.txt.gz`) derivados de Wikipedia en persa para el modelo de palabras y las marcas de palabras dudosas.

## Capacidades

- Reconocimiento de texto persa impreso a partir de escaneos o fotografías de móvil, procesando una línea de texto por inferencia.
- Detección automática de líneas de texto en la página mediante el detector PP-OCRv6 small incluido.
- Reconocimiento de dígitos persas y arábigo-índicos, semiespacio (نیم‌فاصله) y las variantes persas de ک y ی.
- Lectura secundaria de números con distinción de números de nota al pie elevados.
- Marcado de líneas o números dudosos en la propia salida, pensado para revisión humana.
- Clasificación y lectura opcional de líneas en tipografía Nastaliq (solo con `--nastaliq`).
- Ejecución en CPU sin red mediante ONNX Runtime, y en navegador mediante onnxruntime-web.
- Conversión de PDF escaneado y DOCX mecanografiado a texto mediante la orden `khatkhan convert`.

## Casos de uso

- Digitalización de libros impresos en persa: el pipeline detecta líneas y las lee con `rec.onnx` sobre CPU, marcando las dudosas para revisión; adecuado por el tamaño reducido (8 MB) y la ejecución local sin red.
- Procesamiento de formularios y tablas: el lector de números `numbers.onnx` relee los campos numéricos y marca discrepancias entre los dos lectores, útil para extraer importes, fechas o códigos con control de calidad.
- Digitalización de prensa histórica: el modelo está entrenado con daños de impresión simulados y fuentes de época, aunque con la advertencia de que la tipografía de plomo anterior a 1930 se lee bastante peor.
- Conversión de PDF escaneado a texto editable: la orden `khatkhan convert scan.pdf` integra detección, reconocimiento, corrección y marcado en un solo paso.
- OCR en navegador para privacidad: mediante onnxruntime-web el texto se procesa en el propio navegador del usuario, sin enviar la imagen a ningún servidor, como en el sitio khatkhan.app.
- Revisión asistida de documentos legales o administrativos: las marcas de salida señalan líneas y números dudosos, de modo que un operador humano revisa solo lo marcado en lugar de todo el documento.
- Extracción de números de nota al pie en ediciones académicas: el pipeline distingue números elevados de números normales y los coloca tras su palabra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones realizadas por el autor (líneas reales de prueba, tasas de error en números y comparación entre líneas ordenadas y perdidas), pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime. El fichero principal pesa unos 8 MB y el detector unos 9,9 MB, por lo que la huella en memoria es mínima.
- GPU recomendadas: no se documentan requisitos de GPU; el diseño apunta a ejecución en CPU y en navegador (onnxruntime-web).
- Cabe en cualquier equipo: el autor indica que se ejecuta en un procesador ordinario, aunque la velocidad solo se midió en una máquina de escritorio compartida; no se midieron móviles ni portátiles antiguos.
- Opciones de despliegue: ONNX Runtime en local (CPU), onnxruntime-web en navegador, y el paquete `khatkhan` instalable con `pip install "khatkhan[convert]"`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo OCR de este tipo).
- Latencia y throughput estimados: no disponibles; el autor solo indica que la velocidad se midió en una única máquina de escritorio compartida.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Khatkhan (khatkhan-k8) | OCR de línea persa (ONNX) | ~8 MB (`rec.onnx`) + ~9,9 MB detector | Persa (Dari sin evaluar) | Apache-2.0 (léxicos CC BY-SA 4.0) | Hugging Face y GitHub |
| PaddleOCR PP-OCRv5 mobile rec (árabe) | OCR de línea, modelo base | No disponible en la información | Escritura árabe en general | Apache-2.0 | PaddlePaddle |
| PaddleOCR PP-OCRv6 small det | Detector de líneas | ~9,9 MB | Independiente del idioma | Apache-2.0 | Incluido en Khatkhan sin reentrenar |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La escritura manuscrita, la caligrafía y las litografías quedan fuera del alcance del modelo.
- Árabe, urdu, pastún y kurdo no están probados; el dari se escribe con las mismas letras pero no hay conjunto de prueba, por lo que no se reclama nada para él.
- Nastaliq: el lector ordinario no puede leerlo; el lector específico es una primera versión medida mayoritariamente en líneas generadas de una sola familia de fuentes y solo en 49 líneas reales, y está desactivado salvo petición explícita.
- El texto en otras escrituras está pensado para salir marcado, no leído.
- El orden de lectura en páginas a varias columnas, formularios, tablas y fotografías pierde más por orden de líneas y líneas perdidas que por letras erróneas; las dobles páginas y las páginas de periódico son aún más difíciles.
- La tipografía de plomo anterior a 1930 se lee varias veces peor que la impresión moderna.
- Números: algunos se leen mal sin marca, y ۴ y ۷ en sus formas urdu se malinterpretan; no debe usarse la salida para números importantes sin revisión humana.
- La salida de `rec.onnx` por sí sola no es la que se mide: el código de Khatkhan corrige o marca signos sin tinta, números de forma imposible, discrepancias entre lectores y posición de notas al pie; usar el fichero sin ese código produce más errores y menos marcas.
- La velocidad solo se midió en una máquina de escritorio compartida; no hay mediciones en móviles ni portátiles antiguos.
- Licencia: Apache-2.0 para pesos y código, pero los ficheros léxicos son CC BY-SA 4.0 (Wikipedia) y las fuentes de `fonts/` son OFL 1.1; hay que respetar esas condiciones en redistribución.
- El entrenamiento usó 95 ficheros de fuentes sin licencia abierta o con licencia poco clara (fuentes IR estándar iraníes, B antiguas, FarsiWeb, IranNastaliq 2.001 y fuentes de escritura árabe), lo que puede afectar a la redistribución de datos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/RezaRoustaei/khatkhan
- Repositorio GitHub: https://github.com/RezaRoustaei/khatkhan
- Documentación de entrenamiento: https://github.com/RezaRoustaei/khatkhan/blob/main/docs/training.md
- Sitio de demostración en navegador: https://khatkhan.app/
- Modelo base: https://huggingface.co/PaddlePaddle/arabic_PP-OCRv5_mobile_rec
