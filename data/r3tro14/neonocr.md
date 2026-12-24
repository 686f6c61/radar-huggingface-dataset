# R3tro14/NeonOCR

## Resumen

NeonOCR v0.4 preview es un modelo de OCR especializado en lectura de facturas GST (impuesto indio sobre bienes y servicios), desarrollado por el usuario R3tro14. A diferencia de la mayoria de soluciones OCR, todos los componentes entrenados se han formado desde inicializacion aleatoria, sin reutilizar pesos preentrenados ni motores OCR de terceros. El modelo se distribuye en formato ONNX y esta disenado para ejecutarse en CPU.

El pipeline completo ocupa un repositorio muy ligero (0,0 GB) y combina un detector convolutional de mascaras de texto con un reconocedor NeonOCR-Line de 3,1M parametros (CNN, BiLSTM de 2 capas y CTC) que procesa recortes en escala de grises de 1x32xW. A partir del texto reconocido, un conjunto de reglas heuristicas resuelve siete campos concretos: numero de factura, fecha, GSTIN del vendedor, GSTIN del comprador, valor imponible, impuesto total y total final.

Es relevante porque demuestra que es posible construir un sistema de extraccion documental funcional sin dependencias de modelos pesados, con una precision exacta del 64,9% en campos sobre un conjunto de prueba retenido de 7 paginas y 37 campos. Se trata de una version preview, no apta para uso contable sin verificacion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline: detector CNN de mascaras de texto + reconocedor CNN + BiLSTM (2 capas) + CTC |
| Parametros totales | 3,1M (reconocedor NeonOCR-Line); resto de componentes no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa recortes de ancho W <= 640 px) |
| Tipos de cuantizacion | No disponible (pesos exportados a ONNX; no se detallan niveles de cuantizacion) |
| Idiomas soportados | Ingles (solo texto impreso en mayusculas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El sistema consta de dos redes neuronales principales. El detector (`model/detector.onnx`) es una pequena red convolucional entrenada desde cero con parches de documentos generados, que predice una mascara de texto; los componentes conectados de esa mascara se convierten en recortes de palabras. El reconocedor NeonOCR-Line (`model/line/neonocr-line.onnx`) combina una CNN, una BiLSTM de dos capas y una cabeza CTC con 66 clases (mayusculas, digitos, puntuacion y espacio), con entrada en escala de grises de 1x32xW y W <= 640. El preprocesado incluye renderizado de la pagina a 2.200 px de lado largo, correccion de inclinacion mediante busqueda de perfil de proyeccion en ±6 grados y comprobacion de orientacion a 180 grados.

El entrenamiento de NeonOCR-Line partio de inicializacion aleatoria: aproximadamente 9.000 pasos de AdamW con EMA en CPU, seguidos de 7.000 pasos en una GPU Colab T4 (batch 96) y un ajuste fino de 2.000 pasos con tasa de aprendizaje baja. Los pesos publicados promedian los dos ultimos checkpoints. Los datos combinan texto sintetico de facturas (GSTIN con checksum valido, importes agrupados al estilo lakh, fechas, numeros de factura) en 166 fuentes con degradacion de escaneo, mas 10.175 recortes de palabras renderizados desde PDF de facturas digitales publicos y degradados. No se emplearon pesos preentrenados. La resolucion de campos se realiza con reglas en `fields.py` (reparacion de GSTIN con checksum, coherencia conjunta de totales a tipo GST/VAT estandar y verificacion cruzada con el importe en letras). No se menciona RLHF ni DPO.

## Capacidades

- OCR de texto impreso en ingles sobre facturas escaneadas y digitales (PDF, PNG, JPEG).
- Deteccion de texto y segmentacion en palabras y regiones, con cajas de reconocimiento.
- Extraccion de siete campos de factura GST: numero de factura, fecha, GSTIN vendedor, GSTIN comprador, valor imponible, impuesto total y total final.
- Correccion de inclinacion y deteccion de orientacion (incluye escaneos invertidos).
- Seleccion de paginas concretas de un PDF (`--pages`).
- Salida en JSON por pagina con palabras reconocidas, regiones agrupadas y borradores de lineas de detalle.
- Ejecucion en CPU sin servicios externos ni motores OCR de terceros.
- Soporte de eliminacion de capas de texto PDF (todas las paginas pasan por el mismo camino de vision).

## Casos de uso

- Extraccion masiva de campos de facturas GST en lotes: el pipeline procesa PDF y imagenes en CPU y genera un JSON por pagina con los siete campos, adecuado para ingestion en sistemas de contabilidad con revision posterior.
- Digitalizacion de archivos historicos escaneados: la correccion de inclinacion y de orientacion (incluidos escaneos invertidos) permite tratar documentos con calidad irregular sin preprocesado manual.
- Validacion de coherencia fiscal: las reglas de `fields.py` comprueban que valor imponible, impuesto y total cuadren a un tipo GST/VAT estandar, lo que sirve como filtro automatico de facturas con errores.
- Verificacion de GSTIN: la reparacion por slots y el checksum permiten validar y corregir identificadores fiscales antes de registrarlos.
- Integracion en flujos de cuentas por pagar: la salida JSON con cajas y regiones agrupadas permite enlazar cada valor extraido con su posicion en la pagina para revision humana asistida.
- Prototipado offline en entornos sin GPU ni acceso a APIs: el modelo corre en CPU con Python 3.12 y dependencias ligeras, util en auditorias con requisitos de confidencialidad (los datos no salen del equipo).
- Extraccion de importes a partir de paginas concretas de un PDF largo mediante `--pages`, por ejemplo para cribar expedientes que contienen varias facturas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Conjunto | Paginas | Campos | Precision exacta | Notas |
|---|---|---|---|---|
| TEST2 (retenido) | 7 | 37 | 64,9% | Cinco proveedores; escaneado y digital; incluye un escaneo invertido |
| dev2 | 11 | 56 | 76,8% | Escaneos reales de baja calidad; usado para depurar reglas (optimista) |
| dev | 7 | 39 | 97,4% | Paginas digitales con ruido de escaneo simulado; palabras vistas en entrenamiento |

| Campo (TEST2) | Exactos |
|---|---|
| Numero de factura | 3/6 |
| Fecha de factura | 3/6 |
| GSTIN vendedor | 2/5 |
| GSTIN comprador | 1/2 |
| Valor imponible | 5/6 |
| Impuesto total | 5/6 |
| Total final | 5/6 |

Reconocimiento aislado sobre 94 recortes etiquetados a mano de escaneos reales: 93,6% exacto, frente al 89,4% de la version v0.3 y el 63,8% del reconocedor impreso v0.2. No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; al ser un modelo ONNX de 3,1M parametros y ejecutarse en CPU, la huella de memoria es minima.
- GPU recomendadas: no se especifica; el autor menciona entrenamiento en una Colab T4 y ejecucion de inferencia en CPU.
- Cabida en GPU de consumo: si, cualquier GPU consumer moderna puede ejecutarlo, aunque no es necesario.
- Opciones de despliegue: runtime ONNX (via `extract.py` del autor); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el preprocesado fija el lado largo a 2.200 px por pagina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeonOCR v0.4 | 3,1M (reconocedor) | No aplica (recortes W <= 640) | 64,9% exacto en campos TEST2 (7 paginas) | Apache-2.0 | Hugging Face (ONNX) |
| Tesseract | No disponible | No aplica | No disponible | Apache-2.0 | Repositorio abierto |
| DocTR (Mindee) | No disponible | No aplica | No disponible | Apache-2.0 | Repositorio abierto |
| PaddleOCR | No disponible | No aplica | No disponible | Apache-2.0 | Repositorio abierto |

Los datos de los modelos comparables no se han contrastado contra el mismo conjunto TEST2; no existe comparativa directa publicada.

## Limitaciones y advertencias

- Solo texto impreso en ingles; no soporta escritura manual ni alfabetos no latinos, y el reconocedor devuelve todo en mayusculas.
- La precision en campos del conjunto retenido es del 64,9%, insuficiente para uso contable o fiscal sin revision humana; confirma cada valor contra el documento original.
- Los numeros de factura y fechas son los campos mas debiles: un solo caracter mal leido invalida el campo y las fechas pueden tomarse de lineas cercanas de pedido o referencia.
- En escaneos tenues o de baja resolucion el detector puede omitir pares etiqueta/valor completos.
- Solo se evaluan los siete campos indicados; las lineas de detalle, direcciones y nombres de las partes son borradores.
- El conjunto de prueba es pequeno (7 paginas, 37 campos), por lo que las cifras tienen intervalos de confianza amplios.
- Los valores de confianza no estan calibrados.
- La salida OCR bruta puede contener datos bancarios y de contacto; los autores recomiendan mantener los ficheros JSON privados.
- Algunos PDF de prueba compartieron paginas digitales con el entrenamiento del reconocedor, por lo que parte de los proveedores puede resultar familiar al modelo.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias.

## Enlaces

- Hugging Face: https://huggingface.co/R3tro14/NeonOCR
