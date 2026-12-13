# Xylolabs/Phi-4-mini-instruct-GGUF

## Resumen

Phi-4-mini-instruct-GGUF es una familia de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs y orientada a su ejecución con llama.cpp. El modelo base es un transformer denso de 3.836.021.856 parámetros (aproximadamente 3,8 mil millones), desarrollado originalmente por Microsoft Research, que se distribuye bajo licencia MIT. Esta ficha describe la versión cuantizada, no el modelo original.

El interés de esta publicación reside en la escalera de cuantizaciones que ofrece: desde Q2_K (1,73 GB) hasta Q8_0 (4,08 GB), incluyendo variantes IQ de la propia Xylolabs con calibración imatrix y evaluaciones de divergencia KL frente a una referencia BF16. Eso permite desplegar el modelo en hardware muy modesto, desde GPUs de consumo con 8 GB hasta estaciones con 128 GB de memoria unificada, manteniendo la ventana de contexto de 32K que anuncia la model card.

La relevancia actual es práctica: un modelo de 3,8B con contexto de 32K y licencia MIT es un candidato habitual para asistentes locales, clasificación, extracción estructurada y agentes ligeros, y las cuantizaciones GGUF con métricas de fidelidad publicadas facilitan elegir el compromiso entre tamaño y calidad sin reentrenar ni recalibrar nada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-mini-instruct); esta publicación es una cuantización GGUF para llama.cpp |
| Parámetros totales | 3.836.021.856 (~3,8B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; además IQ4_NL, IQ1_M, IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M (estas últimas marcadas como "pending" y por debajo de 4,5 bits por peso) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base Phi-4-mini-instruct es un transformer denso de unos 3,8 mil millones de parámetros. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card de Microsoft, que no forma parte del material proporcionado.

Lo que sí documenta esta publicación es el proceso de cuantización: cuantizaciones GGUF calibradas con imatrix, generadas a partir del commit `cfbefacb` del modelo base, con evaluación de fidelidad frente a una referencia BF16 en GPU completa. Se publican dos métricas por cuantización: divergencia KL media y acuerdo top-1 de token, medidas sobre WikiText-2 y sobre prosa reservada (held-out). La actualización del 9 de diciembre de 2026 rehizo la escalera para que sea estrictamente monótona y reconstruyó Q4_K_M con calibración imatrix limpia.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es text-generation con etiqueta "conversational".
- Razonamiento y matemáticas: capacidades heredadas del modelo base Phi-4-mini-instruct (no se detallan métricas en la información disponible).
- Generación de código: heredada del modelo base; no se aportan evaluaciones específicas en esta publicación.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para esta versión cuantizada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no declara lista de idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere uso con infraestructura de inferencia compatible con la API de Hugging Face.

## Casos de uso

- Asistente local en portátil o mini-PC: con la cuantización IQ4_XS (2,22 GB) o Q4_K_M (2,67 GB), el modelo cabe en equipos con 8 GB de RAM o VRAM y permite un chatbot conversacional sin conexión, con contexto de hasta 32K para conversaciones largas.
- Clasificación y extracción estructurada de documentos: un modelo de 3,8B con Q5_K_M (2,81 GB) puede procesar lotes de textos en CPU o GPU modesta para etiquetado, extracción de entidades y resumen de contratos o informes, con coste por token muy bajo.
- Generación de código asistida en el IDE: la variante Q6_K (3,16 GB) ofrece un buen equilibrio entre fidelidad (KL 0,0458 en WikiText-2, top-1 86,25%) y huella de memoria, adecuada para autocompletado y explicación de fragmentos en un plugin local.
- Enrutamiento y preprocesado en pipelines de agentes: usar Q4_K_S (2,35 GB) como modelo "barato" que decide a qué modelo mayor derivar una consulta, dado su bajo coste de inferencia y su capacidad conversacional.
- Despliegue en GPU de consumo para demos y prototipos: con Q8_0 (4,08 GB) cabe holgadamente en una RTX 4090 o 3090 de 24 GB y permite servir la ventana completa de 32K, según la tabla de hardware de la model card.
- Evaluación y benchmarking de cuantizaciones: la escalera publicada, con métricas KL y top-1 por variante, sirve para estudiar el impacto de la cuantización en un modelo pequeño antes de fijar una configuración de producción.
- Inferencia en Apple Silicon: la model card cita un Mac Studio M5 Max con 128 GB ejecutando Q8_0 a 32K de contexto, lo que habilita uso en estaciones de trabajo sin GPU dedicada.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K), sino métricas de fidelidad de la cuantización frente a la referencia BF16. Se reproducen a continuación:

| Cuantización | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,73 GB | 0,569702 | 62,98% | 0,597137 | 63,81% |
| Q3_K_M | 2,12 GB | 0,113649 | 82,03% | 0,114701 | 82,20% |
| IQ4_XS | 2,22 GB | 0,069340 | 85,73% | 0,061631 | 86,32% |
| Q4_K_S | 2,35 GB | 0,059689 | 86,34% | 0,048213 | 87,89% |
| Q4_K_M | 2,67 GB | 0,063527 | 84,31% | 0,037154 | 89,72% |
| Q5_K_M | 2,81 GB | 0,050209 | 86,20% | 0,025609 | 91,22% |
| Q6_K | 3,16 GB | 0,045848 | 86,25% | 0,020520 | 92,51% |
| Q8_0 | 4,08 GB | 0,003487 | 96,18% | 0,002397 | 97,36% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,16 GB (IQ1_S) y 4,08 GB (Q8_0) solo para pesos; hay que sumar la memoria de la caché KV, que crece con el contexto y puede ser de varios GB a 32K.
- GPU recomendadas según la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas con Q8_0 a 32K de contexto.
- Cabe en GPU de consumo: sí; Q4_K_M (2,67 GB) y Q8_0 (4,08 GB) caben en tarjetas de 8 GB o más, dejando margen para la caché KV.
- Apple Silicon: la model card cita un Mac Studio M5 Max (128 GB) con Q8_0 a 32K.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) es el soporte nativo; también es compatible con los endpoints de Hugging Face según la etiqueta `endpoints_compatible`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La información proporcionada solo cubre esta publicación y su modelo base, por lo que la comparativa se limita a esos dos elementos y a las variantes internas.

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-GGUF | ~3,8B | 32K | GGUF (Q2_K a Q8_0, IQ1 a IQ4) | MIT | Cuantizaciones con métricas KL y top-1 publicadas |
| microsoft/Phi-4-mini-instruct | ~3,8B | 32K (según la model card de la cuantización) | safetensors | MIT | Modelo base en BF16; referencia de fidelidad |

No se dispone de datos de otros modelos comparables (por ejemplo, alternativas de tamaño similar de otros fabricantes) en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de baja precisión degradan la calidad de forma notable: Q2_K baja a un top-1 del 62,98% en WikiText-2, frente al 96,18% de Q8_0; no es recomendable para tareas sensibles.
- Las variantes IQ1 e IQ2 de Xylolabs están marcadas como "pending" y por debajo de 4,5 bits por peso; la propia model card las describe como "for memory-limited use", es decir, para entornos con memoria muy restringida.
- Riesgo de alucinación inherente a un modelo de 3,8B: no se han publicado evaluaciones de veracidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada; conviene evaluarlos antes de un despliegue en producción.
- Idiomas soportados: no declarados en esta publicación; no se debe asumir cobertura multilingüe sin verificarla.
- La ventana de 32K procede de la tabla de hardware de la model card; el consumo de memoria de la caché KV a esa longitud puede superar la VRAM de GPUs pequeñas.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar la licencia del modelo base en su propia model card.
- Esta ficha describe la cuantización, no el modelo original: las capacidades de tool calling, agentes o idiomas deben confirmarse en la model card de microsoft/Phi-4-mini-instruct.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de herramientas de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp (runtime de referencia): no enlazado en la información proporcionada.
