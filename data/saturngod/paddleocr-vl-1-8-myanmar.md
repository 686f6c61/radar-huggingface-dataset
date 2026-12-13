# saturngod/paddleOCR-VL-1.8-myanmar

## Resumen

PaddleOCR-VL-1.8 Myanmar es un ajuste fino experimental del modelo PaddleOCR-VL-1.8 de PaddlePaddle, especializado en el reconocimiento optico de caracteres (OCR) de texto birmano (myanmar). Lo publica el desarrollador independiente saturngod bajo licencia Apache 2.0 y esta pensado exclusivamente para pruebas: el propio autor advierte de que no es apto para produccion y solo se ha validado sobre un conjunto reducido de datos.

El modelo parte de la arquitectura multimodal de PaddleOCR-VL (encoder de vision mas modelo de lenguaje) y congela el encoder visual durante el ajuste, entrenando unicamente la parte del modelo de lenguaje con 288.942 imagenes de lineas de texto birmano durante una epoca (9.029 pasos, learning rate 2e-5, precision bfloat16). El resultado es un modelo de unos 905 millones de parametros y 1,8 GB de pesos en safetensors que responde a la instruccion "OCR:" devolviendo la transcripcion del texto presente en la imagen.

Su relevancia es acotada pero concreta: el birmano es un idioma con scripts complejos y pocos recursos OCR de calidad, y este ajuste demuestra que es posible adaptar un modelo OCR-VL generico a un idioma de bajos recursos con un conjunto de datos relativamente modesto, obteniendo un 90,8 % de coincidencia exacta y un 0,47 % de CER sobre un conjunto de validacion interno. No obstante, al ser un experimento sin publicacion de benchmarks externos ni validacion en documentos reales, debe tratarse como una prueba de concepto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (encoder de vision + modelo de lenguaje), tipo PaddleOCR-VL |
| Parametros totales | 905.601.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | Birmano (my) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 1,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de PaddleOCR-VL-1.8, un sistema image-text-to-text compuesto por un encoder de vision y un modelo de lenguaje que genera la transcripcion textual a partir de la imagen. En este ajuste fino el encoder visual permanece congelado y solo se entrena la parte del modelo de lenguaje (train_mode: llm), lo que reduce el coste computacional y preserva las capacidades de representacion visual del modelo base.

El entrenamiento se realizo sobre 288.942 imagenes de lineas de texto birmano, con una sola epoca y 9.029 pasos, learning rate de 2e-5 y precision bfloat16. La entrada se formula con el prompt fijo "OCR:". No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni la composicion detallada del dataset mas alla de su naturaleza (lineas de texto sueltas). El log completo de entrenamiento esta disponible en el repositorio como `myanmar_train.json`.

## Capacidades

- Reconocimiento optico de caracteres (OCR) de texto birmano en imagenes de lineas de texto.
- Generacion de texto a partir de imagen mediante el pipeline image-text-to-text.
- Respuesta a un prompt fijo de instruccion ("OCR:") para obtener la transcripcion.
- Soporte de conversacion multimodal basica a traves de la plantilla de chat del processor.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.
- Capacidad multilingue limitada al birmano; no se indica soporte de otros idiomas.

## Casos de uso

- Digitalizacion de documentos birmanos escaneados: el modelo puede transcribir lineas de texto de imagenes para construir corpus digitales, aunque requiere preprocesado que aísle cada linea antes de la inferencia.
- Creacion de datasets OCR para idiomas de bajos recursos: sirve como generador de transcripciones preliminares que luego se revisan manualmente, aprovechando su bajo coste de ejecucion (menos de 1.000 millones de parametros).
- Prototipos de lectura de formularios y recibos en birmano: util para validar viabilidad tecnica antes de invertir en un modelo en produccion, siempre con supervision humana.
- Investigacion en adaptacion de modelos OCR-VL a nuevos idiomas: el repositorio documenta el proceso (congelar vision, entrenar LLM, prompt fijo) y puede replicarse para otros scripts.
- Extraccion de texto de capturas y fotos de pantalla en birmano: al trabajar sobre lineas de texto, encaja en imagenes de una sola linea o recortes.
- Evaluacion comparativa de pipelines OCR: sirve como linea base para medir frente a motores OCR comerciales o modelos mayores en tareas de birmano.
- Integracion en entornos de investigacion con `transformers` y GPU de consumo: su tamano (1,8 GB) permite desplegarlo en estaciones de trabajo modestas para experimentos.

## Benchmarks y rendimiento

Los unicos datos publicados son del conjunto de validacion interno del autor (pequeno y del mismo tipo que los datos de entrenamiento):

| Checkpoint | Exact match | CER |
|---|---|---|
| Antes de esta ronda | 89,9 % | 0,51 % |
| Despues de esta ronda | 90,8 % | 0,47 % |
| Despues (ignorando espacios) | 91,1 % | 0,48 % |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares en la informacion disponible. El autor advierte de que estos numeros probablemente seran inferiores en documentos del mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 905 millones de parametros ocupan aproximadamente 1,8 GB de pesos; con overhead de activaciones y procesador de imagen, se estima un uso de 3-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A100 o H100 no son necesarias pero acelerarian el throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `trust_remote_code=True` (metodo documentado). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al requerir codigo remoto y un processor especifico, la integracion en esos motores no esta garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| saturngod/paddleOCR-VL-1.8-myanmar | 905 M | No disponible | Birmano | Apache 2.0 | Ajuste experimental |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | No disponible en la informacion | No disponible | Multilingue (segun modelo base) | Segun modelo base | Modelo oficial |
| Modelos OCR especializados en birmano | No disponible | No disponible | Birmano | No disponible | No disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor indica explicitamente que es solo para pruebas y no esta listo para produccion.
- Entrenado mayoritariamente con imagenes de una sola linea de texto; no se ha probado en maquetas de pagina completa, tablas ni escritura manuscrita.
- Evaluado sobre un conjunto de validacion pequeno y del mismo tipo que los datos de entrenamiento; el rendimiento en documentos reales sera probablemente inferior.
- Riesgo de alucinacion y de errores de transcripcion en scripts birmanos complejos; requiere revision humana.
- Soporte limitado al birmano; no se documentan capacidades multilingues.
- No se documentan sesgos especificos, pero al derivar de un modelo base multilingue puede heredar sesgos de este.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la licencia del modelo base; conviene verificar las condiciones de PaddlePaddle/PaddleOCR-VL-1.8 antes de un uso comercial.
- Requiere `trust_remote_code=True` y una version de `transformers` compatible con `paddleocr_vl`; en caso contrario hay que recurrir al codigo remoto del repositorio base.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saturngod/paddleOCR-VL-1.8-myanmar
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Log de entrenamiento: https://huggingface.co/saturngod/paddleOCR-VL-1.8-myanmar/blob/main/myanmar_train.json
