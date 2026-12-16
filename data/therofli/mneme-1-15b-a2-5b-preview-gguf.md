# TheRofli/mneme-1-15B-A2.5B-preview-GGUF

## Resumen

mneme-1-15B-A2.5B-preview-GGUF es la distribucion cuantizada en formato GGUF del modelo mneme-1-15B-A2.5B-preview, desarrollado por TheRofli. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, disenado con un enfoque "local-first" para ejecucion en hardware de consumo mediante llama.cpp.

El modelo esta orientado a casos de uso de agentes, tool calling, function calling, salida estructurada, generacion de codigo y razonamiento, con un pipeline de refinamiento por refuerzo (etiquetas GSPO) y un ecosistema propio denominado mneme-relay. Segun los metadatos, esta construido sobre una base de tipo MiniCPM5 y solo declara soporte para ingles.

Esta ficha corresponde a la version cuantizada publicada el 12 de diciembre de 2026 (actualizada el 15 de diciembre de 2026), con 1.560 descargas y 3 likes en el momento de la consulta. El repositorio ocupa 72,6 GB e incluye tres variantes GGUF: Q4_K_M (9,18 GB), Q8_0 (15,97 GB) y Q3_K_M-imatrix-prot (7,70 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), base MiniCPM5, transformer |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.5B (A2.5B, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, Q3_K_M-imatrix-prot |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama-cpp); BF16 original en el repo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts sobre una base MiniCPM5, con 15B de parametros totales y aproximadamente 2,5B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de ~2,5B manteniendo la capacidad de un modelo de 15B. La model card etiqueta el modelo como "local-first", "agent", "tool-calling", "function-calling", "structured-output", "code-generation" y "reasoning", e indica que se ha aplicado reinforcement learning con GSPO (Group Sequence Policy Optimization, etiqueta "gspo") sobre la base.

Los datasets declarados en la model card son: Agent-Ark/Toucan-1.5M, nvidia/Nemotron-SFT-Agentic-v2, nvidia/Nemotron-SFT-SWE-v2, open-r1/codeforces, newfacade/LeetCodeDataset, allenai/IF_multi_constraints_upto5, nvidia/Nemotron-Instruction-Following-Chat-v1, open-r1/OpenR1-Math-220k y nvidia/Nemotron-Science-v1. Esto sugiere un entrenamiento centrado en agentes, ingenieria de software, codigo competitivo, matematicas, ciencia e instrucciones con restricciones multiples. No se dispone de datos sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset.

En cuanto a la cuantizacion, la model card documenta que la variante Q3_K_M-imatrix-prot (7,70 GB) se calibro con una imatrix EN/RU/code/JSON, manteniendo las capas siempre activas en Q6_K y la salida en Q8_0. La version anterior Q3_K_M (7,30 GB), sin imatrix, se retiro por provocar bucles de repeticion en llama.cpp. Se reportan metricas de degradacion frente al BF16 GGUF (24,6K tokens por split en llama.cpp b13171): Q4_K_M sin imatrix obtiene Mean KLD in-dist 0,0891, ΔPPL +0,169, Mean KLD OOD 0,1231, ΔPPL OOD +0,392 y Same top p OOD 86,63%; la antigua Q3_K_M obtenia 0,2030 / +0,430 / 0,2873 / +1,122 / 80,21%. Los valores de Q3_K_M-imatrix-prot y Q8_0 no aparecen completos en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y resolucion de problemas (etiqueta reasoning; entrenamiento con open-r1/OpenR1-Math-220k y Nemotron-Science-v1).
- Generacion de codigo y tareas de ingenieria de software (Nemotron-SFT-SWE-v2, codeforces, LeetCodeDataset).
- Tool calling y function calling (etiquetas tool-calling y function-calling).
- Salida estructurada (structured-output), util para JSON y formatos validables.
- Soporte para agentes y razonamiento multi-paso (etiquetas agent y mneme-relay).
- Seguimiento de instrucciones con restricciones multiples (IF_multi_constraints_upto5, Nemotron-Instruction-Following-Chat-v1).
- Capacidades multilingues: solo ingles declarado ("en"). No se declara soporte de otros idiomas.
- Modo de pensamiento (thinking mode), vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes locales con tool calling: el modelo puede ejecutarse en llama.cpp con cuantizacion Q4_K_M (9,18 GB) y gestionar llamadas a funciones y salida estructurada, lo que permite construir agentes que corren enteramente en una estacion de trabajo sin dependencia de API externa.
- Asistente de programacion en IDE: con entrenamiento en SWE, codeforces y LeetCode, el modelo es adecuado para autocompletado, generacion de funciones y resolucion de errores en pipelines de desarrollo, integrado via llama-cpp en herramientas locales.
- Automatizacion de tareas de ingenieria de software: el modelo puede participar en flujos de CI/CD para generar parches, tests o revisiones de codigo, aprovechando su soporte de tool calling y salida estructurada.
- Generacion de JSON y salidas validadas: la etiqueta structured-output y el entrenamiento en instrucciones con restricciones multiples lo hacen apto para extraccion de datos y rellenado de formularios con esquemas estrictos.
- Razonamiento matematico y cientifico asistido: los datasets OpenR1-Math-220k y Nemotron-Science-v1 respaldan su uso en tutoria o resolucion de problemas paso a paso, siempre con verificacion humana.
- Despliegue en hardware de consumo: al tener ~2,5B parametros activos, la variante Q3_K_M-imatrix-prot (7,70 GB) o Q4_K_M (9,18 GB) puede ejecutarse en GPUs consumer con 8-12 GB de VRAM, habilitando asistentes personales offline.
- Prototipado de agentes multi-paso con mneme-relay: el ecosistema mneme-relay sugiere integracion con un framework de orquestacion de agentes, util para experimentar con flujos multi-paso en local.

