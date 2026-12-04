# YOLOW92/yolowocr-v4

## Resumen

YolowOCR-Suite v4 es un conjunto de cinco modelos especializados en vision por computador para el procesamiento de documentos, desarrollado por YOLOW92. No se trata de un modelo de lenguaje generativo, sino de una suite de componentes que cubren el pipeline completo de OCR y analisis de documentos: deteccion de texto, analisis de layout, reconocimiento de texto (en dos variantes: vocabulario amplio y latin), y reconocimiento de formulas matematicas. En total suma 720,77 millones de parametros distribuidos en 1.445,1 MB de pesos en formato BF16 safetensors.

La suite esta disenada especificamente para integrarse con `yolowpdf` (version >= 0.3.0), una libreria de inferencia escrita en Rust puro que funciona en CPU y CUDA sin dependencias de PyTorch ni ONNX Runtime. Esto la hace especialmente atractiva para entornos de produccion donde el tamano del runtime y la portabilidad son criticos, como pipelines de extraccion documental embebidos o servicios de digitalizacion a gran escala.

Cada componente ha sido entrenado de forma independiente con entre 14.000 y 35.000 pasos, y el autor reporta metricas de validacion concretas para cada uno (F1, 1-CER, similitud media, etc.). La relevancia actual reside en que ofrece una alternativa ligera y de licencia permisiva (Apache-2.0) a suites propietarias de OCR documental, con soporte explicito para layout analysis y reconocimiento de formulas, capacidades habitualmente reservadas a soluciones comerciales o a modelos mucho mas pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite de 5 modelos: deteccion (pp_ocrv6_medium_det), layout (pp_doclayout_v3, HGNetV2-B6), reconocimiento (pp_ocrv6_small_rec, SVTR 10L), formulas (pp_formulanet, SAM-ViT-Large + decoder) |
| Parametros totales | 720,77 M (suma de los 5 componentes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | BF16 (unico formato publicado) |
| Idiomas soportados | no disponible (la variante `rec_v4_latin_ultra` usa un vocabulario de 254 caracteres latinos; la variante `rec_v4_ultra` usa 18.710 tokens) |
| Licencia | Apache-2.0 (compatible con MIT segun el autor) |
| Formato de pesos | safetensors (BF16) |

Desglose por componente:

| Componente | Arquitectura | Parametros | Tamano BF16 | Pasos | Metricas de validacion |
|---|---|---:|---:|---:|---|
| `det_v4_xl` | pp_ocrv6_medium_det (1024 px) | 47,40 M | 95,2 MB | 18.000 | F1=0,9392 (P=0,9107, R=0,9696) |
| `layout_v4_xl` | pp_doclayout_v3 (HGNetV2-B6 800x800, 8L 400Q d=384) | 116,96 M | 235,0 MB | 14.000 | F1_all=0,9319, F1_formula=0,9807, plain_fp=0,00/pg |
| `rec_v4_ultra` | pp_ocrv6_small_rec (10L SVTR h=512, vocab 18.710) | 67,45 M | 135,4 MB | 35.000 | 1-CER=0,9635, EM=38,7% |
| `rec_v4_latin_ultra` | pp_ocrv6_small_rec (10L SVTR h=512, vocab 254) | 57,98 M | 116,4 MB | 18.000 | 1-CER=0,9634, EM=39,0% |
| `formula_v4_ultra` | pp_formulanet (24L SAM-ViT-Large 448x896 + 12L Dec + MTP-4) | 430,98 M | 863,1 MB | 20.000 | mean_sim=0,8730, mtp_tau=4,43x (spe=0,9407, hwe=0,8819) |

## Arquitectura y entrenamiento

La suite combina arquitecturas de vision especializadas. El modulo de deteccion emplea `pp_ocrv6_medium_det` a 1024 px, orientado a localizar regiones de texto en imagenes de pagina completa. El modulo de layout usa `pp_doclayout_v3` sobre un backbone HGNetV2-B6 a 800x800 con 8 capas y 400 queries de dimension 384, lo que sugiere un transformer de deteccion de objetos tipo DETR para clasificar regiones documentales (texto, tablas, formulas, figuras). El reconocimiento se basa en SVTR de 10 capas con altura de entrada 512, en dos variantes de vocabulario (18.710 y 254 tokens). El modulo de formulas emplea `pp_formulanet`: un encoder SAM-ViT-Large de 24 capas a 448x896, un decoder de 12 capas y decodificacion especulativa MTP-4 (multi-token prediction con factor tau de 4,43x).

El autor no detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no procede en modelos de vision). Los datos disponibles se limitan al numero de pasos de entrenamiento por componente (14.000-35.000) y a las metricas de validacion. La innovacion tecnica destacable es la decodificacion especulativa MTP-4 en el modulo de formulas, con un factor de aceleracion medido de 4,43x, y la integracion nativa con un runtime Rust puro que elimina la dependencia de PyTorch/ONNX.

