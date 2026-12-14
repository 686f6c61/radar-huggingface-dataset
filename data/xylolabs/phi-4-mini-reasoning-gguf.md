# Xylolabs/Phi-4-mini-reasoning-GGUF

## Resumen

Phi-4-mini-reasoning-GGUF es la distribucion en formato GGUF del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs para su uso con llama.cpp. Se trata de una familia de cuantizaciones calibradas con imatrix que cubre desde Q2_K hasta Q8_0, ademas de variantes propias IQ1_S a IQ4_NL, pensadas para ejecutar un modelo de razonamiento de ~3.800 millones de parametros en hardware de consumo. El modelo base es un transformer denso de Microsoft orientado a tareas de razonamiento con cadenas de pensamiento.

La relevancia de esta publicacion radica en que ofrece una escalera de cuantizaciones con evaluacion de divergencia KL frente a la referencia BF16, algo poco habitual en repos de terceros, lo que permite elegir el compromiso tamano/calidad con datos objetivos. El repo ocupa 36,9 GB e incluye todas las variantes, con ficheros individuales desde 1,14 GB (IQ1_S) hasta 4,08 GB (Q8_0).

La licencia es MIT, lo que facilita su adopcion comercial. No se dispone de informacion sobre idiomas soportados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-reasoning de Microsoft); distribucion en GGUF para llama.cpp |
| Parametros totales | 3.836.021.856 (~3,8 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_XXS, IQ3_M, IQ3_S, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-mini-reasoning es un transformer denso de aproximadamente 3,8 mil millones de parametros especializado en razonamiento, que genera cadenas de pensamiento antes de la respuesta final. Esta publicacion no reentrena el modelo: aplica cuantizacion GGUF con calibracion imatrix sobre el checkpoint base (commit `0e3b1e2d`), generando una escalera de cuantizaciones de Q2_K a Q8_0 mas una serie propia de variantes IQ de baja tasa de bits.

La innovacion tecnica de este repo es la evaluacion de calidad: cada cuantizacion se compara con la referencia BF16 mediante divergencia KL media y acuerdo top-1 sobre WikiText-2 y prosa retenida. Las variantes por debajo de 4,5 bits por peso (IQ1_S a IQ3_S, IQ4_NL) estan marcadas como "pending" y orientadas a entornos con memoria muy limitada. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con cadenas de pensamiento (el modelo base usa etiquetas think).
- Razonamiento matematico y resolucion de problemas estructurados.
- Generacion y comprension de codigo (heredado del modelo base Phi-4-mini).
- Conversacion multi-turno (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Ejecucion local en CPU y GPU mediante llama.cpp.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas paso a paso en un portatil con GPU de 8-12 GB usando Q4_K_M (2,49 GB) o Q5_K_M (2,81 GB), sin depender de la nube.
- Prototipado de agentes de razonamiento: con 32K de contexto y etiquetas think, sirve para pipelines de razonamiento multi-paso en entornos de desarrollo con llama.cpp.
- Asistencia de codigo en el editor: la variante Q8_0 (4,08 GB) cabe en una RTX 4090 o 3090 y ofrece la mayor fidelidad frente a BF16 para autocompletado y explicacion de codigo.
- Despliegue en entornos con memoria restringida: las variantes IQ2_XXS (1,29 GB) o IQ1_S (1,14 GB) permiten ejecutar el modelo en dispositivos con menos de 2 GB de VRAM libre, a costa de calidad.
- Educacion e investigacion: la tabla de divergencia KL permite estudiar el impacto de la cuantizacion en un modelo de razonamiento con datos reproducibles.
- Procesamiento por lotes en servidores modestos: con Q4_K_M y llama.cpp se pueden ejecutar varias instancias en una sola GPU de 24 GB para tareas de clasificacion o resumen con razonamiento.
- Integracion en aplicaciones de escritorio: al ser GGUF y MIT, se puede embeber en herramientas locales (CLI, apps de escritorio) sin restricciones de licencia.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Si publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,73 GB | 2,738845 | 44,01% | 2,275584 | 43,05% |
| Q3_K_M | 2,12 GB | 1,678286 | 55,69% | 1,173046 | 56,46% |
| IQ4_XS | 2,22 GB | 1,144482 | 63,07% | 0,820378 | 62,93% |
| Q4_K_S | 2,35 GB | 1,034189 | 64,60% | 0,714718 | 65,05% |
| Q4_K_M | 2,49 GB | 0,913769 | 65,80% | 0,679654 | 65,40% |
| Q5_K_M | 2,81 GB | 0,448501 | 75,09% | 0,394259 | 73,35% |
| Q6_K | 3,16 GB | 0,272090 | 79,91% | 0,246015 | 78,28% |
| Q8_0 | 4,08 GB | 0,042652 | 91,53% | 0,049414 | 89,51% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~1,2 GB (IQ1_S) hasta ~4,5 GB (Q8_0) solo para pesos; anadir memoria para el contexto KV (a 32K el consumo crece de forma notable).
- GPU recomendadas segun la model card: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con Q4_K_M o IQ4_XS; incluso en iGPU o CPU con las variantes IQ de baja tasa de bits.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por formato GGUF es compatible con Ollama y otros runners basados en llama.cpp. vLLM y TGI no consumen GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-GGUF | ~3,8 B | 32K | GGUF (18 variantes) | MIT | Cuantizaciones con evaluacion KL publicada |
| microsoft/Phi-4-mini-reasoning | ~3,8 B | 32K | safetensors | MIT | Modelo base de referencia en BF16 |
| Qwen2.5-3B-Instruct (GGUF) | ~3,1 B | 32K | GGUF | Apache 2.0 | Alternativa generalista de tamano similar |
| Llama-3.2-3B-Instruct (GGUF) | ~3,2 B | 128K | GGUF | Llama 3.2 Community | Mayor contexto, licencia con restricciones |

Los datos de rendimiento comparado entre estos modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Las variantes por debajo de 4,5 bits por peso (IQ1_S a IQ3_S, IQ4_NL) estan marcadas como "pending" en la model card; su calidad no esta validada con las mismas metricas.
- La caida de fidelidad es abrupta por debajo de Q5_K_M: Q4_K_M retiene solo ~65% de acuerdo top-1 frente a BF16, lo que puede degradar tareas de razonamiento sensible.
- Riesgo de alucinacion inherente a modelos pequenos de razonamiento; las cadenas de pensamiento no garantizan correccion.
- Idiomas soportados no documentados en esta distribucion; verificar el comportamiento multilingue antes de usarla en produccion.
- El contexto de 32K con KV cache puede exceder la VRAM indicada para los pesos solos en GPUs ajustadas.
- Aunque la licencia es MIT, conviene revisar la licencia del modelo base de Microsoft por si hubiera terminos adicionales.
- No hay datos publicados de tool calling ni de rendimiento en benchmarks de tareas para esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio del autor (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
