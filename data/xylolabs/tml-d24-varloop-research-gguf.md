# Xylolabs/TML-d24-varloop-research-GGUF

## Resumen

TML-d24-varloop-research-GGUF es la version cuantizada en formato GGUF del modelo TML-d24-varloop-research de Thinking Machines, publicada por Xylolabs. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidad de entrada imagen-texto a texto, orientado a conversacion multimodal, con 26.070.390.272 parametros totales segun los metadatos del Hub. La cuantizacion emplea el esquema propietario NVFP4 de Xylolabs, disenado para ejecucion en llama.cpp con soporte de escalas por experto.

El modelo es relevante para desarrolladores porque permite ejecutar un MoE multimodal de ~26B parametros en GPUs de consumo (24-32 GB de VRAM) mediante cuantizacion a 4 bits, con perdida de fidelidad medida frente a BF16 (KL de 0,0026-0,0034 en WikiText-2 y 96,4-97,8% de acuerdo top-1). Incluye un proyector de vision separado (sidecar mmproj) y omite el drafter MTP del modelo base.

La ficha se basa exclusivamente en la informacion disponible en el Hub y la model card; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con etiqueta "inkling"; detalles internos no disponibles |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (NVFP4-Lite, 24 GB) / 64K (NVFP4, 32 GB) |
| Tipos de cuantizacion | NVFP4 y NVFP4-Lite (esquema propietario de Xylolabs); sidecar de vision en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Thinking Machines con pipeline `image-text-to-text`. La model card de la cuantizacion menciona un mecanismo de "varloop" con un contador de bucles configurable en tiempo de carga mediante `--override-kv inkling2_loop.loop.count=int:N`, con valor por defecto de tres iteraciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion NVFP4 de Xylolabs introduce escalas por experto (per-expert NVFP4 scales), una innovacion que requiere llama.cpp release `b12611` o posterior; versiones anteriores ignoran esas escalas y producen salidas incorrectas. La distribucion separa el proyector de vision en un archivo sidecar (`mmproj-...-BF16.gguf` de 345,91 MB, o variante Q8_0) y omite el drafter MTP presente en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes (entrada imagen-texto a texto) mediante el proyector de vision sidecar.
- Razonamiento iterativo controlado por el contador de bucles "varloop" (configurable en carga).
- Ejecucion local en llama.cpp con soporte de plantilla Jinja (`--jinja`).
- Modo solo texto disponible omitiendo el proyector de vision.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal local: ejecutar el modelo en una GPU de 24 GB con NVFP4-Lite y el proyector BF16 para mantener conversaciones multi-turno con imagenes de entrada, sin depender de APIs externas.
- Analisis de documentos con imagenes: procesar capturas, diagramas o paginas escaneadas junto con texto en un contexto de 32K-64K tokens, usando el sidecar mmproj para la parte visual.
- Despliegue en estaciones de trabajo con 32 GB de VRAM: emplear la variante NVFP4 (22,9 GB) con contexto de 64K para tareas que requieren ventanas largas, como resumen de informes extensos con figuras.
- Prototipado de agentes con razonamiento iterativo: ajustar el contador de bucles varloop en carga (`--override-kv inkling2_loop.loop.count=int:N`) para equilibrar profundidad de razonamiento y latencia segun la tarea.
- Inferencia en servidor local con llama-server: exponer el modelo via API compatible con endpoints usando `llama-server -m ... --mmproj ... --jinja`, integrable en pipelines internos.
- Evaluacion de calidad de cuantizacion: usar las metricas KL y top-1 frente a BF16 publicadas para decidir entre NVFP4 y NVFP4-Lite segun el presupuesto de memoria y la tolerancia a degradacion.
- Procesamiento solo texto de bajo coste: omitir el proyector de vision y ejecutar la variante Lite (17,6 GB) en GPUs de 24 GB para tareas de chat o generacion sin componente visual.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 publicadas en la model card:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 22,92 GB | 0,0026 | 97,8% | 0,0142 | 96,9% | 0,0025 | 97,8% |
| Xylolabs NVFP4-Lite | 17,63 GB | 0,0034 | 97,6% | 0,0194 | 96,4% | 0,0030 | 97,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,6 GB para NVFP4-Lite (contexto 32K) y 22,9 GB para NVFP4 (contexto 64K), segun la tabla de hardware de la model card.
- GPU recomendadas: no se especifican modelos concretos; la tabla indica presupuestos de memoria de 24 GB y 32 GB.
- GPU de consumo: cabe en GPUs consumer de 24 GB con NVFP4-Lite y de 32 GB con NVFP4; modelos concretos no disponibles.
- Opciones de despliegue: llama.cpp (release `b12611` o posterior) y `llama-server`; el repo usa la libreria `gguf` y etiquetas `llama-cpp`.
- Sidecar de vision: `mmproj-TML-d24-varloop-research-BF16.gguf` o `mmproj-TML-d24-varloop-research-Q8_0.gguf` (345,91 MB).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables con datos de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Requiere llama.cpp `b12611` o posterior; builds anteriores omiten las escalas NVFP4 por experto y generan salidas incorrectas.
- El drafter MTP del modelo base no esta incluido, por lo que no hay decodificacion especulativa en estos GGUF.
- La cuantizacion introduce degradacion medible frente a BF16 (KL de hasta 0,0194 en Chat para NVFP4-Lite, con top-1 de 96,4%).
- El contexto maximo depende de la variante: 32K en NVFP4-Lite y 64K en NVFP4.
- La licencia Apache 2.0 esta sujeta a la Model Acceptable Use Policy de Thinking Machines, que puede restringir usos concretos.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Parametros activos del MoE no disponibles, lo que impide estimar con precision el coste computacional por token.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Model Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorio de herramientas de cuantizacion de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
