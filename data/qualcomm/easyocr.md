# qualcomm/EasyOCR

## Resumen

EasyOCR es un modelo de reconocimiento optico de caracteres (OCR) publicado por Qualcomm en su repositorio de Hugging Face (qualcomm/EasyOCR), consistente en una exportacion optimizada del conocido proyecto open source EasyOCR de JaidedAI para su despliegue en dispositivos con chipsets Qualcomm (Snapdragon, Dragonwing y QCS). El modelo realiza la tarea de image-to-text: detecta regiones de texto en una imagen y las transcribe a texto, con soporte declarado de mas de 80 idiomas y los principales sistemas de escritura.

Tecnicamente no es un unico modelo, sino una pipeline de dos componentes: un detector con 20,8 millones de parametros (checkpoint easyocr-small-stage1, 79,2 MB en float) y un reconocedor con 3,84 millones de parametros (14,7 MB en float). La entrada se procesa a una resolucion de 608x800. El repositorio ocupa 4,9 GB e incluye artefactos pre-exportados en ONNX, QNN_DLC y TFLITE, tanto en precision float como cuantizados w8a8.

Su relevancia radica en que permite ejecutar OCR en el NPU de dispositivos moviles y de borde con latencias de milisegundos (entre 4,8 y 77,4 ms segun chipset y precision), lo que habilita casos de uso en tiempo real sin depender de la nube. La licencia es Apache 2.0, lo que facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR en dos etapas: detector de texto (20,8M parametros) y reconocedor de texto (3,84M parametros); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 24,64M (20,8M detector + 3,84M reconocedor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje); resolucion de entrada 608x800 |
| Tipos de cuantizacion | float y w8a8 (int8 pesos y activaciones) |
| Idiomas soportados | 80+ idiomas y principales sistemas de escritura (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (artefactos pre-exportados); libreria PyTorch |

## Arquitectura y entrenamiento

El modelo es una pipeline de vision por computador en dos etapas. El detector localiza las regiones de texto en la imagen de entrada (resolucion 608x800) y el reconocedor transcribe cada region detectada a caracteres. Los tamanos son reducidos: 20,8M parametros el detector y 3,84M el reconocedor, con pesos en float de 79,2 MB y 14,7 MB respectivamente. Esta basado en la implementacion de EasyOCR de JaidedAI, aunque la informacion disponible no detalla la arquitectura interna exacta (por ejemplo, si emplea CRAFT para deteccion o CRNN para reconocimiento).

No se proporcionan en la informacion disponible datos sobre el dataset de entrenamiento, numero de tokens, composicion, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La innovacion principal del repositorio de Qualcomm no es arquitectonica sino de despliegue: la exportacion y compilacion de los modelos mediante Qualcomm AI Hub Workbench para ejecutarse en el NPU de chipsets Snapdragon y Dragonwing, con cuantizacion w8a8 que reduce la latencia aproximadamente a un tercio respecto a float.

## Capacidades

- Deteccion y reconocimiento de texto en imagenes (image-to-text).
- Soporte de mas de 80 idiomas y los principales sistemas de escritura, segun la model card.
- Ejecucion en NPU de dispositivos Qualcomm con latencias de milisegundos.
- Exportacion con configuraciones personalizadas (pesos fine-tuned, formas de entrada personalizadas, dispositivo y runtime objetivo) mediante la libreria Qualcomm AI Hub Models.
- Compatibilidad con multiples runtimes: ONNX Runtime, QNN_DLC y TFLITE.
- No dispone de generacion de texto, razonamiento, tool calling, agentes ni capacidades multimodales mas alla del OCR.

## Casos de uso

- Digitalizacion de documentos en movil: el modelo detecta y transcribe texto de facturas, recibos o formularios capturados con la camara, ejecutandose en el NPU del telefono con latencias de 5 a 65 ms segun chipset, lo que permite procesar en tiempo real sin conexion.
- Traduccion de carteles y menus en tiempo real: al soportar 80+ idiomas, puede integrarse en aplicaciones de camara que extraen el texto de la escena y lo pasan a un motor de traduccion local.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de texto impreso (etiquetas, libros, senales) en dispositivos de borde con Snapdragon, aprovechando la baja latencia del detector cuantizado w8a8 (4,8-16,6 ms).
- Automatizacion de entrada de datos en logistica: lectura de etiquetas de envio y codigos en dispositivos industriales con chipsets Dragonwing o QCS, donde la inferencia en NPU evita el envio de imagenes a la nube.
- Kioscos y terminales de autoservicio: extraccion de texto de documentos de identidad o tickets en terminales con Qualcomm QCS8450 o Dragonwing IQ-8275, con tiempos de inferencia de 14 a 77 ms.
- Procesamiento documental en el borde para banca o seguros: captura y transcripcion de formularios en dispositivos corporativos, manteniendo los datos en el dispositivo gracias a la ejecucion local.
- Integracion en pipelines de vision existentes: al exportarse a ONNX, puede incorporarse en aplicaciones de escritorio o servidor con ONNX Runtime 1.30.0, no solo en movil.

## Benchmarks y rendimiento

La model card proporciona metricas de rendimiento por dispositivo (tiempo de inferencia y memoria pico) para el detector, no resultados de benchmarks de precision (como MMLU o similares, que no aplican a un modelo OCR). Se muestran los datos destacados:

| Modelo | Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|---|
| detector | ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 13,561 | 0 - 156 | NPU |
| detector | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 15,843 | 5 - 166 | NPU |
| detector | ONNX | float | Snapdragon 8 Elite For Galaxy | 22,175 | 2 - 158 | NPU |
| detector | ONNX | float | Snapdragon X2 Elite | 19,449 | 9 - 9 | NPU |
| detector | ONNX | float | Snapdragon X Elite | 35,995 | 35 - 35 | NPU |
| detector | ONNX | float | Snapdragon 8 Gen 3 Mobile | 26,464 | 8 - 232 | NPU |
| detector | ONNX | float | Snapdragon 8 Gen 1 Mobile | 65,115 | 1 - 230 | NPU |
| detector | ONNX | float | Dragonwing IQ-8275 | 77,448 | 2 - 12 | NPU |
| detector | ONNX | w8a8 | Snapdragon 8 Elite Extreme Gen 6 Mobile | 4,778 | 2 - 159 | NPU |
| detector | ONNX | w8a8 | Snapdragon 8 Elite Gen 5 For Galaxy | 5,453 | 2 - 163 | NPU |
| detector | ONNX | w8a8 | Snapdragon 8 Elite For Galaxy | 7,241 | 2 - 160 | NPU |
| detector | ONNX | w8a8 | Snapdragon X2 Elite | 6,715 | 1 - 1 | NPU |
| detector | ONNX | w8a8 | Snapdragon 8 Gen 3 Mobile | 9,627 | 2 - 212 | NPU |
| detector | ONNX | w8a8 | Snapdragon 8 Gen 1 Mobile | 16,564 | 2 - 213 | NPU |
| detector | ONNX | w8a8 | Dragonwing IQ-8275 | 14,481 | 1 - 11 | NPU |

La cuantizacion w8a8 reduce el tiempo de inferencia del detector aproximadamente a un tercio respecto a float en todos los chipsets mostrados. No se han publicado resultados de metricas de precision (por ejemplo, exactitud de reconocimiento) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el detector en float ocupa 79,2 MB y el reconocedor 14,7 MB; la memoria pico medida en NPU varia entre 0 y 232 MB segun chipset y precision.
- GPU recomendadas: el modelo esta optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Elite Gen 5/Gen 6, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275, QCS8450, QCS8550, entre otros). No se proporcionan requisitos para GPU NVIDIA o AMD.
- Cabe en dispositivos moviles y de borde con NPU Qualcomm; no se indica compatibilidad con GPU de consumo.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC) y TFLITE, con artefactos pre-exportados para runtime universal; exportacion personalizada mediante la libreria Qualcomm AI Hub Models.
- Latencia estimada: 4,8 a 77,4 ms para el detector segun chipset y precision (w8a8 frente a float); no se proporciona throughput del reconocedor ni del pipeline completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qualcomm/EasyOCR | 24,64M (detector + reconocedor) | Entrada 608x800; 80+ idiomas | Inferencia en NPU de 4,8 a 77,4 ms (detector) | Apache 2.0 | Hugging Face, Qualcomm AI Hub |
| EasyOCR (JaidedAI) | No disponible en la informacion | No disponible | No disponible | Apache 2.0 | GitHub, PyPI |
| Alternativas OCR (Tesseract, PaddleOCR) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la disponibilidad y licencia.

