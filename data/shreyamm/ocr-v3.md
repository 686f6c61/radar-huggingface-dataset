# shreyamm/ocr-v3

## Resumen

shreyamm/ocr-v3 es un modelo de reconocimiento optico de caracteres (OCR) especializado en lineas de texto impreso, desarrollado por el usuario shreyamm como un ajuste fino (fine-tuning) del modelo microsoft/trocr-base-printed. Se enmarca en la familia TrOCR (Transformer-based Optical Character Recognition) de Microsoft, que combina un codificador de vision con un decodificador de texto en una arquitectura vision-encoder-decoder. El modelo resuelve la tarea de transcribir imagenes de lineas de texto a cadenas de caracteres, un problema clasico en digitalizacion de documentos, facturas y formularios.

Con 333.921.792 parametros y un tamano de repositorio de 1.3 GB, se trata de un modelo de escala media pensado para inferencia en entornos con recursos moderados. El ajuste se realizo sobre un dataset OCR personalizado (custom-ocr-dataset) durante 7 epocas, alcanzando un Character Error Rate (CER) de aproximadamente 0,0139, lo que indica una tasa de error por caracter inferior al 1,4 por ciento en el conjunto de evaluacion reportado por el autor.

El modelo es relevante para desarrolladores que necesitan un OCR ligero y de codigo abierto con licencia Apache 2.0, sin las restricciones de servicios en la nube ni de modelos propietarios. Su naturaleza de ajuste sobre TrOCR lo hace adecuado para dominios especificos de texto impreso, aunque su alcance queda limitado a la transcripcion de lineas y no a la comprension de documentos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR: codificador de vision + decodificador de texto transformer) |
| Parametros totales | 333.921.792 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el decodificador genera secuencias de texto; no se especifica maximo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (el modelo base es de texto impreso, principalmente ingles; no se declara multilinguismo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR de Microsoft, un esquema vision-encoder-decoder en el que un codificador de vision procesa la imagen de la linea de texto y un decodificador autorregresivo transformer genera la secuencia de caracteres correspondiente. El modelo base microsoft/trocr-base-printed esta preentrenado para reconocimiento de texto impreso, y shreyamm/ocr-v3 lo ajusta sobre un dataset OCR personalizado (custom-ocr-dataset) no descrito en detalle en la model card.

Los hiperparametros de entrenamiento reportados son: learning rate de 1,5078922700531405e-05, batch size de 16, 7 epocas, warmup ratio de 0,14813004670666596, weight decay de 0,017176551931326833, num beams de 2 y length penalty de 1,3612823161368288. La metrica de evaluacion es el Character Error Rate (CER), con un valor de 0,01394585726004922. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente a OCR).

## Capacidades

