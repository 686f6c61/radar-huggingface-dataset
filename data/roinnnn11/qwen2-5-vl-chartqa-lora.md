# Roinnnn11/qwen2.5-vl-chartqa-lora

## Resumen

qwen2.5-vl-chartqa-lora es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario Roinnnn11 sobre el modelo base Qwen2.5-VL-7B-Instruct de Alibaba Cloud. Su proposito es especializar un modelo vision-lenguaje de proposito general en la comprension de graficos y la respuesta a preguntas sobre ellos (chart question answering), tarea en la que los modelos generalistas suelen fallar al extraer valores numericos, tendencias y etiquetas con precision.

El adaptador se ha entrenado sobre el dataset ChartQA (ahmed-masry/ChartQA), un benchmark de referencia para razonamiento visual sobre graficos que combina preguntas de tipo extractivo, numerico y de razonamiento. Al tratarse de un adaptador PEFT de rango bajo (r=4) sobre los modulos q_proj y v_proj, el incremento de almacenamiento es minimo (4,9 MB) y puede fusionarse con el modelo base para obtener un checkpoint denso de 7B parametros listo para inferencia.

La relevancia de esta ficha radica en que ejemplifica el patron habitual de especializacion barata de modelos VLM open source: en lugar de reentrenar un modelo multimodal completo, se aplica un LoRA sobre las proyecciones de atencion para desplazar el comportamiento del modelo hacia un dominio concreto. El resultado es un artefacto ligero, con licencia Apache 2.0 heredada del modelo base, orientado exclusivamente a ingles y a la tarea de lectura de graficos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen2.5-VL (vision-lenguaje) |
| Parametros totales | No disponible (adaptador LoRA de 4,9 MB; el modelo base Qwen2.5-VL-7B-Instruct tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-VL-7B-Instruct soporta contexto largo, pero el adaptador se entreno con max sequence length de 800) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors BF16; el modelo base admite cuantizaciones habituales como 4-bit/8-bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un codificador visual con un decoder de lenguaje. El LoRA se inserta unicamente en las proyecciones q_proj y v_proj de la atencion, con rango r=4, alpha=16 y dropout 0,05. Esta configuracion de rango bajo limita el numero de parametros entrenables y actua como regularizacion implicita, lo que resulta adecuado para una tarea estrecha como la lectura de graficos.

El entrenamiento se realizo sobre el dataset ChartQA durante 4 epocas, con batch size efectivo de 16 (1 x 16 de acumulacion de gradientes), learning rate constante de 2e-4, optimizador AdamW fusionado y precision mixta BF16. La longitud maxima de secuencia fue de 800 tokens. El proceso completo consto de 6.624 pasos y duro aproximadamente 15 horas, a una velocidad de 1,94 muestras por segundo. La perdida de entrenamiento descendio de 3,8226 a 0,0465 (minimo 0,0090, media 0,0660), mientras que la perdida de validacion paso de 0,0824 a 0,0976 (minimo 0,0806, media 0,0897), lo que sugiere un cierto desacoplamiento entre train y validacion que conviene vigilar como posible indicio de sobreajuste. No se documenta el uso de RLHF ni DPO; el ajuste es supervisado sobre pares imagen-pregunta-respuesta.

## Capacidades

- Respuesta a preguntas sobre imagenes de graficos (barras, lineas, sectores, etc.), con extraccion de valores numericos y categorias.
- Identificacion de tendencias, maximos, minimos y comparaciones entre series representadas en el grafico.
- Extraccion de texto de etiquetas, leyendas y ejes del grafico.
- Generacion de respuestas concisas (una palabra, un numero o una frase corta), segun el prompt de sistema incluido en la model card.
- Conversacion multimodal de un solo turno orientada a la tarea; el formato es image-text-to-text.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking.

## Casos de uso

- Extraccion automatizada de KPIs desde dashboards: dado un grafico exportado como imagen, el modelo devuelve el valor de una metrica concreta, lo que permite poblar hojas de calculo o bases de datos sin intervencion manual.
- Analisis de informes financieros: lectura de graficos de ingresos, margenes o cuotas de mercado en PDFs renderizados a imagen para responder preguntas puntuales sobre cifras trimestrales.
- Verificacion de graficos en publicaciones: comprobacion automatica de que el valor citado en el texto coincide con el representado en la figura adjunta.
- Investigacion academica y periodismo de datos: extraccion rapida de series temporales de graficos publicados para su posterior analisis estadistico.
- Generacion de resumenes de paneles de control: a partir de una captura de pantalla con varios graficos, obtener respuestas breves sobre el estado de cada metrica.
- Evaluacion comparativa de modelos VLM: uso del adaptador como referencia especializada en ChartQA para medir la brecha entre modelos generalistas y especializados en una tarea concreta.
- Sistemas de accesibilidad: descripcion breve y cuantitativa del contenido de un grafico para usuarios que no pueden verlo, con respuestas acotadas a la pregunta formulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente aporta ejemplos cualitativos de predicciones sobre muestras, sin metricas agregadas sobre el conjunto de test de ChartQA:

| Ground truth | Prediccion del modelo | Coincidencia |
|---|---|---|
| 2 | 2 | Exacta |
| 91.5 | 91.56 | Aproximada |
| Access music through copyright infringement | Access music through copyright infringement | Exacta |
| 36.6 | 36.5 | Aproximada |
| 0.4 | 0.4 | Exacta |

La model card afirma una precision casi perfecta (100% con tolerancia de aproximacion numerica) sobre las muestras de prueba, pero no se especifica el tamano de dicha muestra ni el protocolo de evaluacion, por lo que esta cifra no debe interpretarse como un resultado de benchmark reproducible.

## Requisitos de hardware

- El adaptador en si ocupa 4,9 MB y no requiere VRAM adicional significativa; el coste real lo determina el modelo base Qwen2.5-VL-7B-Instruct.
- Para inferencia en BF16 del modelo base fusionado se estiman en torno a 16-18 GB de VRAM, lo que encaja en GPUs de 24 GB como la RTX 4090 o la A10G, y con holgura en A100 (40/80 GB) y H100.
- Con cuantizacion de 8 bits el modelo base puede caber en GPUs de 12-16 GB; con 4 bits, en torno a 8-10 GB, lo que abre la puerta a GPUs de consumo como la RTX 4070 o la RTX 3080.
- Opciones de despliegue: transformers con PEFT (carga y fusion del adaptador mediante merge_and_unload), vLLM para servir el modelo fusionado, TGI y llama.cpp/Ollama si se dispone de una conversion GGUF del modelo base.
- No se documentan latencia ni throughput medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-vl-chartqa-lora (este) | 7B (base) + LoRA r=4 | No disponible | ChartQA / graficos | Apache 2.0 | Hugging Face (adaptador) |
| Qwen2.5-VL-7B-Instruct | 7B | No disponible en esta ficha | Vision-lenguaje general | Apache 2.0 | Hugging Face |
| ChartGemma | No disponible | No disponible | Chart understanding | No disponible | Hugging Face |
| MatCha | No disponible | No disponible | Chart y tabla QA (preentrenamiento) | No disponible | Hugging Face |

La comparacion cuantitativa con alternativas especializadas en ChartQA no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia es de especializacion: el adaptador restringe el comportamiento hacia respuestas breves sobre graficos, a costa de perder versatilidad en tareas visuales generales.

## Limitaciones y advertencias

- El modelo esta optimizado para comprension de graficos; su rendimiento en tareas vision-lenguaje generales puede degradarse respecto al modelo base.
- Las predicciones numericas pueden presentar diferencias de precision, tipicamente dentro del 1%, segun la propia model card.
- El rendimiento depende de la calidad y claridad de la imagen del grafico; imagenes borrosas, rotadas o de baja resolucion pueden provocar errores de extraccion.
- La perdida de validacion aumento ligeramente durante el entrenamiento (de 0,0824 a 0,0976), lo que sugiere riesgo de sobreajuste al conjunto de entrenamiento de ChartQA.
- El modelo solo soporta ingles; no se documenta cobertura multilingue.
- No se documentan sesgos especificos, pero al heredar el modelo base Qwen2.5-VL puede arrastrar los sesgos de sus datos de preentrenamiento.
- Riesgo de alucinacion en preguntas que requieran valores no visibles en el grafico o en graficos de baja legibilidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del dataset ChartQA y del modelo base para usos derivados.
- La model card incluye rutas genericas (YOUR_HF_USERNAME) en los ejemplos de codigo, lo que indica que no se ha validado el flujo de carga tal cual se publica; debe sustituirse por el identificador real.
- No se aportan metricas agregadas sobre el test de ChartQA, por lo que las afirmaciones de precision de la model card no son verificables de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Roinnnn11/qwen2.5-vl-chartqa-lora
- Modelo base Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset ChartQA: https://huggingface.co/datasets/ahmed-masry/ChartQA
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio Transformers: https://github.com/huggingface/transformers
- Utilidades Qwen-VL: https://github.com/QwenLM/Qwen2.5-VL
