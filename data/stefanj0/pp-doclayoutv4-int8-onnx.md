# stefanj0/PP-DocLayoutV4-int8-onnx

## Resumen

PP-DocLayoutV4-int8-onnx es una cuantizacion estatica INT8 en formato ONNX del modelo de analisis de maquetacion documental PP-DocLayoutV4, desarrollado originalmente por PaddlePaddle como componente del sistema PaddleOCR-VL-1.8. Esta version concreta la publica el usuario stefanj0 con el objetivo de reducir el coste computacional de la inferencia en CPU sin degradar de forma apreciable la calidad de deteccion de regiones y el orden de lectura.

El modelo resuelve el problema de segmentar una pagina documental en regiones semanticas (parrafos, tablas, figuras, formulas, titulos, referencias, etc.) y determinar el orden de lectura correcto entre ellas, una tarea critica en pipelines de extraccion de documentos, OCR estructurado y conversion a formatos accesibles. La cuantizacion se aplica unicamente al backbone convolucional, manteniendo en FP32 el codificador hibrido, el decodificador transformer y las cabezas de orden de lectura y geometria.

La relevancia de esta ficha radica en que ofrece un artefacto de 62 MB, desplegable con onnxruntime sin dependencias de PaddlePaddle ni GPU, con una aceleracion de 1,86 veces frente a la exportacion FP32 en CPU con AVX-VNNI. Es una opcion practica para entornos de produccion con recursos limitados que necesiten analisis de maquetacion documental a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector tipo DETR con backbone CNN cuantizado, codificador hibrido, decodificador transformer y cabezas de orden de lectura y geometria |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 800x800) |
| Tipos de cuantizacion | INT8 estatico QDQ, pesos QInt8 por canal, activaciones QUInt8, calibracion MinMax |
| Idiomas soportados | no disponible (modelo independiente del idioma; opera sobre imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, formas estaticas) |
| Tamano del artefacto | 62 MB (sha256 `6aba7c07184817d66abe2677ee0f59b67751a8da5ff9b41acc075f19719f9b07`) |
| Entrada | `pixel_values` float32 `[1, 3, 800, 800]`, RGB en `[0, 1]`, sin normalizacion mean/std |
| Salidas | `logits` `[1,300,25]`, `pred_boxes` `[1,300,10]`, `relative_order_logits` `[1,300,300]`, `successor_order_logits` `[1,300,300]`, `warp_params` `[1,5]` |
| Clases | 25 (mismas que PP-DocLayoutV3) |
| Modelo base | PaddlePaddle/PP-DocLayoutV4_safetensors (revision `129c3f7a`) |

## Arquitectura y entrenamiento

El modelo sigue un diseno tipo DETR adaptado a maquetacion documental: un backbone convolucional extrae caracteristicas de la pagina, un codificador hibrido las procesa y un decodificador transformer genera hasta 300 consultas (queries) que predicen clases y cajas. Ademas, dos cabezas matriciales predicen el orden de lectura relativo y de sucesion entre consultas, y una cabeza de warp estima parametros de correccion geometrica de la pagina (rotacion, cizalladura, escalado).

La cuantizacion de esta version afecta solo a las operaciones `Conv` del backbone mediante QDQ estatico, con calibracion MinMax sobre 24 paginas academicas reales. El resto de la red permanece en FP32. La validacion se realizo sobre 40 paginas academicas reservadas, comparando contra la exportacion FP32 como referencia: recall por clase con IoU >= 0,5 de 0,990, precision de 0,988, orden de lectura identico en 40 de 40 paginas y ausencia de salidas no finitas. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF o ajuste fino del modelo base.

## Capacidades

- Deteccion de 25 clases de regiones documentales: abstract, algorithm, aside_text, chart, content, display_formula, doc_title, figure_title, footer, footer_image, footnote, formula_number, header, header_image, image, inline_formula, number, paragraph_title, reference, reference_content, seal, table, text, vertical_text y vision_footnote.
- Prediccion de orden de lectura relativo y de sucesion entre regiones mediante matrices antisimetricas.
- Estimacion de parametros geometricos de la pagina (rotacion, cuadrante de rotacion, cizalladura y factores kx/ky).
- Procesamiento de paginas academicas, tecnicas y con maquetacion compleja (columnas, formulas, tablas, referencias).
- Inferencia en CPU sin GPU, mediante onnxruntime, con aceleracion en procesadores con AVX-VNNI.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues: es un modelo puramente de vision y deteccion.

## Casos de uso