## Capacidades

- Deteccion de regiones de texto en imagenes de documentos a 1024 px (F1=0,9392).
- Analisis de layout documental: clasificacion de regiones (texto plano, formulas, tablas, figuras) con F1 global de 0,9319 y F1 especifico de formulas de 0,9807.
- Reconocimiento de texto OCR con vocabulario amplio de 18.710 tokens (1-CER=0,9635).
- Reconocimiento de texto OCR restringido a caracteres latinos con vocabulario de 254 tokens (1-CER=0,9634).
- Reconocimiento de formulas matematicas a partir de imagen, con similitud media de 0,8730.
- Decodificacion especulativa MTP-4 en el modulo de formulas (aceleracion 4,43x).
- Inferencia en CPU y CUDA mediante Rust puro, sin PyTorch ni ONNX Runtime.
- No se reportan capacidades de generacion de texto libre, tool calling, agentes ni vision general (solo vision documental especializada).

## Casos de uso

- Digitalizacion masiva de PDFs escaneados: la suite encadena deteccion, layout y reconocimiento para convertir lotes de documentos en texto estructurado, con un runtime Rust ligero que facilita el despliegue en servidores sin GPU dedicada.
- Extraccion de formulas cientificas: el modulo `formula_v4_ultra` permite recuperar expresiones matematicas de articulos y libros tecnicos con similitud media de 0,8730, util para bases de conocimiento cientifico o motores de busqueda academica.
- Procesamiento de documentos con layout complejo: `layout_v4_xl` clasifica regiones (texto, tablas, formulas) con F1 de 0,9319, lo que permite segmentar informes financieros, facturas o papers antes de aplicar OCR selectivo.
- OCR multilingue basado en alfabeto latino: la variante `rec_v4_latin_ultra` (vocabulario de 254 caracteres) es adecuada para documentos en lenguas con alfabeto latino y acentos, con menor peso (57,98 M) y 1-CER de 0,9634.
- Servicios embebidos de captura documental: al ejecutarse en Rust puro sobre CPU/CUDA, la suite puede integrarse en aplicaciones de escritorio, dispositivos edge o contenedores minimos sin arrastrar el ecosistema PyTorch.
- Pipeline de enriquecimiento de archivos corporativos: combinacion de deteccion y reconocimiento para indexar contratos, actas o correspondencia en sistemas de gestion documental, con la ventaja de una licencia Apache-2.0 sin restricciones de uso comercial.
- Preprocesado para RAG documental: la salida estructurada (layout + texto + formulas) alimenta pipelines de retrieval-augmented generation sobre PDFs tecnicos, donde la preservacion de formulas y tablas es critica.

## Benchmarks y rendimiento

El autor publica metricas de validacion por componente, no comparativas con otros modelos:

| Componente | Metrica | Valor |
|---|---|---|
| `det_v4_xl` | F1 / Precision / Recall | 0,9392 / 0,9107 / 0,9696 |
| `layout_v4_xl` | F1_all | 0,9319 |
| `layout_v4_xl` | F1_formula | 0,9807 |
| `layout_v4_xl` | Falsos positivos en paginas planas | 0,00 por pagina |
| `rec_v4_ultra` | 1-CER / Exact Match | 0,9635 / 38,7% |
| `rec_v4_latin_ultra` | 1-CER / Exact Match | 0,9634 / 39,0% |
| `formula_v4_ultra` | Similitud media | 0,8730 |
| `formula_v4_ultra` | Factor de aceleracion MTP | 4,43x |
| `formula_v4_ultra` | SPE / HWE | 0,9407 / 0,8819 |

No se han publicado resultados comparativos con modelos de referencia (MMLU, HumanEval, GSM8K no aplican a esta suite) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la suite completa ocupa 1.445,1 MB en BF16, por lo que cabe holgadamente en GPUs consumer con 4 GB o mas; el componente mas pesado (`formula_v4_ultra`) requiere 863,1 MB.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2-4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). El runtime Rust permite tambien ejecucion en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el autor especifica integracion con `yolowpdf` >= 0.3.0 (Rust puro, CPU/CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada, salvo el factor de aceleracion de 4,43x del modulo de formulas por decodificacion especulativa MTP-4.

## Comparativa con modelos similares

No se dispone de datos publicados que permitan una comparativa cuantitativa con suites OCR comparables (PaddleOCR, Surya, DocTR, etc.) en la informacion proporcionada. A continuacion se ofrece una comparativa cualitativa basada en caracteristicas conocidas de alternativas del sector:

| Caracteristica | YolowOCR-Suite v4 | PaddleOCR | Surya | DocTR |
|---|---|---|---|---|
| Parametros totales | 720,77 M (5 componentes) | no disponible | no disponible | no disponible |
| Analisis de layout | si (`layout_v4_xl`) | si | si | parcial |
| Reconocimiento de formulas | si (`formula_v4_ultra`) | si | si | no |
| Runtime sin PyTorch | si (Rust puro) | no | no | no |
| Licencia | Apache-2.0 | Apache-2.0 | GPL-3.0 (restringida) | Apache-2.0 |
| Disponibilidad | Hugging Face | Hugging Face / GitHub | Hugging Face | Hugging Face |

Los datos de PaddleOCR, Surya y DocTR son orientativos y no proceden de la informacion proporcionada; verificar antes de usarlos en produccion.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no soporta tool calling, agentes ni razonamiento multi-paso.
- Solo se publican pesos en BF16; no hay versiones cuantizadas (GGUF, INT8, etc.), lo que limita el despliegue en hardware muy restringido.
- El reconocimiento esta limitado a dos vocabularios: uno amplio de 18.710 tokens y otro latino de 254 caracteres; no se documentan idiomas soportados mas alla de esa distincion.
- Las metricas de validacion son las reportadas por el autor; no hay evaluacion independiente ni comparativa con modelos de referencia.
- El modelo no tiene descargas ni likes en Hugging Face en el momento de la ficha, lo que implica ausencia de validacion por parte de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el autor la describe como "cadena de licencias compatibles Apache-2.0 / MIT"; conviene revisar los terminos de los componentes subyacentes (pp_ocrv6, pp_doclayout_v3, pp_formulanet) por si arrastran condiciones adicionales.
- Riesgo de alucinacion en el reconocimiento de formulas: la similitud media de 0,8730 indica que aproximadamente un 12,7% de la salida puede diferir de la referencia, lo que exige validacion humana en contextos criticos.
- El modulo de reconocimiento tiene un Exact Match de solo 38,7-39,0%, por lo que en documentos con requisitos de exactitud alta (datos financieros, identificadores) sera necesario un paso de verificacion.
- Dependencia del runtime `yolowpdf` >= 0.3.0; no se documentan integraciones alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/YOLOW92/yolowpdf-v4 (URL indicada en la informacion; verificar disponibilidad)
- Repositorio del runtime: https://github.com/YOLOW92/yolowpdf
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
