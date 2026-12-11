# Xylolabs/KORMo-Web-11B-GGUF

## Resumen

KORMo-Web-11B es un modelo multimodal (image-text-to-text) de 10.756 millones de parametros (aproximadamente 11B) especializado en interaccion con interfaces web y tareas de agente GUI. Lo desarrolla KORMo-VL y esta publicado bajo licencia Apache 2.0. Esta ficha cubre concretamente la version cuantizada en GGUF publicada por Xylolabs, pensada para ejecutarse en llama.cpp sobre CUDA, Metal o CPU.

El modelo resuelve el problema del control automatizado de navegadores y aplicaciones web: recibe capturas de pantalla o imagenes de una pagina junto con instrucciones en lenguaje natural y produce acciones o descripciones sobre la interfaz. Es relevante porque combina percepcion visual con razonamiento orientado a agentes en un tamano que cabe en GPUs de consumo cuando se cuantiza a 4-6 bits.

La version GGUF incluye un proyector de vision separado (mmproj) y requiere un parche especifico (`llava-onevision.patch`) sobre un commit concreto de llama.cpp para funcionar. El modelo piensa por defecto (etiquetas think) y permite desactivar ese modo mediante un parametro de plantilla de chat. Soporta coreano e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), proyector de vision estilo LLaVA-OneVision |
| Parametros totales | 10.756.624.384 (aprox. 10,76B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun ejemplo de despliegue del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ4_NL, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S (varias pendientes) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto + tokenizer + chat template en un solo archivo; proyector de vision en mmproj F16 o Q8_0) |

## Arquitectura y entrenamiento

El modelo base KORMo-VL/KORMo-Web-11B es un transformer multimodal con un proyector de vision compatible con la arquitectura LLaVA-OneVision, segun se deduce del parche requerido en llama.cpp. La version publicada aqui es una cuantizacion GGUF del modelo base, con 10.756 millones de parametros totales. El repo incluye un imatrix (`KORMo-Web-11B.imatrix.gguf`) usado para las cuantizaciones de tipo IQ.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El modelo esta etiquetado como `gui-agent` y `web-agent`, lo que indica un entrenamiento orientado a tareas de navegacion e interaccion con interfaces. La model card menciona que el modelo "piensa por defecto" (etiquetas think), lo que sugiere un entrenamiento con capacidades de razonamiento explicito.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto.
- Comprension de capturas de pantalla de paginas web y descripcion de su contenido.
- Control de agentes GUI y web: interpretacion de interfaces para proponer acciones.
- Modo de razonamiento explicito por defecto (etiquetas think), desactivable con `enable_thinking: false`.
- Soporte de tool calling / function calling mediante plantilla Jinja (`--jinja`).
- Capacidades multilingues limitadas a coreano e ingles.
- Procesamiento de imagenes mediante proyector de vision separado (mmproj).
- Conversacion multi-turno con contexto de hasta 32K tokens.

## Casos de uso

- Automatizacion de navegacion web: el modelo recibe capturas de pantalla de una pagina y genera descripciones o acciones para rellenar formularios, hacer clic en elementos o extraer informacion, aprovechando su entrenamiento especifico como web-agent.
- Testing de interfaces de usuario: integrado en pipelines de QA, puede describir el estado visual de una pagina tras un despliegue y detectar regresiones en el layout o en elementos interactivos.
- Asistentes de accesibilidad: dado que interpreta imagenes de interfaces, puede generar descripciones textuales de paginas web para usuarios con discapacidad visual, con contexto de 32K tokens para paginas largas.
- Extraccion de datos de capturas: conversion de informacion visual (tablas, listas, formularios) en texto estructurado para pipelines de scraping asistido.
- Agentes de automatizacion de escritorio: con su etiqueta gui-agent, puede integrarse en bucles de razonamiento multi-paso para operar aplicaciones mediante capturas de pantalla sucesivas.
- Despliegue local en estaciones de trabajo: al caber en GPUs de consumo con cuantizaciones Q4 (6,56 GB), permite prototipar agentes web sin depender de APIs externas, con licencia Apache 2.0 para uso comercial.
- Documentacion tecnica asistida: descripcion automatica de capturas de pantalla de paneles de administracion o dashboards en ingles o coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente aporta metricas de fidelidad de la cuantizacion frente al modelo BF16 (divergencia KL y top-1 sobre WikiText-2, chat y held-out):