## Benchmarks y rendimiento

La model card enlaza un documento docs/BENCHMARK.md, pero los resultados numericos de benchmarks (MMLU, HumanEval, GSM8K, etc.) no estan incluidos en la informacion proporcionada. Solo se dispone de las metricas de degradacion por cuantizacion descritas en la seccion de arquitectura (Mean KLD, ΔPPL y Same top p frente al BF16 GGUF), que no son benchmarks de capacidad sino de fidelidad de la cuantizacion.

No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q3_K_M-imatrix-prot ~7,70 GB de pesos; Q4_K_M ~9,18 GB; Q8_0 ~15,97 GB. A estos valores hay que anadir el overhead de contexto KV y el runtime de llama.cpp.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano de pesos, Q4_K_M encaja en GPUs consumer de 12 GB (RTX 3060 12GB, RTX 4070) y Q8_0 en GPUs de 16-24 GB (RTX 4080, RTX 4090, A5000). Para servidor, A100/H100 son compatibles pero sobredimensionadas para ~2,5B parametros activos.
- Cabe en GPU consumer: si, en Q4_K_M y Q3_K_M-imatrix-prot para tarjetas de 8-12 GB; Q8_0 requiere ~16 GB.
- Opciones de despliegue: llama.cpp (libreria declarada: llama-cpp), con soporte de endpoints compatibles (etiqueta endpoints_compatible). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. La model card menciona pruebas con llama.cpp b13171 y 24,6K tokens por split, pero sin cifras de velocidad.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de modelos comparables declarados en la informacion proporcionada. Como referencia estructural, se compara con alternativas MoE de tamano similar en la misma categoria (agentes y codigo en local):

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato local | Notas |
|---|---|---|---|---|---|
| mneme-1-15B-A2.5B-preview | 15B / ~2.5B | no disponible | Apache-2.0 | GGUF (Q3/Q4/Q8) | Base MiniCPM5, RL con GSPO, solo ingles |
| Alternativas MoE ~15B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se han identificado en la informacion proporcionada modelos comparables concretos con datos verificables; la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo en estado "preview": la etiqueta preview indica que es una version preliminar, no una release estable; no se recomienda para produccion sin evaluacion propia.
- Solo ingles declarado: el campo language solo incluye "en"; el rendimiento en castellano u otros idiomas no esta garantizado. La imatrix de la cuantizacion Q3 incluye RU, pero el modelo no declara soporte de ruso.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad; como todo LLM, puede generar contenido incorrecto, especialmente en matematicas y ciencia.
- Bucles de repeticion en cuantizaciones agresivas: la model card documenta que la antigua Q3_K_M sin imatrix provocaba bucles de repeticion en llama.cpp; se recomienda usar Q4_K_M, Q8_0 o Q3_K_M-imatrix-prot.
- Degradacion por cuantizacion: Q4_K_M presenta ΔPPL OOD de +0,392 y Same top p OOD de 86,63% frente al BF16; para tareas sensibles a precision conviene Q8_0 o el BF16 original.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al derivar de una base MiniCPM5 conviene revisar la licencia y condiciones del modelo base original.
- Ecosistema mneme-relay: el soporte de agentes depende de un framework propio del autor; no se documenta compatibilidad con estandares externos de orquestacion.
- Datos de benchmarks no disponibles en la informacion proporcionada: no se puede validar el rendimiento declarado en las etiquetas frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF
- Modelo base BF16: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview
- Informe tecnico: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF/blob/main/docs/TECHNICAL_REPORT.md
- Benchmarks: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF/blob/main/docs/BENCHMARK.md
- Limitaciones: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF/blob/main/docs/LIMITATIONS.md
- Checksums SHA-256: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF/blob/main/SHA256SUMS
- Descarga Q4_K_M: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF/resolve/main/mneme-1-15B-A2.5B-preview-Q4_K_M.gguf
- Descarga Q8_0: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF/resolve/main/mneme-1-15B-A2.5B-preview-Q8_0.gguf
- Descarga Q3_K_M-imatrix-prot: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF/resolve/main/mneme-1-15B-A2.5B-preview-Q3_K_M-imatrix-prot.gguf