- Extraccion estructurada de documentos academicos: el modelo segmenta secciones, formulas y referencias, permitiendo reconstruir el orden de lectura antes de aplicar OCR y alimentar un pipeline de extraccion de metadatos.
- Conversion a formatos accesibles: la deteccion de orden de lectura y la estimacion de rotacion permiten reordenar el contenido de PDFs escaneados para generar HTML o EPUB con estructura logica correcta.
- Preprocesado en sistemas OCR: al identificar tablas, figuras y formulas, se puede enrutar cada region al motor especializado correspondiente (reconocimiento de tablas, LaTeX, etc.).
- Digitalizacion de archivos con recursos limitados: el artefacto de 62 MB y la inferencia en CPU con onnxruntime permiten desplegar el modelo en servidores sin GPU o en entornos edge.
- Indexacion y busqueda documental: la segmentacion por regiones semanticas facilita la indexacion por secciones (titulos, parrafos, referencias) para motores de busqueda internos.
- Validacion de calidad de digitalizacion: la deteccion de cabeceras, pies, sellos y notas al pie permite auditar automaticamente la integridad de lotes de documentos escaneados.
- Procesamiento por lotes en pipelines CI/CD: al ser ONNX estatico con formas fijas, se puede integrar en servicios de inferencia con onnxruntime o en contenedores ligeros para procesar lotes de paginas.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de validacion de la cuantizacion frente a la exportacion FP32, no frente a etiquetas ground truth (por tanto, son medidas de acuerdo, no de mAP):

| Metrica | Valor |
|---|---|
| Recall (por clase, IoU >= 0,5) | 0,990 |
| Precision | 0,988 |
| Paginas con recall < 90 % | 3 de 40 |
| Orden de lectura identico a FP32 | 40 de 40 paginas |
| Salidas no finitas | 0 |
| Aceleracion frente a FP32 (CPU AVX-VNNI, i7-12700H, 4 hilos) | 1,86x |

No se han publicado resultados de benchmarks estandar (mAP, COCO, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para inferencia en CPU. En GPU, el consumo seria minimo (artefacto de 62 MB), pero no se proporcionan medidas.
- GPU recomendadas: no disponible; el modelo se distribuye para onnxruntime en CPU.
- CPU: probado en Intel i7-12700H con AVX-VNNI y 4 hilos, con aceleracion de 1,86x frente a FP32.
- Cabe en cualquier equipo consumer: el artefacto ocupa 62 MB y la entrada es fija de 800x800.
- Opciones de despliegue: onnxruntime (libreria declarada), con posibilidad de usar execution providers de CPU o GPU segun la configuracion.
- Latencia y throughput: no se proporcionan valores absolutos, solo la mejora relativa de 1,86x frente a FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PP-DocLayoutV4-int8-onnx (este) | no disponible | no aplica | ONNX INT8 | Apache-2.0 | Cuantizado, 62 MB, CPU |
| PP-DocLayoutV4-ONNX (FP32) | no disponible | no aplica | ONNX FP32 | Apache-2.0 | Referencia de validacion, sin cuantizar |
| PaddlePaddle/PP-DocLayoutV4_safetensors | no disponible | no aplica | safetensors | Apache-2.0 | Modelo base original |
| PP-DocLayoutV3 | no disponible | no aplica | varios | Apache-2.0 | Version anterior, mismas 25 clases |

No se dispone de datos de rendimiento comparativo con otros modelos de analisis de maquetacion (por ejemplo, LayoutLMv3 o DiT) en la informacion proporcionada.

## Limitaciones y advertencias

- La validacion se realizo sobre 40 paginas academicas; el comportamiento en otros dominios (facturas, formularios, prensa) no esta documentado.
- El orden de lectura no esta incluido en el grafo: es necesario ejecutar `PPDocLayoutV4ImageProcessor._decode_reading_order` (transformers >= 5.25) o un port fiel sobre las matrices de orden.
- La entrada exige redimensionar a 800x800 sin preservar la relacion de aspecto; el letterboxing queda fuera de distribucion y fragmenta las listas de referencias.
- El modelo no incluye normalizacion mean/std; aplicar normalizacion incorrecta degrada la salida.
- Solo se cuantizo el backbone Conv; el resto de la red en FP32 limita la aceleracion maxima alcanzable.
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento con idiomas o alfabetos no latinos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede haber falsos positivos o negativos en la deteccion de regiones poco frecuentes.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda citar el informe tecnico upstream (arXiv:2612.04209).
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefanj0/PP-DocLayoutV4-int8-onnx
- Exportacion FP32: https://huggingface.co/stefanj0/PP-DocLayoutV4-ONNX
- Modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_safetensors
- Repositorio del proyecto: https://github.com/sjvrensburg/RailReaderCore
- Herramientas de medida: https://github.com/sjvrensburg/RailReaderCore/tree/main/tools/v4-probe
- Informe tecnico upstream: arXiv:2612.04209
