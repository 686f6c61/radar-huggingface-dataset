# PaddlePaddle/UVDoc_grid_v1

## Resumen

UVDoc Grid v1 es un modelo de correccion geometrica de imagenes de documentos desarrollado por PaddlePaddle dentro del ecosistema PaddleOCR. Su funcion no es la de un modelo de lenguaje, sino la de un modulo de preprocesado de vision por computador que endereza paginas con inclinacion, curvatura o distorsion de perspectiva antes de pasar la imagen a un motor de OCR o de analisis de estructura documental. La salida es una imagen corregida que conserva las dimensiones originales de la entrada.

La version Grid v1 reutiliza exactamente los mismos pesos entrenados que el modelo UVDoc original, pero cambia la interfaz de inferencia: en lugar de devolver la imagen corregida completa, devuelve una rejilla de correccion de tamano fijo calculada a partir de una entrada de tamano fijo. PaddleX aplica despues esa rejilla sobre la imagen original por franjas, lo que reduce el pico de memoria en paginas de gran resolucion. El modelo reporta un CER de 0,179 en el benchmark DocUNet.

Es relevante porque el enderezado de documentos es un cuello de botella habitual en pipelines de digitalizacion masiva: fotos de libros, actas, formularios o recibos capturados con movil llegan deformados y degradan la precision del OCR posterior. UVDoc se integra como sub-pipeline opcional en PP-StructureV3 y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de vision para estimacion de rejilla de correccion (doc_img_unwarping); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (etiquetas de la model card; el modelo opera sobre imagenes, no sobre texto) |
| Licencia | apache-2.0 |
| Formato de pesos | pesos de PaddlePaddle; el autor publica un archivo `UVDoc_grid_v1_infer.tar` (0.1 GB de repo) |

## Arquitectura y entrenamiento

UVDoc es un modulo de `doc_img_unwarping` orientado a corregir inclinacion, curvatura de pagina y distorsion de perspectiva en imagenes de documentos. La model card no detalla la arquitectura interna de la red (tipo de backbone, capas, funcion de perdida) ni el volumen o composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de refinamiento posteriores. Lo unico que se documenta es el resultado de evaluacion: CER de 0,179 en DocUNet para el modelo UVDoc original.

La innovacion tecnica de esta version concreta, Grid v1, es de caracter operativo y no de pesos: se mantienen los mismos pesos entrenados, pero la inferencia devuelve una rejilla de correccion pequena calculada desde una entrada de tamano fijo. PaddleX aplica esa rejilla a la imagen original por franjas (strips), de modo que el pico de memoria al procesar paginas grandes baja de forma significativa. La imagen corregida mantiene las dimensiones originales. Para usarla hay que mantener `model_name="UVDoc"` y disponer de una version de PaddleX compatible con Grid v1.

## Capacidades