- Reconocimiento optico de caracteres sobre imagenes de lineas de texto impreso, devolviendo la transcripcion como cadena de texto.
- Procesamiento de imagenes en formato RGB, con gestion de transparencia mediante composicion sobre fondo blanco (segun el ejemplo de uso de la model card).
- Generacion autorregresiva con busqueda por beams (num beams configurable, valor reportado de 2).
- Ajuste especifico sobre un dataset OCR personalizado, lo que puede aportar mejoras en el dominio de dicho dataset frente al modelo base.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision mas alla de OCR, audio ni modo de pensamiento.
- Capacidades multilingues no declaradas.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede transcribir lineas de texto impreso de documentos escaneados, integrandose en un pipeline de extraccion previo a un parser de campos estructurados. Su CER bajo (0,0139) reduce errores en numeros y codigos.
- Procesamiento de formularios en papel: tras un paso de deteccion de lineas de texto, el modelo transcribe cada linea, facilitando la conversion de formularios fisicos a datos digitales en entornos administrativos.
- Lectura de tickets y comprobantes: adecuado para extraer lineas de texto de imagenes de tickets de compra, donde el texto impreso es el formato dominante y el volumen de inferencia puede ser alto con un modelo de 334M de parametros.
- Indexacion de archivos escaneados: para bibliotecas digitales o archivos historicos con texto impreso, el modelo permite generar capas de texto buscable sobre imagenes de lineas, habilitando busqueda full-text.
- Preprocesamiento para pipelines de NLP: la transcripcion OCR puede alimentar modelos de lenguaje o sistemas de extraccion de informacion, actuando como primer eslabon en la cadena de procesamiento documental.
- Automatizacion de entrada de datos en entornos con recursos limitados: al ser un modelo de 334M de parametros con licencia Apache 2.0, puede desplegarse en infraestructura propia sin coste por llamada, adecuado para pymes o proyectos con presupuesto ajustado.
- Verificacion de calidad en impresion: comparar la transcripcion OCR de una prueba de impresion con el texto original para detectar defectos de impresion o caracteres mal formados.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| CER (Character Error Rate) | 0,01394585726004922 | Conjunto de evaluacion del autor (no especificado) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado es el CER sobre el conjunto de evaluacion del autor, cuya composicion y tamano no se detallan, por lo que no es directamente comparable con otros modelos sin esa informacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 333,9M de parametros en precision FP32, los pesos ocupan aproximadamente 1,34 GB; en FP16, unos 0,67 GB. Sumando activaciones y memoria del procesador de vision, se estima un uso de VRAM de entre 2 y 4 GB en FP32 y de 1,5 a 2,5 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como NVIDIA GTX 1650, RTX 3050, RTX 4060, T4, V100, A100 o H100. Para alto throughput, se recomiendan T4 o A100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 4 GB o mas de VRAM (RTX 3060, RTX 4070, etc.), e incluso en CPU para volumentes moderados.
- Opciones de despliegue: transformers (VisionEncoderDecoderModel y TrOCRProcessor), con posibilidad de exportacion a ONNX o TorchScript para optimizacion. No se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, dado que es un modelo vision-encoder-decoder y no un LLM de texto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shreyamm/ocr-v3 | 333,9M | No disponible | 0,0139 (conjunto propio) | Apache 2.0 | Hugging Face |
| microsoft/trocr-base-printed | ~334M | No disponible | No disponible en esta ficha | MIT (modelo base de Microsoft) | Hugging Face |
| microsoft/trocr-large-printed | ~558M | No disponible | No disponible en esta ficha | MIT | Hugging Face |
| EasyOCR (modelos propios) | Variable | No aplica | No disponible | Apache 2.0 | GitHub / pip |

La comparacion directa con alternativas es limitada porque no se dispone de resultados de benchmarks estandar en la informacion proporcionada. El modelo base microsoft/trocr-base-printed es la referencia natural, y el ajuste de shreyamm reporta un CER de 0,0139 sobre su propio conjunto, sin que se pueda verificar la mejora frente al base sin datos comparables.

## Limitaciones y advertencias

- El modelo esta especializado en lineas de texto impreso; no esta disenado para texto manuscrito, documentos completos con layout complejo ni comprension semantica del contenido.
- El CER reportado (0,0139) corresponde a un conjunto de evaluacion no descrito; no hay garantia de que se generalice a otros dominios, idiomas o calidades de imagen.
- No se declaran idiomas soportados; el modelo base esta orientado a texto impreso en ingles, por lo que el rendimiento en otros idiomas es incierto.
- Riesgo de alucinacion: como modelo generativo autorregresivo, puede producir caracteres o palabras que no estan en la imagen, especialmente con imagenes de baja calidad o ruido.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes en Hugging Face, lo que sugiere ausencia de validacion comunitaria.
- No se documenta el dataset de entrenamiento (custom-ocr-dataset), por lo que se desconocen posibles sesgos en la distribucion de texto, tipografias o idiomas.
- El ejemplo de uso de la model card contiene codigo redundante (carga la imagen dos veces y usa una variable image_path no definida), lo que puede requerir correccion por parte del desarrollador.
- No apto para OCR de documentos completos sin un paso previo de deteccion y segmentacion de lineas de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreyamm/ocr-v3
- Modelo base: https://huggingface.co/microsoft/trocr-base-printed
- Repositorio TrOCR (Microsoft): https://github.com/microsoft/unilm/tree/master/trocr
- Documentacion de transformers (VisionEncoderDecoderModel): https://huggingface.co/docs/transformers/model_doc/vision-encoder-decoder
- Documentacion de transformers (TrOCR): https://huggingface.co/docs/transformers/model_doc/trocr
