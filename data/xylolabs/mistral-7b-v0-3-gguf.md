# Xylolabs/Mistral-7B-v0.3-GGUF

## Resumen

Mistral-7B-v0.3-GGUF es una version cuantizada en formato GGUF del modelo base Mistral-7B-v0.3, publicada por Xylolabs. El modelo original, desarrollado por Mistral AI, es un transformer denso de 7.248.023.552 parametros (aproximadamente 7,25 mil millones) orientado a generacion de texto, con una ventana de contexto de 32.768 tokens. Esta ficha se centra en las cuantizaciones publicadas en el repositorio, que van desde Q8_0 (7,703 GB) hasta IQ1_S (1,615 GB) y estan pensadas para ejecutarse con llama.cpp.

El valor practico de esta publicacion radica en la amplia matriz de cuantizaciones disponibles con metricas de fidelidad frente al modelo en BF16 (KL divergence y top-1 sobre WikiText-2 y un conjunto held-out), lo que permite elegir el compromiso entre tamano y calidad de forma informada. En concreto, las cuantizaciones Q4_K_M (4,373 GB) y superiores mantienen mas del 95 % de top-1 frente al BF16, mientras que las cuantizaciones de 2 bits o menos degradan notablemente la precision (IQ1_S cae al 62,784 % de top-1 en WikiText-2).

La relevancia actual del repositorio es la disponibilidad de pesos GGUF de un modelo base consolidado, ejecutable en GPU de 8 GB o superior y en Apple Silicon, con soporte de hasta 32K de contexto en la cuantizacion Q4_K_M, y con licencia Apache 2.0. No obstante, al ser un modelo base (no instruct), no incorpora alineamiento conversacional ni formato de chat, y su uso en produccion exige construir la capa de prompts y evaluacion correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base model Mistral 7B) |
| Parametros totales | 7.248.023.552 (7,25 mil millones), segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun model card: "up to 32K context") |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Ingles (en) y coreano (ko), segun etiquetas de la model card |
| Licencia | Apache License 2.0 |
| Formato de pesos | GGUF (ejecutable con llama.cpp) |
| Metodo de cuantizacion | Imatrix con bloque OBS/GPTQ (segun changelog: Q4_K_M reconstruido con block OBS/GPTQ) |
| Tamano del repositorio | 63,3 GB (incluye todas las cuantizaciones y graficos) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-v0.3, un transformer descodificador de 7,25 mil millones de parametros con ventana de contexto de 32.768 tokens, publicado por Mistral AI como modelo base. Esta publicacion no documenta detalles adicionales de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineamiento como RLHF o DPO) mas alla de la referencia al modelo original y a la conversion a GGUF.

La innovacion destacable de esta publicacion no esta en la arquitectura, sino en el proceso de cuantizacion: el autor informa de cuantizaciones K-quants e I-quants generadas con imatrix y, en el caso concreto de Q4_K_M, de una reconstruccion mediante bloque OBS/GPTQ (segun el changelog de 2026-12-06). La model card proporciona una evaluacion sistematica de la fidelidad frente a BF16 con KL divergence y top-1 sobre WikiText-2 y un conjunto held-out, lo que permite seleccionar cuantizaciones segun la perdida tolerable.

## Capacidades

- Generacion de texto autoregresiva: al ser un modelo base, la forma de uso prevista es continuar un prefijo de texto (llama-completion con un prompt prefijado), no mantener instrucciones conversacionales.
- Procesamiento de contexto largo: hasta 32.768 tokens segun la model card, util para resumenes, analisis de documentos extensos y tareas de continuacion sobre contexto amplio.
- Idiomas: la model card declara soporte de ingles y coreano; no se documentan capacidades para castellano u otros idiomas.
- Modo de cuantizacion seleccionable: 18 cuantizaciones con distinto equilibrio entre tamano y fidelidad (desde 1,615 GB hasta 7,703 GB).
- Ejecucion local mediante llama.cpp: compatible con GPU de 8 GB o superiores, CPU y Apple Silicon.
- No dispone, por lo que se documenta en la informacion proporcionada, de tool calling, function calling, soporte de agentes, vision, audio ni modos de razonamiento o etiquetas think.

## Casos de uso

