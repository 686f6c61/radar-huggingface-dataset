# Xylolabs/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B-GGUF es la version cuantizada en formato GGUF del modelo ornith-ai/Ornith-1.5-9B, publicada por Xylolabs. Se trata de un modelo de generacion de texto de 8.953.803.264 parametros (aproximadamente 9B) orientado a inferencia local mediante llama.cpp, con cuantizaciones calibradas con imatrix desde Q2_K hasta Q8_0 e incluyendo variantes IQ de baja precision (IQ1_S, IQ2_XXS, IQ3_XXS, etc.).

El modelo base es un transformer de 9B con licencia MIT, lo que permite uso comercial sin restricciones significativas. La relevancia de esta publicacion radica en que ofrece un abanico muy amplio de niveles de cuantizacion con datos de fidelidad medidos frente a la referencia BF16 (divergencia KL y acuerdo top-1 en WikiText-2 y prosa reservada), permitiendo elegir el equilibrio entre tamano y calidad segun el hardware disponible.

El repositorio ocupa 85,9 GB en total, aunque cada archivo individual de cuantizacion va desde 2,74 GB (IQ1_S) hasta 9,79 GB (Q8_0). Segun la model card, el modelo cabe en GPUs de 16 GB o mas y en Macs con Apple Silicon hasta 32K de contexto usando la variante Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de 9B segun parametros del modelo base) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | hasta 32K segun la model card (con Q8_0 en 16 GB+) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ1_M, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base ornith-ai/Ornith-1.5-9B en la informacion proporcionada. Los metadatos del Hub indican 8.953.803.264 parametros totales y el pipeline text-generation, lo que es consistente con un modelo transformer denso de ~9B, pero no se confirma si emplea tecnicas como MoE, atencion lineal o arquitecturas hibridas.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion tecnica especifica de esta publicacion es el proceso de cuantizacion: Xylolabs ha generado cuantizaciones GGUF calibradas con imatrix a partir del commit `489cb979` del modelo base, midiendo la fidelidad frente a la referencia BF16 mediante divergencia KL media y acuerdo top-1 en WikiText-2 y prosa reservada. Los datos muestran una degradacion progresiva y bien caracterizada: IQ1_S alcanza un top-1 del 47,68% en WikiText-2, mientras que Q8_0 llega al 97,90%.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` aparece en los metadatos del Hub).
- Razonamiento y generacion de codigo: no disponible explicitamente en la informacion, aunque es esperable en un modelo de 9B de proposito general.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible. No se menciona ningun modo de razonamiento extendido ni capacidades multimodales.

## Casos de uso

- Inferencia local en portatiles y equipos de sobremesa: con cuantizaciones Q4_K_M (5,78 GB) o Q5_K_M (6,64 GB) el modelo puede ejecutarse en GPUs consumer de 8-12 GB o en Macs con Apple Silicon, ofreciendo un asistente de texto general sin depender de la nube.
- Despliegue en GPUs de 16 GB con contexto largo: la variante Q8_0 (9,79 GB) permite hasta 32K de contexto en GPUs de 16 GB o mas, adecuada para tareas de resumen de documentos extensos o analisis de conversaciones largas.
- Prototipado rapido con llama-cli: el comando `llama-cli -hf Xylolabs/Ornith-1.5-9B-GGUF:Q4_K_M` permite descargar y ejecutar el modelo en un solo paso, util para evaluar calidad antes de integrarlo en produccion.
- Entornos con restricciones extremas de memoria: las variantes IQ1_S (2,74 GB) e IQ2_XXS (2,81 GB) permiten ejecutar el modelo en dispositivos con 4 GB de RAM o VRAM, a costa de una calidad notablemente inferior (top-1 del 47,68% y 61,18% respectivamente).
- Integracion en pipelines de generacion de texto con endpoints compatibles: el tag `endpoints_compatible` sugiere que el modelo puede servirse a traves de infraestructura compatible con la API de Hugging Face, facilitando su uso en aplicaciones web o backends de chat.
- Evaluacion comparativa de cuantizaciones: los datos de divergencia KL y acuerdo top-1 por cuantizacion permiten a un equipo elegir de forma informada el nivel de compresion optimo para su presupuesto de hardware y requisitos de calidad.
- Uso comercial en productos derivados: la licencia MIT permite integrar el modelo en aplicaciones comerciales sin obligaciones de atribucion restrictivas ni clausulas de uso aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente proporciona metricas de fidelidad de las cuantizaciones frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 2,74 GB | 1,618774 | 47,68% | 1,907364 | 43,84% |
| IQ2_XXS | 2,81 GB | 0,813835 | 61,18% | 0,878383 | 61,16% |
| IQ1_M | 2,88 GB | 1,091433 | 55,24% | 1,264081 | 54,17% |
| IQ2_XS | 3,29 GB | 0,482274 | 70,24% | 0,498887 | 70,73% |
| IQ2_S | 3,38 GB | 0,381608 | 72,86% | 0,371429 | 74,44% |
| IQ2_M | 3,61 GB | 0,330171 | 75,41% | 0,331447 | 76,45% |
| IQ3_XXS | 3,83 GB | 0,238964 | 79,28% | 0,239151 | 79,37% |
| Q2_K | 3,91 GB | 0,312257 | 76,89% | 0,303031 | 77,53% |
| IQ3_S | 4,29 GB | 0,147099 | 84,02% | 0,140883 | 84,47% |
| IQ3_M | 4,41 GB | 0,156161 | 83,94% | 0,128934 | 84,92% |
| Q3_K_M | 4,74 GB | 0,138756 | 84,95% | 0,128388 | 85,04% |
| IQ4_XS | 5,33 GB | 0,056063 | 91,04% | 0,046336 | 90,92% |
| IQ4_NL | 5,42 GB | 0,056834 | 90,68% | 0,045374 | 91,23% |
| Q4_K_S | 5,49 GB | 0,046676 | 91,50% | 0,038525 | 91,46% |
| Q4_K_M | 5,78 GB | 0,042200 | 92,09% | 0,033990 | 92,08% |
| Q5_K_M | 6,64 GB | 0,015203 | 95,40% | 0,010532 | 95,75% |
| Q6_K | 7,56 GB | 0,012215 | 96,14% | 0,005495 | 96,75% |
| Q8_0 | 9,79 GB | 0,005353 | 97,90% | 0,002106 | 98,13% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3 GB con IQ1_S hasta ~10 GB con Q8_0, mas el espacio adicional para la cache KV segun la longitud de contexto.
- GPU recomendadas: segun la model card, el modelo cabe en GPUs de 16 GB o mas (por ejemplo, RTX 4080, RTX 4090, A100, H100) usando Q8_0 hasta 32K de contexto.
- GPUs consumer: las cuantizaciones Q4_K_M (5,78 GB) y Q5_K_M (6,64 GB) caben en GPUs de 8-12 GB como RTX 3060 12 GB, RTX 4070 o RTX 4070 Ti. Las variantes IQ2/IQ3 permiten ejecucion en GPUs de 4-6 GB.
- Apple Silicon: compatible con Macs con Apple Silicon hasta 32K de contexto con Q8_0, segun la model card.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier runtime compatible con GGUF (Ollama, LM Studio, etc., aunque no se mencionan explicitamente en la informacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Ornith-1.5-9B ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo comparte categoria (9B, licencia permisiva, formato GGUF) con otros modelos abiertos de tamano similar, pero no se han proporcionado metricas que permitan compararlos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No hay informacion sobre sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible. Como todo modelo generativo de 9B, es esperable cierto grado de alucinacion, pero no hay datos especificos.
- Limitaciones de contexto o idioma: el contexto maximo documentado es de 32K con Q8_0 en 16 GB+; no se especifican los idiomas soportados ni la calidad por idioma.
- Restricciones de licencia: la licencia MIT es permisiva y permite uso comercial, modificacion y redistribucion con atribucion. No se identifican restricciones adicionales en la informacion proporcionada.
- Caveats para produccion: las cuantizaciones de baja precision (IQ1, IQ2) degradan significativamente la calidad (top-1 inferior al 75% en IQ2_M); para produccion se recomienda Q4_K_M o superior. La model card no documenta el comportamiento del modelo base en tareas de razonamiento, codigo o tool calling, por lo que habria que validarlo antes de usarlo en esos escenarios.
- El repositorio completo ocupa 85,9 GB, pero solo es necesario descargar el archivo de la cuantizacion elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
