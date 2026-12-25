# Xylolabs/gemma-4-31B-it-GGUF

## Resumen

Gemma 4 31B IT GGUF es la version cuantizada en formato GGUF del modelo multimodal `google/gemma-4-31B-it`, preparada por Xylolabs para su ejecucion con llama.cpp en CUDA, Metal o CPU. El modelo base es un modelo de Google de 30.697 millones de parametros con pipeline `image-text-to-text`, es decir, acepta imagenes y texto como entrada y genera texto como salida, e incorpora un modo de razonamiento configurable mediante la plantilla de chat.

La relevancia de esta publicacion radica en que ofrece 18 ficheros cuantizados (desde IQ2_M de 10,7 GB hasta Q8_0 de 32,6 GB) acompanados de metricas de fidelidad frente a la referencia BF16 en GPU completa (divergencia KL media y acuerdo top-1). Esto permite elegir un compromiso concreto entre memoria y perdida de calidad: por ejemplo, Q4_K_M (18,3 GB) conserva un 93,69 % de acuerdo top-1 con una KL media de 0,0353, mientras que Q5_K_M (21,8 GB) sube al 96,75 %.

El repositorio incluye tambien los sidecars de proyeccion multimodal (`mmproj`) en F16 y Q8_0, lo que habilita el uso de entrada de imagen en llama.cpp, y un fichero de importancia `imatrix` de 27,52 MB para cuantizaciones guiadas por importancia. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es Gemma 4 de Google; la model card no detalla la arquitectura interna) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 64K en configuracion de 48 GB de memoria; 32K recomendado con 24-32 GB (la model card no declara la ventana maxima del modelo base) |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, Q3_K_M, IQ4_XS-imat, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (18 ficheros en total); sidecars mmproj en F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La model card de esta publicacion no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento: no se especifican tipo de transformer, mecanismos de atencion, numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo unico que se indica es que se trata de una conversion a GGUF y cuantizacion de los pesos originales de `google/gemma-4-31B-it`, realizada por Xylolabs, con licencia Apache 2.0.

La innovacion tecnica destacable de esta ficha es el proceso de cuantizacion: se publica un fichero `gemma-4-31B-it.imatrix` (27,52 MB) que actua como matriz de importancia para las cuantizaciones IQ, y se reportan metricas de fidelidad frente a la referencia BF16 ejecutada con `-ngl 99` sobre 8x1024 fragmentos de la plantilla de chat. Ademas, la plantilla de chat admite el parametro `enable_thinking` para activar o desactivar el modo de razonamiento: con `--chat-template-kwargs '{"enable_thinking":false}'` el modelo responde directamente.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat compatible con `--jinja`.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), habilitada en llama.cpp mediante los sidecars `mmproj-gemma-4-31B-it-F16.gguf` o `mmproj-gemma-4-31B-it-Q8_0.gguf`.
- Modo de razonamiento activable o desactivable mediante `enable_thinking` en la plantilla de chat.
- Soporte multilingue limitado a los idiomas declarados: ingles y coreano.
- Ejecucion en llama.cpp sobre CUDA, Metal y CPU, incluyendo `llama-cli` y `llama-server`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, audio ni vision especializada mas alla de la entrada de imagen generica.

## Casos de uso

