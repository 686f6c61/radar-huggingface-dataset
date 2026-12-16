# Singlate/Singlate-OCR-KoEnJa-ScanDocument

## Resumen

Singlate-OCR-KoEnJa-ScanDocument es un modelo de reconocimiento de texto (OCR) de líneas especializado en documentos escaneados, documentos digitales y fotografías en coreano, inglés y japonés. Lo desarrolla Singlate como un ajuste fino del checkpoint oficial PP-OCRv6 Small Recognition de PaddlePaddle, del que hereda la arquitectura completa. El modelo resuelve un problema concreto: la lectura de recortes de línea de texto en entornos documentales multilingües donde los reconocedores genéricos de PaddleOCR tienen un rendimiento muy bajo en japonés y en coreano escaneado.

El modelo cuenta con 5.728.861 parámetros antes de la fusión de inferencia, una altura de entrada de 48 píxeles y un vocabulario CTC de 22.163 clases (incluida la clase blank). Se distribuye en formato de grafo estático de PaddlePaddle junto con el checkpoint de ajuste fino y el vocabulario ordenado. Es relevante porque demuestra que un ajuste fino ligero sobre un reconocedor pequeño de PaddleOCR puede multiplicar por más de 4 la precisión en japonés y mejorar de forma sustancial el coreano escaneado, manteniendo un coste computacional reducido apto para CPU y GPU de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LCNetV4 (backbone) + LightSVTR (encoder) + cabeza CTC |
| Parametros totales | 5.728.861 (antes de la fusion de inferencia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de linea, no generativo) |
| Tipos de cuantizacion | FP16 (PaddleX), FP32 (PaddleX oneDNN); no se documentan otras |
| Idiomas soportados | coreano (ko), ingles (en), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | Paddle static graph (`inference.json`, `inference.pdiparams`, `inference.yml`), checkpoint `model.pdparams`, vocabulario `characters.txt` |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de línea basado en la arquitectura de PP-OCRv6 Small Recognition: backbone LCNetV4, encoder LightSVTR y cabeza de decodificación CTC con 22.163 clases, incluida la clase blank. La altura de entrada es de 48 píxeles y el benchmark de calidad aplica un límite de anchura de 1.280 píxeles. No es un modelo generativo ni un transformer de lenguaje: procesa recortes de línea ya detectados y devuelve la transcripción. Para OCR de página completa se requiere un detector de texto y un módulo de orden de lectura externos.

El ajuste fino parte del checkpoint oficial upstream y se entrenó con un split de 167.638 líneas, de las cuales 66.000 son sintéticas generadas a partir de texto propio del proyecto con fuentes OFL. El muestreador equilibra la exposición entre coreano, inglés y japonés. Las clases CTC compartidas se inicializaron por coincidencia de caracteres contra el diccionario oficial de Paddle, y el checkpoint se seleccionó en el paso 24.000 usando fuentes de validación separadas. Los datos de entrenamiento incluyen AI Hub 공공행정문서 OCR (dataset 88) para coreano, DocLayNet (CDLA-Permissive-1.0) para inglés y líneas impresas verticales y horizontales del dataset PD OCR part 2 de la National Diet Library para japonés, además de transcripciones humanas, celdas de texto de PDF y etiquetas renderizadas.

## Capacidades

- Reconocimiento de texto de línea en coreano, inglés y japonés sobre recortes de imagen.
- Procesamiento de documentos escaneados, documentos digitales (PDF con capa de texto renderizada) y fotografías de texto.
- Manejo de líneas verticales y horizontales en japonés (según los datos de entrenamiento de la NDL).
- Salida mediante decodificación CTC con vocabulario multilingüe unificado de 22.163 clases.
- Inferencia en CPU (PaddleX oneDNN FP32) y GPU (PaddleX FP16).
- No dispone de tool calling, function calling, modo de razonamiento, visión general ni capacidades de agente: es exclusivamente un reconocedor de texto.
- No realiza detección de texto ni orden de lectura; debe combinarse con un pipeline de detección para páginas completas.

## Casos de uso

