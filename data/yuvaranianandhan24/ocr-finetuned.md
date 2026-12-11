# yuvaranianandhan24/OCR-finetuned

## Resumen

OCR-finetuned es un adaptador LoRA (rank 16) que especializa el modelo vision-language Llama 3.2 11B Vision Instruct para la extraccion de texto en imagenes de documentos. Lo publica el usuario yuvaranianandhan24 en Hugging Face y esta pensado para tareas de Document AI: leer texto de facturas, formularios, capturas o escaneos y devolverlo en formato textual. El adaptador se entrena sobre la version cuantizada en 4 bits de Unsloth del modelo base, usando Unsloth y TRL como herramientas de fine-tuning.

El modelo subyacente es Mllama, la arquitectura multimodal de Meta presentada junto a Llama 3.2, con 11 mil millones de parametros y soporte de entrada imagen-texto. El adaptador pesa aproximadamente 269 MB y se distribuye en formato safetensors compatible con PEFT, por lo que no sustituye al modelo base: hay que cargar primero los pesos de Llama 3.2 11B Vision y despues aplicar el adaptador.

Su relevancia es acotada pero concreta: demuestra un flujo de trabajo reproducible para especializar un VLM generico en OCR mediante LoRA de bajo rango y cuantizacion 4 bits, algo asequible en hardware de consumo. No obstante, no publica metricas de evaluacion (CER, WER) ni datos sobre el corpus de entrenamiento, lo que limita su uso en produccion sin una validacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mllama (Llama 3.2 Vision) con adaptador LoRA |
| Parametros totales | 11 mil millones (modelo base); adaptador LoRA de aproximadamente 269 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base en 4 bits (bitsandbytes); adaptador LoRA en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.2 11B Vision Instruct, un modelo Mllama que combina un encoder visual con un decoder de lenguaje tipo transformer. La especializacion se realiza mediante LoRA de rango 16 sobre la version del modelo base cuantizada en 4 bits con bitsandbytes y publicada por Unsloth. El entrenamiento se llevo a cabo con Unsloth y Hugging Face TRL, segun indica la model card.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni el regimen de congelacion de capas. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras). La unica informacion verificable es el rango del adaptador (16), la precision base (4 bits) y el tamano del artefacto (aproximadamente 269 MB).

## Capacidades

- Extraccion de texto (OCR) de imagenes de documentos: el caso de uso principal declarado por el autor.
- Entrada imagen-texto conversacional: acepta mensajes multimodales con imagenes y prompts en texto.
- Generacion de texto libre a partir de la lectura de documentos, no solo transcripcion literal.
- Capacidad de seguir instrucciones en formato chat mediante la plantilla de Llama 3.2.
- Soporte multilingue limitado al ingles segun los metadatos del repositorio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otras capacidades especiales.
- El modelo base Mllama soporta vision; el adaptador hereda esa capacidad pero la especializa en OCR.

## Casos de uso

