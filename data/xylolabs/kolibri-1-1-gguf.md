# Xylolabs/Kolibri-1.1-GGUF

## Resumen

Kolibri-1.1-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Aleph-Alpha/Kolibri-1.1, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer de arquitectura MoE (mixture of experts) con 75.112.665.344 parametros totales, orientado a generacion de texto conversacional en aleman e ingles, y distribuido bajo licencia Apache 2.0.

La relevancia de esta publicacion radica en que hace accesible un modelo MoE de gran tamano en hardware de consumo y estaciones de trabajo: las cuantizaciones van desde Q2_K (27,54 GB) hasta Q8_0 (79,95 GB), lo que permite ejecutar el modelo en GPUs de 24 GB mediante offload parcial, en GPUs de 48 GB con contexto de 256K, y en GPUs de 80-96 GB con cuantizaciones de mayor fidelidad. El repositorio incluye un imatrix propio (839,47 MB) y una tabla de evaluacion de precision frente a los pesos originales en BF16.

Un caveat importante: estos ficheros requieren una version de llama.cpp compilada desde el PR #32891, ya que la rama master solo carga Kolibri-1 y no Kolibri-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 75.112.665.344 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K segun configuracion de hardware (32K en 24 GB con offload) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con imatrix) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0, con los terminos de la model card del modelo original |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en BF16 |

## Arquitectura y entrenamiento

El modelo base Aleph-Alpha/Kolibri-1.1 emplea una arquitectura MoE, segun las etiquetas del repositorio y la model card. No se dispone en la informacion proporcionada de detalles sobre el numero de expertos, el numero de parametros activos por token, la profundidad de la red ni la dimension del estado oculto. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: Xylolabs genera cuantizaciones con matriz de importancia (imatrix) y publica metricas de divergencia KL y acuerdo top-1 frente a los pesos originales en BF16 en cuatro conjuntos de evaluacion (WikiText-2, chat, held-out y aleman). El modelo base en BF16 obtiene 6 de 7 aciertos en una prueba de razonamiento mencionada en la model card (falla al decir que Sally tiene 2 hermanas), lo que sirve como referencia de fidelidad para las cuantizaciones.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento de sentido comun y tareas de comprension textual (evaluado con WikiText-2 y conjuntos held-out).
- Conversacion multi-turno con ventana de contexto de hasta 256K tokens en configuraciones de 48 GB o superiores.
- Ejecucion local en llama.cpp con soporte para CUDA, Metal y CPU.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en aleman e ingles desplegado en local: el modelo puede gestionar dialogos multi-turno con contexto de hasta 256K tokens en GPUs de 48 GB o superiores, lo que permite mantener historiales largos sin truncar.
- Procesamiento de documentos extensos en aleman: con la ventana de 256K tokens y la cuantizacion Q3_K_M (36,0 GB) en una GPU de 48 GB, es viable resumir o extraer informacion de contratos, informes tecnicos o expedientes administrativos completos.
- Inferencia en estaciones de trabajo con GPU de 24 GB: mediante offload parcial y contexto de 32K, el modelo puede ejecutarse en tarjetas consumer de gama alta, adecuado para prototipado y pruebas de concepto.
- Servicio de generacion de texto en CPU: las cuantizaciones Q2_K (27,54 GB) y Q3_K_M (35,96 GB) permiten servir el modelo en servidores sin GPU, con la perdida de fidelidad documentada en la tabla de precision.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de divergencia KL y acuerdo top-1 por cuantizacion, util para seleccionar el equilibrio entre tamano y calidad en funcion del presupuesto de memoria.
- Integracion en pipelines de llama.cpp: al ser compatible con `llama-server` y el flag `--jinja`, el modelo puede exponerse como API HTTP local para aplicaciones internas que requieran confidencialidad de datos en aleman.
- Investigacion sobre cuantizacion de modelos MoE: la publicacion de imatrix y metricas por conjunto de evaluacion sirve como referencia metodologica para estudiar el impacto de la cuantizacion en arquitecturas MoE.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de las cuantizaciones frente a los pesos originales en BF16 (divergencia KL y acuerdo top-1). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Aleman KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 79,95 GB | 0,033185 | 93,09% | 0,027771 | 93,78% | 0,033388 | 92,47% | 0,022904 | 93,71% |
| Q6_K | 61,72 GB | 0,037349 | 92,38% | 0,029260 | 93,84% | 0,033871 | 92,59% | 0,023578 | 92,86% |
| Q5_K_M | 53,36 GB | 0,038642 | 92,38% | 0,035284 | 93,35% | 0,036133 | 92,55% | 0,024266 | 93,12% |
| Q4_K_M | 45,48 GB | 0,042334 | 91,57% | 0,039790 | 92,90% | 0,042232 | 91,39% | 0,029751 | 92,49% |
| Q4_K_S | 42,75 GB | 0,043994 | 91,62% | 0,039677 | 92,53% | 0,042005 | 91,45% | 0,033432 | 92,02% |
| IQ4_XS | 40,14 GB | 0,050141 | 90,99% | 0,039278 | 92,88% | 0,045060 | 91,08% | 0,037808 | 91,72% |
| Q3_K_M | 35,96 GB | 0,060112 | 89,98% | 0,047926 | 91,47% | 0,055180 | 89,82% | 0,046146 | 90,92% |
| Q2_K | 27,54 GB | 0,109661 | 85,93% | 0,082128 | 87,53% | 0,100483 | 86,69% | 0,089554 | 85,96% |