- Digitalización de archivos administrativos coreanos: el modelo alcanza un 79,85 % de precisión exacta de línea y un CER del 3,26 % en el conjunto de escaneos coreanos, frente al 62,15 % / 8,27 % de PP-OCRv5 Mobile Korean, lo que lo hace adecuado para pipelines de digitalización de documentos públicos.
- Extracción de texto de documentos digitales en inglés: con un 89,69 % de precisión exacta y un CER del 0,50 % en el conjunto Document, es apto para indexación de PDF y búsqueda full-text en repositorios documentales.
- Procesamiento de documentos japoneses: el salto frente a PP-OCRv5 Mobile Korean es de 7,08 % a 65,08 % de precisión en escaneos y de 14,31 % a 55,38 % en documentos, lo que lo convierte en una opción viable para OCR japonés con un modelo pequeño.
- Digitalización de publicaciones periódicas japonesas: el entrenamiento incluye líneas verticales de la National Diet Library, por lo que puede aplicarse a recortes de columnas verticales de periódicos y revistas históricas.
- Procesamiento por lotes en CPU para entornos sin GPU: con PaddleX oneDNN FP32 y cuatro núcleos físicos, la latencia mediana por lote 1 es de 20,6 ms y el rendimiento por lote 16 es de 43,3 líneas/s, suficiente para digitalización de volumen medio en servidores sin acelerador.
- Servicio de OCR en producción con GPU de gama media: en una RTX A6000 con FP16 alcanza 227,7 líneas/s con lote 16 y un pico de VRAM de 2.032 MiB, lo que permite desplegar el reconocedor junto al detector en una sola GPU.
- Pipeline de lectura de formularios y recibos multilingües: al combinar el reconocedor con un detector de texto, puede extraer campos de documentos que mezclan coreano, inglés y japonés en una misma página.

## Benchmarks y rendimiento

Precisión exacta de línea y CER tras normalización NFC y de espacios en blanco. La media ponderada igualada de los seis grupos de escaneo y documento es de 69,22 % de precisión y 4,80 % de CER.

| Idioma | Conjunto | Lineas | PP-OCRv5 Mobile Korean (precision / CER) | Singlate (precision / CER) |
|---|---|---:|---:|---:|
| Coreano | Scan | 650 | 62,15 % / 8,27 % | 79,85 % / 3,26 % |
| Coreano | Document | 1.927 | 67,93 % / 5,13 % | 64,24 % / 5,62 % |
| Coreano | Photo | 200 | 83,50 % / 8,01 % | 54,00 % / 20,23 % |
| Ingles | Scan | 650 | 60,31 % / 4,95 % | 61,08 % / 5,35 % |
| Ingles | Document | 1.300 | 86,38 % / 0,74 % | 89,69 % / 0,50 % |
| Ingles | Photo | 200 | 46,50 % / 29,06 % | 56,50 % / 22,97 % |
| Japones | Scan | 650 | 7,08 % / 83,12 % | 65,08 % / 6,79 % |
| Japones | Document | 650 | 14,31 % / 83,19 % | 55,38 % / 7,29 % |
| Japones | Photo | 850 | 0,00 % / 87,70 % | 29,53 % / 23,91 % |

Benchmark de inferencia interno sobre 288 recortes coreanos decodificados (fotos, escaneos y documentos electrónicos), con PaddleX FP16, límite de anchura de 1.280 px y una RTX A6000:

| Lote | VRAM pico v5 | VRAM pico Singlate | Lineas/s v5 | Lineas/s Singlate |
|---:|---:|---:|---:|---:|
| 1 | 404 MiB | 470 MiB | 143,4 | 114,6 |
| 16 | 1.276 MiB | 2.032 MiB | 312,3 | 227,7 |

En CPU Intel Xeon Silver 4310 a 2,10 GHz con cuatro núcleos físicos fijados, PaddleX oneDNN FP32 y el mismo límite de anchura, la latencia mediana por lote 1 fue de 20,6 ms para Singlate frente a 16,8 ms para v5, y el rendimiento por lote 16 fue de 43,3 líneas/s frente a 49,4 líneas/s.

