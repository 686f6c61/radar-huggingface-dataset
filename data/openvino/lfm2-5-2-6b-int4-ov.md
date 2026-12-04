# OpenVINO/LFM2.5-2.6B-int4-ov

## Resumen

LFM2.5-2.6B-int4-ov es la version cuantizada a INT4 del modelo LFM2.5-2.6B de Liquid AI, convertida al formato OpenVINO IR (Intermediate Representation) por el equipo de OpenVINO (Intel) y comprimida con NNCF. El modelo base, LFM2.5-2.6B, es un modelo de generacion de texto conversacional desarrollado por Liquid AI, disenado para despliegue eficiente en entornos de recursos limitados. Esta version concreta no es un modelo nuevo, sino un artefacto de despliegue optimizado para ejecucion en CPU, GPU y NPU de Intel mediante el toolkit OpenVINO.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 2.600 millones de parametros en hardware de consumo y en dispositivos edge sin GPU dedicada, gracias a la compresion de pesos a INT4 asimetrico con group_size 128. El repositorio ocupa aproximadamente 1,6 GB, lo que lo hace adecuado para portatiles, mini-PC y sistemas embebidos con aceleracion Intel.

La informacion disponible sobre el modelo base es limitada en esta ficha: la model card remite a la model card original de LiquidAI/LFM2.5-2.6B para detalles de arquitectura, entrenamiento y limitaciones. Los datos de arquitectura, contexto y benchmarks del modelo base no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5-2.6B de Liquid AI; la model card no detalla la arquitectura) |
| Parametros totales | 2.600 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrico (INT4_ASYM), group_size 128, ratio 1.0; pesos comprimidos con NNCF |
| Idiomas soportados | arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano, japones, coreano, polaco, portugues, ruso, espanol, tailandes, vietnamita |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |
| Tamano del repositorio | 1,6 GB |
| Compatibilidad | OpenVINO >= 2026.5.0, Optimum Intel >= 2.3.0, transformers 5.2.0 |
| Libreria | openvino |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Esta publicacion es un artefacto de cuantizacion y conversion, no un modelo entrenado desde cero. El proceso aplicado es: (1) conversion del modelo base LiquidAI/LFM2.5-2.6B al formato OpenVINO IR, y (2) compresion de pesos mediante `nncf.compress_weights` en modo INT4_ASYM con group_size 128 y ratio 1.0. No se realizo ningun entrenamiento adicional, destilacion ni ajuste fino en esta version.

La arquitectura subyacente corresponde al modelo base LFM2.5-2.6B de Liquid AI. La model card de esta version no describe la arquitectura interna (si es transformer denso, MoE, SSM o hibrida), ni los datos de entrenamiento, ni si hubo RLHF/DPO. Toda esa informacion debe consultarse en la model card original de LiquidAI/LFM2.5-2.6B, que no forma parte de la informacion proporcionada. La innovacion tecnica destacable de esta publicacion es exclusivamente la compresion INT4 con OpenVINO para inferencia eficiente en hardware Intel (CPU, GPU integrada y NPU).

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline declarado (text-generation, conversational).
- Soporte multilingue en 16 idiomas: arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano, japones, coreano, polaco, portugues, ruso, espanol, tailandes y vietnamita.
- Plantilla de chat integrada (chat template) para formatear conversaciones con roles user/assistant.
- Inferencia en CPU, GPU y NPU de Intel mediante OpenVINO GenAI u Optimum Intel.
- Capacidades de tool calling, agentes, razonamiento o thinking mode: no disponibles en la informacion proporcionada (la model card no las menciona para esta version).
- Capacidades de vision o audio: no disponibles (el pipeline es exclusivamente text-generation).

## Casos de uso

