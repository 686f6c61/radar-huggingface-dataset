# opendatalab/MinerU-4_models_onnx

## Resumen

MinerU-4_models_onnx es un paquete de ocho grafos ONNX que el proyecto MinerU (desarrollado por OpenDataLab) utiliza como backend "small" para el parseo de documentos PDF e imagenes. No es un modelo generativo unico, sino un conjunto de modelos especializados que cubren analisis de layout de pagina, deteccion y reconocimiento de texto OCR, deteccion de texto en sellos, reconocimiento de formulas matematicas y clasificacion y estructura de tablas.

El bundle esta disenado para ejecutarse en CPU mediante ONNX Runtime (version 1.20.1 o superior, ya que incluye un grafo con IR 10) y se integra en MinerU 4 configurando `model.small_backend` a `onnx`. La variante "Basic" de MinerU usa este paquete completo; la variante "Standard" anade ademas un modelo vision-lenguaje que se selecciona por separado. El repositorio ocupa 1,7 GB e incluye pesos de PP-DocLayoutV2, PP-OCRv6 Tiny Det, PP-OCRv6 Small Rec, PP-OCRv4 (deteccion en sellos), PP-FormulaNet plus-M, PP-LCNet_x1_0_table_cls, unet y slanet-plus.

Su relevancia actual radica en que permite desplegar un pipeline de extraccion documental completo sin GPU, con modelos ligeros y exportados a un formato portable (ONNX). Es una pieza de infraestructura para aplicaciones de digitalizacion, RAG sobre PDFs y procesamiento masivo de documentos en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos ONNX especializados (CNN y transformers de vision segun tarea) |
| Parametros totales | No disponible (ocho modelos independientes; tamano del repo 1,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos ONNX; el grafo de formulas se exporto en FP32) |
| Idiomas soportados | No disponible (OCR orientado a chino e ingles segun PP-OCRv6) |
| Licencia | No disponible (la model card indica que los modelos originales conservan sus respectivas licencias y atribucion) |
| Formato de pesos | ONNX (IR 10 y IR 8 segun el grafo) |

## Arquitectura y entrenamiento

El paquete agrupa ocho modelos con arquitecturas distintas segun la tarea. El analisis de layout usa PP-DocLayoutV2; la deteccion y el reconocimiento de texto usan PP-OCRv6 Tiny Det y PP-OCRv6 Small Rec; la deteccion de texto en sellos usa PP-OCRv4; el reconocimiento de formulas usa PP-FormulaNet plus-M; la clasificacion de tablas usa PP-LCNet_x1_0_table_cls; y la estructura de tablas usa unet para tablas con bordes y slanet-plus para tablas sin bordes.

No se proporcionan datos sobre el entrenamiento (numero de tokens, composicion del dataset, tecnicas de ajuste) en la informacion disponible. Como innovaciones tecnicas destacables, la model card menciona que el grafo FP32 de PP-FormulaNet plus-M se exporto desde el checkpoint Torch correspondiente con opset 17, IR 8 y un bucle ONNX autorregresivo que soporta batches dinamicos; MinerU agrupa hasta ocho recortes de formula por lote de inferencia en CPU. La exportacion actual fuerza EOS en el token generado 1536 (la anterior permitia hasta 2560). En SLANet Plus se corrigio un problema de nombres duplicados en 16 entradas del cuerpo del bucle ONNX, con resultados identicos byte a byte en coordenadas de celdas y probabilidades de estructura antes y despues del cambio.

## Capacidades

- Analisis de layout de pagina (deteccion de regiones como texto, titulos, tablas, figuras).
- Deteccion y reconocimiento OCR de texto en imagenes y PDFs (PP-OCRv6).
- Deteccion de texto en sellos (PP-OCRv4), con reconocimiento delegado al reconocedor de texto principal.
- Reconocimiento de formulas matematicas y salida en LaTeX (PP-FormulaNet plus-M), con soporte de batches dinamicos.
- Clasificacion de tablas (con o sin bordes).
- Extraccion de estructura de tablas: coordenadas de celdas y probabilidades de estructura para tablas sin bordes (SLANet Plus) y con bordes (unet).
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion con MinerU 4 mediante `mineru-kit` para descarga y verificacion del bundle.

