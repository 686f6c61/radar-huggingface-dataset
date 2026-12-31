# RezaRoustaei/khatkhan

## Resumen

Khatkhan (خط‌خوان, "lector de líneas" en persa) es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto persa impreso, desarrollado por RezaRoustaei. Se distribuye como un conjunto de ficheros ONNX que ejecutan la inferencia en CPU, sin necesidad de red ni de GPU, y que también funcionan en el navegador mediante onnxruntime-web. No es un modelo de lenguaje: es un sistema de image-to-text compuesto por un detector de líneas de texto, un reconocedor de líneas y un pequeño clasificador de tipografía Nastaliq.

Técnicamente, el reconocedor principal (`rec.onnx`, alias khatkhan-k8, 7.999.915 bytes) es un ajuste fino en varias etapas del modelo `PaddlePaddle/arabic_PP-OCRv5_mobile_rec` de PaddleOCR, mientras que el detector (`det/inference.onnx`, 9.880.512 bytes) es el PP-OCRv6 small de PaddleOCR sin reentrenar. El reconocedor de Nastaliq (`nastaliq/rec.onnx`, khatkhan-nastaliq-f) comparte tamaño con el principal y va acompañado de un clasificador de 49.617 bytes que distingue Nastaliq del resto de impresos.

Su relevancia reside en el enfoque de despliegue: OCR de persa impreso (libros, formularios, tablas, periódicos) en máquinas de usuario con CPU convencional, con marcado explícito de líneas y números dudosos para revisión humana, y con número de nota al pie elevado preservado. El proyecto incluye código de conversión a PDF/DOCX, un generador de líneas sintéticas y un evaluador, todo bajo Apache-2.0. El modelo tiene 15 likes y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR de líneas derivado de PaddleOCR PP-OCRv5 mobile (rec) + detector PP-OCRv6 small (det) + clasificador binario de tipografía Nastaliq; todo exportado a ONNX |
| Parametros totales | No disponible en número de parámetros; tamaños de fichero: rec.onnx 7.999.915 bytes, numbers.onnx 1.587.413 bytes, det 9.880.512 bytes, clasificador Nastaliq 49.617 bytes (~12.000 pesos), rec Nastaliq 7.999.915 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (reconoce una línea de texto por llamada; el término "contexto" no es aplicable a un OCR) |
| Tipos de cuantizacion | No disponible; los ficheros se distribuyen en ONNX (precisión no especificada en la model card) |
| Idiomas soportados | Persa (fa), con dígitos persa y arábigo-índicos, medio espacio y formas persas de ک y ی; Dari comparte alfabeto pero no hay conjunto de prueba; árabe, urdu, pastún y kurdo no están probados |
| Licencia | Apache-2.0 para modelo y código; `words.tsv.gz` y `lexicon.txt.gz` bajo CC BY-SA 4.0 (Wikipedia persa); fuentes en `fonts/` bajo OFL 1.1 |
| Formato de pesos | ONNX (ONNX Runtime); incluye `rec.dict.txt` como alfabeto y ficheros auxiliares `words.tsv.gz` y `lexicon.txt.gz` |

## Arquitectura y entrenamiento

El sistema combina un detector de líneas (PP-OCRv6 small de PaddleOCR, publicado tal cual, sin reentrenamiento) con reconocedores de línea. El reconocedor principal `rec.onnx` (khatkhan-k8) se ha ajustado en cadena de forma incremental: parte de `PaddlePaddle/arabic_PP-OCRv5_mobile_rec`, pasa por un modelo previo del autor (j4) entrenado con líneas generadas de persa, dari y árabe, luego por las ejecuciones k1 a k5b (solo persa y dari) y finalmente por k5c, k6, k7 (20.000 pasos) y k8 (16.000 pasos de 128 líneas cada uno).

Datos de entrenamiento de k8: el 46 % son líneas generadas sintéticamente a partir de 60.000 frases de Wikipedia persa (volcado del 2023-11-01, CC BY-SA 4.0) más nombres inventados, números, fechas, códigos y líneas de formularios, dibujadas con 169 ficheros de fuentes y con daños simulados de impresión y fotografía de móvil (74 fuentes con licencia abierta, 95 sin licencia clara o no abierta, como las fuentes estándar IR iraníes). No se indica en la información disponible el número total de tokens ni si hubo RLHF o DPO (no aplica en un OCR).

