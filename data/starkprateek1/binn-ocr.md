# starkprateek1/BiNN-OCR

## Resumen

BiNN-OCR es un pipeline de OCR y parsing de documentos desarrollado por starkprateek1 que convierte PDF, escaneos e imagenes de paginas en Markdown, LaTeX o JSON. La propuesta diferencial es su huella: tres redes neuronales con 22,6 millones de pesos en total, el 96 % de ellos de 1 bit, empaquetados en 3,85 MB. El motor esta escrito en C++20 con kernels AVX2 y no requiere ni Python ni GPU, por lo que puede ejecutarse en CPU.

El sistema no es un modelo end-to-end, sino una pipeline compuesta por tres redes: `best.binn` (1,49 MB) para lineas de texto en 13 idiomas con CNN + RetNet y decodificacion CTC; `math_1bit.binn` (2,17 MB) para convertir imagenes de formulas a LaTeX con CNN + Transformer; y `pagenet_multi_1bit.binn` (0,19 MB), una U-Net de layout de pagina con 8 mascaras. Los PDF digitales se leen de su capa de texto, mientras que tablas, graficos y formulas nativos se reconstruyen mediante reglas geometricas.

Su relevancia actual radica en que demuestra que tareas de parsing documental de calidad razonable pueden ejecutarse en hardware muy limitado (CPU, sin dependencias Python) y con una licencia MIT permisiva, ademas de cubrir 13 idiomas con foco en lenguas indicas, donde reporta un 97,5 % de exactitud media de caracteres frente al 93,2 % de Tesseract 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres redes: CNN + RetNet (CTC) para texto, CNN + Transformer para formulas, U-Net para layout |
| Parametros totales | 22,6 millones (96 % de 1 bit) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no autoregresivo de contexto largo) |
| Tipos de cuantizacion | Pesos binarios de 1 bit (96 %); formato propietario `.binn` |
| Idiomas soportados | 13: en, hi, mr, sa, bn, as, gu, pa, or, ta, te, kn, ml |
| Licencia | MIT |
| Formato de pesos | `.binn` (contenedor propietario con checksum, solo legible por el motor C++20) |

Tamanos de los ficheros que componen el pipeline:

| Fichero | Tarea | Tamano |
|---|---|---|
| `best.binn` | Lineas de texto, 13 idiomas (CNN + RetNet, CTC) | 1,49 MB |
| `math_1bit.binn` | Imagen de formula a LaTeX (CNN + Transformer) | 2,17 MB |
| `pagenet_multi_1bit.binn` | Layout de pagina, 8 mascaras (U-Net) | 0,19 MB |
| `en_lexicon.txt` | Lista de palabras en ingles para el decodificador | 0,33 MB |

## Arquitectura y entrenamiento

La arquitectura es una pipeline modular de tres redes independientes en lugar de un modelo unico. La red de texto combina una CNN con un bloque RetNet y usa CTC como objetivo de decodificacion, lo que permite reconocer lineas sin alineacion previa. La red de formulas es una CNN seguida de Transformer que mapea la imagen a tokens LaTeX. La red de layout es una U-Net que segmenta la pagina en 8 mascaras. Los pesos son mayoritariamente binarios (1 bit), lo que reduce el almacenamiento a unos 3,85 MB y permite inferencia en CPU con kernels AVX2.

Los datos de entrenamiento incluyen lineas impresas y escaneadas generadas a partir de fuentes tipograficas, el split `train` de Mozhi (dataset de OCR indico), escritura manuscrita de IAM y Bentham, y los datasets UniMER, LaTeX_OCR, latex-formulas y DocLayNet para formulas y layout. No se detalla el numero total de tokens ni de muestras en la informacion disponible, ni si se empleo RLHF o DPO (no aplicable en un modelo de reconocimiento). Las reglas geometricas de la pipeline se ajustaron sobre la mitad de las paginas de ParseBench-2 y sobre un split de desarrollo de olmOCR-bench.

