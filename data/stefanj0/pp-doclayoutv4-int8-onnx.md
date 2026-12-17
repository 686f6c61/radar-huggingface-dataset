# stefanj0/PP-DocLayoutV4-int8-onnx

## Resumen

PP-DocLayoutV4-int8-onnx es una cuantizacion estatica INT8 en formato ONNX del modelo PP-DocLayoutV4, el analizador de layout documental empleado en PaddleOCR-VL-1.8. Lo publica el usuario stefanj0 y deriva del checkpoint oficial PaddlePaddle/PP-DocLayoutV4_safetensors. Su funcion es detectar y clasificar los elementos estructurales de una pagina (parrafos, titulos, tablas, figuras, formulas, referencias, etc.) y predecir el orden de lectura, ademas de estimar parametros de rectificacion geometrica de la pagina.

El modelo resuelve un paso previo habitual en pipelines de OCR y comprension documental: segmentar la pagina en regiones con clase y orden de lectura antes de aplicar reconocimiento de texto o modelos de vision-lenguaje. La version cuantizada reduce el peso del repositorio a unos 0,1 GB (63 MB el fichero ONNX principal) y acelera la inferencia entre 1,7 y 1,9 veces frente al export FP32 en CPU con AVX-VNNI, manteniendo un 99,0 % de recall y un 98,8 % de precision frente a la referencia FP32 en 40 paginas academicas no vistas.

La relevancia actual radica en que permite ejecutar analisis de layout de calidad casi identica a FP32 en CPU sin GPU, lo que facilita el despliegue en entornos de digitalizacion documental, archivado y pipelines de OCR a gran escala. La entrada es una imagen de 800x800 sin normalizacion y la salida incluye logits de 25 clases, cajas orientadas, dos matrices de orden de lectura y parametros de deformacion de pagina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos tipo DETR con backbone convolucional, encoder, decoder transformer y cabezas de orden de lectura y geometria de pagina (arquitectura PP-DocLayoutV4) |
| Parametros totales | no disponible (el export ONNX ocupa 63 MB en INT8; el numero exacto de parametros no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 800x800 px) |
| Tipos de cuantizacion | INT8 estatico (QDQ, pesos QInt8 por canal, activaciones QUInt8, calibracion MinMax); atencion, decoder y cabezas de orden en FP32; existe tambien export FP32 separado |
| Idiomas soportados | no disponible (el modelo procesa imagenes; los 25 clases incluyen `vertical_text` para texto vertical) |
| Licencia | Apache-2.0 (heredada del checkpoint upstream de PaddlePaddle) |
| Formato de pesos | ONNX (opset 17, formas estaticas); ficheros `PP-DocLayoutV4-int8-v2.onnx` (actual) y `PP-DocLayoutV4-int8.onnx` (primera version) |

## Arquitectura y entrenamiento

PP-DocLayoutV4 es un detector de layout documental con arquitectura de tipo DETR: un backbone convolucional extrae caracteristicas de la imagen de 800x800, un encoder las procesa y un decoder transformer genera hasta 300 consultas (queries) que producen logits de clase, cajas orientadas de cuatro esquinas y dos matrices de orden de lectura (orden relativo y sucesor). Ademas incorpora una cabeza de geometria de pagina que predice cinco parametros de rectificacion: roll en grados, confianza del cuadrante de roll, shear en grados y factores kx/ky.

La cuantizacion INT8 se aplica solo a las operaciones `Conv` del backbone, el encoder y las proyecciones de entrada, con formato QDQ, pesos QInt8 por canal, activaciones QUInt8 y calibracion MinMax sobre 24 paginas academicas reales. Se excluyen de la cuantizacion las cuatro convoluciones de la cabeza de geometria, asi como la atencion, el decoder transformer y las cabezas de orden de lectura (MatMul), que permanecen en FP32. La primera version de la cuantizacion si cuantizaba la cabeza de geometria, lo que colapsaba la prediccion de roll y shear en paginas inclinadas entre 2 y 8 grados; la version v2 corrige ese problema dejando esa cabeza en FP32. El export se genero con transformers 5.25.1, torch 2.15.0 y `torch.onnx.export` (exportador TorchScript, opset 17, formas estaticas) a partir del checkpoint `PaddlePaddle/PP-DocLayoutV4_safetensors` en la revision `129c3f7aa406953441d56d443ac6883733d69f24`.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento original ni sobre el uso de RLHF o DPO, ya que el modelo es un detector de vision y esos datos no aparecen en la informacion proporcionada. La decodificacion del orden de lectura no esta incluida en el grafo ONNX: debe ejecutarse `PPDocLayoutV4ImageProcessor._decode_reading_order` (disponible en transformers >= 5.25) o un port fiel sobre las dos matrices de orden restringidas a las consultas conservadas.