Hay también un segundo reconocedor, `numbers.onnx`, que relee únicamente los números de una línea para distinguir números de notas al pie elevados de otros números, y un clasificador de 12.000 pesos que determina si una línea es Nastaliq y activa el reconocedor específico `nastaliq/rec.onnx`. El código propio del proyecto aplica además reglas de corrección: signos sin tinta debajo, números de forma imposible, discrepancias entre los dos lectores y posición de los números de nota al pie.

## Capacidades

- Reconocimiento de texto impreso persa moderno en líneas individuales: libros, cartas, formularios, tablas y periódicos, a partir de escaneos planos o fotos de móvil.
- Manejo de dígitos persa y arábigo-índicos, medio espacio (ZWNJ) y variantes persas de ک y ی.
- Detección automática de líneas de texto en la página mediante el detector PP-OCRv6 small.
- Segundo pase sobre números (`numbers.onnx`) para detectar números de nota al pie elevados y marcar inconsistencias entre lectores.
- Marcado de líneas y números dudosos en la salida, pensado para revisión humana; el marcado forma parte de la salida.
- Reconocimiento opcional de línea en tipografía Nastaliq impresa mediante el flag `--nastaliq` (modelo khatkhan-nastaliq-f).
- Clasificación automática de líneas Nastaliq frente a otro tipo de impresión.
- Conversión de escaneos a PDF con texto seleccionable y a DOCX (`khatkhan convert scan.pdf typed.docx`).
- Ejecución sin red en CPU (ONNX Runtime) y en navegador (onnxruntime-web).
- Integración mediante CLI (`khatkhan read page.jpg`) o carpeta de modelo local (`--model FOLDER`).

## Casos de uso

- Digitalización de libros impresos persas: el detector de líneas PP-OCRv6 y el reconocedor k8 procesan páginas escaneadas en CPU sin conexión; la salida convertida a PDF con texto permite búsqueda y copia, y los marcados de duda señalan qué páginas requieren revisión humana.
- Extracción de datos de formularios y tablas administrativas: las líneas de formulario generadas sintéticamente durante el entrenamiento cubren campos de nombres, fechas, códigos y números; las columnas y tablas se detectan por líneas, aunque la model card advierte de pérdidas por orden de lectura en páginas multiccolumna.
- Procesamiento de correspondencia y documentos de oficina: cartas y documentos mecanografiados se reconocen con la CLI y se convierten a DOCX; útil para archivos personales o institucionales que no deben salir de la máquina del usuario.
- Edición de periódicos y publicaciones con notas al pie: el segundo lector de números distingue números de nota al pie elevados, de modo que se preserva su posición tras la palabra correspondiente al reconstruir el texto.
- Reconocimiento Nastaliq para publicaciones en esa tipografía: activando `--nastaliq`, el clasificador delega en el reconocedor especializado; la model card indica que es una primera versión medida sobre todo con líneas generadas y solo 49 líneas reales, por lo que es adecuado para pre-extracción con revisión posterior.
- Integración en herramientas de accesibilidad o de búsqueda local para usuarios persa-hablantes: al ejecutarse en navegador con onnxruntime-web y sin enviar la página al servidor, permite ofrecer lectura de texto en imágenes dentro de una aplicación web sin coste de inferencia en la nube.
- Control de calidad de OCR en pipelines editoriales: el código de puntuación y el marcado de números imposibles o discrepancias entre los dos lectores sirven para decidir qué líneas enrutar a revisión humana en lugar de enviar todo el documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, etc., que además no aplican a un OCR) en la información disponible. La model card menciona mediciones propias por fichero (tasa de error de caracteres y de líneas perdidas, y tasa de números mal leídos sin marcar), pero no incluye las cifras concretas en la información proporcionada. También indica que la velocidad se midió en una única máquina de escritorio compartida y que no se evaluaron móviles ni portátiles antiguos. No se inventan números.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el proyecto está diseñado para CPU mediante ONNX Runtime, sin GPU. La memoria RAM necesaria no se cuantifica en la model card.
- GPU recomendadas: no se especifican; el diseño es de CPU (incluido navegador con onnxruntime-web).
- Cabe en GPU de consumidor: no es el objetivo; el modelo es lo bastante pequeño (suma de ficheros ONNX inferior a 28 MB) para ejecutarse en CPU, por lo que también cabría en cualquier GPU convencional, aunque no se documentan estas pruebas.
- Opciones de despliegue: ONNX Runtime en CPU, onnxruntime-web en navegador, CLI `khatkhan` (pip install "khatkhan[convert]"), carpeta de modelo local con `--model`, y demo web en khatkhan.app. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un OCR ONNX.
- Latencia y throughput: no disponibles; la model card solo indica que la velocidad se midió en un sobremesa compartido, sin publicar cifras en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible métricas propias de Khatkhan frente a alternativas, y la única comparación explícita de la model card es frente a sus propias versiones anteriores (k1 a k7) y frente al modelo base `PaddlePaddle/arabic_PP-OCRv5_mobile_rec`, del que desciende. Se ofrece una comparativa estructural con los modelos de la familia PaddleOCR mencionados:

