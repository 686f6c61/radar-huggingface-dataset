# Xylolabs/PaddleOCR-VL-1.8-QC

## Resumen

Xylolabs/PaddleOCR-VL-1.8-QC es una compilacion cuantizada y empaquetada como context binaries de QNN del modelo PaddlePaddle/PaddleOCR-VL-1.8 (revision `7ce6ff8e4aac`), pensada para ejecutar OCR basado en vision-language model sobre la NPU Qualcomm Hexagon. El proyecto lo publica Xylolabs como proyecto comunitario independiente y no esta afiliado ni patrocinado por Qualcomm. Es relevante porque permite ejecutar un VLM de OCR en hardware movil y de borde (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68) sin GPU ni servidor, con un consumo de memoria del orden de 207 MB en ejecucion y alrededor de 2 GB de artefactos empaquetados en el repositorio.

El paquete contiene un codificador visual NaViT de 392x392 y un proyector en precision W8A16 que producen 196 tokens visuales tras un merge espacial 2x2, junto con un decodificador de 18 capas en W8A16 con pesos por canal, compilado en dos binarios de contexto con pesos compartidos (AR=64 y AR=1), cache KV en UINT8, LM head en W8A16 y una longitud de contexto de 1024 tokens. La licencia es Apache 2.0, heredada del modelo base PaddleOCR-VL-1.8.

La ficha del modelo publica cifras medidas en QCS6490: 1,557.7 ms para la etapa de vision, 776.4 tok/s en prefill y 30.15 tok/s en decodificacion. El modelo base PaddleOCR-VL-1.8 se orienta a parsing de documentos con mayor cobertura de idiomas y mejor precision que sus versiones 1.0, 1.5 y 1.6, segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM de tipo image-text-to-text: codificador visual NaViT (392x392) con proyector y decodificador transformer de 18 capas; empaquetado en binarios de contexto QNN con pesos compartidos AR=64 y AR=1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W8A16 en vision y decodificador (pesos por canal), LM head en W8A16, cache KV en UINT8 |
| Idiomas soportados | en, zh, multilingual (segun los metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (Qualcomm) para ONNX Runtime QNN; ejecutado mediante `onnxruntime` y `onnxruntime-qnn` |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion del PaddleOCR-VL-1.8 original, no un entrenamiento nuevo. La parte visual usa un codificador NaViT que recibe imagenes de 392x392 y, tras un merge espacial 2x2, genera 196 tokens visuales; el proyector y el codificador estan cuantizados a W8A16. El decodificador tiene 18 capas, pesos W8A16 por canal compartidos entre dos binarios de contexto (uno para prefill con AR=64 y otro para decodificacion con AR=1), cache KV en UINT8, LM head en W8A16 y una ventana de contexto de 1024 tokens. Los tamanos de los binarios son 681.0 MB para vision y 366.9 MB para texto.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones de decodificacion especulativa. La model card del paquete cuantizado menciona que la version 1.8 se entrena a partir de PaddleOCR-VL-1.6, aunque lo marca como una confirmacion pendiente en sus notas internas. El procedimiento de cuantizacion empleado (calibracion, granularidad exacta, posible uso de metodos BFP/GPTQ, dado el nombre de repo `tensix-bfp-gptq`) no esta documentado en la informacion proporcionada.

## Capacidades

- Reconocimiento optico de caracteres y parsing de documentos a partir de imagenes (pipeline image-text-to-text).
- Procesamiento de imagen con codificador NaViT a resolucion fija de 392x392 y 196 tokens visuales por imagen.
- Generacion de texto condicionada por imagen, con prompts sencillos del tipo `"OCR:"` para la tarea de extraccion de texto.
- Multilingue: soporte para ingles, chino y otros idiomas segun los metadatos (sin lista completa de idiomas disponible).
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN, con binarios de contexto precompilados.
- Modo de prefill y decodificacion separados (AR=64 / AR=1) para optimizar el throughput en la NPU.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos en dispositivos de borde: ejecutar el OCR sobre una NPU Hexagon en un terminal industrial, un lector de cobro o un dispositivo de campo para extraer texto de facturas y albaranes sin conexion a la nube, aprovechando los 207 MB de RSS medidos.
- Escaneo de carteles y etiquetas en movilidad: integrado en una aplicacion de movil o wearable con chip Qualcomm, el modelo procesa imagenes de 392x392 y devuelve texto en ingles o chino con una latencia de vision de alrededor de 1,5 s en QCS6490.
- Automatizacion de archivo y clasificacion documental: usar el modelo como primer extractor de texto y campos en un pipeline de gestion documental; los 196 tokens visuales por pagina delimitan el volumen de texto util extraible por captura.
- Kioscos de autoservicio y atencion en punto de venta: reconocimiento de DNI, tickets o formularios en local en un SoC QCS6490, con la ventaja de no enviar imagenes a servicios externos.
- Verificacion en linea de produccion: lectura de codigos, numeros de serie y etiquetas en cadenas de fabricacion donde se requiere inferencia sobre NPU y no hay GPU disponible.
- Evaluacion y prototipado de OCR en hardware Qualcomm: el repositorio incluye un script de ejecucion (`run_paddleocr_vl_qcs6490.py`) y benchmarks publicos que permiten reproducir las cifras y comparar con otras variantes en la misma plataforma.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 392x392, `ctx_len=1024`, pesos compartidos AR=64/AR=1):