- Asistente conversacional en portatiles y mini-PC con CPU Intel: el modelo cuantizado a INT4 ocupa unos 1,6 GB y puede ejecutarse con OpenVINO GenAI en CPU sin GPU dedicada, lo que permite desplegar un chatbot local en equipos de oficina.
- Generacion de texto en el edge: en dispositivos con NPU Intel (por ejemplo, AI PCs), el modelo puede ejecutarse con baja latencia para tareas de resumen o redaccion asistida sin conexion a la nube.
- Procesamiento por lotes en servidores sin GPU: al soportar inferencia en CPU con OpenVINO, es adecuado para pipelines de generacion de texto a gran escala donde el coste de GPU es prohibitivo.
- Prototipado rapido de aplicaciones RAG: los notebooks de OpenVINO incluyen ejemplos de generacion de texto con RAG, por lo que el modelo puede integrarse como generador en un sistema de recuperacion aumentada sobre documentacion interna.
- Atencion al cliente automatizada en varios idiomas: al cubrir 16 idiomas, puede gestionar conversaciones multi-turno en espanol, ingles, aleman, frances, etc., siempre que la longitud de contexto del modelo base sea suficiente (dato no disponible en esta ficha).
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en hardware Intel, los datos no salen del dispositivo, lo que encaja en casos de uso sanitarios o legales con datos sensibles.
- Integracion en aplicaciones de escritorio: mediante la API de OpenVINO GenAI se puede incrustar el modelo en herramientas nativas de Windows o Linux para funciones de asistencia de escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta version cuantizada no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas de rendimiento frente al modelo base o a otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser una cuantizacion INT4 con repositorio de 1,6 GB, la huella de pesos ronda los 1,3-1,6 GB; el consumo adicional de memoria depende de la longitud de contexto y del runtime.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. El artefacto esta orientado a hardware Intel (CPU, GPU integrada y NPU) mediante OpenVINO.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 2-4 GB de memoria libre, aunque la model card no confirma GPU dedicadas concretas; el soporte declarado es para dispositivos Intel via OpenVINO.
- Opciones de despliegue: OpenVINO GenAI (LLMPipeline), Optimum Intel (OVModelForCausalLM), con soporte para CPU, GPU y NPU. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenVINO/LFM2.5-2.6B-int4-ov | 2.600 M | no disponible | OpenVINO IR INT4 | LFM Open License v1.0 | Version cuantizada para hardware Intel |
| LiquidAI/LFM2.5-2.6B | 2.600 M | no disponible | safetensors (presumiblemente) | LFM Open License v1.0 | Modelo base original de Liquid AI |
| Otras cuantizaciones del mismo modelo base | 2.600 M | no disponible | GGUF, etc. | LFM Open License v1.0 | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa de rendimiento con alternativas de la misma categoria. La comparativa se limita a formato, licencia y origen.

## Limitaciones y advertencias

- La cuantizacion INT4 puede degradar la calidad de generacion respecto al modelo base en tareas sensibles a la precision numerica; no se han publicado evaluaciones comparativas en la informacion disponible.
- La model card remite explicitamente a la model card original de LiquidAI/LFM2.5-2.6B para las limitaciones del modelo; esta ficha no puede detallar sesgos conocidos ni riesgos de alucinacion sin esa informacion.
- El formato OpenVINO IR no es portable a runtimes como llama.cpp u Ollama; requiere OpenVINO >= 2026.5.0 y Optimum Intel >= 2.3.0, lo que limita su uso a ecosistemas Intel.
- La licencia LFM Open License v1.0 es una licencia "other" con terminos propios; es imprescindible revisar el texto completo antes de un uso comercial, ya que puede imponer restricciones adicionales.
- El modelo esta declarado como text-generation; no soporta vision, audio ni otras modalidades.
- La fecha de creacion del repositorio (2026-12-02) y el numero de descargas (15) indican que es un artefacto reciente y con poca validacion comunitaria.
- No se dispone de informacion sobre la longitud de contexto, lo que impide garantizar su idoneidad para conversaciones o documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/LFM2.5-2.6B-int4-ov
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Repositorio OpenVINO en GitHub: https://github.com/openvinotoolkit/openvino
- Instalacion de OpenVINO 2026.5: https://docs.openvino.ai/install
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de compresion de pesos: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- NNCF (Neural Network Compression Framework): https://github.com/openvinotoolkit/nncf
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Notebooks de OpenVINO (LLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=LLM
- Notebooks de OpenVINO (RAG): https://openvinotoolkit.github.io/openvino_notebooks/?search=RAG+system&tasks=Text+Generation
