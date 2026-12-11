# yuvaranianandhan24/finetuned-llama3.2-11B-OCR1

## Resumen

`yuvaranianandhan24/finetuned-llama3.2-11B-OCR1` es un ajuste fino (fine-tune) del modelo vision-lenguaje Llama 3.2 11B Vision Instruct de Meta, especializado en OCR: extraccion de texto a partir de imagenes de documentos. Lo publica el usuario independiente yuvaranianandhan24 en Hugging Face y se distribuye como pesos completos (unos 21 GB en safetensors), por lo que no requiere cargar un adaptador aparte. El problema que aborda es concreto: convertir imagenes de documentos en texto legible dentro de un pipeline de IA documental, apoyandose en la capacidad multimodal nativa de la familia Llama 3.2 Vision.

Tecnicamente es un transformer multimodal de tipo Mllama (la arquitectura de vision de Llama 3.2), con 10.670.220.835 parametros totales segun los safetensors del repositorio. El modelo base es la version cuantizada en 4 bits de Unsloth (`unsloth/llama-3.2-11b-vision-instruct-unsloth-bnb-4bit`), sobre la que se ha realizado el ajuste. La licencia es la Llama 3.2 Community License y el unico idioma declarado es el ingles.

Su relevancia es limitada pero clara: es un ejemplo practico de como adaptar un VLM generico a una tarea de document AI mediante fine-tuning, y resulta util para quien quiera evaluar o reutilizar un OCR basado en VLM. No obstante, el autor no publica metricas de evaluacion (ni CER ni WER), el modelo tiene muy poca traccion (10 descargas, 0 likes) y no hay evidencia cuantitativa de que supere a un OCR clasico o a un VLM generico en esta tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mllama (vision-lenguaje, Llama 3.2 Vision) |
| Parametros totales | 10.670.220.835 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | El modelo se distribuye en safetensors; el base usado fue una cuantizacion 4 bits de Unsloth. No se documentan otras cuantizaciones publicadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (repo de unos 21,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mllama de Llama 3.2 Vision: un transformer de lenguaje con un codificador de vision acoplado que procesa imagenes y las inyecta como tokens en el contexto del modelo de lenguaje, permitiendo entrada imagen+texto y salida de texto. El pipeline declarado es `image-text-to-text` y la clase de referencia es `MllamaForConditionalGeneration`, con `AutoProcessor` para el preprocesado de imagen y plantilla de chat.

El entrenamiento consiste en un fine-tuning supervisado sobre el modelo base cuantizado en 4 bits de Unsloth, orientado a la tarea de lectura de texto en imagenes de documentos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, attention lineal, etc.) mas alla de las propias de la arquitectura Mllama.

## Capacidades

- Extraccion de texto (OCR) a partir de imagenes de documentos, con salida en texto plano.
- Entrada multimodal imagen+texto y salida de texto, mediante el procesador Mllama.
- Conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Comprension de documentos en ingles, segun el unico idioma declarado.
- Uso con `transformers` y `accelerate`, con carga automatica por `device_map="auto"`.
- Compatibilidad declarada con text-generation-inference y endpoints compatibles.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.
- No se documentan capacidades de audio ni modo thinking.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede recibir la imagen de una factura y devolver el texto extraido, para su posterior parseo y validacion contra el documento original. Es adecuado por su especializacion en lectura de texto, aunque requiere verificacion manual de importes y fechas.
- Extraccion de texto de formularios escaneados: util para volcar campos de formularios en papel a un sistema de gestion documental, con revision humana de los valores criticos.
- Procesamiento por lotes de archivos historicos: para convertir imagenes de documentos en texto indexable en un buscador interno, dado que el modelo se carga una vez y procesa imagenes de forma iterativa.
- Prototipado de pipelines de document AI: sirve como componente OCR dentro de un flujo mas amplio (deteccion de layout, clasificacion, extraccion estructurada) en fase de experimentacion.
- Investigacion sobre VLM aplicados a OCR: permite comparar un fine-tune especifico frente al modelo base generico en tareas de lectura de documentos.
- Asistencia a la revision de documentos: generar una transcripcion preliminar que un operador corrige, reduciendo el tiempo de tecleo en tareas de transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no hay resultados de evaluacion (como tasas de error de caracteres o de palabras).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de unos 21,4 GB, se necesita al menos esa cantidad de VRAM para cargar el modelo en precision nativa; en cuantizaciones de 4 bits el requisito baja sustancialmente, pero no se documentan cuantizaciones publicadas para este fine-tune.
- GPU recomendadas: para carga completa en precision nativa, GPU de 24 GB o mas (RTX 4090, A100 40/80 GB, H100). Para cuantizacion 4 bits, GPU consumer de 12-16 GB podrian ser suficientes, aunque no hay datos publicados.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) con pesos completos; en GPUs de 12-16 GB solo con cuantizacion, sin datos confirmados.
- Opciones de despliegue: `transformers` con `accelerate` (documentado), text-generation-inference (declarado compatible), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetuned-llama3.2-11B-OCR1 | 10,67 B | no disponible | OCR de documentos | Llama 3.2 Community License | Hugging Face (10 descargas) |
| Llama 3.2 11B Vision Instruct (Meta) | 10,67 B aprox. | no disponible | VLM generalista | Llama 3.2 Community License | Hugging Face (modelo oficial) |
| Modelos OCR clasicos (p. ej. Tesseract) | no aplica | no aplica | OCR tradicional | Apache 2.0 (Tesseract) | Ampliamente disponible |

La comparacion cuantitativa de rendimiento no esta disponible porque el autor no publica metricas. Frente al modelo base, la unica diferencia documentada es el fine-tuning para OCR; frente a OCR clasico, no hay evidencia publicada de mejora.

## Limitaciones y advertencias

- No hay resultados de evaluacion publicados (CER, WER u otras metricas), por lo que no se puede afirmar que supere al modelo base ni a un OCR clasico.
- El modelo puede leer mal o inventar texto; la propia model card recomienda verificar importes, fechas e identificadores contra el documento original.
- Solo declara soporte de ingles; no se documenta rendimiento en castellano ni en otros idiomas.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar sus terminos antes de un despliegue en produccion.
- Traccion muy baja (10 descargas, 0 likes) y publicacion por un autor independiente, sin garantias de mantenimiento ni soporte.
- No se documenta la longitud de contexto soportada ni el dataset de entrenamiento, lo que dificulta evaluar sesgos y cobertura.
- Riesgo de sesgos heredados del modelo base Llama 3.2 Vision, no documentados especificamente para este fine-tune.
- No se documentan cuantizaciones ligeras publicadas, lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuvaranianandhan24/finetuned-llama3.2-11B-OCR1
- Modelo base (Unsloth, 4 bits): https://huggingface.co/unsloth/llama-3.2-11b-vision-instruct-unsloth-bnb-4bit
- Licencia Llama 3.2 Community License: https://developer.meta.com/ai/llama3_2/license/