## Requisitos de hardware

- VRAM estimada: 470 MiB de pico con lote 1 y 2.032 MiB con lote 16 en FP16, incluyendo memoria del runtime y del asignador medidas con `nvidia-smi`.
- GPU recomendadas: RTX A6000 (benchmark oficial); por el reducido consumo de VRAM, cualquier GPU consumer con 4 GB o más es suficiente para el reconocedor en solitario.
- Cabe en GPU consumer: sí, con amplio margen; el pico de 2.032 MiB con lote 16 deja espacio para el detector de texto en tarjetas de 8 GB.
- Despliegue: PaddlePaddle y PaddleX (`create_model("PP-OCRv6_small_rec", model_dir=...)`), con soporte de dispositivo CPU y GPU. No se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,6 ms medianos por línea en CPU (lote 1) y 43,3 líneas/s (lote 16); 114,6 líneas/s en GPU (lote 1) y 227,7 líneas/s (lote 16).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Precisión media (6 grupos) | Licencia | Formato |
|---|---|---|---|---|---|
| Singlate-OCR-KoEnJa-ScanDocument | 5.728.861 | ko, en, ja | 69,22 % / 4,80 % CER | Apache-2.0 | Paddle static graph |
| PP-OCRv5 Mobile Korean | no disponible | coreano (control) | no disponible (por grupo en la tabla) | no disponible | PaddleX |
| PP-OCRv6 Small Recognition (base) | no disponible | no disponible | no disponible | no disponible | Paddle static graph |

La comparativa directa disponible en la información es frente a PP-OCRv5 Mobile Korean, usado como control oficial: Singlate mejora el coreano escaneado (+17,70 puntos de precisión), el inglés documental (+3,31 puntos) y el japonés de forma drástica (+58,00 puntos en escaneos, +41,07 en documentos), pero empeora en coreano fotográfico (-29,50 puntos) y en coreano documental (-3,69 puntos). No se han publicado datos comparativos frente a PP-OCRv6 Small Recognition sin ajustar ni frente a otros reconocedores de la misma categoría.

## Limitaciones y advertencias

- El modelo solo reconoce líneas ya recortadas; no detecta texto ni calcula orden de lectura. Un pipeline de página completa necesita un detector externo.
- Rendimiento desigual por dominio: en coreano fotográfico cae al 54,00 % de precisión con un CER del 20,23 %, muy por debajo del control PP-OCRv5 Mobile Korean (83,50 % / 8,01 %). No es recomendable para fotos de texto coreano.
- En coreano documental también es ligeramente inferior al control (64,24 % frente a 67,93 %).
- El japonés fotográfico sigue siendo débil (29,53 % de precisión, CER del 23,91 %), aunque muy superior al control (0,00 % / 87,70 %).
- El benchmark de calidad aplica un límite de anchura de 1.280 píxeles; líneas más anchas pueden degradar la precisión.
- El throughput es entre un 20 % y un 27 % inferior al de PP-OCRv5 Mobile Korean según el benchmark interno, con mayor consumo de VRAM en lote 16 (2.032 MiB frente a 1.276 MiB).
- La licencia Apache-2.0 cubre los archivos del modelo y el vocabulario, pero los términos de los datasets de origen (AI Hub, DocLayNet, NDL) aplican a los materiales fuente y pueden imponer restricciones adicionales en usos derivados.
- Riesgo de alucinación de caracteres en CTC: en líneas con ruido, baja resolución o mezcla de alfabetos pueden aparecer sustituciones, especialmente en japonés y coreano fotográfico.
- No se documentan sesgos específicos ni evaluación fuera de los conjuntos internos del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Singlate/Singlate-OCR-KoEnJa-ScanDocument
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- Dataset AI Hub 공공행정문서 OCR (dataset 88): https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=88
- Política de reutilización de resultados de AI Hub: https://aihub.or.kr/aihubnews/faq/list.do
- DocLayNet: https://github.com/DS4SD/DocLayNet
- NDL PD OCR dataset part 2: https://github.com/ndl-lab/pdmocrdataset-part2
