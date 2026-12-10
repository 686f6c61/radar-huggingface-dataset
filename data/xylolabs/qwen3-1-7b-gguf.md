# Xylolabs/Qwen3-1.7B-GGUF

## Resumen

Xylolabs/Qwen3-1.7B-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen3-1.7B de Alibaba Qwen, preparadas específicamente para su uso con llama.cpp. Lo desarrolla Xylolabs, un tercero independiente que no es el autor del modelo original, y ofrece una escalera de cuantizaciones que va desde Q2_K (0,88 GB) hasta Q8_0 (2,17 GB), incluyendo variantes propias IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M e IQ4_NL calibradas con imatrix.

El modelo base es Qwen3-1.7B, un transformer denso de 2.031.739.904 parámetros (aproximadamente 2,03 mil millones) con licencia Apache 2.0, diseñado para generación de texto y conversación. La contribución de este repositorio no es el modelo en sí, sino la cadena de cuantizaciones con evaluación de divergencia KL frente a la referencia BF16, lo que permite elegir el compromiso entre tamaño y fidelidad con datos objetivos.

Es relevante ahora porque permite ejecutar un modelo de la familia Qwen3 en hardware muy modesto: la variante Q4_K_M ocupa 1,28 GB y mantiene un 89,83 % de acuerdo top-1 con la referencia en WikiText-2, lo que la hace viable en GPUs de consumo, mini-PC y equipos con poca memoria. El contexto declarado en la tabla de hardware del autor es de 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (~2,03 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (según tabla de hardware del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_S, IQ2_M, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: parte de los pesos de Qwen/Qwen3-1.7B (commit `70d244cc`) y genera cuantizaciones GGUF calibradas con imatrix para llama.cpp. La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso de aproximadamente 2,03 mil millones de parámetros; la model card de este repositorio no detalla la composición del dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

La innovación técnica de este repositorio es la evaluación de fidelidad: el autor publica divergencia KL media y acuerdo top-1 frente a una referencia GGUF en BF16 sobre WikiText-2 y sobre prosa reservada (held-out). Además, incluye cuantizaciones propias de muy baja tasa de bits (IQ1_S a 2,078 bpw, IQ1_M a 2,174 bpw, IQ2_XXS a 2,320 bpw) con tipos de tensor ajustados por límite ("cap-fitted tensor types"), pensadas para entornos con memoria muy restringida.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation) y la etiqueta "conversational".
- Razonamiento y matemáticas heredados del modelo base Qwen3-1.7B.
- Generación de código, capacidad habitual en la familia Qwen3 (no verificada explícitamente en esta model card).
- Soporte de tool calling y function calling: no confirmado en la información disponible para este repositorio.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Modo thinking con etiquetas think: no confirmado en la información de este repositorio.
- Visión y audio: no disponibles en este modelo.

## Casos de uso

- Despliegue en equipos con poca memoria: la variante IQ1_S ocupa 0,528 GB y permite ejecutar el modelo en dispositivos con menos de 1 GB de RAM libre para pesos, a costa de una fidelidad reducida frente a la referencia.
- Asistentes conversacionales locales: con Q4_K_M (1,28 GB) se obtiene un 89,83 % de acuerdo top-1 en WikiText-2, suficiente para chatbots de propósito general en portátiles sin GPU dedicada.
- Generación de texto en CPU con llama.cpp: el formato GGUF y la instrucción `llama-cli -hf Xylolabs/Qwen3-1.7B-GGUF:Q4_K_M` permiten arrancar el modelo con un solo comando en estaciones de trabajo sin CUDA.
- Prototipado rápido de pipelines de NLP: al ocupar entre 0,5 y 2,2 GB, se pueden levantar varias instancias en paralelo en una sola GPU para pruebas A/B de prompts.
- Evaluación de cuantizaciones: los datos de divergencia KL y top-1 publicados permiten elegir la variante adecuada para un presupuesto de memoria concreto sin tener que medir uno mismo.
- Inferencia en GPUs de consumo: la tabla de hardware del autor indica que Q8_0 (2,17 GB) cabe con contexto de 32K en RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, RTX PRO 6000 y Mac Studio M5 Max.
- Aplicaciones de generación de texto con contexto largo: los 32K tokens declarados permiten resumir documentos extensos o mantener conversaciones con historial amplio en hardware modesto.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente a la referencia BF16 en GGUF), no benchmarks de tareas como MMLU o HumanEval:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 0,88 GB | 0,535481 | 71,05 % | 0,696087 | 65,39 % |
| Q3_K_M | 1,07 GB | 0,173089 | 83,28 % | 0,201476 | 80,96 % |
| IQ4_XS | 1,18 GB | 0,077986 | 88,36 % | 0,083841 | 87,41 % |
| Q4_K_S | 1,24 GB | 0,064579 | 89,28 % | 0,065105 | 88,60 % |
| Q4_K_M | 1,28 GB | 0,060707 | 89,83 % | 0,060003 | 89,14 % |
| Q5_K_M | 1,47 GB | 0,023418 | 93,45 % | 0,023577 | 92,66 % |
| Q6_K | 1,67 GB | 0,010279 | 95,67 % | 0,009906 | 95,56 % |
| Q8_0 | 2,17 GB | 0,003164 | 97,50 % | 0,003146 | 97,47 % |

Las variantes IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M e IQ4_NL figuran como "pending" y no tienen métricas de fidelidad publicadas en la información disponible.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,528 GB (IQ1_S) y 2,17 GB (Q8_0) solo para los pesos; hay que sumar la memoria para la caché KV según el contexto.
- GPU recomendadas por el autor para Q8_0 con contexto de 32K: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, RTX PRO 6000 y Mac Studio M5 Max.
- Cabe en GPU de consumo: sí; Q4_K_M (1,28 GB) y Q8_0 (2,17 GB) caben en cualquier GPU con 4 GB o más de VRAM, y las variantes IQ1 e IQ2 caben incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; la model card solo documenta llama.cpp con `llama-cli -hf Xylolabs/Qwen3-1.7B-GGUF:Q4_K_M`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-1.7B-GGUF | ~2,03 B | 32K | Apache 2.0 | GGUF | Cuantizaciones con evaluación KL publicada |
| Qwen/Qwen3-1.7B | ~2,03 B | no disponible en esta ficha | Apache 2.0 | safetensors | Modelo base original |
| Otras cuantizaciones GGUF de Qwen3-1.7B de terceros | ~2,03 B | 32K | Apache 2.0 | GGUF | Sin datos de fidelidad comparables en la información disponible |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de muy baja tasa de bits (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M) degradan notablemente la fidelidad; el autor las marca como "for memory-limited use" y figuran como "pending" sin métricas publicadas.
- Q2_K pierde aproximadamente 29 puntos de acuerdo top-1 frente a Q8_0 en WikiText-2 (71,05 % frente a 97,50 %), por lo que no es recomendable para tareas sensibles a la precisión.
- Riesgo de alucinación inherente a un modelo de 2 mil millones de parámetros; no se han publicado evaluaciones específicas de factualidad en este repositorio.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento multilingüe antes de usarlo en producción fuera del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-1.7B; conviene revisar la licencia original.
- El repositorio tiene 0 likes y 4.630 descargas en el momento de la consulta; es un proyecto de terceros, no oficial de Qwen.
- Las variantes IQ propias están marcadas como "pending", lo que sugiere que su validación puede no estar completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