## Capacidades

- Reconocimiento de lineas de texto impreso y escaneado en 13 idiomas (ingles y 12 lenguas indicas: hindi, marati, sanscrito, bengali, assames, guyarati, punyabi, oriya, tamil, telugu, kannada y malayalam).
- Conversion de imagenes de formulas matematicas a LaTeX.
- Segmentacion de layout de pagina mediante U-Net con 8 mascaras.
- Reconstruccion de tablas y graficos nativos (PDF digital) mediante reglas geometricas.
- Salida en Markdown, LaTeX y JSON.
- Lectura directa de la capa de texto de PDF digitales.
- Ejecucion en CPU sin Python ni GPU mediante servidor local (`binnocr-server`) con interfaz web.
- Soporte parcial de escritura manuscrita (IAM y Bentham en entrenamiento).
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso; no es un LLM generativo.

## Casos de uso

- Digitalizacion masiva de libros en lenguas indicas: la pipeline reconoce texto en 12 escrituras indicas con un 97,5 % de exactitud media de caracteres en palabras de libros indios, lo que la hace adecuada para escanear volumenes historicos sin GPU.
- Pipeline de ingestión documental para RAG en un servidor modesto: la conversion a Markdown y JSON con deteccion de layout permite preparar corpus de PDF para indexacion en un entorno sin NVIDIA, ejecutando el motor C++20 sobre el CPU del propio servidor.
- Extraccion de formulas academico-tecnicas a LaTeX desde escaneos de articulos: la red `math_1bit.binn` convierte recortes de formulas a codigo LaTeX, integrable en flujos de publicacion cientifica (cobertura del 76,7 % en arXiv math de olmOCR-bench).
- Procesado de facturas y formularios: la segmentacion de layout y el campo de forms (74,3 en ParseBench-2) permiten localizar y extraer campos estructurados de documentos administrativos con OCR regulado en CPU.
- Reconstruccion de tablas en informes financieros digitales: en PDF nativos las tablas se reconstruyen por reglas geometricas con salida JSON, aportando una puntuacion de tablas de 75,2 en olmOCR-bench y 60,1 en ParseBench-2.
- Procesado de graficos de barras y lineas en PDF digital: la pipeline mide barras y lineas desde el propio dibujo (52,6 en charts de ParseBench-2 en la evaluacion global reportada), util para extraer series de informes anuales.
- Distribucion en entornos con restricciones: al ocupar 3,85 MB y no necesitar Python ni GPU, puede incrustarse en herramientas de escritorio, contenedores ligeros o dispositivos de borde para OCR documental puntual.

## Benchmarks y rendimiento

| Benchmark | Resultado global |
|---|---|
| ParseBench-2 (v2.19, parse-bench 2.4.0, 4.317 casos) | 67,6 |
| olmOCR-bench (olmocr 0.4.27, 1.403 PDF) | 69,5 (69,5 reevaluado en PDF no usados para ajuste; 71,2 en split de desarrollo) |
| Mozhi (palabras de libros indios, exactitud media de caracteres de seis escrituras) | 97,5 % (Tesseract 5: 93,2 %) |

Desglose en ParseBench-2:

| ParseBench-2 | Text | Formatting | Tables | Charts | Layout | Forms |
|---|---|---|---|---|---|---|
| BiNN-OCR | 62,9 | 83,4 | 60,1 | 52,6 | 72,3 | 74,3 |

Desglose en olmOCR-bench:

| olmOCR-bench | arXiv math | Headers | Tiny text | Multi-column | Old scans | Old scans math | Tables | Baseline |
|---|---|---|---|---|---|---|---|---|
| BiNN-OCR | 76,7 | 91,8 | 79,0 | 71,5 | 22,2 | 40,2 | 75,2 | 99,7 |

## Requisitos de hardware