## Capacidades

- Deteccion de layout documental con 25 clases: abstract, algorithm, aside_text, chart, content, display_formula, doc_title, figure_title, footer, footer_image, footnote, formula_number, header, header_image, image, inline_formula, number, paragraph_title, reference, reference_content, seal, table, text, vertical_text y vision_footnote.
- Prediccion de cajas orientadas (cuatro esquinas en orden TL, TR, BR, BL) normalizadas respecto a la imagen de entrada, lo que permite manejar elementos rotados o inclinados.
- Prediccion del orden de lectura mediante dos matrices de 300x300: orden relativo (que consulta se lee antes que cual) y sucesor directo (que consulta sigue inmediatamente a cual).
- Estimacion de parametros de rectificacion de pagina (roll, shear, kx, ky) para enderezar paginas escaneadas o fotografiadas con distorsion geometrica.
- Soporte de texto vertical mediante la clase `vertical_text`.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU, con aceleracion AVX-VNNI.
- No dispone de tool calling, function calling, capacidades de agente, modo de razonamiento ni procesamiento de audio; es un modelo de vision puro de un solo paso.

## Casos de uso

- Digitalizacion masiva de articulos academicos: el modelo segmenta cada pagina en titulos, parrafos, formulas, tablas, figuras y referencias, y proporciona el orden de lectura, lo que permite alimentar un OCR posterior con la estructura correcta y reconstruir el documento en Markdown o XML. Su recall del 99,0 % frente a FP32 en paginas academicas lo hace adecuado para este dominio.
- Pipelines de OCR con PaddleOCR-VL: al ser el modelo de layout de PaddleOCR-VL-1.8, se integra directamente en el flujo de reconocimiento para decidir que regiones se envian a reconocimiento de texto, que regiones son tablas o formulas y en que orden procesarlas.
- Enderezado y rectificacion de escaneos: los parametros `warp_params` permiten aplicar `page_rectify` de PaddleX para corregir paginas rotadas (hasta 8 grados), con shear o con distorsion combinada; en las pruebas, la version v2 reduce una rotacion de 8 grados a 1,29 grados residuales de mediana, y los cuartos de vuelta se recuperan en 16 de 16 paginas.
- Procesamiento de documentos en servidores sin GPU: al ejecutarse en ONNX Runtime sobre CPU con AVX-VNNI y ocupar 63 MB, es adecuado para entornos de archivado, bibliotecas digitales o servicios en contenedores con recursos limitados, con una aceleracion de 1,7 a 1,9 veces frente a FP32.
- Extraccion de estructura para busqueda y recuperacion: las cajas y clases permiten indexar secciones, tablas y figuras por separado, mejorando la recuperacion de fragmentos en sistemas RAG sobre documentos tecnicos.
- Analisis de formularios y documentos administrativos: la deteccion de clases como `seal`, `header`, `footer`, `table` y `text` permite localizar sellos, encabezados y tablas en documentos escaneados para su posterior validacion o extraccion de campos.
- Revision de calidad de digitalizaciones: comparar el orden de lectura y las regiones detectadas con una referencia permite detectar paginas mal escaneadas, fragmentadas o con orientacion incorrecta antes de pasar al OCR.

## Benchmarks y rendimiento

Los datos disponibles son medidas de acuerdo frente al export FP32 del mismo modelo sobre 40 paginas academicas reales no vistas (no son mAP sobre un conjunto etiquetado):

| Metrica | Valor |
|---|---|
| Recall (consciente de clase, IoU >= 0,5) | 0,990 |
| Precision | 0,988 |
| Paginas con recall < 90 % | 3 / 40 |
| Orden de lectura identico a FP32 | 40 / 40 paginas |
| Salidas no finitas | 0 |
| Aceleracion frente a FP32 (CPU AVX-VNNI, i7-12700H, 4 hilos) | 1,7-1,9x |
| Diferencia maxima absoluta de `warp_params` frente a FP32 en paginas rectas | roll 0,14 grados, shear 0,56 grados, kx/ky 0,003 |

Calidad de rectificacion con `page_rectify` de PaddleX sobre 16 paginas con distorsion sintetica (inclinacion maxima de linea de rejilla residual, mediana):

