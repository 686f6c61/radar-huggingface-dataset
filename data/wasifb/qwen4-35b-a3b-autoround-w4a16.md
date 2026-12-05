# wasifb/Qwen4-35B-A3B-AutoRound-W4A16

## Resumen

Qwen4-35B-A3B-AutoRound-W4A16 es una cuantizacion INT4 weight-only del modelo Qwen4-35B-A3B, desarrollada por el usuario wasifb mediante la herramienta AutoRound de Intel. El objetivo es claro y muy concreto: hacer que un modelo MoE de gran tamano pueda servirse en una unica GPU de consumo de 24 GB, en concreto una RTX 3090, manteniendo un contexto util de 86K tokens con cache KV en FP8 y decodificacion especulativa MTP. Es, por tanto, una ficha de despliegue practico mas que una propuesta de investigacion.

La particularidad tecnica mas destacable es el tratamiento de la tabla de embeddings n-gram (PLE) de 20.000 millones de parametros: se conserva en FP8 E4M3 tal como la publico Qwen en su variante oficial FP8, y vLLM la lee bajo demanda desde disco NVMe mediante `--engram-config.disk_offload true`, de modo que esos 20,5 GB nunca ocupan VRAM. En la GPU quedan unos 19,24 GiB de pesos INT4/BF16, lo que deja espacio para cache KV y contexto largo.