| Hardware | Precision | Binarios (V + T) | Vision | Prefill | Decode | RSS / Temp |
|---|---|---:|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 V + W8A16 T | 681.0 + 366.9 MB | 1,557.7 ms | 776.4 tok/s | 30.15 tok/s | 207 MB / 46.1 °C |

No se han publicado resultados de benchmarks de calidad (por ejemplo, MMLU, DocVQA o similares) en la informacion disponible; las unicas cifras son las de latencia, throughput y recursos en la NPU citada.

## Requisitos de hardware

- VRAM/RAM: el benchmark reporta 207 MB de RSS en ejecucion en la NPU QCS6490; el repositorio ocupa 2.5 GB por los binarios de vision y texto.
- Hardware objetivo: NPU Qualcomm Hexagon (medido en Hexagon HTP v68, SoC QCS6490 DragonWing). No se declara compatibilidad con GPU NVIDIA, AMD ni Apple.
- GPU de consumo: no aplica; los binarios QNN no estan pensados para GPU de consumo. Para ejecutar el modelo base PaddleOCR-VL-1.8 en GPU habria que acudir a la version original del repositorio PaddlePaddle.
- Opciones de despliegue: ONNX Runtime con el proveedor de ejecucion QNN (`onnxruntime-qnn`), en el binario de contexto QNN. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: vision 1,557.7 ms, prefill 776.4 tok/s y decode 30.15 tok/s en QCS6490.
- Dependencias de ejecucion: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `pillow`, `tokenizers<1` y `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/PaddleOCR-VL-1.8-QC | no disponible (18 capas en el decodificador) | 1024 tokens | QNN context binaries (Hexagon NPU) | Apache 2.0 | Hub de Hugging Face y guia Model Zoo de Xylolabs |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | no disponible en la informacion facilitada | no disponible | Pesos originales (no especificados aqui) | Apache 2.0 | PaddlePaddle Hub |
| PaddleOCR-VL 1.0 / 1.5 / 1.6 (citados en la card) | no disponible | no disponible | Pesos originales | Apache 2.0 | PaddlePaddle Hub |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de parametros ni de contexto de las versiones anteriores, por lo que cualquier comparacion de rendimiento entre ellas no puede cuantificarse con la informacion disponible.

## Limitaciones y advertencias

- Contexto corto: `ctx_len=1024` tokens limita la cantidad de texto que se puede generar en una sola llamada; paginas con mucho texto pueden requerir troceado.
- Resolucion fija: el codificador visual trabaja a 392x392 y produce 196 tokens visuales, lo que limita el detalle disponible para tipografias muy pequenas o imagenes densas.
- Alucinacion: como todo VLM de OCR, puede generar caracteres o palabras no presentes en la imagen; no hay en la informacion disponible una evaluacion de tasa de error ni de fidelidad.
- Idiomas: los metadatos declaran en, zh y multilingual, pero no se detalla la lista completa de idiomas ni la calidad por idioma. No hay confirmacion de soporte de espanol.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Licencia: Apache 2.0, con obligaciones de incluir aviso de licencia y NOTICE; el proyecto base tambien es Apache 2.0. Debe conservarse la atribucion a PaddlePaddle.
- Marcas y soporte: proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; no hay garantia de soporte oficial.
- Notas de la propia card: quedan confirmaciones pendientes sobre la cadena de licencia (`apache-2.0` frente a "Apache License 2.0") y sobre el modelo base exacto del entrenamiento de 1.8 (1.6 segun el paper). Conviene verificar antes de usarlo en produccion.
- Estado de publicacion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta (creado el 2026-12-20, actualizado el 2026-12-22), lo que indica una publicacion muy reciente y no validada de forma amplia.
- Fuera del hardware objetivo: sin NPU Hexagon no hay ruta de ejecucion documentada para estos binarios.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-QC
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Revision del modelo base citada en la card: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8/tree/7ce6ff8e4aac
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/paddleocr-vl-1.8-qc/
- Repositorio de benchmarks NPU de Xylolabs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia en la card (assets y metodologia de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper citado en los metadatos (arXiv:2612.04209): https://arxiv.org/abs/2612.04209
