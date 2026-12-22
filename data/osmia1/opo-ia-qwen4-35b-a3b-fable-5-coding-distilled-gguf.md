# OSMIA1/OPO-IA-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF

## Resumen

OPO-IA-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF es un reempaquetado en formato GGUF de un ajuste fino LoRA del modelo Qwen/Qwen4-35B-A3B, destilado sobre trazas de programación y depuración del profesor Fable 5 (dataset DSFFGFG456/fable-5-coding-and-debugging-traces). El modelo base es un transformer de mezcla de expertos (MoE) con 35.896.231.808 parámetros totales y aproximadamente 3B activos por token, lo que permite ejecutarlo en hardware modesto descargando los expertos a RAM del sistema.

El ajuste se realizó durante 1 época en BF16 de forma nativa con LoRA, se fusionó en FP32 y se exportó a 7 cuantizaciones GGUF (desde Q8_0 de 39,6 GB hasta IQ2_XXS de 13,7 GB) más el adaptador LoRA original en BF16. Una particularidad crítica es que Qwen4-35B-A3B emplea una tabla de embeddings n-grama por capa (engram/PLE, `per_layer_token_embd.weight`) de 20,5B valores que el ajuste no modifica; los GGUF de este repositorio la omiten para ahorrar unos 22 GB por descarga y debe aportarse aparte mediante `--ple` en llama.cpp.

