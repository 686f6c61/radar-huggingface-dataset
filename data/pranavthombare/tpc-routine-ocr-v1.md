# pranavthombare/tpc-routine-ocr-v1

## Resumen

TPC Routine OCR v1 es un modelo ONNX de 10,9 MB para reconocimiento de texto (OCR) sobre una unica linea recortada de texto impreso, disenado para ejecutarse en CPU. Lo publica el usuario pranavthombare en Hugging Face y esta orientado a documentos empresariales en ingles: referencias de factura, fechas, cantidades y precios. Funciona sin conexion una vez descargados los pesos.

El modelo parte del reconocedor movil PaddleOCR PP-OCRv4 en la distribucion ONNX de RapidOCR 1.4.4 y aplica un ajuste fino unicamente sobre la proyeccion de salida CTC (11.616 parametros), manteniendo fijos el codificador visual y el vocabulario. No es un modelo de lenguaje generativo ni un OCR de pagina completa: requiere un recorte ajustado de una linea y un detector externo para paginas enteras.

Su relevancia practica reside en el despliegue: al ser un ONNX pequeno con inferencia en CPU, se puede integrar en pipelines de procesamiento documental ligeros, sin GPU y con dependencias minimas (onnxruntime, numpy, pillow).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto con salida CTC, derivada del reconocedor movil PaddleOCR PP-OCRv4 (codificador visual fijo + proyeccion CTC ajustada) |
| Parametros totales | no disponible (solo se indica que el ajuste fino actualizo 11.616 parametros de la proyeccion de salida CTC) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a texto por linea; entrada de 48 px de alto y hasta 1600 px de ancho) |
| Tipos de cuantizacion | no disponible (se distribuye directamente en ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero `routine-v1.onnx`, 10,9 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del reconocedor movil PP-OCRv4 de PaddleOCR en su distribucion ONNX de RapidOCR 1.4.4: un codificador visual que procesa la imagen de la linea (redimensionada a 48 px de alto, en RGB convertido a BGR y normalizado a [-1, 1]) y una proyeccion de salida CTC que produce probabilidades por caracter. El ajuste fino actualizo 11.616 parametros de esa proyeccion para cubrir ASCII imprimible y la clase blank; el codificador visual y el vocabulario quedaron congelados. El alfabeto se incluye en los metadatos del ONNX.

El entrenamiento se realizo durante seis epocas sobre 3.072 lineas sinteticas de documentos empresariales renderizadas con fuentes Liberation, sin documentos de clientes ni respuestas de benchmarks. La evaluacion se hizo en CPU con 468 cadenas distintas renderizadas con fuentes DejaVu y el mismo generador de texto. La decodificacion es CTC con colapso de repeticiones (groupby sobre los indices de maxima probabilidad), tal como muestra el codigo de ejemplo de la model card. El digest SHA-256 del fichero es `db6143174aaea32e095adfc9c7e5b07cd4bac6173f6e120eed8df805ca220ccd`.

## Capacidades

- Reconocimiento de texto impreso en una linea recortada de documentos empresariales en ingles (referencias de factura, fechas, cantidades, precios).
- Devuelve probabilidades por caracter y permite decodificacion CTC propia.
- Incluye el diccionario de caracteres (alfabeto) en los metadatos del modelo ONNX.
- Inferencia en CPU sin conexion una vez descargados los pesos.
- Entrada de imagen RGB redimensionada a 48 px de alto y ancho variable (minimo 320 px, maximo 1600 px, multiplos de 32).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre: es exclusivamente un modelo de imagen a texto por linea.
- No incluye deteccion de texto: requiere un detector separado para paginas completas.

## Casos de uso

- Extraccion de campos en facturas: recortar cada linea de referencia, fecha, cantidad o precio y pasarla al modelo para obtener la cadena; su tamano (10,9 MB) y ejecucion en CPU permiten procesar lotes en servidores sin GPU.
- Digitalizacion de tickets y albaranes en entornos sin conexion: el modelo funciona offline tras la descarga y puede integrarse en aplicaciones de escritorio o dispositivos edge.
- Pipelines de contabilidad automatizada: combinar un detector de lineas con este reconocedor para volcar importes y numeros de referencia a un sistema de gestion, validando despues con reglas de negocio dado el riesgo en importes e identificadores.
- Indexacion y busqueda de archivo documental: extraer lineas de documentos escaneados para construir indices de texto y busqueda interna, usando el OCR como etapa previa a un motor de busqueda.
- Preprocesado para modelos de lenguaje: alimentar un LLM con el texto extraido de documentos estructurados (por ejemplo, para resumen de facturas) sin depender de APIs de OCR en la nube.
- Validacion de formularios impresos: reconocer lineas de campos rellenados en formularios empresariales en ingles y comparar con los datos declarados en un sistema.
- Prototipado rapido de OCR en CPU: al requerir solo onnxruntime, numpy y pillow, sirve para pruebas de concepto de reconocimiento de lineas en entornos con recursos limitados.

## Benchmarks y rendimiento

Evaluacion en CPU sobre 468 cadenas sinteticas distintas renderizadas con fuentes DejaVu y el mismo generador de texto del entrenamiento:

| Modelo | Coincidencias exactas de linea | Tasa de error por caracter |
|---|---:|---:|
| Modelo ONNX original (PP-OCRv4 mobile rec) | 348 / 468 (74,36 %) | 2,51 % |
| TPC Routine OCR v1 | 447 / 468 (95,51 %) | 0,34 % |

Estas cifras miden reconocimiento sobre recortes sinteticos y no establecen la precision sobre escaneos reales ni documentos completos.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para inferencia en CPU con ONNX Runtime (`CPUExecutionProvider`).
- GPU recomendadas: no disponible; no se documenta uso de GPU, aunque ONNX Runtime podria ejecutarlo en GPU si se dispone de un proveedor compatible.
- Cabe en cualquier equipo con CPU moderna: el fichero pesa 10,9 MB y la entrada es una imagen de 48 px de alto por hasta 1600 px de ancho.
- Opciones de despliegue: ONNX Runtime (Python, con `onnxruntime`), integrable en aplicaciones de escritorio, servidores o dispositivos edge; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card solo indica que la evaluacion se realizo en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| TPC Routine OCR v1 | OCR de linea (ONNX, CTC) | 10,9 MB | Ingles | Apache 2.0 | Ajuste fino de la proyeccion CTC de PP-OCRv4 mobile; 95,51 % de coincidencias exactas en evaluacion sintetica |
| PaddleOCR PP-OCRv4 mobile rec | OCR de linea (reconocedor movil) | no disponible en la informacion | Multilingue (segun version) | Apache 2.0 (segun proyecto PaddleOCR) | Modelo base del que deriva; 74,36 % de coincidencias exactas en la misma evaluacion sintetica |
| RapidOCR 1.4.4 ONNX | Distribucion ONNX del reconocedor PP-OCRv4 | no disponible en la informacion | no disponible | no disponible en la informacion | Paquete del que se tomo el fichero base; incluye pipeline de deteccion y reconocimiento |

## Limitaciones y advertencias

- Solo reconoce texto impreso en una linea recortada; no detecta lineas ni procesa paginas completas, por lo que necesita un detector externo.
- Entrenado y evaluado unicamente con lineas sinteticas en ingles; la precision en escaneos reales, documentos completos, manuscritos, lineas rotadas u otros idiomas no esta establecida.
- Puede emitir caracteres no ASCII heredados de su vocabulario original.
- Riesgo de error en importes e identificadores: la propia model card recomienda evaluar con documentos propios antes de confiar en la salida, especialmente en cifras y referencias.
- No es un modelo generativo: no admite instrucciones, tool calling ni razonamiento; su unica funcion es transcribir la imagen de una linea.
- Limite de ancho de entrada de 1600 px: las lineas mas largas deben dividirse en recortes mas cortos (el codigo de ejemplo lanza un error si se supera).
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos; deben revisarse los avisos de atribucion del fichero base en NOTICE.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranavthombare/tpc-routine-ocr-v1
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv4_mobile_rec
- Distribucion RapidOCR 1.4.4 ONNX: https://pypi.org/project/rapidocr-onnxruntime/1.4.4/