| Cuantizacion | Tamano | KL WikiText-2 | top-1 | KL chat | top-1 | KL held-out | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 11,44 GB | 0,001357 | 98,30% | 0,004699 | 98,40% | 0,000973 | 98,52% |
| Q6_K | 8,83 GB | 0,002771 | 97,58% | 0,006418 | 97,77% | 0,002077 | 97,82% |
| Q5_K_M | 7,66 GB | 0,006964 | 95,99% | 0,010319 | 96,52% | 0,004865 | 96,88% |
| Q4_K_M | 6,56 GB | 0,016915 | 94,06% | 0,028158 | 94,45% | 0,013323 | 94,48% |
| Q4_K_S | 6,23 GB | 0,022264 | 93,11% | 0,034518 | 93,80% | 0,017122 | 93,84% |
| IQ4_XS | 5,90 GB | 0,027927 | 92,33% | 0,042670 | 92,99% | 0,021583 | 92,86% |
| Q3_K_M | 5,31 GB | 0,051346 | 89,69% | 0,070909 | 90,91% | 0,038036 | 90,66% |
| IQ3_M | 4,98 GB | 0,085897 | 87,25% | 0,127902 | 87,67% | 0,067227 | 88,11% |

## Requisitos de hardware

- VRAM estimada: desde unos 3 GB (IQ1_S, 2,58 GB de pesos) hasta 11,4 GB (Q8_0) para el modelo de texto; anadir entre 0,59 GB (mmproj Q8_0) y 0,87 GB (mmproj F16) para el proyector de vision.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) para Q8_0 con contexto de 32K; RTX 5090 (32 GB) para Q8_0 con mayor margen; GPUs con 8-12 GB para Q4_K_M o Q5_K_M.
- Cabe en GPU de consumo: si, desde Q4_K_M (6,56 GB) en adelante en GPUs de 8 GB o mas; cuantizaciones Q3 e inferiores permiten GPUs de 6 GB o menos.
- Opciones de despliegue: llama.cpp (rama con el parche `llava-onevision.patch` aplicado sobre el commit `e4b620af19f02960dea7a3a81de7c5805aa3a333`), con `llama-server` o `llama-mtmd-cli`; soporte CUDA, Metal y CPU.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks para comparar directamente con alternativas. A continuacion se comparan caracteristicas estructurales con modelos multimodales de tamano similar orientados a agentes:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| KORMo-Web-11B (GGUF) | ~10,76B | 32K | ko, en | Apache 2.0 | GGUF |
| Qwen2.5-VL-7B | ~7B | 32K (extensible) | multilingue | Apache 2.0 | safetensors, GGUF |
| LLaVA-OneVision-7B | ~7B | 32K | en | Apache 2.0 | safetensors, GGUF |
| InternVL2-8B | ~8B | 8K-32K | multilingue | MIT | safetensors |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion en la interpretacion de imagenes y en la generacion de acciones sobre interfaces, especialmente con cuantizaciones agresivas (Q3 e inferiores).
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_S, IQ3_XXS, Q2_K, IQ2_*, IQ1_*) estan marcadas como pendientes y orientadas a entornos con memoria muy limitada; la degradacion de calidad es significativa (top-1 por debajo del 88% en IQ3_M).
- Requiere aplicar un parche especifico a un commit concreto de llama.cpp; no funciona con versiones estandar sin ese parche.
- El modelo piensa por defecto, lo que incrementa la latencia y el consumo de tokens; es necesario desactivar el modo think para respuestas directas.
- No se han publicado datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar el cumplimiento de las condiciones de los datos de entrenamiento del modelo base, no documentadas aqui.
- El repo ocupa 97,2 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Licencia: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF/blob/main/LICENSE
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/e4b620af19f02960dea7a3a81de7c5805aa3a333
- Parche de vision: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF/resolve/main/llava-onevision.patch
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
