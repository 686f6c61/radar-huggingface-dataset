# Xylolabs/Qwen3-4B-Thinking-2507-GGUF

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo Qwen/Qwen3-4B-Thinking-2507, un transformer denso de 4.022 millones de parametros (~4B) desarrollado por Alibaba Qwen y especializado en razonamiento con modo "thinking" (etiquetas think). El modelo base esta pensado para tareas que requieren cadenas de razonamiento explicitas: matematicas, logica, generacion de codigo y resolucion de problemas multi-paso.

El valor anadido de este repositorio no es el modelo en si, sino el conjunto de cuantizaciones de baja precision (desde IQ1_S de 1,06 GB hasta Q8_0 de 4,28 GB) optimizadas para llama.cpp, con metricas de divergencia KL y coincidencia top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada. Esto permite ejecutar un modelo de razonamiento de 4B en GPUs consumer de 8 GB o en Apple Silicon manteniendo contextos de hasta 32K, algo relevante para despliegues locales y entornos con recursos limitados.

El repositorio se publica bajo licencia Apache 2.0, acumula mas de 13.000 descargas y es compatible con endpoints de inferencia estandar. Su relevancia actual radica en que demuestra que las tecnicas de cuantizacion con imatrix permiten degradar un modelo de razonamiento hasta ~1-2 GB con perdidas controladas y medibles, facilitando su uso en portatiles, edge y entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K segun la model card del repositorio |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer denso de ~4B parametros perteneciente a la familia Qwen3 de Alibaba. La variante "Thinking-2507" esta orientada a razonamiento explicito: el modelo genera cadenas de pensamiento delimitadas por etiquetas think antes de producir la respuesta final, lo que mejora el rendimiento en tareas de logica, matematicas y codigo a costa de un mayor numero de tokens generados. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La contribucion especifica de este repositorio es la cuantizacion con calibracion imatrix: se calculan estadisticas de activacion por capa sobre un corpus de calibracion y se usan para asignar precision de forma no uniforme, preservando las capas y canales mas sensibles. El autor reporta metricas de divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite elegir el nivel de cuantizacion segun el presupuesto de memoria y la tolerancia a perdida de calidad.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento explicito en modo thinking (etiquetas think), con cadenas de pensamiento antes de la respuesta.
- Resolucion de problemas matematicos, logicos y de sentido comun mediante razonamiento multi-paso.
- Generacion y comprension de codigo en lenguajes habituales.
- Soporte de conversaciones multi-turno con contexto largo (hasta 32K tokens segun la model card).
- Compatible con llama.cpp y con endpoints de inferencia estandar (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada para esta variante.

## Casos de uso

- Razonamiento local en portatiles: con la cuantizacion Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) el modelo cabe en GPUs de 8 GB y en Apple Silicon, permitiendo ejecutar un modelo de razonamiento sin conexion para analisis de problemas, resumenes con logica y asistencia tecnica.
- Asistente de programacion offline: usando Q8_0 (4,28 GB) o Q6_K (3,31 GB) se obtiene una calidad cercana a BF16 (96-98% de acuerdo top-1) para autocompletado, explicacion de codigo y generacion de tests en entornos sin acceso a API.
- Despliegue en edge y dispositivos con poca VRAM: las variantes IQ2_M (1,51 GB) o Q2_K (1,67 GB) permiten ejecutar el modelo en GPUs de 4 GB o en Raspberry Pi con suficiente RAM, a costa de una caida notable de calidad (74-77% top-1).
- Educacion y tutoria: el modo thinking hace visible el razonamiento paso a paso, util para explicar soluciones matematicas o depurar logica en entornos docentes.
- Procesamiento de documentos largos: con hasta 32K de contexto en Q8_0 se pueden resumir contratos, informes o hilos de conversacion extensos en local.
- Prototipado rapido de agentes: al ser compatible con llama.cpp y endpoints estandar, sirve para probar pipelines de agentes con razonamiento multi-paso antes de escalar a modelos mayores.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a investigadores medir el impacto real de cada nivel de cuantizacion en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) del modelo base en la informacion disponible. El autor proporciona metricas de fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,06 GB | 3,025038 | 29,41% | 3,620272 | 19,70% |
| IQ1_M | 1,13 GB | 1,808929 | 45,38% | 2,151873 | 37,33% |
| IQ2_XXS | 1,25 GB | 1,013193 | 58,86% | 1,240838 | 53,58% |
| IQ2_XS | 1,35 GB | 0,604004 | 67,97% | 0,717815 | 64,81% |
| IQ2_S | 1,42 GB | 0,495976 | 70,41% | 0,586079 | 68,02% |
| IQ2_M | 1,51 GB | 0,379102 | 74,21% | 0,429158 | 73,43% |
| Q2_K | 1,67 GB | 0,309184 | 76,69% | 0,376487 | 74,98% |
| IQ3_XXS | 1,67 GB | 0,215395 | 80,41% | 0,241915 | 79,84% |
| IQ3_S | 1,90 GB | 0,108463 | 85,86% | 0,118483 | 85,27% |
| IQ3_M | 1,96 GB | 0,105451 | 86,15% | 0,111910 | 85,51% |
| Q3_K_M | 2,08 GB | 0,098871 | 86,38% | 0,111466 | 86,72% |
| IQ4_XS | 2,27 GB | 0,034857 | 91,54% | 0,036137 | 91,71% |
| IQ4_NL | 2,38 GB | 0,034554 | 91,66% | 0,035632 | 91,82% |
| Q4_K_S | 2,38 GB | 0,034398 | 91,89% | 0,035464 | 91,90% |
| Q4_K_M | 2,50 GB | 0,029217 | 92,47% | 0,031708 | 92,19% |
| Q5_K_M | 2,89 GB | 0,010457 | 95,20% | 0,012350 | 95,46% |
| Q6_K | 3,31 GB | 0,004391 | 96,83% | 0,005375 | 96,82% |
| Q8_0 | 4,28 GB | 0,001171 | 98,28% | 0,001327 | 98,22% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,5 GB con IQ2_M hasta ~4,5-5 GB con Q8_0, incluyendo overhead de contexto KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070/4080/4090, A100, H100; tambien funciona en Apple Silicon (M1/M2/M3) con memoria unificada.
- Cabe en GPU consumer: si, en GPUs de 8 GB o superiores con Q4_K_M o Q5_K_M; las variantes IQ2/IQ3 caben en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), LM Studio y cualquier runtime compatible con GGUF; tambien es compatible con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Contexto maximo practico: hasta 32K tokens segun la model card, con Q8_0 (4,3 GB) en GPUs de 8 GB o superiores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (BF16) | ~4B | no disponible | Apache 2.0 | Hugging Face | Referencia de calidad; requiere ~8 GB en BF16 |
| Xylolabs/Qwen3-4B-Thinking-2507-GGUF (este) | ~4B | hasta 32K | Apache 2.0 | Hugging Face | Cuantizaciones GGUF con metricas KL publicadas |
| Otras cuantizaciones GGUF de Qwen3-4B | ~4B | no disponible | Apache 2.0 | Hugging Face | Sin metricas KL/top-1 publicadas en la informacion disponible |
| Modelos de razonamiento 4B comparables (p. ej. familias Llama, Gemma) | ~4B | no disponible | variable | Hugging Face | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q4_K_M degradan notablemente la calidad: IQ2_M cae al 74% de acuerdo top-1 y IQ1_S al 29%, lo que puede romper tareas de razonamiento.
- El modo thinking genera cadenas de razonamiento extensas, aumentando la latencia y el consumo de tokens frente a respuestas directas.
- Riesgo de alucinacion inherente a modelos de 4B: no es adecuado para tareas que exijan precision factual alta sin verificacion.
- Idiomas soportados no documentados en la informacion disponible; el rendimiento fuera de ingles y chino puede ser inferior.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar los terminos del modelo base Qwen3-4B-Thinking-2507 antes de desplegarlo en produccion.
- El repositorio ocupa 37 GB por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que la evaluacion de calidad debe hacerse mediante pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
