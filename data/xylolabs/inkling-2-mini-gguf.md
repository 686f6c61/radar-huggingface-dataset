# Xylolabs/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es la coleccion de cuantizaciones GGUF del modelo multimodal Inkling-2-Mini de Thinking Machines, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de arquitectura MoE (mixture of experts) con 26.070.390.272 parametros totales y capacidad de entrada imagen-texto ("image-text-to-text"), orientado a inferencia conversacional local y en servidores con llama-server.

La relevancia de esta publicacion radica en que ofrece ocho variantes cuantizadas (desde NVFP4 de 22,92 GB hasta IQ2_XXS de 8,49 GB) con metricas de fidelidad frente a F32 (KL divergence y top-1 agreement en WikiText-2, chat y held-out), lo que permite elegir el compromiso entre tamano y precision. Ademas, incluye un proyector de vision separado (mmproj) y matrices de importancia (imatrix) para reproducir las cuantizaciones.

El modelo base es de noviembre de 2026 y la cuantizacion se actualizo en diciembre de 2026 con block GPTQ en IQ3_XXS. La licencia es Apache 2.0, sujeta a la politica de uso aceptable de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer multimodal imagen-texto |
| Parametros totales | 26.070.390.272 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, NVFP4-Lite, NVFP4-XL, IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K, IQ2_XXS (mas proyector mmproj Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La model card indica que el modelo base es `thinkingmachines/Inkling-2-Mini` y que la arquitectura es MoE, con capacidad de entrada imagen-texto. El repositorio no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; toda esa informacion figura como no disponible en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: las cinco variantes IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K e IQ2_XXS se derivan del archivo NVFP4 mediante tipos mixtos por tensor y una importance matrix propia, con block GPTQ aplicado a IQ3_XXS. La vision se gestiona con un proyector separado (`mmproj-Inkling-2-Mini-Q8_0.gguf`, 345,91 MB) que se pasa a llama-server mediante `--mmproj`. Se requiere llama.cpp release `b12611` o posterior; versiones anteriores omiten las escalas NVFP4 por experto y producen salidas incorrectas.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes combinada con texto mediante el proyector mmproj.
- Soporte de modo solo texto (omitiendo `--mmproj` en llama-server).
- Compatible con endpoints (tag `endpoints_compatible`).
- Arquitectura MoE, lo que permite activar solo un subconjunto de expertos por token (numero de parametros activos no disponible).
- Capacidades de tool calling, agentes, razonamiento multi-paso o thinking mode: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional local con entrada de imagen: usando llama-server con `--mmproj` y `--jinja`, el modelo puede procesar preguntas sobre imagenes (capturas, diagramas, fotos) en un entorno sin dependencia de la nube, gracias al proyector Q8_0 incluido.
- Despliegue en equipos con VRAM limitada: la variante IQ3_XXS (11,66 GB) o Q2_K (9,14 GB) permite ejecutar un modelo MoE de 26.000 millones de parametros en GPUs de consumo de gama alta, con perdidas de fidelidad acotadas y medidas (top-1 del 94,1 % y 87,9 % respectivamente frente a F32).
- Servidor de inferencia con endpoints compatibles: el tag `endpoints_compatible` y el uso de llama-server con `--jinja` facilitan integrar el modelo en infraestructuras que ya exponen una API compatible con OpenAI.
- Pipeline de vision por lotes en CPU o GPU mixta: al ser GGUF con llama.cpp, se puede desplegar en servidores sin GPU dedicada usando cuantizaciones bajas (Q2_K, IQ2_XXS) para tareas de descripcion o clasificacion de imagenes con requisitos de latencia laxos.
- Evaluacion y seleccion de cuantizacion: las metricas KL y top-1 publicadas por variante permiten a un equipo elegir la cuantizacion optima segun su presupuesto de memoria y su tolerancia a degradacion, sin tener que re-evaluar cada archivo.
- Reproduccion de cuantizaciones personalizadas: las matrices de importancia publicadas (`.imatrix`) y el proyector permiten regenerar cuantizaciones propias con llama.cpp y block GPTQ, util para ajustar el modelo a un dominio concreto.
- Uso en investigacion sobre cuantizacion de MoE: la tabla comparativa de ocho variantes con KL en WikiText-2, chat y held-out sirve como referencia para estudiar el impacto de la cuantizacion en modelos MoE multimodales.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a F32 (KL divergence y top-1 agreement) para cada cuantizacion. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 | 22,92 GB | 0,0023 | 98,0 % | 0,0219 | 97,4 % | 0,0021 | 98,1 % |
| NVFP4-Lite | 17,63 GB | 0,0030 | 97,6 % | 0,0194 | 97,3 % | 0,0027 | 97,9 % |
| NVFP4-XL | 17,61 GB | 0,0026 | 97,8 % | 0,0214 (†) | 97,2 % | 0,0024 | 97,9 % |
| IQ4_XS | 15,73 GB | 0,0037 | 97,4 % | 0,0232 (†) | 96,9 % | 0,0035 | 97,5 % |
| Q3_K_M | 13,63 GB | 0,0153 | 94,9 % | 0,0450 (†) | 95,1 % | 0,0134 | 95,3 % |
| IQ3_XXS | 11,66 GB | 0,0193 | 94,1 % | 0,0511 | 94,1 % | 0,0154 | 94,9 % |
| Q2_K | 9,14 GB | 0,0857 | 87,9 % | 0,1470 (†) | 88,8 % | 0,0733 | 89,1 % |
| IQ2_XXS | 8,49 GB | 0,1086 | 86,2 % | 0,1962 (†) | 87,9 % | 0,0900 | 87,8 % |

(†) El texto de calibracion de estos archivos comparte formulacion con el texto de test de chat (aproximadamente el 2 % de sus ventanas de 48 caracteres), por lo que su KL de chat resulta baja; la comparacion debe hacerse en WikiText-2 y held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,49 GB (IQ2_XXS) y 22,92 GB (NVFP4) solo para los pesos; hay que sumar el proyector mmproj Q8_0 (345,91 MB) y el overhead de contexto KV.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, las variantes de 8-12 GB caben en GPUs de consumo de gama alta; las de 15-23 GB requieren GPUs de 24 GB o superiores.
- Cabe en GPU de consumo: si, en las cuantizaciones IQ2_XXS (8,49 GB), Q2_K (9,14 GB), IQ3_XXS (11,66 GB) y Q3_K_M (13,63 GB), segun el modelo concreto de GPU y el contexto configurado.
- Opciones de despliegue: llama.cpp (release `b12611` o posterior) y llama-server con `--mmproj` y `--jinja`; el modelo base es compatible con el ecosistema llama.cpp. vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado modelos comparables en la informacion disponible. La model card menciona "All files and rivals" en `BENCHMARKS.md`, pero no se incluyen los datos de esos rivales en la informacion proporcionada. Como referencia interna, la comparativa entre cuantizaciones del mismo modelo se recoge en la tabla de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; el modelo es de tipo conversacional y multimodal, por lo que conviene validar salidas en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, pero el uso esta sujeto a la Model Acceptable Use Policy de Thinking Machines; revisar ambos documentos antes de uso comercial.
- Dependencia critica de version: se requiere llama.cpp `b12611` o posterior; versiones anteriores omiten las escalas NVFP4 por experto y producen salida incorrecta.
- Las cuantizaciones Q2_K e IQ2_XXS degradan notablemente la fidelidad (KL 0,0857 y 0,1086 en WikiText-2; top-1 87,9 % y 86,2 %), por lo que no son adecuadas para tareas sensibles a precision.
- Las metricas de chat de NVFP4-XL, IQ4_XS, Q3_K_M, Q2_K e IQ2_XXS estan marcadas con (†) por solapamiento entre calibracion y test; no deben usarse como unica referencia de calidad.
- El modelo requiere el proyector mmproj para tareas de vision; omitirlo desactiva la entrada de imagen.
- Numero de parametros activos no disponible, lo que dificulta estimar coste computacional por token.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/inkling-2-mini-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Politica de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/blob/main/LICENSE
