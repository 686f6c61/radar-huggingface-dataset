# omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token. Este repositorio concreto, publicado por omko-ai, contiene una cuantizacion GGUF en 2 bits (esquema IQ2_XS) optimizada para ejecutarse en llama.cpp estandar, lo que permite desplegar el modelo en hardware de consumo con un unico fichero de 24,5 GB.

La relevancia de esta build radica en su eficiencia de cuantizacion: segun la model card, mantiene un 86,4 % de coincidencia con el token mas probable del modelo original y una divergencia KL media de 0,200, cifras que superan a otras builds de 2 bits comparables (Unsloth, bartowski). El modelo base soporta una ventana de contexto de 1.048.576 tokens, segun se indica en las instrucciones de ejecucion.

El repositorio no incluye informacion sobre datos de entrenamiento, composicion del dataset ni resultados de benchmarks del modelo original. La licencia aplicada a esta build es la Omko Open Model License (OOML) v1.0, mientras que el modelo base se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base); 35B nominales segun denominacion |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens (maximo del modelo base) |
| Tipos de cuantizacion | IQ2_XS (2 bits) en esta build; existen otras builds del mismo modelo en el ecosistema (UD-IQ2_XXS, IQ2_S, UD-IQ2_S) |
| Idiomas soportados | no disponible |
| Licencia | Omko Open Model License (OOML) v1.0 para esta build; Apache 2.0 para el modelo base |
| Formato de pesos | GGUF (fichero `Qwen4-35B-A3B-llama_cpp-IQ2_XS-24.5GB.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card de esta build no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta build es el proceso de cuantizacion a 2 bits con el esquema IQ2_XS, que segun las mediciones del autor logra un 86,4 % de coincidencia de token superior y un KLD medio de 0,200, mejorando las builds de Unsloth (UD-IQ2_XS: 85,8 % / 0,211) y bartowski (IQ2_XS: 80,6 % / 0,401) con un tamano comparable. El fichero incluye una tabla de embeddings n-gram de 11,5 GB que todos los builds del modelo incorporan. El modelo requiere llama.cpp build b12969 o superior.

## Capacidades

- Generacion de texto conversacional, con ajustes de muestreo recomendados (temperatura 1.0, top-p 0.95, top-k 20, min-p 0).
- Razonamiento y generacion de codigo: capacidades inferidas de la categoria del modelo base, aunque no documentadas en esta build.
- Soporte de contexto largo: hasta 1.048.576 tokens, segun la model card.
- Compatibilidad con API compatible con OpenAI mediante `llama-server`.
- Ejecucion en GPU (Vulkan, CUDA, etc.) y CPU a traves de llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no documentado en esta build.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta build.
- Modo thinking, vision o audio: no documentados en esta build.

## Casos de uso

- Despliegue en hardware de consumo: con 24,5 GB en 2 bits, el modelo puede ejecutarse en GPUs con 24 GB de VRAM o en configuraciones con offloading parcial a CPU, gracias a llama.cpp. Adecuado para prototipado local sin infraestructura de servidor.
- Asistente conversacional local: mediante `llama-server` se obtiene una interfaz web y una API compatible con OpenAI, util para integrar el modelo en aplicaciones de chat privadas sin dependencia de la nube.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite analizar libros completos, expedientes o bases de codigo en una sola pasada, aunque el coste de memoria crece con el contexto y conviene ajustar `-c` al caso de uso.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de fidelidad (same top token y KLD) que permiten comparar esta build con otras alternativas de 2 bits antes de elegir una para produccion.
- Generacion de codigo en entornos con recursos limitados: al ser un MoE con 3B activos, el coste por token es bajo, lo que lo hace viable para autocompletado y generacion de codigo en estaciones de trabajo sin GPU de datacenter.
- Investigacion y experimentacion: util para estudiar el impacto de la cuantizacion agresiva (2 bits) en la calidad de un MoE de 35B, con metricas de divergencia publicadas y reproducibles mediante `llama-bench`.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) del modelo original ni de esta build. Si se publican metricas de fidelidad de cuantizacion:

| Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|
| Unsloth UD-IQ2_XXS | 11,88 | 84,2 % | 0,255 |
| bartowski IQ2_XS | 12,07 | 80,6 % | 0,401 |
| Omko IQ2_XS (esta build) | 12,95 | 86,4 % | 0,200 |
| Unsloth UD-IQ2_XS | 12,95 | 85,8 % | 0,211 |
| bartowski IQ2_S | 13,03 | 82,0 % | 0,361 |
| Unsloth UD-IQ2_S | 14,02 | 87,1 % | 0,175 |

Los tamanos excluyen la tabla de embeddings n-gram de 11,5 GB que incluye cada build.

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24,5 GB para el fichero GGUF completo en 2 bits; con contexto largo la memoria adicional para la cache KV puede ser considerable.
- GPUs recomendadas: RTX 4090 (24 GB) al limite, A100 (40/80 GB), H100 (80 GB), o GPUs AMD/Intel con soporte Vulkan.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas, o con offloading parcial a CPU en GPUs con menos VRAM.
- Opciones de despliegue: llama.cpp build b12969 o superior (`llama-cli`, `llama-server`, `llama-bench`). No se mencionan vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; el autor sugiere medirlos con `llama-bench` (`tg256` para velocidad de generacion).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta build, Omko IQ2_XS) | 35B nominales | ~3B | 1.048.576 | OOML v1.0 (build); Apache 2.0 (base) | GGUF |
| Qwen4-35B-A3B (build Unsloth UD-IQ2_S) | 35B nominales | ~3B | 1.048.576 | Apache 2.0 (base) | GGUF |
| Qwen4-35B-A3B (build bartowski IQ2_S) | 35B nominales | ~3B | 1.048.576 | Apache 2.0 (base) | GGUF |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento funcional con modelos de otras familias.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce perdida de fidelidad: incluso la mejor build mantiene un 86,4 % de coincidencia con el token superior del original, lo que implica divergencias en generaciones largas.
- La licencia OOML v1.0 de esta build es distinta de la Apache 2.0 del modelo base; es necesario revisar los terminos de uso comercial en el fichero LICENSE y NOTICE antes de desplegarla en produccion.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones idiomaticas en la informacion proporcionada.
- El contexto maximo de 1.048.576 tokens requiere memoria adicional para la cache KV; en la practica conviene limitar `-c` al tamano necesario.
- Requiere llama.cpp build b12969 o superior; versiones anteriores pueden no ser compatibles con el formato IQ2_XS de esta build.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su calidad en uso real.
- No se documentan capacidades de tool calling, agentes o modo thinking para esta build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Equipo Qwen: https://huggingface.co/Qwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b12969: https://github.com/ggml-org/llama.cpp/releases/tag/b12969