| Modelo | Tipo | Tamano del fichero | Contexto / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Khatkhan k8 (`rec.onnx`) | OCR de líneas persa, ajuste fino sobre PP-OCRv5 mobile | 7.999.915 bytes | ONNX, CPU, browser | Apache-2.0 | Hugging Face (RezaRoustaei/khatkhan) y demo khatkhan.app |
| `PaddlePaddle/arabic_PP-OCRv5_mobile_rec` | OCR de líneas para escritura árabe (modelo base) | No disponible en la información | PaddlePaddle / ONNX | Apache-2.0 | Hugging Face |
| PaddleOCR PP-OCRv6 small detector | Detección de líneas de texto | 9.880.512 bytes | ONNX/PaddlePaddle | Apache-2.0 | Incluido tal cual en este repo |
| Khatkhan nastaliq-f (`nastaliq/rec.onnx`) | OCR de líneas en tipografía Nastaliq impresa | 7.999.915 bytes | ONNX | Apache-2.0 | Incluido en este repo (opcional) |

No se dispone de datos de rendimiento comparativo con otros OCR persas (Tesseract, EasyOCR, Surya) en la información proporcionada.

## Limitaciones y advertencias

- La escritura manual, la caligrafía y las litografías están fuera del alcance del modelo.
- El árabe, el urdu, el pastún y el kurdo no se han probado; el dari comparte alfabeto pero no hay conjunto de prueba, por lo que no se reclama rendimiento para él.
- Nastaliq: el lector ordinario no puede leer esta tipografía; el lector específico es una primera versión, medida sobre todo con líneas generadas en una única familia de fuentes y solo 49 líneas reales, y desactivado salvo que se pida explícitamente.
- El texto en otros alfabetos está pensado para salir marcado, no leído.
- Orden de lectura: las páginas a varias columnas, los formularios, las tablas y las fotos pierden más por orden de líneas y líneas perdidas que por letras erróneas; las dobles páginas y los periódicos son más difíciles todavía.
- La tipografía con plomo antigua (anterior a 1930 aproximadamente) se lee varias veces peor que la impresión moderna.
- Números: algunos se leen mal sin marca (la model card remite a sus conteos, no incluidos en la información disponible), y ۴ y ۷ en sus formas urdu se leen erróneamente. No usar la salida para números críticos sin verificación humana.
- `rec.onnx` por sí solo no es lo que se mide: el código de Khatkhan corrige o marca errores del fichero; quien use solo el ONNX obtendrá más errores y menos marcas.
- La velocidad solo se midió en un sobremesa compartido; no hay datos de móviles ni de portátiles antiguos.
- Licencias: modelo y código Apache-2.0, pero `words.tsv.gz` y `lexicon.txt.gz` son CC BY-SA 4.0 (derivados de Wikipedia persa) y las fuentes en `fonts/` son OFL 1.1; cualquier redistribución debe respetar esas condiciones y el fichero NOTICE.
- El modelo se publicó el 2026-12-28 con 0 descargas en el repositorio de Hugging Face, por lo que la validación por terceros es aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RezaRoustaei/khatkhan
- Demo web: https://khatkhan.app
- Repositorio de código (Apache-2.0): https://github.com/RezaRoustaei/khatkhan
- Documentación de entrenamiento: https://github.com/RezaRoustaei/khatkhan/blob/main/docs/training.md
- Modelo base: https://huggingface.co/PaddlePaddle/arabic_PP-OCRv5_mobile_rec
- PaddleOCR (proyecto de origen): https://github.com/PaddlePaddle/PaddleOCR
