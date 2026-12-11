# yuvaranianandhan24/finetuned-llama3.2-11B-OCR

## Resumen

El modelo `yuvaranianandhan24/finetuned-llama3.2-11B-OCR` es un adaptador LoRA de rango 16 que especializa el modelo vision-language Llama 3.2 11B Vision Instruct en tareas de reconocimiento optico de caracteres (OCR) sobre imagenes de documentos. Lo desarrolla el usuario independiente yuvaranianandhan24 y esta orientado a flujos de Document AI, es decir, extraccion de texto a partir de capturas o escaneos.

Tecnicamente no es un modelo completo, sino un adaptador PEFT de aproximadamente 269 MB que se carga sobre la version cuantizada a 4 bits del modelo base (`unsloth/llama-3.2-11b-vision-instruct-unsloth-bnb-4bit`). La arquitectura subyacente es Mllama, el transformer multimodal de Meta con 11.000 millones de parametros y capacidad de procesar imagenes junto con texto.

Su relevancia es limitada pero concreta: demuestra un flujo de fine-tuning accesible (Unsloth + TRL) para adaptar un VLM generalista a una tarea de extraccion documental, con un coste de entrenamiento y almacenamiento bajo gracias al esquema LoRA. No obstante, el autor no publica metricas de evaluacion, por lo que su calidad real en produccion no esta verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mllama (transformer multimodal vision-language de Llama 3.2 Vision) |
| Parametros totales | 11.000 millones (modelo base); adaptador LoRA de ~269 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 Vision) |
| Tipos de cuantizacion | base en 4 bits (bitsandbytes); adaptador LoRA en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.2 11B Vision Instruct, un modelo Mllama que combina un codificador de vision con un decoder de lenguaje transformer para tareas image-text-to-text. El fine-tuning se realizo con LoRA de rango 16 sobre la version del modelo base cuantizada a 4 bits mediante bitsandbytes, empleando las librerias Unsloth y Hugging Face TRL. El resultado es un adaptador de unos 269 MB que se carga con `PeftModel` sobre el modelo base.

No se dispone de informacion sobre el dataset de entrenamiento: ni el numero de imagenes o documentos, ni su composicion, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio esquema de adaptacion eficiente de parametros.

## Capacidades

- Extraccion de texto a partir de imagenes de documentos (OCR) en ingles.
- Generacion de texto conversacional heredada del modelo base Llama 3.2 Vision Instruct.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Comprension de documentos escaneados o fotografias para tareas de Document AI.
- Soporte de plantillas de chat mediante `apply_chat_template` del procesador.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no documentadas especificamente para este adaptador (dependerian del modelo base, pero no se verifican en la model card).

## Casos de uso

- Digitalizacion de facturas y recibos: el adaptador puede extraer lineas de texto de imagenes de documentos financieros; requiere validacion manual de importes y fechas por el riesgo de error de lectura.
- Procesamiento de formularios escaneados: util para poblar bases de datos a partir de campos impresos, siempre con un paso de revision posterior.
- Extraccion de texto de capturas de pantalla o fotografias de documentos: escenario natural para un VLM afinado en OCR sobre imagenes no perfectamente alineadas.
- Preprocesado en pipelines de Document AI: como primer paso de extraccion de texto antes de un parser estructurado o de un modelo de extraccion de entidades.
- Prototipado rapido de soluciones OCR: el tamano reducido del adaptador (269 MB) permite experimentar sin reentrenar un VLM completo.
- Investigacion sobre fine-tuning eficiente de VLMs: sirve como ejemplo reproducible de adaptacion LoRA con Unsloth y TRL sobre Llama 3.2 Vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente en la model card que aun no existen resultados de evaluacion (como tasas de error de caracteres o de palabras).

## Requisitos de hardware

- El adaptador en si ocupa unos 269 MB, pero requiere cargar el modelo base completo Llama 3.2 11B Vision, que en cuantizacion de 4 bits ronda los 6-7 GB de pesos.
- VRAM estimada para inferencia: aproximadamente 8-12 GB en 4 bits, dependiendo de la longitud de contexto y del numero de tokens generados; mas en precisiones superiores.
- GPU recomendadas: A100 o H100 para produccion con concurrencia; RTX 4090 (24 GB) o RTX 3090 para uso individual comodo.
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas en cuantizacion 4 bits (por ejemplo RTX 4080, RTX 4090); en 8 GB es ajustado.
- Opciones de despliegue: transformers + peft + bitsandbytes (flujo documentado por el autor); vLLM y TGI para servir el modelo base con soporte multimodal segun version; llama.cpp/Ollama no soportan de forma estandar el adaptador multimodal Mllama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetuned-llama3.2-11B-OCR (este) | 11B (base) + LoRA r16 | no disponible | OCR via adaptador LoRA | Llama 3.2 Community | Hugging Face |
| Llama 3.2 11B Vision Instruct (base) | 11B | no disponible en la informacion | VLM generalista | Llama 3.2 Community | Hugging Face |
| Alternativas OCR dedicadas (p. ej. modelos especializados en OCR) | no disponible | no disponible | OCR puro | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No hay metricas de evaluacion publicadas (CER, WER u otras), por lo que la calidad del OCR no esta cuantificada.
- Riesgo de alucinacion y de mala lectura: el autor advierte que el modelo puede leer mal o inventar texto, y recomienda verificar importes, fechas e identificadores contra el documento original.
- Soporte limitado al ingles segun la model card.
- Depende del modelo base cuantizado a 4 bits, lo que puede degradar ligeramente la precision respecto a una inferencia en mayor precision.
- La licencia Llama 3.2 Community impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar sus terminos antes de desplegar en produccion.
- Modelo con cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- No recomendado para uso autonomo en produccion sin un sistema de validacion o revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/yuvaranianandhan24/finetuned-llama3.2-11B-OCR
- Modelo base: https://huggingface.co/unsloth/llama-3.2-11b-vision-instruct-unsloth-bnb-4bit
- Licencia Llama 3.2: https://developer.meta.com/ai/llama3_2/license/
- Unsloth: https://github.com/unslothai/unsloth
- Hugging Face TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
