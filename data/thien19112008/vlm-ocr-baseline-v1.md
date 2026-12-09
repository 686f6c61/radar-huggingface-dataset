# thien19112008/vlm-ocr-baseline-v1

## Resumen

vlm-ocr-baseline-v1 es un adaptador LoRA (PEFT) publicado por el usuario thien19112008 en Hugging Face, diseñado como linea base para tareas de OCR (reconocimiento optico de caracteres) sobre modelos de vision-lenguaje. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador que debe cargarse sobre el modelo base unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit, una version cuantizada a 4 bits del Qwen2-VL de 2.000 millones de parametros de Alibaba.

El modelo resuelve el problema de la extraccion y transcripcion de texto a partir de imagenes mediante instrucciones en lenguaje natural, aprovechando las capacidades multimodales del Qwen2-VL subyacente. El entrenamiento se realizo con SFT (supervised fine-tuning) usando las librerias TRL y Unsloth, lo que sugiere un flujo de trabajo orientado a la eficiencia en memoria y velocidad de entrenamiento sobre GPUs de consumo.

La relevancia de esta ficha es limitada: el repositorio no incluye model card sustantiva (la plantilla esta practicamente vacia), no declara licencia, idiomas ni datos de entrenamiento, y registra cero descargas y cero likes en el momento de la consulta. Debe tratarse como un artefacto experimental o de investigacion personal, no como un modelo listo para produccion. Su tamano de repositorio es de aproximadamente 0,1 GB, coherente con un adaptador LoRA de rango bajo sobre un modelo de 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen2-VL (vision-lenguaje) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen2-VL-2B tiene ~2.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2-VL soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | El modelo base esta cuantizado a 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (framework PEFT 0.22.0) |
| Modelo base | unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit |
| Tamano del repositorio | ~0,1 GB |
| Pipeline declarado | text-generation |
| Etiquetas | peft, lora, sft, transformers, trl, unsloth, conversational |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante SFT sobre el modelo base Qwen2-VL-2B-Instruct en su variante cuantizada a 4 bits de Unsloth. Qwen2-VL es un transformer multimodal que combina un codificador visual con un decodificador de lenguaje, capaz de procesar imagenes y texto de forma conjunta; el adaptador modula los pesos del decodificador (y potencialmente del proyector visual) para especializarlo en tareas de OCR. Al ser LoRA, solo se entrenan matrices de baja dimension, lo que reduce drasticamente el numero de parametros ajustables y el coste de entrenamiento.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de tokens vistos, la longitud de las secuencias ni los hiperparametros concretos (rango LoRA, alpha, learning rate, epocas). La model card no documenta el regimen de entrenamiento (fp16, bf16, etc.) ni si se aplicaron tecnicas de RLHF o DPO; la unica senal es la etiqueta "sft". Tampoco se detalla ninguna innovacion tecnica adicional mas alla del uso de Unsloth para acelerar el fine-tuning.

## Capacidades

- Generacion de texto condicionada a imagenes: el modelo base Qwen2-VL permite responder preguntas sobre el contenido visual; el adaptador esta orientado a la transcripcion de texto en imagenes (OCR).
- Extraccion de texto de documentos, capturas, formularios y similares, siempre que el modelo base y el adaptador hayan sido entrenados para ello (no confirmado por el autor).
- Conversacion multi-turno: la etiqueta "conversational" y el pipeline text-generation indican soporte de dialogos, heredado del modelo base Instruct.
- Capacidades multimodales heredadas del Qwen2-VL-2B: comprension de imagenes y texto combinados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos escaneados: el adaptador puede emplearse para transcribir texto de facturas, recibos o formularios en un pipeline de ingestion documental, aprovechando la naturaleza multimodal del modelo base Qwen2-VL-2B. Requiere validacion previa porque no hay metricas publicadas.
- Extraccion de datos de capturas de pantalla: en herramientas de automatizacion de UI o RPA, el modelo podria leer etiquetas y valores de pantallas para completar flujos, aunque su tamano de 2B limita la precision en escenas densas.
- Preprocesado de datasets OCR: util como linea base para comparar contra motores OCR clasicos (Tesseract, PaddleOCR) en experimentos academicos, dado su caracter de "baseline".
- Prototipado rapido en entornos con GPU de consumo: al ser un adaptador sobre un modelo de 2B cuantizado a 4 bits, puede ejecutarse en GPUs modestas, lo que facilita pruebas de concepto de asistentes que leen imagenes.
- Asistencia a personas con discapacidad visual: transcripcion de texto de imagenes capturadas con el movil, siempre que se valide la calidad y se anada una capa de seguridad.
- Investigacion en fine-tuning eficiente: sirve como ejemplo reproducible de SFT con LoRA + Unsloth + TRL sobre un VLM pequeno, util para quienes quieran replicar el flujo con sus propios datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2-VL-2B en 4 bits ocupa aproximadamente 1,5-2 GB de pesos; con overhead de activaciones y cache KV, se estima un consumo de 4-8 GB de VRAM para contextos moderados (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM para el modelo base cuantizado; el adaptador anade un coste marginal.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el modelo base), vLLM (si soporta el adaptador y el modelo base), llama.cpp/Ollama solo si se convierte el modelo fusionado a GGUF; TGI no confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vlm-ocr-baseline-v1 (este) | Adaptador sobre 2B | No disponible | No disponible | Hugging Face (0 descargas) | Linea base experimental, sin benchmarks |
| Qwen2-VL-2B-Instruct | ~2B | No disponible en esta ficha | No disponible | Hugging Face (oficial) | Modelo base multimodal; el adaptador se apoya en el |
| Tesseract OCR | No aplica (motor clasico) | No aplica | Apache 2.0 | Amplia | OCR clasico sin capacidades generativas |
| PaddleOCR | No aplica (motor clasico) | No aplica | Apache 2.0 | Amplia | OCR con deteccion y reconocimiento; sin lenguaje natural |

La comparativa con modelos generativos multimodales de mayor tamano (Qwen2-VL-7B, InternVL, etc.) no es posible con los datos disponibles, ya que este adaptador no publica metricas.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es una plantilla vacia; no hay informacion sobre datos, hiperparametros, evaluacion ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial; es imprescindible contactar con el autor o verificar la licencia del modelo base antes de cualquier despliegue.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar texto que no aparece en la imagen, especialmente con imagenes ruidosas o de baja resolucion.
- Tamano limitado: 2B parametros es pequeno para OCR complejo (tablas densas, caligrafia, documentos multi-columna); la precision esperada es inferior a la de modelos mayores o motores OCR especializados.
- Sin benchmarks: no hay evidencia cuantitativa de calidad; cualquier uso en produccion requiere evaluacion propia sobre un conjunto representativo.
- Idiomas no declarados: se desconoce si el adaptador cubre espanol u otros idiomas; el modelo base Qwen2-VL es multilingue, pero el fine-tuning puede haber sesgado la salida.
- Cero adopcion: 0 descargas y 0 likes indican que el artefacto no ha sido validado por la comunidad.
- Dependencia del modelo base cuantizado: la carga requiere la version bnb-4bit de Unsloth, lo que puede limitar la portabilidad a otros entornos de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thien19112008/vlm-ocr-baseline-v1
- Modelo base: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Modelo original Qwen2-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Calculadora de impacto de carbono (referenciada en la model card): https://mlco2.github.io/impact#compute
- Paper citado en los tags (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