- VRAM: no aplica; el motor esta disenado para CPU con kernels AVX2. Uso de memoria RAM no especificado en la informacion disponible.
- GPU recomendadas: no disponible; el autor indica que no necesita GPU.
- Compatibilidad con GPU de consumo: no aplica, no requiere GPU.
- Opciones de despliegue: servidor incluido `binnocr-server` (C++20) con interfaz web en `http://127.0.0.1:8080`; build via CMake. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.binn` es propietario.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Naturaleza | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| BiNN-OCR | Pipeline OCR/parsing en CPU (C++20, 1-bit) | 3,85 MB (22,6 M parametros) | no aplica | MIT | 13 idiomas; 67,6 ParseBench-2; 69,5 olmOCR-bench |
| Tesseract 5 | OCR clasico de CPU | no disponible | no aplica | Apache-2.0 | 93,2 % de exactitud en Mozhi frente a 97,5 % de BiNN-OCR |
| olmOCR (mencionado como benchmark) | Modelo de parsing basado en LLM | no disponible | no disponible | no disponible | Solo se dispone de su benchmark como referencia, no de comparativa directa de rendimiento |
| Modelos VLM de documentos de gran tamano | VLM end-to-end | cientos de millones a miles de millones | varias k | no disponible | No se aportan datos comparativos en la informacion disponible |

No se han publicado en la informacion disponible comparativas directas con alternativas de la misma categoria aparte de la referencia a Tesseract 5 en el benchmark Mozhi.

## Limitaciones y advertencias

- La escritura manuscrita es mayoritariamente ilegible en el modelo, y mas de la mitad de las formulas de libros escaneados antiguos contienen algun error (22,2 en old scans y 40,2 en old scans math en olmOCR-bench).
- La red no lee graficos: las barras y lineas se miden del dibujo, pero diagramas de dispersion, tartas y graficos de lineas que son imagenes no se leen.
- Las escrituras fuera de los 13 idiomas indicados no se reconocen desde imagen.
- Es una pipeline, no un modelo end-to-end; los PDF digitales dependen de su capa de texto y las tablas/graficos/formulas nativos de reglas geometricas.
- Las reglas se ajustaron sobre la mitad de ParseBench-2 y un split de desarrollo de olmOCR-bench, lo que supone riesgo de sobreajuste de las heuristica; en PDF no usados para ajuste el resultado cae de 71,2 a 69,5 en su propia reimplementacion del scorer.
- El formato de pesos `.binn` es propietario y solo lo lee este motor, lo que limita su integracion con el ecosistema Python/PyTorch/TensorFlow y con herramientas de despliegue habituales.
- Licencia MIT sobre codigo y pesos, pero varios datasets de entrenamiento (IAM, Bentham, LaTeX_OCR, DocLayNet, entre otros) no declaran licencia en su pagina: revisar sus terminos antes de uso comercial.
- El repositorio de Hugging Face tiene tamano 0,0 GB y 0 descargas, lo que sugiere pocos ficheros o vacio: los pesos reales se indican en el repositorio de GitHub del autor.
- No se documentan sesgos linguisticos, de genero ni culturales especificos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/starkprateek1/BiNN-OCR
- Repositorio GitHub: https://github.com/prateekstark/BiNN-OCR
- Dataset ParseBench-2: https://huggingface.co/datasets/llamaindex/ParseBench-2
- Dataset olmOCR-bench: https://huggingface.co/datasets/allenai/olmOCR-bench
- Dataset Mozhi (Indic-Mozhi-OCR): https://huggingface.co/datasets/darknight054/indic-mozhi-ocr
- Dataset UniMER: https://huggingface.co/datasets/alephpi/UniMER-Train
- Dataset LaTeX_OCR: https://huggingface.co/datasets/linxy/LaTeX_OCR
- Dataset latex-formulas: https://huggingface.co/datasets/OleehyO/latex-formulas
- Dataset DocLayNet v1.2: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