- Fine-tuning sobre dominio especifico con recursos limitados: partir de la cuantizacion Q4_K_M (4,373 GB) o Q5_K_M (5,128 GB) permite experimentar con un modelo base de 7B en una GPU de 8 GB o en Apple Silicon, conservando mas del 95 % de top-1 frente a BF16 en Q4_K_M.
- Generacion y autocompletado de texto en aplicaciones locales: usar llama-completion con un prompt prefijado para tareas de continuacion (redaccion asistida, generacion de descripciones a partir de plantillas) en despliegues sin conexion.
- Prototipado de evaluacion de cuantizaciones: el repositorio incluye metricas KL y top-1 por cuantizacion, lo que permite reproducir y comparar la degradacion entre Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q2_K e IQ1_S antes de decidir una configuracion de produccion.
- Despliegue en dispositivos de borde con presupuesto de memoria muy reducido: la cuantizacion IQ2_M (2,504 GB, 81,461 % de top-1 en held-out) o IQ2_XS (2,201 GB, 75,647 % en held-out) permite ejecutar el modelo en equipos con menos de 4 GB de VRAM asumiendo una perdida notable de calidad.
- Tareas de evaluacion y comparacion de modelos base: utilizar el modelo original Mistral-7B-v0.3 frente a sus cuantizaciones para estudiar el impacto de la compresion en tareas de generation de texto en ingles y coreano.
- Base para pipelines de generacion de texto en servidores con GPU de 8-16 GB: la cuantizacion Q4_K_M (4,4 GB) ocupa un espacio reducido y permite servir peticiones de continuacion con hasta 32K de contexto sin necesidad de GPUs de gama alta.
- Investigacion sobre efectos de la cuantizacion en longitud de contexto: la combinacion de cuantizaciones extremas (IQ2_XXS, IQ1_M, IQ1_S) y contexto de hasta 32K permite analizar como interactua la compresion con el atendimiento a contexto largo.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye una tabla de fidelidad frente a BF16 con KL divergence y top-1 sobre WikiText-2 y held-out para cada cuantizacion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 7,703 GB | 0,000308 | 99,167 % | 0,000498 | 98,902 % |
| Q6_K | 5,947 GB | 0,001425 | 98,245 % | 0,002304 | 97,686 % |
| Q5_K_M | 5,128 GB | 0,002671 | 97,559 % | 0,003371 | 96,784 % |
| Q4_K_M | 4,373 GB | 0,008046 | 95,789 % | 0,008078 | 95,265 % |
| Q4_K_S | 4,145 GB | 0,010122 | 94,995 % | 0,012059 | 94,559 % |
| IQ4_NL | 4,130 GB | 0,010584 | 95,113 % | 0,013506 | 94,353 % |
| IQ4_XS | 3,912 GB | 0,011005 | 94,975 % | 0,013776 | 94,333 % |
| Q3_K_M | 3,523 GB | 0,027457 | 91,917 % | 0,036589 | 90,637 % |
| IQ3_M | 3,289 GB | 0,036483 | 91,441 % | 0,049925 | 89,402 % |
| IQ3_S | 3,186 GB | 0,037885 | 91,211 % | 0,053144 | 88,980 % |
| IQ3_XXS | 2,831 GB | 0,066923 | 87,907 % | 0,087644 | 85,520 % |
| Q2_K | 2,723 GB | 0,109719 | 85,328 % | 0,166658 | 80,882 % |
| IQ2_M | 2,504 GB | 0,127952 | 83,804 % | 0,162545 | 81,461 % |
| IQ2_S | 2,314 GB | 0,177725 | 81,074 % | 0,234873 | 77,363 % |
| IQ2_XS | 2,201 GB | 0,204583 | 79,691 % | 0,278603 | 75,647 % |
| IQ2_XXS | 1,995 GB | 0,301545 | 75,946 % | 0,397451 | 70,755 % |
| IQ1_M | 1,758 GB | 0,516130 | 69,343 % | 0,711325 | 60,618 % |
| IQ1_S | 1,615 GB | 0,781037 | 62,784 % | 0,999577 | 52,480 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo en Q4_K_M ocupa 4,373 GB en disco; segun la model card, encaja en GPU de 8 GB o superiores y en Apple Silicon Macs con contexto de hasta 32K. Las cuantizaciones Q8_0 (7,703 GB) requieren mas memoria, y las IQ2/IQ1 permiten bajar de 3 GB de pesos.
- GPU recomendadas: la model card solo indica GPU de 8 GB o superiores y Apple Silicon. No se especifican modelos concretos (A100, H100, RTX 4090 u otros).
- GPU de consumo: cualquier GPU con 8 GB o mas de VRAM puede ejecutar al menos Q4_K_M con hasta 32K de contexto segun el autor; las cuantizaciones de 4 bits o menos reducen el requisito por debajo de los 8 GB de pesos.
- Opciones de despliegue: llama.cpp (build recomendada: commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior) mediante llama-completion y el parametro -hf; tambien es compatible con endpoints segun la etiqueta endpoints_compatible. No se documentan otros motores (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no se publican datos de latencia ni de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-v0.3-GGUF | 7,25 B | 32.768 tokens | GGUF (18 cuantizaciones) | Apache 2.0 | Metricas KL/top-1 frente a BF16 publicadas |
| mistralai/Mistral-7B-v0.3 (original) | 7,25 B | 32.768 tokens | safetensors (BF16) | Apache 2.0 | Modelo base de referencia sin cuantizar |
| Otras cuantizaciones GGUF de Mistral-7B-v0.3 | 7,25 B | 32.768 tokens | GGUF | Apache 2.0 | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento (benchmarks de tareas) para comparar frente a modelos de la misma categoria; la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Es un modelo base, no un modelo instruct: no esta alineado para seguir instrucciones ni para mantener conversaciones multi-turno; requiere prompts de continuacion y evaluacion manual.
- Idiomas: la model card declara solo ingles y coreano; no hay evidencia de calidad en castellano u otros idiomas.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible; al ser un modelo base, la generacion puede derivar en contenido factualmente incorrecto sin senales de seguridad.
- Degradacion por cuantizacion: las cuantizaciones por debajo de Q4_K_M pierden precision progresivamente (Q3_K_M al 91,917 % de top-1 en WikiText-2; IQ1_S al 62,784 %), por lo que no son recomendables para tareas sensibles a la calidad.
- Contexto largo: aunque el modelo soporta hasta 32K tokens, la model card solo afirma que la cuantizacion Q4_K_M encaja en 8 GB con contexto de hasta 32K; no se publican mediciones de calidad en contextos largos ni de la latencia asociada.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre la calidad tras la cuantizacion.
- Caveat de produccion: el changelog indica que Q4_K_M se reconstruyo el 2026-12-06 con block OBS/GPTQ; conviene fijar la version concreta del archivo si se compara entre despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF
- Modelo original: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Build recomendada de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: BENCHMARKS.md en el repositorio del modelo
