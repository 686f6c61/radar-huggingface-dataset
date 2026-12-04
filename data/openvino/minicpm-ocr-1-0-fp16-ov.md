# OpenVINO/MiniCPM-OCR-1.0-fp16-ov

## Resumen

MiniCPM-OCR-1.0-fp16-ov es la conversion al formato OpenVINO IR (Intermediate Representation) del modelo MiniCPM-OCR-1.0 desarrollado por OpenBMB. Se trata de un modelo multimodal de tipo image-text-to-text especializado en reconocimiento optico de caracteres (OCR) y comprension de documentos, que acepta imagenes junto con instrucciones en lenguaje natural y genera texto estructurado a partir de ellas. Esta version concreta la publica el equipo de OpenVINO (Intel) para su despliegue optimizado sobre hardware Intel (CPU, GPU integrada y NPU) mediante el toolkit OpenVINO.

El modelo resuelve el problema de extraer texto de imagenes de documentos, recibos, formularios y capturas de pantalla de forma conversacional: en lugar de un pipeline OCR clasico por etapas, se le pasa una imagen y una instruccion textual (por ejemplo "Text Recognition:") y el modelo devuelve el contenido reconocido. Al estar convertido a OpenVINO IR con pesos en fp16, esta pensado para inferencia en entornos sin GPU dedicada, como portatiles con CPU Intel o dispositivos edge con NPU.

La relevancia actual radica en que permite ejecutar un modelo OCR multimodal de forma local y con licencia Apache 2.0, sin depender de servicios en la nube. El repositorio ocupa 2,9 GB en fp16 y soporta ingles y chino. No se dispone de informacion publica sobre el numero exacto de parametros ni la longitud de contexto en la documentacion consultada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM-OCR-1.0, multimodal image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (pesos en precision media); otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation), compatible con OpenVINO 2026.5.0+ y Optimum Intel 2.3.0+ |

## Arquitectura y entrenamiento

La model card de esta conversion no detalla la arquitectura interna del modelo base MiniCPM-OCR-1.0; unicamente indica que se trata de un modelo image-text-to-text convertido a OpenVINO IR. Por la naturaleza de la tarea (OCR y comprension de documentos) y la familia MiniCPM, se trata de un modelo multimodal que combina un codificador visual con un decodificador de lenguaje, pero no se especifican en la informacion disponible el tipo exacto de transformer, el numero de capas, la dimension oculta ni el tamano del vocabulario.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La conversion a OpenVINO IR preserva los pesos del modelo original en fp16 y no introduce cambios arquitectonicos; su unico proposito es optimizar la inferencia sobre el runtime de OpenVINO. Para detalles de entrenamiento debe consultarse la model card del modelo original de OpenBMB.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos, recibos, formularios y capturas.
- Generacion de texto a partir de imagenes con instrucciones en lenguaje natural (pipeline image-text-to-text).
- Interaccion conversacional multimodal: acepta mensajes con contenido de imagen y texto combinados.
- Extraccion de texto estructurado mediante prompts como "Text Recognition:".
- Soporte de inferencia local en CPU, GPU integrada y NPU mediante OpenVINO.
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision general mas alla de OCR, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de recibos y facturas: se pasa la imagen del recibo al modelo con un prompt de reconocimiento y se obtiene el texto para su volcado a un sistema de contabilidad, ejecutandose en local sobre CPU Intel sin coste de API.
- Extraccion de texto de formularios escaneados: el modelo reconoce campos impresos en documentos administrativos y devuelve el contenido para su validacion posterior en un pipeline de gestion documental.
- Procesamiento por lotes en el edge: al ejecutarse con OpenVINO en dispositivos con NPU o GPU integrada, permite OCR en kioscos, escaneres de oficina o equipos industriales desconectados de la nube.
- Indexacion de documentos para busqueda: el texto reconocido de capturas y PDFs renderizados se almacena en un indice de busqueda o en un sistema RAG, aprovechando la licencia Apache 2.0 para uso comercial.
- Accesibilidad: conversion de imagenes de texto (capturas, fotos de carteles) a texto legible para lectores de pantalla o sintesis de voz, en aplicaciones de escritorio con CPU Intel.
- Preprocesado en pipelines de NLP: el modelo actua como primer eslabon que convierte imagenes en texto que alimenta despues a otro modelo de lenguaje o a un clasificador, reduciendo la dependencia de servicios OCR externos.
- Prototipado rapido en portatiles: con Optimum Intel y OpenVINO GenAI, un desarrollador puede probar el modelo en su equipo sin GPU dedicada, gracias a los pesos fp16 y al soporte de CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 2,9 GB en fp16; se requiere al menos esa cantidad de memoria libre para cargar los pesos, mas overhead del runtime y del procesador de imagenes.
- GPU recomendadas: no se especifican; el modelo esta optimizado para hardware Intel (CPU, GPU integrada y NPU) mediante OpenVINO.
- Cabe en GPU consumer: si, en la medida en que se ejecute sobre GPU integrada Intel o GPU dedicada con suficiente memoria (2,9 GB de pesos); no se documentan requisitos para GPUs NVIDIA.
- Opciones de despliegue: OpenVINO GenAI (VLMPipeline), Optimum Intel (OVModelForVisualCausalLM), runtime de OpenVINO 2026.5.0 o superior.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo base MiniCPM-OCR-1.0 de OpenBMB es la alternativa directa (mismos pesos, formato PyTorch y licencia Apache 2.0), mientras que esta version OpenVINO se distingue por su formato IR optimizado para hardware Intel. No se dispone de comparaciones con otros modelos OCR multimodales en los datos consultados.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion y de errores de reconocimiento en imagenes de baja calidad, rotadas o con tipografias complejas; la model card remite a las limitaciones del modelo original.
- No se documentan sesgos especificos; al ser un modelo entrenado principalmente con datos en ingles y chino, puede presentar sesgos linguisticos y culturales.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la model card del modelo original para condiciones adicionales.
- Requiere OpenVINO 2026.5.0 o superior y Optimum Intel 2.3.0 o superior; versiones anteriores no son compatibles.
- El modelo esta orientado a OCR y comprension de documentos; no debe asumirse capacidad de vision general, razonamiento complejo ni tool calling.
- Al ser una conversion de formato, cualquier limitacion del modelo base se hereda en esta version.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/MiniCPM-OCR-1.0-fp16-ov
- Modelo original: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Documentacion de OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel y OpenVINO: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-optimum-intel.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Notebook de OCR con MiniCPM-OCR: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/minicpm-ocr
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Repositorio de OpenVINO en GitHub: https://github.com/openvinotoolkit/openvino
- Instalacion de OpenVINO 2026.5: https://docs.openvino.ai/install
- OpenVINO Toolkit (Intel): https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- OpenVINO en Wikipedia: https://en.wikipedia.org/wiki/OpenVINO
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