## Requisitos de hardware

- VRAM estimada: entre 27,54 GB (Q2_K) y 79,95 GB (Q8_0) solo para los pesos; el contexto adicional requiere memoria extra.
- GPU de 24 GB: ejecucion con offload parcial y contexto de 32K.
- GPU de 48 GB: Q3_K_M (36,0 GB) con contexto de 256K.
- GPU de 80 GB: Q6_K (61,7 GB, dos ficheros) con contexto de 256K.
- GPU de 96 GB: Q8_0 (80,0 GB, dos ficheros) con contexto de 256K.
- GPU recomendadas: A100 80 GB, H100 80/96 GB; en consumer, tarjetas de 24 GB (RTX 4090, RTX 3090) solo con offload y contexto reducido.
- Opciones de despliegue: llama.cpp (obligatorio compilar desde el PR #32891), `llama-server` con `--jinja -ngl 99 -c 32768 --temp 1.0 --top-p 0.99 --top-k 128`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (MoE de ~75B parametros con soporte aleman/ingles). La model card menciona la existencia de "rivals" en el fichero BENCHMARKS.md del repositorio, pero no se incluyen sus datos en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kolibri-1.1-GGUF (Xylolabs) | 75,1B totales (MoE) | hasta 256K | Apache 2.0 | Hugging Face, GGUF |
| Aleph-Alpha/Kolibri-1.1 (base) | 75,1B totales (MoE) | no disponible | Apache 2.0 | Hugging Face, BF16 |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere llama.cpp compilado desde el PR #32891; la rama master no carga Kolibri-1.1, solo Kolibri-1.
- El modelo base en BF16 falla en al menos una prueba de razonamiento de sentido comun (6 de 7 aciertos en la prueba de Sally), por lo que las cuantizaciones heredan ese margen de error.
- La cuantizacion Q2_K degrada notablemente la fidelidad: acuerdo top-1 del 85,93% en WikiText-2 y divergencia KL de 0,109661, frente al 93,09% y 0,033185 de Q8_0.
- Soporte linguistico limitado a aleman e ingles; no se documentan otros idiomas.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El repositorio ocupa 387,7 GB en total; descargar todas las cuantizaciones requiere espacio de almacenamiento considerable.
- La licencia Apache 2.0 se aplica junto con los terminos de la model card del modelo original; es necesario revisar ambos documentos antes de un uso comercial.
- El modelo tiene solo 1 like y 12.318 descargas en el momento de la consulta; la validacion comunitaria es limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Kolibri-1.1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/32891
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: fichero BENCHMARKS.md dentro del repositorio GGUF