- Asistente conversacional local con entrada de imagen: usando `llama-server` con el sidecar `mmproj` en Q8_0 (0,810 GB), se puede desplegar un asistente que responde preguntas sobre capturas de pantalla, diagramas o fotos en una estacion de trabajo equipada con una GPU de 32 GB, donde el fichero Q5_K_M (21,8 GB) deja margen para 32K de contexto.
- Analisis de documentos con imagenes en un flujo de trabajo interno: la combinacion de contexto de 32K y `enable_thinking` permite procesar paginas escaneadas con instrucciones de razonamiento paso a paso, aunque con atencion a las limitaciones idiomaticas del modelo (solo en y ko).
- Despliegue en portatiles o equipos con GPU de 24 GB: con `gemma-4-31B-it-Q3_K_M.gguf` (15,3 GB) y 32K de contexto, se puede ejecutar el modelo en una RTX 4090 o similar, aceptando una perdida medible (89,26 % de acuerdo top-1, KL media 0,1059) a cambio de caber en VRAM consumer.
- Prototipado y evaluacion de calidad de cuantizaciones: el repositorio publica `BENCHMARKS.md`, graficas de KL media y top-1 por tamano de fichero, lo que permite a un equipo de investigacion reproducir la eleccion de cuantizacion en funcion de su presupuesto de memoria.
- Inferencia en CPU o entornos sin GPU dedicada: los GGUF de menor tamano (IQ2_M de 10,749 GB, IQ3_XXS de 11,831 GB) son la unica opcion practica con llama.cpp sobre CPU, aunque con el mayor coste de fidelidad (79,60 % y 84,64 % de top-1 respectivamente).
- Integracion en herramientas de agente de codigo: la model card propone un prompt para que un agente de codigo ejecute el modelo en llama.cpp siguiendo las instrucciones de arranque, util para automatizar la puesta en marcha de entornos de pruebas.
- Servicio de chat compatible con la API de llama.cpp: con la etiqueta `endpoints_compatible` y `llama-server`, se puede exponer el modelo como backend detras de un cliente existente sin cambiar la logica de aplicacion.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados son las metricas de fidelidad de cada cuantizacion frente a la referencia BF16 en GPU completa (`-ngl 99`, 8x1024 fragmentos de plantilla de chat). No se publican resultados de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales respecto al modelo base.

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Xylolabs IQ2_M | 10,749 GB | 0,3654 | 79,60 % |
| Xylolabs IQ3_XXS | 11,831 GB | 0,2274 | 84,64 % |
| Xylolabs Q3_K_M | 15,287 GB | 0,1059 | 89,26 % |
| Xylolabs IQ4_XS-imat | 16,736 GB | 0,0497 | 93,03 % |
| Xylolabs Q4_K_M | 18,308 GB | 0,0353 | 93,69 % |
| Xylolabs Q5_K_M | 21,846 GB | 0,0114 | 96,75 % |
| Xylolabs Q6_K | 25,201 GB | 0,0044 | 97,97 % |
| Xylolabs Q8_0 | 32,636 GB | 0,0015 | 98,78 % |

Ademas, la model card indica que todos los 18 ficheros y las comparaciones entre cuantizadores estan en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia segun la tabla de la model card:
  - 24 GB de memoria: `gemma-4-31B-it-Q3_K_M.gguf` (15,3 GB) con contexto de 32K.
  - 32 GB de memoria: `gemma-4-31B-it-Q5_K_M.gguf` (21,8 GB) con contexto de 32K.
  - 48 GB de memoria: `gemma-4-31B-it-Q8_0.gguf` (32,6 GB) con contexto de 64K.
- Para las cuantizaciones mas pequenas (IQ2_M de 10,749 GB, IQ3_XXS de 11,831 GB), no se publica una recomendacion de memoria ni de contexto en la model card.
- Si cabe en GPU consumer: la configuracion de 24 GB con Q3_K_M es compatible con tarjetas de 24 GB de VRAM como la RTX 4090; no se han detallado otras tarjetas concretas (A100, H100, RTX 3090) en la informacion disponible.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) sobre CUDA, Metal o CPU, con commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. No se mencionan vLLM, Ollama ni TGI.
- Los sidecars multimodal suman memoria adicional: 1,199 GB para `mmproj-gemma-4-31B-it-F16.gguf` y 0,810 GB para `mmproj-gemma-4-31B-it-Q8_0.gguf`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay informacion en la busqueda proporcionada sobre modelos comparables de la misma categoria (modelos multimodales de ~30 B en GGUF). Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B IT GGUF (esta ficha) | ~30,7 B | 32K-64K segun memoria | KL media 0,0015-0,3654 segun cuantizacion | Apache 2.0 | Hugging Face, llama.cpp |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte para ingles y coreano; no hay evidencia publicada de rendimiento en castellano, por lo que el uso en espanol no esta respaldado por la documentacion.
- Fidelidad de las cuantizaciones extremas: IQ2_M pierde mas del 20 % de acuerdo top-1 (79,60 %) y Q3_K_M casi un 11 % (89,26 %). Para tareas sensibles conviene partir de Q4_K_M o superior.
- No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K, evaluaciones multimodales) que permitan validar capacidades fuera de la fidelidad a BF16.
- Riesgo de alucinacion: inherente a modelos generativos; no hay datos publicados de tasas de alucinacion para Gemma 4 31B IT.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Requisito de version: es necesario usar llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; versiones antiguas pueden no soportar la plantilla de chat, los sidecars `mmproj` o el parametro `enable_thinking`.
- El repositorio ocupa 272,5 GB en total, por lo que conviene descargar solo el fichero GGUF y el sidecar que se vayan a usar.
- La licencia Apache 2.0 se aplica al paquete de esta ficha segun la model card; conviene verificar las condiciones del modelo base `google/gemma-4-31B-it` en el Hub antes de un uso comercial.
- La model card no documenta limites de contexto maximo del modelo base, ni comportamiento con prompts largos mas alla de las configuraciones de 32K y 64K listadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-31b-it-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs tensix-bfp-gptq (usado para los activos del README): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repo del modelo): https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF/blob/main/BENCHMARKS.md
