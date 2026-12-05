# WhiskyAKM/Qwen4-35B-A3B-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba) y cuantizado por el usuario WhiskyAKM. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35B parametros totales y 3B parametros activos por token, disenado para generacion de texto y comprension de imagenes (pipeline image-text-to-text). La cuantizacion emplea el formato NVFP4 combinado con Q5_K e IQ4_NL, lo que reduce el peso del modelo a 30,7 GB para su uso en llama.cpp y otros runtimes compatibles con GGUF.

La caracteristica mas destacable de esta arquitectura es la inclusion de una capa PLE (probablemente "Parallel Layer Extension" o similar) que anade 20B parametros adicionales, elevando el total a 55.518.096.796 parametros segun los datos de safetensors. Esta capa PLE puede descargarse a SSD, lo que permite ejecutar el modelo en hardware con VRAM limitada a costa de latencia adicional. El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y soporta multiples idiomas.

Este modelo es relevante porque combina la eficiencia de un MoE con solo 3B parametros activos (bajo coste computacional por token) con capacidades multimodales (vision) y una ventana de contexto que, segun los ejemplos de uso, alcanza al menos 32.768 tokens. La cuantizacion NVFP4 busca un equilibrio entre calidad y tamano, con una divergencia KL (KLD) reportada de 0,032 respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa PLE adicional |
| Parametros totales | 55.518.096.796 (35B nucleo + 20B capa PLE) |
| Parametros activos | 3B (segun model card) |
| Longitud de contexto | 32.768 tokens (valor usado en los ejemplos de la model card; no se especifica el maximo oficial) |
| Tipos de cuantizacion | NVFP4 + Q5_K (capas de atencion) + IQ4_NL (PLE); vision en BF16 |
| Idiomas soportados | Multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos por token. La innovacion principal reside en la capa PLE, que anade 20B parametros adicionales (total 55B) y que, segun la model card, puede descargarse a SSD para reducir los requisitos de memoria. Esta capa parece actuar como una extension de parametros de gran capacidad que no se activa completamente en cada token, permitiendo un equilibrio entre capacidad y eficiencia. El modelo es multimodal (image-text-to-text), con un proyector de vision separado en BF16 (mmproj.gguf, 0,9 GB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en la informacion proporcionada. La cuantizacion NVFP4 combina precision de 4 bits (NVFP4) en algunas capas con Q5_K en las capas de atencion e IQ4_NL en la capa PLE, logrando un tamano de 30,7 GB con una divergencia KL de 0,032 respecto al modelo original.

## Capacidades

- Generacion de texto conversacional y razonamiento general.
- Comprension de imagenes (image-text-to-text) mediante el proyector de vision mmproj.gguf.
- Soporte multilingue (etiqueta "multilingual").
- Compatible con llama.cpp y runtimes GGUF, incluyendo llama-cli y llama-server con API compatible con OpenAI.
- Capacidad de descargar la capa PLE a SSD para reducir uso de VRAM.
- No se especifica soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.
- No se especifica soporte de audio ni otras modalidades mas alla de texto e imagen.

## Casos de uso

- Asistente conversacional multilingue: el modelo puede gestionar dialogos multi-turno en varios idiomas gracias a su soporte multilingue y a una ventana de contexto de al menos 32.768 tokens, adecuada para conversaciones largas o documentos extensos.
- Analisis de imagenes con descripcion textual: usando el proyector de vision (mmproj.gguf), se puede emplear para tareas de image-text-to-text como descripcion de imagenes, respuesta a preguntas sobre contenido visual o extraccion de informacion de capturas y documentos escaneados.
- Despliegue en servidor con API compatible con OpenAI: mediante llama-server se puede exponer un endpoint compatible con OpenAI para integrarlo en aplicaciones existentes sin cambiar el codigo cliente.
- Procesamiento de documentos largos: con 32.768 tokens de contexto, el modelo puede resumir o extraer informacion de documentos extensos en una sola pasada.
- Ejecucion en hardware con VRAM limitada: la posibilidad de descargar la capa PLE a SSD permite ejecutar el modelo en equipos con menos memoria grafica, a costa de mayor latencia, lo que lo hace util para prototipado local.
- Generacion de texto asistida en entornos de desarrollo: integrable en pipelines mediante llama.cpp para tareas de generacion de texto, resumen o reescritura en herramientas internas.
- Investigacion y evaluacion de cuantizaciones: la ficha incluye la metrica KLD (0,032), lo que permite comparar la perdida de calidad frente al modelo original en experimentos de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la divergencia KL (KLD) de 0,032 para el archivo cuantizado, que mide la diferencia respecto al modelo original, pero no se proporcionan resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF principal pesa 30,7 GB; el proyector de vision anade 0,9 GB. Con la capa PLE descargada a SSD, la VRAM necesaria se reduce (no se especifica la cantidad exacta).
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano del archivo, se requeriria al menos una GPU con 32 GB o mas de VRAM si se carga todo en memoria (por ejemplo, A100 40GB, H100, o configuraciones multi-GPU).
- Cabe en GPU de consumo: no se especifica; con 30,7 GB de pesos, no cabria en GPUs de consumo de 24 GB sin descargar la capa PLE a SSD o usar offloading parcial.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con API compatible con OpenAI), y otros runtimes compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Se puede indicar que el modelo base Qwen4-35B-A3B es el referente directo, pero no se aportan datos de rendimiento de alternativas.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-GGUF | 55,5B (35B + 20B PLE) | 3B | 32.768 (segun ejemplos) | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (original) | 55,5B | 3B | no disponible | Apache 2.0 | safetensors |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de calidad respecto al modelo original, cuantificada con una KLD de 0,032; en tareas sensibles a la precision puede degradarse el rendimiento.
- El modelo puede presentar sesgos heredados de los datos de entrenamiento del modelo base; no se detallan en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad.
- La longitud maxima de contexto no se especifica oficialmente; los ejemplos usan 32.768 tokens, pero podria ser menor o mayor.
- El soporte multilingue esta declarado, pero no se detallan los idiomas cubiertos ni su calidad relativa.
- La descarga de la capa PLE a SSD puede incrementar la latencia de forma significativa; no se proporcionan mediciones.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original.
- No se especifica soporte de tool calling ni de modo thinking, lo que limita su uso en pipelines de agentes complejos sin verificacion adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/WhiskyAKM/Qwen4-35B-A3B-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggerganov/llama.cpp
