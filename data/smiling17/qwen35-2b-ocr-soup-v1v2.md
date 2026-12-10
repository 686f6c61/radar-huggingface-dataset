# Smiling17/qwen35-2b-ocr-soup-v1v2

## Resumen

Smiling17/qwen35-2b-ocr-soup-v1v2 es un ajuste fino (finetune) del modelo base unsloth/Qwen3.5-2B, publicado por el usuario Smiling17 en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto, lo que lo situa en la categoria de modelos con capacidades de vision y OCR. El nombre del repositorio ("ocr-soup") sugiere un ajuste orientado a tareas de reconocimiento optico de caracteres, aunque la model card no aporta detalles sobre el dataset de entrenamiento ni sobre el objetivo concreto del ajuste.

El modelo tiene 2.274.069.824 parametros totales (aproximadamente 2,3 mil millones), lo que lo convierte en un modelo compacto y desplegable en hardware de consumo. La arquitectura declarada es qwen3_5, la familia Qwen 3.5 de Alibaba, y los pesos se distribuyen en formato safetensors con un tamano de repositorio de 4,6 GB. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de este modelo radica en su combinacion de tamano reducido, capacidades multimodales y licencia permisiva, lo que lo hace adecuado para tareas de OCR y procesamiento de documentos en entornos con recursos limitados. Sin embargo, la informacion publicada es muy escasa: no hay benchmarks, no se detalla el dataset de entrenamiento y el modelo no cuenta con descargas ni likes en el momento de la consulta, lo que indica que es un experimento reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal image-text-to-text) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas estandar como GGUF/AWQ, pero no se documenta) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3_5, que corresponde a la familia Qwen 3.5 de Alibaba. Se trata de un transformer multimodal disenado para tareas de image-text-to-text, lo que implica un codificador de vision acoplado a un decodificador de lenguaje. El pipeline declarado en Hugging Face es image-text-to-text y la libreria es transformers, con tags que indican compatibilidad con text-generation-inference y endpoints_compatible.

El ajuste fino se realizo partiendo de unsloth/Qwen3.5-2B utilizando Unsloth y la libreria TRL de Hugging Face, segun indica la model card. Unsloth es una herramienta de entrenamiento optimizada que reduce el uso de memoria y acelera el entrenamiento aproximadamente 2x. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si el ajuste fue de tipo LoRA o full fine-tuning, aunque el tag "unsloth" sugiere el uso de sus optimizaciones. No hay informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto e inferencia multimodal: acepta imagenes y texto como entrada y genera texto, lo que permite tareas de descripcion de imagenes, respuesta a preguntas visuales y extraccion de texto.
- OCR y procesamiento de documentos: el nombre del repositorio ("ocr-soup") sugiere un ajuste orientado a reconocimiento optico de caracteres, aunque no se documenta el rendimiento especifico.
- Conversacion multi-turno: el tag "conversational" indica soporte para dialogos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede procesar imagenes de documentos y extraer texto mediante OCR, aprovechando su naturaleza image-text-to-text y su ajuste orientado a esta tarea. Es adecuado por su tamano compacto, que permite desplegarlo en servidores modestos.
- Extraccion de datos de facturas y recibos: se puede usar para leer campos estructurados (importes, fechas, nombres) a partir de imagenes, integrandolo en pipelines de automatizacion contable.
- Accesibilidad: descripcion de imagenes para personas con discapacidad visual, generando texto descriptivo a partir de fotos o capturas.
- Procesamiento de formularios en entornos con recursos limitados: al tener solo 2,3 mil millones de parametros, puede ejecutarse en GPU de consumo, lo que facilita su despliegue en oficinas o dispositivos edge para digitalizar formularios.
- Moderacion de contenido visual: analisis de imagenes para detectar texto no deseado o verificar contenido, aunque requiere validacion adicional por la falta de benchmarks.
- Prototipado rapido de aplicaciones multimodales: gracias a su licencia Apache 2.0 y su compatibilidad con transformers y text-generation-inference, sirve como base para experimentos de vision-lenguaje sin coste de licencia.
- Asistencia en lectura de capturas de pantalla: extraccion de texto de capturas para su uso en herramientas de automatizacion o resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,3 mil millones de parametros en precision fp16, se requieren aproximadamente 4,6 GB de VRAM solo para los pesos, mas overhead de activaciones y cache KV; en la practica, unos 6-8 GB. Con cuantizacion a 8 bits, unos 3-4 GB; a 4 bits, unos 2-3 GB.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100. Cabe en GPU de consumo con al menos 8 GB de VRAM en fp16, y en 4-6 GB con cuantizacion.
- Si cabe en consumer GPU: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (tag endpoints_compatible), vLLM (compatible con arquitecturas transformer estandar, aunque no se documenta oficialmente), llama.cpp/Ollama (requiere conversion a GGUF, no documentada). Unsloth puede usarse para inferencia optimizada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Smiling17/qwen35-2b-ocr-soup-v1v2 | 2,27 B | no disponible | Apache 2.0 | Si (image-text-to-text) | Hugging Face |
| Qwen2-VL-2B (Alibaba) | 2 B | 32k (tipico) | Apache 2.0 | Si | Hugging Face |
| SmolVLM-2B (Hugging Face) | 2,25 B | 8k (tipico) | Apache 2.0 | Si | Hugging Face |
| InternVL2-2B | 2 B | 8k (tipico) | MIT | Si | Hugging Face |

La comparativa se basa en caracteristicas generales de modelos de tamano similar; no se dispone de datos de rendimiento del modelo evaluado para comparar benchmarks. El modelo aqui descrito es un finetune no validado, mientras que las alternativas cuentan con documentacion extensa y evaluaciones publicadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un finetune de Qwen3.5-2B, hereda los sesgos del modelo base, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: alto en tareas de OCR y extraccion de texto, ya que no hay benchmarks que validen la precision; se recomienda validacion humana en produccion.
- Limitaciones de contexto o idioma: solo se declara soporte para ingles; no se especifica la longitud de contexto, lo que impide planificar tareas con documentos largos.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen3.5-2B puede tener sus propios terminos que conviene revisar.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, lo que indica falta de validacion por la comunidad; no hay model card detallada, ni dataset, ni evaluaciones; el nombre "soup" sugiere una mezcla de modelos o tecnicas no documentadas. No se recomienda su uso en produccion sin una evaluacion exhaustiva previa.
- Fecha de creacion futura (2026-12-10) en los metadatos, lo que puede indicar un error de registro o un repositorio de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/Smiling17/qwen35-2b-ocr-soup-v1v2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
