# TechieeVrund/gujarati-ocr-gemma4-31b-lora

## Resumen

El repositorio `TechieeVrund/gujarati-ocr-gemma4-31b-lora` contiene un adaptador LoRA (PEFT) entrenado sobre el modelo multimodal `unsloth/gemma-4-31B-it` para una tarea muy concreta: transcribir lineas cortas de texto manuscrito en guyaratí a partir de imagenes recortadas. No es un checkpoint fusionado de 31B, sino unicamente los pesos del adaptador (267,2 millones de parametros entrenables, un 0,85 % del total del modelo base), que deben cargarse encima del modelo original.

El modelo resuelve un problema de nicho: el reconocimiento optico de caracteres (OCR) de escritura manual en guyaratí, un idioma con relativamente pocos recursos y para el que los modelos generalistas suelen fallar. El adaptador se entreno con 848 recortes etiquetados de forma privada y se evalua con una metrica de coincidencia exacta del 28,2 % frente al 0,0 % del modelo base sin adaptador, lo que demuestra que la especializacion es efectiva aunque el rendimiento absoluto sigue siendo modesto.

Es relevante ahora porque muestra un patron de bajo coste (entrenamiento LoRA en 2x Tesla T4 durante 8,5 horas con Unsloth) para adaptar modelos de vision-lenguaje de gran tamano a tareas OCR de idiomas de bajos recursos, sin necesidad de reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Gemma 4 31B Instruct (vision-lenguaje) |
| Parametros totales | 31.540.320.304 en el modelo base; 267.233.792 entrenables en el adaptador (0,85 %) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (max sequence length de entrenamiento: 1024) |
| Tipos de cuantizacion | Carga del modelo base en 4 bits (bitsandbytes) durante entrenamiento e inferencia; no se detallan otras |
| Idiomas soportados | Guyaratí (`gu`) para la tarea OCR; el modelo base Gemma 4 soporta multiples idiomas, pero el adaptador solo se entreno para guyaratí |
| Licencia | Gemma (licencia de la familia Gemma de Google) |
| Formato de pesos | PEFT/safetensors (adaptador LoRA); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `unsloth/gemma-4-31B-it`, un transformer multimodal de 31.540 millones de parametros que procesa imagenes y texto. El LoRA se aplico a las capas de vision, las capas de lenguaje, la atencion y el MLP. La configuracion de LoRA es: rango `r=32`, `lora_alpha=64`, `lora_dropout=0.05`, `bias=none`. El entrenamiento se realizo con Unsloth 2026.11.6 y TRL `SFTTrainer` en Kaggle con 2x Tesla T4 y `device_map="balanced"`, cargando el modelo base en 4 bits. Se entrenaron 3 epocas (147 pasos) con batch size efectivo 8 (gradient accumulation 8), learning rate 1e-4, scheduler lineal con 10 pasos de warmup, optimizador `adamw_8bit`, weight decay 0.001, semilla 3407 y precision float32 (las T4 no soportan bf16 y Unsloth rechazo float16 para Gemma 4). El tiempo total de entrenamiento fue de 8 horas y 27 minutos.

Los datos provienen de recortes etiquetados de forma privada (no publicados en el repositorio): 848 para entrenamiento, 138 para validacion y 105 para test, total 1091. Los recortes casi duplicados se agruparon mediante hash perceptual (`imagehash.phash`, distancia de Hamming <= 4) para evitar fugas entre particiones, y se uso `GroupShuffleSplit` con `random_state=42` para separar el 80 % de entrenamiento y dividir el 20 % restante en validacion y test. Cada ejemplo es una conversacion de un turno con la instruccion fija "Transcribe the Gujarati text in this image." y la etiqueta en guyaratí como respuesta. El preprocesado aplicado tanto en entrenamiento como en evaluacion consiste en escala de grises, CLAHE (`clipLimit=2.0`, mosaico 4x4), umbral adaptativo gaussiano (bloque 25, C=15) y guardado en RGB, con reescalado a altura 96 px. No se menciona RLHF ni DPO.

## Capacidades