- Digitalizacion de facturas y recibos: el adaptador puede leer importes, fechas y numeros de referencia de imagenes de documentos y devolverlos como texto estructurado, siempre con verificacion manual posterior dado que el autor advierte de posibles errores en cifras e identificadores.
- Extraccion de datos de formularios escaneados: util para pipelines de ingestion documental donde se necesita pasar de imagen a texto antes de un parseo posterior con reglas o modelos de extraccion de entidades.
- Procesamiento de correspondencia en papel: lectura de cartas, notificaciones o contratos escaneados para su indexacion en sistemas de gestion documental.
- Automatizacion de archivo historico: conversion de documentos fisicos digitalizados a texto plano para busqueda y recuperacion, con revision humana en campos criticos.
- Preprocesado para RAG documental: uso del adaptador como primer paso para convertir PDFs escaneados o imagenes en texto que alimente un indice vectorial, aceptando que la calidad depende de la nitidez de la imagen.
- Prototipado de asistentes de lectura de documentos: dado su tamano (adaptador de aproximadamente 269 MB) y su base en 4 bits, permite experimentar con OCR asistido por VLM en una sola GPU de consumo antes de invertir en soluciones comerciales.
- Investigacion sobre fine-tuning de VLM: sirve como referencia reproducible de un flujo LoRA con Unsloth y TRL sobre Llama 3.2 Vision para estudiar el efecto de la especializacion en tareas de lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no hay resultados de evaluacion (como tasas de error de caracteres o de palabras).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base son 11B parametros; en 4 bits (bitsandbytes) se situa en torno a 6-7 GB para los pesos, mas overhead de activaciones y del encoder visual, por lo que conviene contar con al menos 12-16 GB de VRAM en la practica.
- GPU recomendadas: A100 o H100 para despliegue con concurrencia; RTX 4090 (24 GB) para uso individual con margen; RTX 3090 (24 GB) y RTX 4080 (16 GB) como opciones viables en 4 bits.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM usando cuantizacion 4 bits; en tarjetas de 8-12 GB puede requerir cuantizaciones mas agresivas o descarga parcial a CPU.
- Opciones de despliegue: transformers con PEFT y bitsandbytes (flujo documentado por el autor); vLLM y TGI para servir el modelo base con adaptadores si la version lo soporta; llama.cpp u Ollama solo si existe una conversion GGUF del modelo base Mllama, no documentada en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCR-finetuned (este modelo) | 11B (base) + LoRA | no disponible | OCR sobre Llama 3.2 Vision | llama3.2 | Hugging Face, 0 descargas |
| Llama 3.2 11B Vision Instruct | 11B | no disponible en la informacion proporcionada | VLM generalista | llama3.2 | Hugging Face (Meta) |
| Qwen2-VL 7B Instruct | 7B | no disponible en la informacion proporcionada | VLM generalista con OCR integrado | Apache 2.0 (segun version) | Hugging Face |
| PaddleOCR / Tesseract | no aplica (no generativo) | no aplica | OCR clasico | Apache 2.0 / Apache 2.0 | Repositorios publicos |

La comparativa con modelos generativos es aproximada: no hay datos de benchmarks publicados para este adaptador que permitan una comparacion cuantitativa con Qwen2-VL ni con el propio Llama 3.2 Vision. Frente a motores OCR clasicos como Tesseract o PaddleOCR, la ventaja teorica es la capacidad de comprender el contexto del documento y devolver texto con formato, a costa de mayor coste computacional y riesgo de alucinacion.

## Limitaciones y advertencias

- No hay resultados de evaluacion publicados: se desconoce la tasa de error de caracteres (CER) y de palabras (WER) en documentos reales.
- Riesgo de alucinacion: el autor advierte que el modelo puede leer mal o inventar texto; es obligatorio verificar importes, fechas e identificadores contra el documento original.
- Solo soporta ingles segun los metadatos del repositorio; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Licencia Llama 3.2 Community License: impone restricciones de uso comercial, obligaciones de atribucion y clausulas especificas para productos con mas de 700 millones de usuarios mensuales; revisar antes de integrar en produccion.
- Requiere cargar el modelo base completo (11B) ademas del adaptador; no es un modelo autonomo.
- El adaptador se entreno sobre una version cuantizada en 4 bits del modelo base, lo que puede introducir diferencias de comportamiento al aplicarlo sobre pesos en otra precision.
- Sin informacion sobre el dataset de entrenamiento: no se puede evaluar la cobertura de dominios (facturas, manuscritos, tablas, documentos historicos) ni el riesgo de sesgos en el corpus.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso comunitario ni de validacion independiente.
- No se documenta soporte de tool calling ni de flujos agente, lo que limita su integracion en pipelines automatizados complejos sin capas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yuvaranianandhan24/OCR-finetuned
- Modelo base en Hugging Face: https://huggingface.co/unsloth/llama-3.2-11b-vision-instruct-unsloth-bnb-4bit
- Licencia Llama 3.2 Community License: https://developer.meta.com/ai/llama3_2/license/
- Unsloth: https://github.com/unslothai/unsloth
- Hugging Face TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