El modelo está orientado a tareas de código y razonamiento agéntico, con soporte nativo de tool calling en formato Qwen4 y licencia Apache 2.0. Su relevancia radica en ofrecer un destilado de un profesor propietario de programación en un MoE local ejecutable en GPUs de consumo mediante offload selectivo de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con tabla engram/PLE por capa |
| Parametros totales | 35.896.231.808 |
| Parametros activos | ~3B por token (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_XS, IQ2_XXS (7 variantes GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado) y adapter_bf16.safetensors (LoRA BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35,9B parámetros totales y unos 3B activos por token. Incluye una tabla de embeddings n-grama por capa (engram/PLE, `per_layer_token_embd.weight`) con 20,5B valores que actúa como memoria léxica y que el ajuste no modifica. El ajuste fino se realizó como LoRA nativo en BF16 durante 1 época sobre el dataset DSFFGFG456/fable-5-coding-and-debugging-traces, compuesto por trazas de programación y depuración generadas por el profesor Fable 5. Posteriormente el LoRA se fusionó en FP32 y se exportó a BF16 en shards y a siete cuantizaciones GGUF con matriz de importancia (imatrix).

La innovación técnica destacable es el uso de la tabla engram/PLE separada del resto de pesos: los GGUF del repositorio la omiten y se carga externamente con `--ple` en llama.cpp, lo que reduce el tamaño de cada descarga en unos 22 GB. El adaptador LoRA original (`adapter_bf16.safetensors`) también se incluye para permitir fusionar el destilado sobre otras construcciones de Qwen4-35B-A3B. No se han documentado detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento orientado a código y depuración.
- Soporte nativo de tool calling en formato `<tool_call>` de Qwen4, utilizable con `llama-server --jinja`.
- Compatibilidad con clientes OpenAI-compatible como OpenCode, Cline, Roo y otros.
- Capacidades agénticas y razonamiento multi-paso (según las etiquetas del repositorio: agentic, code, reasoning).
- Estilo de trabajo destilado del profesor Fable 5: leer el problema, razonar, corregir y explicar.
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).
- Modo de pensamiento con etiquetas think: no confirmado en la información disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de depuración en IDE: el modelo puede recibir un stack trace y el fragmento de código relevante, razonar sobre la causa raíz y proponer un parche, aprovechando el ajuste sobre trazas de depuración de Fable 5.
- Agente de programación con tool calling: integrado en clientes como Cline, Roo u OpenCode mediante el formato `<tool_call>` de Qwen4, puede invocar herramientas de edición de ficheros, ejecución de tests y búsqueda en repositorio.
- Generación de código en pipelines de CI/CD: con `llama-server --jinja` expuesto como endpoint OpenAI-compatible, puede generar parches automáticos o revisiones de código en flujos de integración continua.
- Revisión de código en local: al ejecutarse con cuantizaciones IQ2/IQ4 en GPUs de 12–16 GB o incluso solo CPU, permite revisiones de código sin enviar el código a servicios externos.
- Tutoría de programación en estaciones de trabajo modestas: el MoE con 3B activos y offload de expertos (`--n-cpu-moe`) permite desplegarlo en portátiles con 8 GB de VRAM y 48 GB de RAM.
- Prototipado de agentes multi-paso: la combinación de razonamiento y tool calling facilita construir agentes que encadenan lecturas de ficheros, ejecuciones de comandos y verificaciones.
- Ajuste posterior sobre el destilado: el adaptador `adapter_bf16.safetensors` incluido permite fusionar el destilado en otras variantes de Qwen4-35B-A3B o continuar el ajuste con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño del fichero GGUF): Q8_0 39,6 GB, Q6_K 30,5 GB, Q4_K_M 22,0 GB, IQ4_XS 19,7 GB, Q3_K_M 17,4 GB, IQ2_XS e IQ2_XXS en el rango de 12–16 GB.
- La tabla engram/PLE se carga en RAM del sistema (`-ot per_layer_token_embd=CPU`): 21,8 GB en Q8_0 o 11,5 GB en IQ4_NL, y no consume VRAM.
- GPU recomendadas según la guía del autor: 48 GB+ VRAM para Q8_0; 32 GB para Q6_K; 24 GB para Q4_K_M; 20 GB para IQ4_XS; 16 GB para Q3_K_M con `--n-cpu-moe 8`; 12–16 GB o solo CPU para IQ2_XS/IQ2_XXS con tabla engram IQ4_NL.
- En GPU de consumo: cabe en RTX 4090 (24 GB) con Q4_K_M; en portátiles con 8 GB de VRAM se recomienda Q4_K_M con `--n-cpu-moe 99` y 48 GB+ de RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`), con soporte de offload selectivo de expertos mediante `--n-cpu-moe` y carga externa de la tabla engram con `--ple`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OPO-IA-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | GGUF en HF + LoRA BF16 |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | HF (modelo base) |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF (origen del reempaquetado) | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | GGUF en HF |
| unsloth/Qwen4-35B-A3B-GGUF (cuantizaciones del base, incluye tabla engram IQ4_NL) | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | GGUF en HF |

El modelo se diferencia del base Qwen4-35B-A3B por el ajuste LoRA sobre trazas de Fable 5 y por la omisión de la tabla engram en los GGUF, que debe descargarse aparte. Frente al repositorio original de banyohavlusu23, este es un reempaquetado sin cambios de pesos documentados. No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Los GGUF no incluyen la tabla engram/PLE: sin descargarla y pasarla con `--ple`, llama.cpp no arranca.
- El ajuste LoRA no modifica la tabla engram, por lo que el destilado de Fable 5 se aplica solo al resto de pesos.
- Riesgo de alucinación en código y explicaciones no cuantificado: no hay benchmarks publicados.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Longitud de contexto: no disponible en la documentación.
- Licencia Apache 2.0 permite uso comercial, pero el dataset de destilación (fable-5-coding-and-debugging-traces) proviene de un profesor propietario; conviene revisar los términos del dataset antes de uso comercial en producción.
- El repositorio ocupa 157,6 GB en total por incluir las 7 cuantizaciones y el adaptador; descargar solo el fichero necesario.
- El modelo es un reempaquetado por OSMIA1 de un repositorio de terceros (banyohavlusu23); la trazabilidad del ajuste original depende de la documentación de ese repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Repositorio origen del reempaquetado: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de destilación: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Tabla engram Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Cuantizaciones del base con tabla engram IQ4_NL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Colección Qwen4 Frontier Distills: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Colección Coder Models: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Colección Agents & Tool Callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Discord del autor: https://discord.gg/hKrYsatX9X
