# omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, desarrollado por el equipo Qwen (Alibaba). Este repositorio, publicado por omko-ai, contiene builds cuantizados en formato GGUF del modelo base para su ejecucion con llama.cpp, incluyendo variantes de 2 bits y 4 bits, asi como el codificador de vision en F16 para entrada de imagenes.

Su relevancia radica en que permite ejecutar un modelo multimodal de 35B en GPU de consumo (16 GB de VRAM) gracias a cuantizaciones agresivas de 2 bits, manteniendo una fidelidad alta respecto al modelo original en BF16. El autor compara sus builds frente a 13 alternativas publicas midiendo coincidencia de token siguiente y divergencia KL media sobre 854.335 tokens de evaluacion, con resultados competitivos en IQ2_XS, IQ2_S, IQ4_XS y Q4_K_M.

El repositorio tiene 118,1 GB en total, 17.550 descargas y 11 likes, con pipeline `image-text-to-text` y licencia OOML (distinta de la del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, con cabeza MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 35.000 millones (56.376.690.560 parametros de pesos completos segun metadatos del Hub) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ4_XS, Q4_K_M; codificador de vision en F16 |
| Idiomas soportados | No disponible |
| Licencia | OOML (licencia propia del autor de los builds; el modelo base Qwen4-35B-A3B tiene su propia licencia) |
| Formato de pesos | GGUF (llama.cpp) |
| Entrada | Texto e imagen (requiere `mmproj` F16 de 0,9 GB para imagen) |
| Runtime | llama.cpp build b12969 o superior |
| Receta de cuantizacion | Omko Fit v1 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. Incluye una cabeza MTP (multi-token prediction) que permite decodificacion especulativa en llama.cpp mediante `--spec-type draft-mtp`, acelerando la generacion. La entrada multimodal se gestiona con un codificador de vision separado (`mmproj-Qwen4-35B-A3B-llama_cpp-F16-0.9GB.gguf`).

Los builds de este repositorio no reentrenan el modelo: son cuantizaciones GGUF con la receta Omko Fit v1 aplicada sobre los pesos del modelo base. La evaluacion de fidelidad se realizo sobre 854.335 tokens generados a partir de 600 prompts de datasets publicos de chat, codigo, uso de herramientas, matematicas y multilingue, midiendo coincidencia de token siguiente y divergencia KL media sobre los 1.024 tokens mas probables del original. Los tamanos reportados excluyen una tabla de embeddings n-grama de 11,5 GB que todos los builds incluyen.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 131.072 tokens.
- Comprension de imagen y texto combinados (pipeline `image-text-to-text`) mediante el codificador de vision F16.
- Razonamiento, codigo, matematicas y uso de herramientas, segun los datasets de evaluacion empleados (chat, coding, tool-use, math, multilingual).
- Decodificacion especulativa mediante la cabeza MTP integrada en llama.cpp.
- Compatible con endpoints de llama.cpp (`endpoints_compatible`).
- Capacidades multilingues: los prompts de evaluacion incluyen datos multilingues, pero no se publica la lista de idiomas soportados.

## Casos de uso

- Asistente conversacional local en GPU de 16 GB: con IQ2_XS o IQ2_S y contexto de 131.072 tokens, se puede desplegar un asistente multimodal completo en una RTX 4090 o similar sin depender de la nube.
- Analisis de documentos con imagenes: el codificador de vision permite procesar capturas, diagramas o documentos escaneados junto con texto en un mismo flujo.
- Generacion de codigo asistida en local: el modelo soporta tool calling y puede integrarse en editores o pipelines de CI/CD para autocompletado y revision de codigo.
- Razonamiento matematico de varios pasos: con 3B parametros activos y contexto largo, es adecuado para problemas que requieren cadenas de razonamiento extensas.
- Agentes multi-paso: la ventana de 131.072 tokens y el soporte de tool use permiten mantener estado de agente con historial largo y llamadas a herramientas.
- Despliegue en entornos con VRAM limitada: las variantes IQ2_XS (24,5 GB en disco) e IQ2_S (25,5 GB) caben en 16 GB de VRAM con contexto completo y cabeza MTP, segun el autor.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de la cuantizacion sobre un modelo MoE multimodal de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion frente al modelo original BF16 sobre 854.335 tokens:

| Build | Tamano (GB) | Mismo token siguiente | KLD media |
|---|---|---|---|
| bartowski IQ2_XS | 12,05 | 80,3 % | 0,421 |
| Omko IQ2_XS | 12,95 | 86,2 % | 0,211 |
| Unsloth UD-IQ2_XS | 12,95 | 85,5 % | 0,223 |
| bartowski IQ2_S | 13,02 | 81,6 % | 0,381 |
| ISTA IQ2_S | 13,38 | 84,8 % | 0,274 |
| bartowski IQ2_M | 14,00 | 83,6 % | 0,310 |
| Omko IQ2_S | 14,02 | 87,8 % | 0,171 |
| Unsloth UD-IQ2_S | 14,02 | 86,8 % | 0,185 |
| ISTA Q2_K_XL | 14,45 | 86,8 % | 0,212 |
| ISTA IQ3_XXS | 15,53 | 88,5 % | 0,164 |
| ISTA IQ3_S | 16,60 | 89,8 % | 0,132 |
| Omko IQ4_XS | 20,52 | 92,6 % | 0,065 |
| Unsloth UD-IQ4_XS | 20,52 | 92,1 % | 0,077 |
| bartowski IQ4_XS | 20,70 | 92,1 % | 0,079 |
| bartowski Q4_K_M | 23,23 | 92,6 % | 0,069 |
| Omko Q4_K_M | 23,66 | 93,5 % | 0,052 |
| Unsloth UD-Q4_K_M | 23,66 | 93,3 % | 0,057 |

Los tamanos excluyen la tabla de embeddings n-grama de 11,5 GB presente en todos los builds. La KLD depende del texto de evaluacion, por lo que solo es comparable dentro de la misma columna.

## Requisitos de hardware

- VRAM estimada: los builds IQ2_XS e IQ2_S caben en 16 GB de VRAM con contexto de 131.072 tokens y cabeza MTP, segun el autor. IQ4_XS (32,0 GB en disco) y Q4_K_M (35,2 GB) requieren aproximadamente 24 GB o mas de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para IQ2_XS/IQ2_S con margen; A100/H100 para builds de 4 bits con contexto completo. El autor menciona compatibilidad con Vulkan en Linux y Windows (GPU Intel o AMD).
- GPU de consumo: si, en tarjetas de 16 GB o mas para las variantes de 2 bits.
- Despliegue: llama.cpp build b12969 o superior con `llama-server`; soporte de endpoints compatibles con APIs de chat.
- Parametros de ejecucion recomendados por el autor: `-ngl 99 -c 131072 -fa on -ctk q8_0 -ctv q8_0 --spec-type draft-mtp --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Omko Qwen4-35B-A3B GGUF (este repo) | 35B (3B activos) | 131.072 | OOML | GGUF | Cuantizaciones IQ2_XS a Q4_K_M, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | 131.072 | Licencia del modelo base | Safetensors (BF16) | Requiere mas VRAM; referencia de fidelidad |
| bartowski Qwen4-35B-A3B GGUF | 35B (3B activos) | 131.072 | Licencia del build | GGUF | Mismo rango de cuantizaciones, fidelidad inferior segun la tabla del autor |
| Unsloth UD-Qwen4-35B-A3B GGUF | 35B (3B activos) | 131.072 | Licencia del build | GGUF | Cuantizaciones dinámicas UD; fidelidad intermedia |

## Limitaciones y advertencias

- Las cuantizaciones de 2 bits (IQ2_XS, IQ2_S) introducen una divergencia notable: 86,2 % y 87,8 % de coincidencia de token siguiente respectivamente, frente al 93,5 % de Q4_K_M. Para tareas sensibles a la precision conviene usar builds de 4 bits.
- La licencia OOML es propia del autor de los builds y distinta de la del modelo base; es necesario revisar ambas antes de uso comercial.
- No se publica la lista de idiomas soportados ni datos de sesgo.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de seguridad o alineacion para estos builds.
- La tabla de embeddings n-grama de 11,5 GB que todos los builds incluyen no aparece en los tamanos reportados, lo que puede afectar las estimaciones de VRAM en produccion.
- Requiere llama.cpp build b12969 o superior; versiones anteriores no son compatibles.
- El contexto de 131.072 tokens con KV cache en q8_0 consume VRAM adicional que debe contarse aparte del tamano del fichero GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Receta Omko Fit v1 y changelog: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