## Casos de uso

- Digitalizacion masiva de PDFs en servidores sin GPU: el bundle completo se ejecuta con ONNX Runtime en CPU, lo que permite procesar lotes de documentos en infraestructura convencional. MinerU agrupa hasta ocho recortes de formula por lote de inferencia para aprovechar el paralelismo en CPU.
- Extraccion de texto para pipelines RAG: el OCR (PP-OCRv6) y el analisis de layout (PP-DocLayoutV2) permiten segmentar y transcribir documentos antes de indexarlos en un sistema de busqueda o generacion aumentada.
- Conversion de articulos cientificos a LaTeX: PP-FormulaNet plus-M reconoce formulas matematicas y las devuelve en LaTeX, lo que facilita la reconstruccion de contenido tecnico en formato editable.
- Extraccion estructurada de tablas financieras o administrativas: la combinacion de PP-LCNet_x1_0_table_cls, unet y slanet-plus permite clasificar la tabla y recuperar su estructura (celdas y relaciones) tanto en tablas con bordes como sin ellos.
- Procesamiento de documentos con sellos: la deteccion especifica de texto en sellos (PP-OCRv4) permite localizar y leer marcas o sellos en contratos y documentos oficiales.
- Integracion en pipelines de CI/CD documental: `mineru-kit models download` y `verify` permiten automatizar la descarga y verificacion de pesos en entornos de despliegue, con comprobacion de integridad mediante SHA-256.
- Despliegue en entornos con restricciones de red o sin acceso a GPU: los pesos ONNX son portables y pueden distribuirse en imagen de contenedor, ejecutandose en cualquier plataforma que soporte ONNX Runtime 1.20.1 o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el backend ONNX de MinerU esta pensado para ejecucion en CPU.
- GPU recomendadas: no disponible (no se documenta uso en GPU).
- Cabe en consumer GPU: no aplica para el backend ONNX; se ejecuta en CPU.
- Opciones de despliegue: ONNX Runtime 1.20.1 o superior (requerido por el grafo IR 10), integrado en MinerU 4 con `model.small_backend = onnx`. Descarga y verificacion mediante `mineru-kit models download` y `mineru-kit models verify`. Los pesos tambien estan disponibles en ModelScope.
- Latencia y throughput: no disponibles. La model card indica que MinerU agrupa hasta ocho recortes de formula por lote de inferencia en CPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables con datos de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- No es un modelo generativo generalista: es un paquete de modelos especializados de parseo documental; no debe evaluarse como LLM.
- La exportacion actual de PP-FormulaNet plus-M fuerza EOS en el token generado 1536, lo que limita formulas muy largas (la exportacion anterior permitia hasta 2560).
- El grafo IR 10 exige ONNX Runtime 1.20.1 o superior; versiones anteriores no pueden cargarlo directamente.
- La licencia no esta indicada en la informacion disponible; la model card senala que los modelos originales conservan sus respectivas licencias y atribucion, por lo que es necesario revisar cada licencia antes de uso comercial.
- Los idiomas soportados no estan documentados; el OCR PP-OCRv6 esta orientado a chino e ingles.
- MinerU proporciona el diccionario de caracteres para PP-OCRv6; el uso directo de los grafos fuera de MinerU requiere gestionar ese diccionario.
- Riesgo de errores en OCR y reconocimiento de formulas en documentos de baja calidad, rotados o con tipografias poco habituales; no se documentan tasas de error.
- No se dispone de informacion sobre sesgos, alucinacion ni rendimiento en dominios especificos.

## Enlaces

- Hugging Face: https://huggingface.co/opendatalab/MinerU-4_models_onnx
- ModelScope: https://modelscope.cn/models/OpenDataLab/MinerU-4_models_onnx
- Configuracion de modelos de MinerU: https://opendatalab.github.io/MinerU/usage/model_source/
- Manifest con revisiones y checksums: https://huggingface.co/opendatalab/MinerU-4_models_onnx/blob/94f94d478ae2704610b823cbeff9d5d6284806e0/manifest.json
- Issue original de SLANet Plus: https://github.com/opendatalab/PDF-Extract-Kit/issues/238
