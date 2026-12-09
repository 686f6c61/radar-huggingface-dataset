# tranminhkhoi8407/qwen2-vl-2b-ocr-lora

## Resumen

`tranminhkhoi8407/qwen2-vl-2b-ocr-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante SFT sobre el modelo base `unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit`, una version cuantizada a 4 bits del modelo multimodal Qwen2-VL-2B-Instruct de Alibaba. El nombre del repositorio sugiere una especializacion en tareas de OCR (reconocimiento optico de caracteres), aunque la model card no documenta explicitamente el objetivo ni el dataset de entrenamiento.

Se trata de un adaptador de bajo rango (formato PEFT) que no contiene los pesos completos del modelo base, sino unicamente las matrices diferenciales entrenadas. Esto implica que para su uso es necesario cargar primero el modelo base y aplicar despues el adaptador. El repositorio ocupa aproximadamente 0.1 GB, coherente con un adaptador LoRA de un modelo de 2.000 millones de parametros.

Su relevancia es limitada: se trata de un experimento de fine-tuning publicado sin documentacion tecnica, sin resultados de evaluacion y sin licencia declarada. Resulta util unicamente como referencia para quien quiera reproducir un pipeline de fine-tuning de OCR con Unsloth sobre Qwen2-VL, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen2-VL-2B-Instruct (transformer multimodal con vision encoder) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene ~2.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2-VL-2B-Instruct, no documentada en esta ficha) |
| Tipos de cuantizacion | el modelo base se distribuye en 4 bits (bnb-4bit); el adaptador en safetensors |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2-VL-2B-Instruct, un modelo multimodal de tipo transformer que combina un encoder de vision con un decoder de lenguaje, capaz de procesar imagenes y texto de forma conjunta. El modelo base fue cuantizado a 4 bits mediante bitsandbytes y preparado por Unsloth para entrenamiento eficiente en memoria. Sobre esa base se entreno un adaptador LoRA mediante SFT (supervised fine-tuning) usando las librerias TRL y PEFT (version 0.21.2).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, hiperparametros (rango del LoRA, alpha, learning rate, epocas) ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card es una plantilla sin completar. El unico indicio del proposito del entrenamiento es el sufijo `ocr` en el nombre del repositorio, que sugiere un ajuste orientado a extraccion de texto a partir de imagenes.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes, segun el nombre del repositorio; no verificado con evaluacion publica.
- Al heredar Qwen2-VL-2B-Instruct, el modelo base conserva capacidades multimodales de descripcion de imagenes y respuesta a preguntas visuales, aunque el fine-tuning puede haber alterado su comportamiento general.
- Generacion de texto conversacional (pipeline declarado: text-generation).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio, vision): vision heredada del modelo base; el resto no disponible.

## Casos de uso

- Extraccion de texto en documentos escaneados: el adaptador, si el entrenamiento OCR ha sido efectivo, podria aplicarse a la digitalizacion de facturas, recibos o formularios, procesando la imagen y devolviendo el texto estructurado.
- Digitalizacion de archivos historicos: util para proyectos de preservacion documental que necesiten transcribir imagenes de baja calidad, siempre que se valide previamente la calidad del adaptador.
- Procesamiento de tickets y comprobantes en pipelines internos: integrable con el modelo base para extraer campos clave (importes, fechas, emisor) en flujos automatizados de contabilidad.
- Base para experimentacion en fine-tuning multimodal: sirve como referencia para reproducir un pipeline Unsloth + TRL + PEFT sobre Qwen2-VL-2B en tareas de OCR.
- Prototipado rapido de asistentes de lectura de imagenes: al ser un adaptador ligero (0.1 GB), permite iterar rapidamente en entornos con recursos limitados.
- Investigacion academica sobre LoRA en modelos multimodales pequenos: util para estudiar el efecto del fine-tuning de bajo rango en tareas de percepcion visual, comparando con el modelo base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 1,5-2 GB; con el adaptador aplicado, el consumo total ronda los 2-3 GB en funcion de la longitud de contexto y el tamano de imagen.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070); para entrenamiento o lotes grandes, A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB de VRAM.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el modelo base), vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama solo si se convierte el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2-vl-2b-ocr-lora (este) | ~2.000 M (base) + LoRA | no disponible | Vision + texto | no disponible | Hugging Face |
| Qwen2-VL-2B-Instruct (base) | ~2.000 M | no disponible en esta ficha | Vision + texto | Apache 2.0 (segun el modelo original de Alibaba) | Hugging Face |
| Qwen2-VL-7B-Instruct | ~7.000 M | no disponible en esta ficha | Vision + texto | Apache 2.0 | Hugging Face |
| PaddleOCR (familia OCR clasica) | no disponible | no aplica | Vision (OCR dedicado) | Apache 2.0 | GitHub / Hugging Face |

La comparativa con PaddleOCR es orientativa: se trata de un sistema especializado en OCR sin componente generativo, por lo que la comparacion directa de rendimiento no es posible sin datos de evaluacion.

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre dataset, hiperparametros, evaluacion ni uso previsto.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido. Es un riesgo legal relevante para produccion.
- No hay resultados de benchmarks que validen la calidad del OCR ni de otras tareas.
- Al ser un adaptador LoRA, requiere cargar el modelo base cuantizado a 4 bits, lo que puede degradar la precision respecto al modelo original en fp16/bf16.
- Riesgo de alucinacion inherente a los modelos generativos: puede inventar texto que no aparece en la imagen, especialmente en documentos con baja resolucion o ruido.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen2-VL-2B-Instruct, no evaluados en este adaptador.
- Limitaciones de idioma: no declaradas; el rendimiento en castellano u otros idiomas distintos del entrenado es desconocido.
- El fine-tuning sobre un unico dominio (OCR, presumiblemente) puede degradar capacidades generales del modelo base (conversacion, VQA) por olvido catastrofico.
- No apto para produccion sin una evaluacion previa sobre un conjunto de validacion propio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tranminhkhoi8407/qwen2-vl-2b-ocr-lora
- Modelo base (Unsloth, 4 bits): https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Modelo original Qwen2-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Paper de referencia sobre impacto medioambiental (citado en la model card): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact (citada en la model card): https://mlco2.github.io/impact