| Distorsion | Sin corregir | FP32 | INT8 v2 | Primera INT8 |
|---|---|---|---|---|
| Rotada 3 grados / 8 grados | 3,0 / 8,0 grados | 0,63 / 0,98 grados | 0,75 / 1,29 grados | 3,13 / 7,52 grados |
| Shear 8 grados | 8,0 grados | 2,46 grados | 2,77 grados | 5,65 grados |
| Tilt + shear + keystone | 7,5 grados | 1,51 grados | 1,67 grados | 5,01 grados |
| Cuartos de vuelta | no disponible | 16/16 | 16/16 | 16/16 |

La distorsion de tipo keystone apenas se recupera en paginas digitales, segun el autor, porque la cabeza se entreno con fotografias. No se han publicado resultados de benchmarks estandar (mAP, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el fichero ONNX de 63 MB mas las activaciones de una entrada de 800x800 y 300 consultas ocupan previsiblemente menos de 1 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no se especifican; al ser un modelo pequeno en ONNX Runtime puede ejecutarse en cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) y en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, aunque el caso de uso principal documentado es CPU.
- Opciones de despliegue: ONNX Runtime (libreria declarada), con soporte de aceleracion AVX-VNNI en CPU; el autor lo produjo para RailReaderCore y la decodificacion del orden de lectura requiere el `PPDocLayoutV4ImageProcessor` de transformers >= 5.25 o un port fiel.
- Latencia y throughput: no se publican cifras absolutas; solo la aceleracion relativa de 1,7 a 1,9 veces frente a FP32 en un i7-12700H con 4 hilos y AVX-VNNI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-DocLayoutV4-int8-onnx (este) | no disponible (63 MB en INT8) | Imagen fija 800x800 | Recall 0,990 y precision 0,988 frente a FP32 en 40 paginas; orden de lectura identico en 40/40 | Apache-2.0 | Hugging Face, ONNX Runtime |
| PP-DocLayoutV4-ONNX (FP32) | no disponible (export FP32 del mismo modelo) | Imagen fija 800x800 | Referencia de las metricas anteriores | Apache-2.0 | Hugging Face, ONNX Runtime |
| PaddlePaddle/PP-DocLayoutV4_safetensors | no disponible | Imagen fija 800x800 | Modelo original en safetensors | Apache-2.0 | Hugging Face, transformers |
| PP-DocLayoutV3 | no disponible | no disponible | no disponible (la tabla de clases de V4 es la misma que la de V3) | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo y a su predecesor, ya que en la informacion proporcionada no aparecen otros detectores de layout comparables con datos de rendimiento.

## Limitaciones y advertencias

- La cuantizacion excluye la cabeza de geometria, la atencion, el decoder y las cabezas de orden, de modo que la aceleracion se limita a las convoluciones; el resto se ejecuta en FP32.
- La primera version (`PP-DocLayoutV4-int8.onnx`) colapsa la prediccion de roll y shear en paginas inclinadas entre 2 y 8 grados; debe usarse `PP-DocLayoutV4-int8-v2.onnx` salvo que un cliente este fijado al hash de la primera.
- La entrada debe redimensionarse a 800x800 sin preservar la relacion de aspecto; el letterboxing esta fuera de distribucion y fragmenta listas de referencias en bloques por entrada.
- La entrada espera RGB en [0, 1] sin normalizacion de media ni desviacion; aplicar normalizacion estandar altera los resultados.
- La decodificacion del orden de lectura no esta en el grafo ONNX y requiere codigo adicional (`PPDocLayoutV4ImageProcessor._decode_reading_order` o un port fiel); no basta con cargar el ONNX y leer las matrices.
- La recuperacion de distorsion keystone es pobre en paginas digitales porque la cabeza se entreno con fotografias.
- La calibracion se realizo sobre 24 paginas academicas reales; el comportamiento en otros dominios (formularios, facturas, periodicos) no esta validado en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos o negativos en la deteccion de regiones y de errores en el orden de lectura en paginas muy densas o con layout atipico.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; el autor recomienda citar el informe tecnico upstream (arXiv:2612.04209).
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que su adopcion y soporte comunitario son minimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefanj0/PP-DocLayoutV4-int8-onnx
- Export FP32: https://huggingface.co/stefanj0/PP-DocLayoutV4-ONNX
- Checkpoint upstream: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_safetensors
- Repositorio RailReaderCore: https://github.com/sjvrensburg/RailReaderCore
- Herramientas y mediciones: https://github.com/sjvrensburg/RailReaderCore/tree/main/tools/v4-probe
- Informe tecnico upstream: arXiv:2612.04209 (referenciado en la model card; no se proporciona URL directa)