El checkpoint tiene 22.473.119.600 parametros reales en safetensors y 42,4 GB en disco. La licencia es Apache-2.0, heredada del modelo base. No se han publicado evaluaciones de calidad (perplejidad ni benchmarks) frente al modelo BF16 original; el autor solo reporta comprobaciones funcionales y metricas de velocidad y capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con 256 expertos enrutados, top-8, atencion con DeltaNet, capas MTP y tabla de embeddings n-gram (PLE) |
| Parametros totales | 22.473.119.600 (segun safetensors); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible de forma explicita; el sufijo A3B del modelo base sugiere aproximadamente 3B activos |
| Longitud de contexto | 86.592 tokens con cache KV FP8 y MTP n=1 en RTX 3090; 175.296 sin MTP; 47.872 con KV BF16 y MTP |
| Tipos de cuantizacion | INT4 group 128 simetrico (AutoRound, auto_gptq) para expertos y atencion; BF16 para routers, shared experts, embeddings, LM head y torre de vision; FP8 E4M3 para la tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards de pesos INT4/BF16 mas shards FP8 de la tabla PLE) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 256 expertos enrutados con activacion top-8, expertos compartidos, routers, hiper-conexiones y capas de atencion que combinan mecanismos DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`) con atencion dispersa indexada. Incluye ademas una capa MTP (multi-token prediction) que actua como drafter para decodificacion especulativa, y una tabla de embeddings n-gram (PLE) de aproximadamente 20.000 millones de parametros que funciona como memoria asociativa de secuencias.

La cuantizacion se realizo con AutoRound de Intel sobre 512 muestras de 2048 tokens del dataset `NeelNanda/pile-10k`, con 200 iteraciones de ajuste. Se cuantizan a INT4 los 256 expertos enrutados, las proyecciones q/k/v/o de atencion y las proyecciones DeltaNet `in_proj_qkv`, `in_proj_z` y `out_proj`. La capa MTP se cuantiza a INT4 con round-to-nearest (no se ajusta con AutoRound). Permanecen en BF16 los expertos compartidos, routers, hiper-conexiones, `in_proj_a/b` de DeltaNet, el indexador de atencion dispersa, las proyecciones PLE, el LM head, los embeddings y la torre de vision. La tabla PLE se copia sin modificar desde Qwen/Qwen4-35B-A3B-FP8 (revision `4d35041f`) en FP8 E4M3 con una escala por tensor, y se marca con `text_config.ple_embedding_dtype = "float8_e4m3fn"` para que vLLM la interprete correctamente. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo thinking (parser `qwen4` de razonamiento en vLLM).
- Generacion de codigo, incluyendo streaming de tool calls con thinking activado, segun las comprobaciones funcionales del autor.
- Tool calling y function calling nativos: la configuracion de vLLM usa `--enable-auto-tool-choice --tool-call-parser qwen4`.
- Decodificacion especulativa mediante la capa MTP integrada, con aceptacion de borradores del 85 al 90 por ciento.
- Capacidades multimodales presentes en el modelo base (torre de vision en BF16), aunque la configuracion de servicio probada las desactiva con `--limit-mm-per-prompt '{"image":0,"video":0}'`.
- Contexto largo efectivo de hasta 86K tokens en una sola RTX 3090, y hasta 175K sin MTP.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con 161-175 tok/s de decodificacion en una RTX 3090, el modelo permite autocompletado, refactorizacion y explicacion de codigo en un entorno de desarrollo sin depender de la nube, usando tool calling para invocar linters o ejecutar tests.
- Agente de automatizacion con tool calling: el soporte nativo de function calling y el parser de razonamiento de vLLM permiten construir agentes multi-paso que encadenan busquedas, llamadas a API y ejecucion de comandos, con contexto de 86K tokens para mantener el historial de la sesion.
- Analisis de documentos largos: los 86K tokens de contexto con cache KV FP8 permiten procesar informes, contratos o bases de codigo extensas en una sola pasada, sin trocear el contenido y sin perder coherencia entre secciones.
- Prototipado de investigacion en MoE: al ser un checkpoint INT4 con receta de construccion publica (`club3090_build_recipe.json`), sirve para estudiar el comportamiento de cuantizaciones AutoRound en arquitecturas MoE con atencion hibrida y capas MTP en hardware de consumo.
- Servicio de inferencia de bajo coste: con vLLM en modo OpenAI-compatible, se puede desplegar un endpoint interno para un equipo pequeno con una sola GPU de 24 GB, limitando `--max-num-seqs 4` para mantener latencias estables.
- Evaluacion de decodificacion especulativa: la capa MTP con aceptacion del 85-90 por ciento y las metricas de prefill (6.700 tok/s a 10K tokens) lo convierten en un banco de pruebas realista para estudiar tecnicas de speculative decoding en produccion.
- Generacion de codigo en pipelines de CI/CD: integrado via API OpenAI, puede generar parches, resumenes de cambios o documentacion tecnica a partir de diffs, con tool calling para consultar el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que no se ha ejecutado perplejidad ni comparacion contra el modelo BF16. Si se reportan metricas de velocidad y capacidad medidas en una RTX 3090 (24 GB, sm_86, limite de 390 W):

| Cache KV | MTP | Contexto maximo | Decodificacion tok/s (ensayo / codigo) | Prefill a 10K tok/s | Aceptacion de borradores MTP |
|---|---|---|---|---|---|
| FP8 | n=1 | 86.592 | 161,0 / 175,5 | 6.712 | ~85% |
| FP8 | off | 175.296 | 120,3 / 121,1 | 6.857 (6.774 a 90K) | — |
| BF16 | n=1 | 47.872 | 170,8 / 185,8 | 6.424 | ~88-90% |
| BF16 | off | 93.568 | 127,3 / 128,4 | 6.668 | — |

Los pesos INT4 ocupan 19,24 GiB en GPU (19,75 GiB con MTP). Con cambios adicionales de vLLM no incluidos en el repositorio (activaciones int8, LM head int8, embedding de entrada en memoria host fijada), el autor reporta 200K-224K de contexto y 188-225 tok/s con MTP en la misma tarjeta.

## Requisitos de hardware

- VRAM estimada: 19,24 GiB de pesos INT4 en GPU; 19,75 GiB con la capa MTP activa. La tabla PLE de 20,5 GB queda en disco y se lee bajo demanda, por lo que no consume VRAM.
- GPU recomendada: RTX 3090 de 24 GB (configuracion probada). Cualquier GPU Ampere o superior con al menos 24 GB deberia poder ejecutar la misma configuracion; no se han probado otras.
- Cabe en GPU de consumo: si, en RTX 3090 y previsiblemente en RTX 4090 (24 GB, Ada). No cabe en GPUs de 16 GB o menos con este contexto.
- Almacenamiento: SSD NVMe obligatorio para la tabla PLE; el autor advierte explicitamente de que los archivos deben estar en SSD.
- Despliegue: exclusivamente vLLM con la imagen `vllm/vllm-openai:qwen4` (sha256 `63a160daa7b2…`, construida desde vllm-project/vllm#71659). Transformers no puede cargar la tabla PLE en FP8. No requiere `--trust-remote-code`.
- Flags criticos: `--engram-config.disk_offload true`, `--no-enable-extensible-kv-cache` (41-120 por ciento mas contexto en 24 GB), `--kv-cache-dtype fp8`, `--max-num-seqs 4`, `--max-num-batched-tokens 4096`. No anadir `--no-async-scheduling` (coste del 24 por ciento en decodificacion).
- Latencia y throughput: 161-175 tok/s de decodificacion y 6.700 tok/s de prefill a 10K tokens en RTX 3090 con FP8 KV y MTP n=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AutoRound-W4A16 (este) | 22,47B reales | 86K en RTX 3090 | INT4 + FP8 PLE | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (BF16) | 35B nominales | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B nominales | no disponible | FP8 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de calidad para ninguno de los tres, por lo que la comparacion se limita a formato, licencia y disponibilidad. Frente al BF16, este checkpoint reduce el espacio en GPU de forma que permite servir el modelo en 24 GB, a costa de una perdida de calidad no cuantificada. Frente al FP8 oficial, ofrece menor huella en VRAM pero requiere el truco de offload en disco de la tabla PLE.

## Limitaciones y advertencias

- Calidad no evaluada: no hay perplejidad ni benchmarks frente al BF16; se desconoce la degradacion real introducida por la cuantizacion INT4 en expertos y atencion.
- Dependencia estricta de vLLM: Transformers no puede cargar la tabla PLE en FP8, y la configuracion requiere una imagen concreta de vLLM con soporte day-0 de Qwen4. Otras herramientas (llama.cpp, Ollama, TGI) no estan soportadas.
- Requiere SSD NVMe: el offload de la tabla PLE a disco penaliza fuertemente si los archivos estan en HDD o en almacenamiento de red.
- Contexto limitado en 24 GB: 86K tokens con FP8 KV y MTP; el contexto completo de 175K solo es alcanzable sin decodificacion especulativa o con mas VRAM.
- La capa MTP se cuantizo con round-to-nearest, no con AutoRound, por lo que su calidad relativa puede ser inferior a la del resto de modulos cuantizados.
- Las claves extra `mtp.layers.40.*` en `extra_config` son un parche necesario para vLLM; sin ellas la carga falla con `'Qwen4ExpQSAQKVIndexerLinear' object has no attribute 'data'`.
- Capacidades multimodales desactivadas en la configuracion probada; no se ha validado el rendimiento con vision.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue mas alla de lo que herede el modelo base.
- Riesgo de alucinacion y sesgos: no evaluados en esta cuantizacion; se heredan los del modelo base, no documentados aqui.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.
- Fecha de creacion del repositorio: 2026-12-04, con actualizacion el mismo dia; se trata de un artefacto muy reciente y sin rodaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wasifb/Qwen4-35B-A3B-AutoRound-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8 oficial (origen de la tabla PLE, revision `4d35041f`): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- AutoRound de Intel: https://github.com/intel/auto-round
- Pull request de soporte Qwen4 en vLLM: https://github.com/vllm-project/vllm/pull/71659
