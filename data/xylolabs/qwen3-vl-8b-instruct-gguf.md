# Xylolabs/Qwen3-VL-8B-Instruct-GGUF

## Resumen

Qwen3-VL-8B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo multimodal Qwen3-VL-8B-Instruct de Qwen (Alibaba), publicada por Xylolabs para su ejecucion con llama.cpp. El modelo base cuenta con 8.190.735.360 parametros de pesos y procesa entradas de imagen y texto para generar texto (`image-text-to-text`). Esta distribucion concreta ofrece cuantizaciones calibradas con imatrix desde IQ1_S (2,12 GB) hasta Q8_0 (8,71 GB), lo que permite desplegarlo en GPU de consumo y en equipos con memoria muy limitada.

El principal valor anadido de esta publicacion es la tabla de fidelidad frente al GGUF de referencia en BF16, medida con divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada. Con Q4_K_M (5,03 GB) se alcanza un 93,75 % de acuerdo top-1 en WikiText-2 y un 94,30 % en prosa reservada, y con Q8_0 se llega al 97,79 % y 98,47 % respectivamente. La licencia Apache 2.0 y la compatibilidad con llama.cpp hacen que sea especialmente relevante para entornos locales, prototipado y despliegue en el borde sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) del modelo base Qwen3-VL-8B-Instruct; cuantizado con GGUF y calibracion imatrix |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible (la model card solo indica que Q8_0 cabe en una GPU de 16 GB con 32K de contexto) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-8B-Instruct, un modelo multimodal de tipo transformer que acepta imagenes y texto (`image-text-to-text`) y genera texto conversacional. Xylolabs no reentrena el modelo: la publicacion es una cuantizacion de `Qwen/Qwen3-VL-8B-Instruct` (commit `0c351dd0`) generada para llama.cpp con calibracion imatrix, un metodo que estima la importancia de cada tensor a partir de datos de calibracion para repartir mejor el error de cuantizacion en los niveles mas bajos de bit.

La model card documenta la fidelidad de cada cuantizacion frente al GGUF de referencia en BF16 mediante divergencia KL media y acuerdo top-1, tanto en WikiText-2 como en una muestra de prosa reservada. Los datos concretos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. Las etiquetas del repositorio incluyen `imatrix`, `quantized`, `llama.cpp` y `conversational`.

## Capacidades

- Generacion de texto multimodal: procesa imagenes acompanadas de instrucciones en lenguaje natural (descripcion de graficos, analisis de capturas, respuesta a preguntas sobre imagenes) mediante `llama-mtmd-cli`.
- Conversacion multi-turno (`conversational`) con plantilla Jinja, invocable con `--jinja`.
- Razonamiento y comprension de imagenes: el ejemplo oficial de la model card consiste en describir un grafico (`accuracy-top1-dark.png`).
- Integracion con llama.cpp para inferencia local en CPU y GPU.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan en la informacion disponible capacidades de tool calling, modo thinking, audio ni agentes multi-paso especificas de esta cuantizacion.

## Casos de uso

- Descripcion y extraccion de datos de graficos y capturas: usando la cuantizacion Q4_K_M o Q5_K_M se pueden analizar figuras tecnicas, tablas renderizadas e infografias en local, con un acuerdo top-1 superior al 93 % respecto al BF16.
- Asistencia en escritorio con GPU de 8-12 GB: con IQ4_XS (4,56 GB) o Q4_K_S (4,80 GB) el modelo cabe holgadamente en tarjetas de consumo, permitiendo un asistente visual offline sin coste por token.
- Procesamiento por lotes en servidores sin GPU dedicada: las variantes Q2_K (3,28 GB) e IQ2_M (3,05 GB) permiten ejecutar analisis de imagenes en equipos modestos a cambio de una fidelidad del 80-81 % top-1.
- Prototipado rapido de aplicaciones vision-lenguaje: los comandos `llama-cli -hf ...` y `llama-mtmd-cli` permiten validar prompts e interfaces antes de migrar a una GPU con el modelo completo en BF16.
- Evaluacion comparativa de cuantizaciones: la tabla de KL y top-1 de la model card sirve para elegir el compromiso tamano-fidelidad adecuado a cada presupuesto de memoria antes de fijar una version en produccion.
- Educacion e investigacion: al tener licencia Apache 2.0 y ejecutarse en portatiles, es adecuado para laboratorios que necesitan reproducir experimentos de vision-lenguaje sin infraestructura en la nube.
- Inferencia en el borde con Windows/Linux mediante llama.cpp: la etiqueta `endpoints_compatible` facilita exponerlo tras una API compatible con endpoints locales en entornos on-premise.

## Benchmarks y rendimiento

