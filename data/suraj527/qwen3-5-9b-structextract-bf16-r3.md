# Suraj527/Qwen3.5-9B-StructExtract-bf16-r3

## Resumen

Qwen3.5-9B-StructExtract-bf16-r3 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B de Alibaba, publicado por el usuario Suraj527 en Hugging Face. Se trata de un modelo de texto especializado en extraccion de datos estructurados: convierte documentos no estructurados en JSON que cumple un esquema predefinido. El autor ha fusionado (merged) los pesos LoRA entrenados sobre el modelo base, eliminando el encoder de vision para dejar unicamente la parte textual, con 8.953.803.264 parametros en BF16 sin cuantizar.

El modelo resuelve un problema muy concreto en pipelines de automatizacion documental: la conversion fiable de facturas, formularios u otros documentos a JSON estructurado. El entrenamiento consistio en SFT con LoRA sobre datos sinteticos etiquetados programaticamente, lo que permite generar pares documento-JSON a escala sin anotacion humana. La plantilla de chat desactiva el modo de razonamiento (thinking) por defecto y los valores de generacion recomendados son temperatura 0 y top_k 1, lo que indica un diseno orientado a la determinacion y reproducibilidad mas que a la creatividad.

Es relevante porque los modelos especializados en extraccion estructurada con salida JSON constrenida son un componente clave en arquitecturas de agentes y automatizacion de back-office. Al estar basado en Qwen3.5-9B, hereda la ventana de contexto larga del modelo base (hasta 65.536 tokens segun el ejemplo de despliegue del autor) y la licencia Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (qwen3_5_text), export de texto del modelo base Qwen3.5-9B sin encoder de vision |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (segun el comando de despliegue del autor con --max-model-len 65536) |
| Tipos de cuantizacion | BF16 sin cuantizar en el repo publicado; al ser safetensors estandar es convertible a otras precisiones con herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5 en su variante de texto (tag qwen3_5_text). El autor ha eliminado el encoder de vision del modelo base multimodal y ha fusionado los pesos LoRA en los pesos del language model, resultando en un checkpoint denso de 8.953.803.264 parametros en BF16. No se especifica en la informacion disponible el numero de capas, dimension oculta ni atencion (GQA/MHA), por lo que esos detalles se consideran no disponibles.

El entrenamiento consistio en SFT con LoRA sobre datos sinteticos de extraccion documento-a-JSON etiquetados programaticamente. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion principal no es arquitectonica sino de comportamiento: la plantilla de chat desactiva el modo de razonamiento por defecto y los valores de generacion recomendados (temperatura 0, top_k 1) estan pensados para decodificacion greedy en vLLM, lo que reduce la variabilidad de la salida y facilita la validacion determinista del JSON resultante.

## Capacidades

- Extraccion de datos estructurados: convierte documentos (facturas, formularios, contratos) en JSON que cumple un esquema proporcionado.
- Salida JSON constrenida mediante JSON-object mode, que restringe la generacion a JSON valido.
- Generacion de texto conversacional en formato chat multi-turno (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modo thinking esta desactivado por defecto.
- Capacidades multilingues: no disponible.
- Capacidad especial: modo de extraccion determinista (temperatura 0, top_k 1) con limite de salida de 2.048 tokens.
- Capacidad de vision: eliminada en este export (el encoder de vision no esta incluido).

## Casos de uso

- Extraccion de datos de facturas: el modelo recibe el texto de una factura y un esquema JSON con campos como invoice_id y total, y devuelve un objeto JSON que se valida contra el esquema. Es adecuado por su entrenamiento especifico en documento-a-JSON y su decodificacion greedy determinista.
- Procesamiento de formularios en back-office: conversion de formularios escaneados (previamente OCR-izados) a registros estructurados para su insercion en bases de datos, aprovechando el modo JSON-object para garantizar salida parseable.
- Pipelines de automatizacion documental en vLLM: despliegue como endpoint compatible con OpenAI y consumo desde servicios internos con response_format json_object, integrándose en flujos ETL.
- Enriquecimiento de datos para analitica: extraccion de campos clave de contratos o informes para alimentar almacenes de datos, con validacion posterior de los valores extraidos.
- Preprocesamiento para agentes: uso como primer paso de un agente que necesita convertir entrada no estructurada en JSON antes de invocar herramientas o APIs.
- Generacion de datasets sinteticos de extraccion: al estar entrenado sobre datos sinteticos etiquetados programaticamente, puede servir como baseline o generador en la construccion de conjuntos de datos de extraccion.
- Moderacion y clasificacion estructurada: extraccion de campos de decision (categoria, severidad, entidades) en flujos de revision de contenido, con salida JSON validable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (8.953.803.264 parametros x 2 bytes), mas overhead de KV cache y activaciones; en la practica se recomienda al menos 24 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 9 GB de pesos; en 4 bits: aproximadamente 4,5 GB de pesos, mas overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto limitado o en cuantizacion 8/4 bits.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16 con contexto reducido, o en GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: vLLM (recomendado por el autor, con --max-model-len 65536), transformers; llama.cpp/Ollama requeririan conversion a GGUF, no documentada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-StructExtract-bf16-r3 | 8.953.803.264 | 65.536 | Extraccion documento-a-JSON (LoRA fusionado) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | Modelo generalista multimodal | Apache-2.0 | Hugging Face |
| Alternativas especializadas en extraccion JSON | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los valores extraidos pueden ser incorrectos aunque el JSON sea valido: el propio autor advierte que debe validarse la salida para el uso previsto.
- El modo JSON-object solo garantiza que la salida sea JSON, no que los datos sean correctos ni que cumplan exactamente el esquema.
- El modo de razonamiento (thinking) esta desactivado por defecto; no se ha evaluado su comportamiento con razonamiento activado.
- El encoder de vision ha sido eliminado: no acepta imagenes, solo texto.
- No se especifican los idiomas soportados; el rendimiento fuera del ingles (u otros idiomas del dataset sintetico) es desconocido.
- Riesgo de alucinacion en campos no presentes en el documento; el entrenamiento con datos sinteticos puede no cubrir la variabilidad de documentos reales.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero al ser un derivado del modelo base, se heredan sus condiciones; verificar la licencia del modelo base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad, lo que supone un riesgo adicional para produccion.
- No se documentan requisitos de contexto mas alla del ejemplo de despliegue; contextos muy largos pueden degradar la precision de extraccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suraj527/Qwen3.5-9B-StructExtract-bf16-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/c202236235762e1c871ad0ccb60c8ee5ba337b9a/LICENSE