- Correccion de inclinacion, curvatura de pagina y distorsion de perspectiva en imagenes de documentos.
- Generacion de una rejilla de correccion de tamano fijo a partir de una entrada de tamano fijo.
- Aplicacion por franjas de la rejilla sobre la imagen original, con menor pico de memoria en paginas de alta resolucion.
- Salida de imagen corregida con las mismas dimensiones que la entrada.
- Integracion como preprocesado opcional en el pipeline PP-StructureV3 (deteccion de layout, OCR general, reconocimiento de tablas, sellos y formulas).
- Interfaz de linea de comandos (`paddleocr text_image_unwarping`) y API Python (`TextImageUnwarping`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni modo de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Digitalizacion de libros y actas: fotografiar paginas encuadernadas produce curvatura junto al lomo; UVDoc endereza la pagina antes del OCR y reduce los errores de reconocimiento en las zonas deformadas.
- Captura de documentos con movil: las fotos tomadas en angulo presentan perspectiva; pasar la imagen por UVDoc antes del OCR normaliza la geometria y mejora la precision del pipeline.
- Preprocesado en PP-StructureV3: activando `use_doc_unwarping=True` se incorpora el enderezado como sub-pipeline opcional dentro del analisis de layout, tablas, sellos y formulas, sin montar un flujo paralelo.
- Procesamiento de lotes de gran resolucion: el modo Grid v1 aplica la rejilla por franjas, lo que permite procesar escaneos de alta resolucion con un pico de memoria menor que devolviendo la imagen corregida completa.
- Extraccion de formularios y recibos: los formularios arrugados o curvados se enderezan antes de la deteccion de campos, lo que ayuda a que la deteccion de layout localice correctamente las casillas.
- Digitalizacion de archivos historicos: documentos encuadernados o plegados se normalizan geometricamente antes de la transcripcion, paso previo habitual en proyectos de preservacion documental.
- Construccion de pipelines OCR propios: el modulo `TextImageUnwarping` se puede invocar por separado y guardar la imagen corregida (`save_to_img`) y el JSON de resultado (`save_to_json`) para alimentar cualquier motor OCR posterior.

## Benchmarks y rendimiento

| Modelo | Benchmark | Metrica | Valor |
|---|---|---|---|
| UVDoc | DocUNet | CER | 0,179 |

El valor corresponde al modelo UVDoc original segun la model card; Grid v1 reutiliza los mismos pesos. No se han publicado en la informacion disponible resultados adicionales de benchmarks ni comparativas con otros modelos de enderezado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeno, pero no se detalla el consumo de memoria.
- GPU recomendadas: no disponible. El modelo se distribuye para PaddlePaddle con soporte CUDA 11.8 y CUDA 12.6, y existe instalacion para CPU.
- Cabe en GPU de consumo: no disponible de forma explicita; al ser un modelo de vision de 0,1 GB de repo es plausible, pero no hay datos confirmados.
- Opciones de despliegue: PaddlePaddle 3.0.0 (GPU CUDA 11.8 / CUDA 12.6 o CPU), paquete `paddleocr` de PyPI, CLI `paddleocr text_image_unwarping` y API Python `TextImageUnwarping`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de enderezado de documentos. Como referencia interna del propio autor, la model card solo menciona el modelo UVDoc original, del que Grid v1 hereda los pesos y del que difiere unicamente en la interfaz de inferencia (rejilla de correccion frente a imagen corregida completa).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UVDoc Grid v1 | no disponible | no aplica | CER 0,179 en DocUNet (pesos compartidos con UVDoc) | apache-2.0 | Hugging Face, PaddleOCR |
| UVDoc (original) | no disponible | no aplica | CER 0,179 en DocUNet | apache-2.0 | Hugging Face, PaddleOCR |
| Otros modelos de unwarping | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos, dominios de entrenamiento ni comportamiento fuera de distribucion; no hay informacion sobre el rendimiento con tipos de documento distintos de los usados en DocUNet.
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto), pero si existe riesgo de correccion geometrica erronea en imagenes que no son documentos o con deformaciones extremas; no se documentan tasas de fallo.
- Las etiquetas de idioma son en y zh, aunque el modelo opera sobre imagenes y no sobre texto; la calidad del OCR posterior dependera del motor OCR que se use, no de este modulo.
- Requiere una version de PaddleX compatible con Grid v1 y mantener `model_name="UVDoc"`; con versiones antiguas la interfaz de rejilla no estara disponible.
- Dependencia del ecosistema PaddlePaddle/PaddleOCR: no se ofrecen pesos en formatos alternativos como safetensors o GGUF.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de las dependencias de PaddlePaddle y PaddleX en produccion.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo reciente o poco adoptado; no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PaddlePaddle/UVDoc_grid_v1
- Modelo UVDoc original: https://huggingface.co/PaddlePaddle/UVDoc
- Descarga del modelo (.tar): https://huggingface.co/PaddlePaddle/UVDoc_grid_v1/resolve/archives/UVDoc_grid_v1_infer.tar
- Repositorio PaddleOCR: https://github.com/paddlepaddle/paddleocr
- Documentacion de PaddleOCR: https://paddlepaddle.github.io/PaddleOCR/latest/en/index.html
- Documentacion del modulo TextImageUnwarping: https://paddlepaddle.github.io/PaddleOCR/latest/en/version3.x/module_usage/text_image_unwarping.html
- Documentacion del pipeline PP-StructureV3: https://paddlepaddle.github.io/PaddleOCR/latest/en/version3.x/pipeline_usage/PP-StructureV3.html
- Instalacion de PaddlePaddle: https://www.paddlepaddle.org.cn/en/install/quick