La model card no incluye benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.). Los unicos datos publicados son metricas de fidelidad de cuantizacion frente al GGUF BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 2,12 GB | 1,369242 | 53,71 % | 1,430678 | 50,65 % |
| IQ1_M | 2,26 GB | 0,948729 | 60,43 % | 1,043370 | 58,16 % |
| IQ2_XXS | 2,49 GB | 0,585643 | 68,17 % | 0,603933 | 68,07 % |
| IQ2_XS | 2,70 GB | 0,407573 | 72,98 % | 0,388020 | 74,37 % |
| IQ2_S | 2,86 GB | 0,362653 | 74,39 % | 0,324521 | 76,73 % |
| IQ2_M | 3,05 GB | 0,217264 | 79,99 % | 0,223157 | 80,07 % |
| Q2_K | 3,28 GB | 0,209577 | 80,50 % | 0,212153 | 81,34 % |
| IQ3_XXS | 3,37 GB | 0,132559 | 83,43 % | 0,118765 | 85,55 % |
| IQ3_S | 3,79 GB | 0,073504 | 88,03 % | 0,062823 | 88,99 % |
| IQ3_M | 3,90 GB | 0,074152 | 88,25 % | 0,061420 | 89,11 % |
| Q3_K_M | 4,12 GB | 0,060863 | 89,05 % | 0,059914 | 89,25 % |
| IQ4_XS | 4,56 GB | 0,023000 | 93,26 % | 0,021234 | 93,88 % |
| IQ4_NL | 4,79 GB | 0,021736 | 93,43 % | 0,019781 | 93,96 % |
| Q4_K_S | 4,80 GB | 0,022811 | 93,43 % | 0,019342 | 94,08 % |
| Q4_K_M | 5,03 GB | 0,020018 | 93,75 % | 0,016494 | 94,30 % |
| Q5_K_M | 5,85 GB | 0,009959 | 95,22 % | 0,006901 | 96,22 % |
| Q6_K | 6,73 GB | 0,005222 | 96,25 % | 0,003209 | 97,43 % |
| Q8_0 | 8,71 GB | 0,002069 | 97,79 % | 0,001020 | 98,47 % |

## Requisitos de hardware

- VRAM estimada para los pesos: desde 2,12 GB (IQ1_S) hasta 8,71 GB (Q8_0); Q4_K_M ocupa 5,03 GB y Q5_K_M 5,85 GB. A esta cifra hay que sumar la memoria de la cache KV y del codificador de vision.
- La model card indica que Q8_0 cabe en una GPU de 16 GB con un contexto de 32K.
- GPU recomendadas: una GPU de 16 GB (RTX 4080, RTX 4090, A4000) para Q8_0 con 32K; tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 3070, RTX 4060 Ti) para cuantizaciones IQ4_XS, Q4_K_S o Q4_K_M.
- En GPU de consumo cabe cualquiera de las cuantizaciones de la tabla; incluso IQ1_S/IQ2_M quedan al alcance de equipos con 4-6 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), Ollama y cualquier frontend que acepte GGUF; la etiqueta `endpoints_compatible` permite exponerlo tras una API compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El repo ocupa 76,3 GB en total porque incluye las 18 cuantizaciones; en descarga individual solo se obtiene el archivo seleccionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-GGUF (Q4_K_M) | 8,19 B | no disponible | 93,75 % top-1 frente a BF16 en WikiText-2 | Apache 2.0 | GGUF, llama.cpp |
| Qwen/Qwen3-VL-8B-Instruct (BF16) | 8,19 B | no disponible | referencia de fidelidad | Apache 2.0 | safetensors |
| Otras cuantizaciones GGUF del mismo modelo base | 8,19 B | no disponible | no disponible | Apache 2.0 | GGUF |

No se dispone en la informacion proporcionada de datos de otros modelos multimodales de 8 B comparables (por ejemplo, alternativas de la familia LLaVA o InternVL) ni de sus resultados de benchmarks, por lo que la comparativa se limita al propio modelo base y a sus cuantizaciones. Para comparar rendimiento funcional habria que consultar los benchmarks publicados por Qwen del modelo base.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q3_K_M degradan notablemente la fidelidad: IQ2_M ronda el 80 % de top-1 y IQ1_S baja al 53,71 % en WikiText-2, por lo que no son recomendables para tareas sensibles a la precision.
- Las metricas publicadas son de fidelidad frente al BF16 sobre texto (WikiText-2 y prosa reservada); no hay mediciones de degradacion especifica en tareas de vision.
- No se documentan idiomas soportados ni sesgos conocidos en la informacion disponible; el modelo base Qwen tiene sesgos propios que se heredan en la cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje y vision-lenguaje; en cuantizaciones agresivas el riesgo aumenta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen3-VL-8B-Instruct y su model card para condiciones adicionales.
- El contexto maximo y el comportamiento con secuencias muy largas no se especifican; la unica referencia es que Q8_0 cabe en 16 GB con 32K.
- La fecha de actualizacion del repo (2026-12-28) y el changelog (reemision de varias cuantizaciones el 2026-12-08) indican que los archivos pueden cambiar; conviene fijar una revision concreta en produccion.
- Para uso con imagenes hay que usar `llama-mtmd-cli` o el servidor equivalente con soporte multimodal; `llama-cli` a secas no procesa imagenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repo: ./BENCHMARKS.md (dentro del propio repositorio de Hugging Face)