## Limitaciones y advertencias

- La informacion disponible no detalla sesgos conocidos del modelo; al ser un modelo OCR, los sesgos se relacionarian con el rendimiento desigual entre idiomas y sistemas de escritura, pero no se cuantifican.
- Riesgo de errores de reconocimiento en imagenes de baja calidad, texto manuscrito o fuentes inusuales; no se publican tasas de error en la informacion disponible.
- La resolucion de entrada esta fijada en 608x800 para los artefactos pre-exportados; aunque se puede exportar con formas personalizadas, el rendimiento en otras resoluciones no esta documentado.
- El soporte de 80+ idiomas se declara en la model card, pero no se especifica el nivel de precision por idioma.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de EasyOCR (JaidedAI), cuya licencia tambien es Apache 2.0; conviene verificar los terminos de los modelos preentrenados originales.
- Los artefactos estan optimizados para hardware Qualcomm; su uso en otros aceleradores requeriria reexportacion y no se garantiza el rendimiento mostrado.
- El repositorio ocupa 4,9 GB, lo que puede ser excesivo para entornos con almacenamiento limitado.
- No se proporcionan datos de entrenamiento ni de evaluacion de robustez, lo que dificulta auditar el comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EasyOCR
- EasyOCR en Qualcomm AI Hub: https://aihub.qualcomm.com/models/easyocr
- Repositorio Qualcomm AI Hub Models (EasyOCR): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/easyocr
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion original de EasyOCR (JaidedAI): https://github.com/JaidedAI/EasyOCR
- Web de Qualcomm: https://www.qualcomm.com/