- Transcripcion OCR de lineas cortas de texto manuscrito en guyaratí a partir de imagenes recortadas.
- Procesamiento de entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Generacion de texto en guyaratí como salida del OCR, conservando saltos de linea de la anotacion.
- Funciona con un unico prompt fijo: "Transcribe the Gujarati text in this image."
- Capacidad conversacional heredada del modelo base Gemma 4 Instruct (formato chat con `apply_chat_template`).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso especifico para el adaptador.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Digitalizacion de notas manuscritas en guyaratí: el adaptador transcribe lineas cortas recortadas de cuadernos o formularios, util para archivar documentos historicos o personales en formato texto.
- Extraccion de campos en formularios manuscritos: tras segmentar un formulario en lineas o celdas, cada recorte se pasa al modelo con el prompt fijo para obtener el texto de cada campo.
- Construccion de corpus etiquetados para idiomas de bajos recursos: el OCR puede acelerar la anotacion de grandes volumenes de texto manuscrito en guyaratí que luego alimenten otros modelos.
- Verificacion de direcciones o nombres en logistica: transcripcion de lineas manuscritas en etiquetas o albaranes en guyaratí para su cotejo con bases de datos.
- Asistencia a la transcripcion en entornos educativos: apoyo a la correccion de ejercicios manuscritos en guyaratí, con revision humana posterior dada la tasa de error.
- Prototipado de pipelines OCR multilingues: como componente especializado dentro de un sistema mayor que detecte el idioma y derive las lineas en guyaratí a este adaptador.
- Investigacion en adaptacion LoRA de modelos de vision-lenguaje: el repositorio sirve como referencia reproducible de entrenamiento de bajo coste en 2x T4 con Unsloth para tareas OCR.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion (49 recortes) con decodificacion greedy (`do_sample=False`, `max_new_tokens=128`) y el mismo preprocesado de entrenamiento. La columna "base" es el mismo checkpoint con el adaptador desactivado.

| Modelo | CER | WER | Exact match |
| --- | ---: | ---: | ---: |
| Este adaptador | 0.328 | 0.553 | 0.282 |
| Gemma 4 31B IT base | 9.520 | 8.873 | 0.000 |

El autor advierte que el CER y el WER del modelo base no son tasas de error OCR reales: sin el adaptador, Gemma responde con prosa en ingles en lugar de emitir la linea en guyaratí, por lo que `jiwer` compara una cadena larga en ingles con una etiqueta corta en guyaratí. La comparacion directa es la coincidencia exacta (0.000 frente a 0.282; el texto del README menciona tambien 0.490 en una frase, dato inconsistente con la tabla). Existe un split de test de 49 recortes reservado que no se evaluo en esta ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 31.540 millones de parametros; en 4 bits ocupa aproximadamente 16-18 GB solo en pesos, mas overhead de activaciones y del adaptador. En fp16/bf16 requeriria del orden de 63 GB, lo que excede cualquier GPU consumer.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en precision completa o 8 bits; en 4 bits puede ejecutarse en una RTX 4090 (24 GB) o A6000 (48 GB) con margen ajustado.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) cargando en 4 bits; no en GPUs de 12-16 GB.
- Opciones de despliegue: el codigo de ejemplo usa `unsloth.FastVisionModel` con `load_in_4bit=True`; tambien es viable cargar el adaptador PEFT sobre el modelo base con `transformers` y `peft`, o servir con vLLM si soporta el modelo base Gemma 4 multimodal. No se documentan otras opciones como llama.cpp u Ollama para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de otros modelos OCR de guyaratí en la informacion proporcionada. La unica comparacion disponible es frente al modelo base sin adaptador (ver seccion de benchmarks). Como referencia estructural:

| Modelo | Parametros | Contexto | Exact match (validacion) | Licencia | Disponibilidad |
| --- | --- | --- | ---: | --- | --- |
| Este adaptador (LoRA sobre Gemma 4 31B IT) | 31,5B base + 267M adaptador | No disponible | 0.282 | Gemma | Hugging Face (adaptador PEFT) |
| Gemma 4 31B IT base (sin adaptador) | 31,5B | No disponible | 0.000 | Gemma | Hugging Face |
| Otros modelos OCR de guyaratí | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador esta disenado para un unico prompt ("Transcribe the Gujarati text in this image."); usarlo con otras instrucciones puede degradar la calidad.
- No es un OCR generalista de guyaratí: solo se entreno con recortes de lineas o bloques pequenos, no con paginas completas.
- El preprocesado de la imagen debe coincidir exactamente con el de entrenamiento (escala de grises, CLAHE, umbral adaptativo, reescalado a 96 px de altura); cualquier desviacion afecta al rendimiento.
- La coincidencia exacta del 28,2 % y un CER de 0,328 implican una tasa de error alta para uso en produccion sin revision humana.
- El conjunto de datos de entrenamiento es privado y no se publica, lo que limita la reproducibilidad completa del entrenamiento.
- El modelo base se distribuye bajo la licencia Gemma de Google, con las restricciones de uso comercial que dicha licencia impone; el adaptador hereda esas condiciones.
- El adaptador solo cubre guyaratí; el modelo base puede responder en otros idiomas, pero no se ha validado para OCR en ellos.
- Al ser un adaptador PEFT, no puede desplegarse de forma autonoma: requiere cargar el modelo base `unsloth/gemma-4-31B-it` de 31,5B parametros.
- El autor indica que no se han evaluado datos de test en esta ejecucion, por lo que el rendimiento en datos no vistos puede diferir del de validacion.
- El repositorio tiene muy pocas descargas (59) y likes (1), por lo que no hay evidencia externa de robustez en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TechieeVrund/gujarati-ocr-gemma4-31b-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-31B-it
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
