# OpenVINO/MiniCPM-OCR-1.0-int8-ov

## Resumen

MiniCPM-OCR-1.0-int8-ov es la conversion al formato OpenVINO IR del modelo MiniCPM-OCR-1.0 de OpenBMB, un modelo multimodal de tipo image-text-to-text especializado en reconocimiento optico de caracteres (OCR) y extraccion de texto a partir de imagenes. Esta version la publica OpenVINO, el equipo de Intel responsable del toolkit de inferencia, y comprime los pesos a INT8 mediante NNCF para reducir el tamano del repositorio hasta aproximadamente 1,5 GB y acelerar la inferencia en hardware Intel (CPU, GPU integrada y NPU).

El modelo original es un VLM conversacional que acepta imagenes y texto como entrada y genera texto como salida, con soporte para los idiomas ingles y chino. La version OpenVINO mantiene la licencia Apache 2.0 del modelo base y esta pensada para despliegues en entornos de produccion sobre infraestructura Intel, desde AI PCs hasta servidores y dispositivos de borde.

Su relevancia actual radica en que permite ejecutar un modelo OCR multimodal en hardware de consumo sin GPU dedicada, gracias a la compresion INT8 y al backend OpenVINO, lo que facilita casos de digitalizacion documental, extraccion de datos de recibos y automatizacion de procesos en local. No se dispone de datos publicados sobre el numero exacto de parametros ni la longitud de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) image-text-to-text; pesos en formato OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (INT8_ASYM para el modelo de lenguaje; INT8_SYM para embedding y vision), group_size -1 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (modelo optimizado); modelo base original en safetensors (no confirmado en la informacion) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original MiniCPM-OCR-1.0 (numero de capas, dimensiones, mecanismo de atencion ni composicion del dataset de entrenamiento). Se sabe que se trata de un modelo multimodal de tipo image-text-to-text, es decir, un VLM que combina un codificador visual con un modelo de lenguaje para procesar imagenes y generar texto. La version publicada por OpenVINO no reentrena el modelo: unicamente convierte los pesos al formato IR y aplica compresion de pesos con NNCF.

El proceso de cuantizacion utiliza `nncf.compress_weights` con modo INT8_ASYM para el modelo de lenguaje y INT8_SYM para los componentes de embedding y vision, con group_size -1 (cuantizacion por canal). Esta compresion reduce el tamano del modelo y acelera la inferencia en CPU y NPU Intel, a costa de una posible perdida menor de precision que no se cuantifica en la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo original.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes: extraccion de texto de recibos, documentos y capturas.
- Generacion de texto a partir de imagenes en un formato conversacional multi-turno (pipeline image-text-to-text).
- Procesamiento conjunto de imagen y texto mediante plantilla de chat (`apply_chat_template`).
- Soporte de inferencia en CPU, GPU y NPU a traves de OpenVINO.
- Compatibilidad con Optimum Intel y OpenVINO GenAI para integracion en pipelines de Python.
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision avanzada mas alla de OCR, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de recibos y facturas: el modelo recibe la imagen de un recibo y devuelve el texto reconocido, tal como muestra el ejemplo de la model card con la prompt "Text Recognition:". Es adecuado por su naturaleza especializada en OCR y su bajo coste de despliegue en INT8.
- Extraccion de datos en AI PCs: al ejecutarse sobre OpenVINO en CPU o NPU, permite procesar documentos localmente sin enviar imagenes a la nube, lo que resulta util en entornos con requisitos de privacidad.
- Automatizacion de archivo documental: integrado en un pipeline por lotes, puede transcribir lotes de imagenes escaneadas y volcar el texto a un sistema de gestion documental.
- Procesamiento en dispositivos de borde: su tamano comprimido (repositorio de 1,5 GB) y el soporte de OpenVINO para hardware Intel lo hacen viable en equipos sin GPU dedicada para tareas de captura y lectura de texto en campo.
- Asistencia a personas con discapacidad visual: lectura en voz alta de texto presente en imagenes capturadas por camara, ejecutandose en local sobre un portatil con CPU Intel.
- Preprocesamiento para pipelines RAG: conversion de documentos escaneados a texto antes de indexarlos en un sistema de recuperacion, usando el modelo como etapa de OCR en la ingestion.
- Verificacion de documentos en procesos internos: comprobacion de que el texto de una imagen coincide con datos esperados, aprovechando la inferencia de baja latencia en INT8 sobre CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision OCR, latencia ni throughput, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa aproximadamente 1,5 GB en INT8, por lo que la inferencia requiere del orden de 2 GB de memoria, aunque la cifra exacta no se especifica en la informacion.
- GPU recomendadas: no se detallan; el modelo esta optimizado para hardware Intel (CPU, GPU integrada y NPU) mediante OpenVINO. No se confirma soporte para A100, H100 o RTX 4090 en esta version.
- Cabe en GPU de consumo: si, en el sentido de que puede ejecutarse en CPU y GPU integrada Intel gracias a la compresion INT8; no se especifican modelos concretos de GPU de consumo.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`), Optimum Intel (`OVModelForVisualCausalLM`), y el notebook de OpenVINO Notebooks para OCR con MiniCPM-OCR. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta version.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables (parametros, contexto, rendimiento o licencia) que permitan una comparativa rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se documenta soporte de castellano ni de otros idiomas.
- Al ser una conversion cuantizada a INT8, puede presentar una perdida de precision respecto al modelo original en FP32/BF16, no cuantificada en la model card.
- Riesgo de alucinacion inherente a los modelos generativos: puede producir texto no presente en la imagen, especialmente en documentos de baja calidad.
- La model card remite a la del modelo original para las limitaciones; no se detallan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial con atribucion; conviene revisar los terminos del modelo base original.
- Requiere OpenVINO 2026.5.0 o superior y Optimum Intel 2.3.0 o superior; versiones anteriores no son compatibles.
- El modelo esta orientado a hardware Intel; el rendimiento en otras plataformas no esta documentado.
- No se documentan capacidades de agente, tool calling ni razonamiento multi-paso, por lo que no deberia asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/MiniCPM-OCR-1.0-int8-ov
- Modelo base original: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Repositorio de OpenVINO en GitHub: https://github.com/openvinotoolkit/openvino
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Notebook de OCR con MiniCPM-OCR: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/minicpm-ocr
- Guia de compresion de pesos de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- NNCF: https://github.com/openvinotoolkit/nncf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
