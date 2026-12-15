# OpenVINO/Phi-3-mini-4k-instruct-int4-gq-ov

## Resumen

Phi-3-mini-4k-instruct-int4-gq-ov es una version cuantizada y convertida a formato OpenVINO IR del modelo Phi-3-mini-4k-instruct de Microsoft, publicada por el equipo de OpenVINO. El modelo original es un transformer decoder-only de 3.800 millones de parametros con una ventana de contexto de 4.096 tokens, entrenado por Microsoft sobre un corpus curado de datos sinteticos y filtrados de la web, orientado a razonamiento, codigo y matematicas en un tamano que cabe en hardware de consumo.

La relevancia de esta variante concreta reside en que los pesos han sido comprimidos a INT4 asimetrico (INT4_ASYM, ratio 1.0, group_size 128) mediante NNCF y empaquetados en OpenVINO IR, con el objetivo de ejecutar inferencia en la NPU integrada de los procesadores Intel Core Ultra 200V, Intel Core Ultra Series 3 e Intel Core Series 3. Esto permite desplegar un LLM de 3,8B en portatiles y equipos de sobremesa sin GPU dedicada, usando OpenVINO GenAI como runtime.

El repositorio ocupa 4,1 GB y se distribuye bajo licencia MIT, heredada del modelo base. Esta pensado para desarrolladores que quieran integrar un asistente local en Windows sobre hardware Intel con aceleracion NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-3-mini), convertido a OpenVINO IR |
| Parametros totales | 3.800 millones (modelo base Phi-3-mini-4k-instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | INT4 asimetrico (INT4_ASYM), ratio 1.0, group_size 128, comprimido con NNCF |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base esta orientado principalmente a ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente, Phi-3-mini-4k-instruct, es un transformer decoder-only denso de 3.800 millones de parametros con atencion de tipo multi-head y una ventana de contexto de 4.096 tokens. Microsoft lo entreno sobre un dataset curado que combina datos web filtrados de alta calidad con datos sinteticos generados por modelos mayores, con un enfasis declarado en razonamiento, codigo y matematicas. El ajuste final incluyo supervision y preferencias (SFT y DPO) para alinear el comportamiento instructivo.

Esta variante no modifica la arquitectura: aplica compresion de pesos con NNCF (`nncf.compress_weights`) en modo INT4_ASYM con ratio 1.0 y group_size 128, y exporta el grafo a OpenVINO IR. La model card menciona que la inferencia en NPU esta optimizada para compresion group-wise con `INT4_SYM` y group_size 128, lo que introduce una discrepancia entre el modo de compresion declarado en el repositorio (INT4_ASYM) y el recomendado para NPU (INT4_SYM); conviene verificar el comportamiento en el runtime objetivo. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en esta variante.

## Capacidades

- Generacion de texto en ingles con calidad de instruccion, orientada a tareas de razonamiento de complejidad media.
- Generacion y explicacion de codigo en lenguajes habituales (Python, JavaScript, C++, etc.), con enfasis en fragmentos cortos y medianos.
- Resolucion de problemas matematicos de nivel escolar y universitario basico.
- Soporte de instrucciones multi-turno dentro de la ventana de 4.096 tokens.
- Capacidad de seguir formatos y plantillas de chat (chat template de Phi-3).
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el modelo base esta principalmente orientado a ingles.
- Ejecucion en NPU Intel mediante OpenVINO GenAI (`ov_genai.LLMPipeline` con `device="NPU"`).

## Casos de uso

- Asistente local en portatiles Intel Core Ultra: el modelo se ejecuta en la NPU integrada con OpenVINO GenAI, permitiendo un chatbot offline con contexto de 4.096 tokens sin GPU dedicada y con consumo energetico reducido.
- Generacion de codigo en IDE para equipos de desarrollo sin GPU: al ser un modelo de 3,8B cuantizado a INT4, cabe en memoria del sistema y ofrece autocompletado y explicacion de fragmentos con latencia aceptable en NPU.
- Resumen y reescritura de documentos cortos: la ventana de 4.096 tokens permite procesar articulos, correos e informes breves en local, manteniendo los datos en el dispositivo.
- Educacion y tutoria de matematicas: el modelo base esta entrenado con enfasis en razonamiento matematico, por lo que puede resolver y explicar problemas de nivel escolar en aplicaciones educativas offline.
- Prototipado de agentes conversacionales en Windows: con OpenVINO GenAI y el pipeline de chat, se pueden construir demos de asistentes multi-turno integrados en aplicaciones de escritorio.
- Clasificacion y extraccion de informacion estructurada: el modelo puede seguir instrucciones para extraer campos de texto libre en pipelines de procesamiento documental local, sin enviar datos a la nube.
- Evaluacion de modelos en hardware Intel: util como referencia para medir throughput y latencia de un LLM de 3,8B en NPU frente a CPU y GPU en la misma plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante no incluye metricas de MMLU, HumanEval, GSM8K ni similares; solo remite a la model card del modelo original de Microsoft para obtener detalles adicionales.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 4,1 GB en disco con pesos INT4; la huella en memoria durante la inferencia es del orden de 2-3 GB, dependiendo del runtime y del contexto activo.
- GPU recomendadas: no aplica de forma principal; esta variante esta optimizada para NPU. Puede ejecutarse en CPU Intel con OpenVINO como alternativa.
- NPU objetivo: Intel Core Ultra 200V, Intel Core Ultra Series 3 e Intel Core Series 3.
- Cabe en hardware de consumo: si, en equipos con los procesadores Intel mencionados, sin necesidad de GPU dedicada.
- Runtime: OpenVINO 2026.5.1 como requisito base; en Windows, Intel NPU Driver 32.0.100.4023 como minimo.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.LLMPipeline`), con soporte de dispositivo `NPU`; tambien es posible usar OpenVINO Runtime directamente. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos GGUF o safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| OpenVINO/Phi-3-mini-4k-instruct-int4-gq-ov | 3,8B | 4.096 | OpenVINO IR INT4 | MIT | NPU Intel Core Ultra |
| microsoft/Phi-3-mini-4k-instruct | 3,8B | 4.096 | safetensors (bf16/fp16) | MIT | GPU/CPU generica |
| Phi-3-mini-128k-instruct (OpenVINO) | 3,8B | 128.000 | OpenVINO IR | MIT | NPU/CPU Intel |
| Llama-3.2-3B-Instruct | 3,2B | 128.000 | safetensors/GGUF | Llama 3.2 Community | GPU/CPU generica |

La ventaja de esta variante frente al modelo original es el tamano reducido (INT4) y la integracion con NPU Intel; su principal limitacion frente a alternativas es la ventana de contexto de 4.096 tokens, inferior a la de Phi-3-mini-128k o Llama-3.2-3B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; el modelo base hereda los sesgos de su dataset de entrenamiento, principalmente en ingles.
- Riesgo de alucinacion: presente, como en todos los LLM de este tamano; el modelo puede generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual.
- Limitacion de contexto: 4.096 tokens, insuficiente para documentos largos o conversaciones extensas; para esos casos conviene usar la variante de 128k del modelo base.
- Idioma: el modelo base esta orientado principalmente a ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; se recomienda revisar la model card del modelo original para condiciones adicionales.
- Caveat de cuantizacion: la model card declara compresion INT4_ASYM en el repositorio pero recomienda INT4_SYM para NPU; puede haber diferencias de precision o rendimiento segun el runtime y el driver.
- Compatibilidad restringida: solo funciona con OpenVINO 2026.5.1 o superior y con los procesadores Intel listados; no es portable a GPUs NVIDIA/AMD ni a otros runtimes sin reconversion.
- Requiere driver especifico en Windows (Intel NPU Driver 32.0.100.4023 o superior); el comportamiento puede variar segun la configuracion de plataforma y driver.
- El modelo tiene solo 31 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/Phi-3-mini-4k-instruct-int4-gq-ov
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Documentacion de OpenVINO IR: https://docs.openvino.ai/2024/documentation/openvino-ir-format.html
- NNCF (compresion de pesos): https://github.com/openvinotoolkit/nncf
- Guia de compresion de pesos de OpenVINO: https://docs.openvino.ai/2024/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia en NPU con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- Repositorio OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Ejemplos de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai?tab=readme-ov-file#openvino-genai-samples
- Licencia MIT: https://choosealicense.com/licenses/mit/
