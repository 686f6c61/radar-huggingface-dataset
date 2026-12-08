# sangwan001/findly-ocr-ppocrv5-latin

## Resumen

Findly PP-OCRv5 mobile Latin bundle es un repositorio espejo que empaqueta, sin modificaciones, los artefactos ONNX oficiales de PaddlePaddle correspondientes al detector de texto PP-OCRv5 mobile y al reconocedor de alfabeto latino PP-OCRv5 mobile. Lo publica el usuario sangwan001 bajo licencia Apache-2.0 y su funcion es ofrecer un paquete autocontenido listo para desplegar en entornos de inferencia ONNX, especialmente en dispositivos moviles o con recursos limitados.

No se trata de un modelo de lenguaje ni de un transformer generativo: es una pipeline OCR clasica de dos etapas (deteccion de cajas de texto y reconocimiento de caracteres) basada en redes convolucionales y CTC, distribuida en formato ONNX. El detector ocupa unos 4,8 MB y el reconocedor unos 8,0 MB, por lo que el bundle completo ronda los 13 MB, un tamano idoneo para aplicaciones moviles y edge.

Su relevancia actual radica en la ligereza y en la trazabilidad: el autor documenta hashes SHA-256 y revisiones upstream exactas, lo que facilita la verificacion de integridad en pipelines de produccion. La model card no ofrece datos de contexto, parametros, benchmarks ni idiomas soportados mas alla del alfabeto latino implicito en el reconocedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas: detector de texto y reconocedor de texto, ambos en ONNX (PP-OCRv5 mobile) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (los artefactos se distribuyen en ONNX sin indicar cuantizacion) |
| Idiomas soportados | alfabeto latino (segun el reconocedor Latin PP-OCRv5 mobile); lista concreta de idiomas no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`detector/inference.onnx`, `recognizer/inference.onnx`) con configuraciones YAML asociadas |

## Arquitectura y entrenamiento

El bundle reproduce los artefactos oficiales de PaddleOCR PP-OCRv5 en su variante mobile. La pipeline consta de un detector de texto (modelo `PP-OCRv5_mobile_det_onnx`, 4.826.518 bytes) que localiza regiones de texto en la imagen, y un reconocedor (`latin_PP-OCRv5_mobile_rec_onnx`, 8.042.023 bytes) que transcribe cada region detectada. Ambos se exportan a ONNX para inferencia portable y se acompanan de ficheros `inference.yml` con la configuracion de preprocesado, postprocesado y, en el caso del reconocedor, el diccionario completo de caracteres.

El autor no ha entrenado ni modificado pesos: se trata de una copia byte a byte de las revisiones upstream indicadas (detector en la revision `e6f4fa85...` y reconocedor en `89d3a50e...`). No se documentan en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste fino o RLHF (no aplicable en OCR). La innovacion practica del bundle es la verificabilidad: hashes SHA-256 por fichero y atribucion en `NOTICE.md`.

## Capacidades

- Deteccion de regiones de texto en imagenes (modelo detector PP-OCRv5 mobile).
- Reconocimiento optico de caracteres sobre alfabeto latino (modelo reconocedor Latin PP-OCRv5 mobile).
- Extraccion de texto en escenarios de OCR de documentos, capturas y fotografia, en formato ONNX portable.
- Ejecucion en entornos con recursos limitados gracias al tamano reducido del bundle (aprox. 13 MB en total).
- Integracion en pipelines ONNX Runtime en movil, navegador (via WebAssembly/WebGPU segun runtime) y servidor.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking: no es un modelo generativo.

## Casos de uso

- Digitalizacion de documentos en aplicaciones moviles: el bundle ONNX se integra en apps Android/iOS con ONNX Runtime Mobile para extraer texto de facturas, tickets y formularios sin conexion, gracias al reducido tamano del detector y del reconocedor.
- OCR en el navegador: despliegue con ONNX Runtime Web para leer texto de imagenes subidas por el usuario en aplicaciones web, evitando enviar datos a servidores externos.
- Escaneo de documentos en dispositivos edge: uso en Raspberry Pi u otros SBC con ONNX Runtime para digitalizar archivos en entornos sin conectividad.
- Preprocesado de pipelines de NLP: extraccion de texto de PDFs e imagenes antes de pasarlo a un modelo de lenguaje o a un sistema de busqueda, como etapa OCR previa.
- Automatizacion de archivo y gestion documental: clasificacion y extraccion de campos en lotes de imagenes escaneadas en servidores con CPU, dado el bajo coste computacional del modelo mobile.
- Lectura de matriculas, senalizacion o etiquetas en alfabeto latino: reconocimiento de texto en fotografias de campo para aplicaciones de inventario o logistica.
- Verificacion de integridad en produccion: el bundle incluye hashes SHA-256 y revisiones upstream fijas, lo que permite auditar la cadena de suministro del modelo en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de modelos ONNX de 4,8 MB y 8,0 MB, la huella de memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no especificadas; el modelo esta pensado para inferencia en CPU y entornos mobile. Cualquier GPU compatible con ONNX Runtime (por ejemplo, series RTX o A100/H100) puede ejecutarlo, pero no se documentan cifras.
- GPU de consumo: si, cabe en cualquier GPU de consumo actual e incluso en dispositivos sin GPU dedicada, dado el tamano del bundle.
- Opciones de despliegue: ONNX Runtime (incluidas variantes Mobile y Web), PaddleOCR con exportacion ONNX, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano aproximado | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Findly PP-OCRv5 mobile Latin bundle | Detector + reconocedor OCR | aprox. 13 MB (4,8 MB + 8,0 MB) | alfabeto latino | Apache-2.0 | ONNX |
| PaddleOCR PP-OCRv5 mobile (upstream) | Detector + reconocedor OCR | equivalente (mismos artefactos) | segun variante | Apache-2.0 | Paddle / ONNX |
| Tesseract OCR | Motor OCR clasico | decenas de MB con datos de idioma | multiples | Apache-2.0 | propio |
| EasyOCR | Pipeline OCR basada en deep learning | cientos de MB | multiples | Apache-2.0 | PyTorch |

La comparativa se limita a caracteristicas generales; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre el alfabeto latino; no reconoce otros sistemas de escritura salvo que se sustituya el reconocedor.
- No es un modelo de lenguaje: no genera texto libre, no razona y no soporta agentes ni tool calling.
- Riesgo de errores de reconocimiento en imagenes de baja calidad, rotadas, con ruido o con tipografias poco comunes; no se documentan tasas de error.
- No se han publicado evaluaciones de sesgo ni de robustez en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar la atribucion y el `NOTICE.md` del bundle.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.
- El bundle no incluye pesos entrenados por el autor; cualquier problema de calidad proviene de los modelos upstream de PaddlePaddle.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sangwan001/findly-ocr-ppocrv5-latin
- Detector upstream: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_onnx/tree/e6f4fa85f00e168c862bc462aebca69eef9b3d3d
- Reconocedor upstream: https://huggingface.co/PaddlePaddle/latin_PP-OCRv5_mobile_rec_onnx/tree/89d3a50e2c27e2e7cceeab0e944c25c807d5db4f
