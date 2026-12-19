# ziouf/NemoChonk-Nano-95B-A7B-Uncensored-Loom

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-Loom es un paquete de despliegue para el runtime Loom (hrx-loom 0.3.0, backend AMDGPU/Strix Halo) del modelo AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF, una variante sin censura de la arquitectura Mistral 5 Nano con 95,2 B parametros totales y 6,7 B activos (MoE), cuantizada en Q4_K_M. El repositorio no duplica los pesos GGUF: contiene un `model.json` con las origenes fijadas por revision (`2d97c7fa3125be8cd9be881d815518bfcdbe8d71`) que `loom-fetch` materializa desde el repositorio base, junto con los programas Loom de control, prefill, servicio y almacenamiento.

El modelo esta disenado para ejecucion local en hardware AMD Strix Halo con memoria unificada (122 GiB de RAM compartida en el caso documentado), con un presupuesto de servicio de 86 GB que cubre 55,0 GiB de pesos, una KV pool de 1 310 720 posiciones (15,0 GiB) y 9,1 GiB de workspace. Soporta contexto nativo de 1 048 576 tokens, atencion dispersa (sparse attention) con top-2048, razonamiento con niveles `reasoning_effort` (`low`, `high`, `max`), tool calling con formato Mistral NemoChonk v15 y conversacion multilingue en ingles, frances y espanol.

Su relevancia actual radica en que demuestra un stack completo de inferencia MoE de gran escala sobre GPU integrada AMD, con verificaciones de paridad numerica frente a llama.cpp CPU (16/16 tokens identicos en greedy) y mediciones de throughput de prefill superiores a 1 250 tok/s en prompts de hasta 8 020 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `nemochonk`, Mistral 5 Nano) con atencion dispersa |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B |
| Longitud de contexto | 1 048 576 tokens (nativo, construido en `model.json`) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 2 ficheros) |
| Idiomas soportados | Ingles, frances, espanol |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`) |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como paquete Loom (`weights.loom`, `model.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `nemochonk` (Mistral 5 Nano), un transformer de mezcla de expertos (MoE) con 95,2 B parametros totales y 6,7 B activos por token. El paquete Loom implementa un prefill con GEMM densos m256, MoE agrupado por experto en f16 con K=128 G32 y seleccion top-10 en paralelo sobre 28 capas, mientras que el decodificacion usa 8 grupos MoE. Incorpora atencion dispersa mediante un indexador con proyeccion, almacenamiento de claves y seleccion top-2048, activada cuando el prompt supera los 2 048 tokens.

El model card no documenta datos de entrenamiento (numero de tokens, composicion del dataset, ni si hubo RLHF o DPO). Si documenta el formato de chat oficial Mistral NemoChonk v15, con etiquetas `[SYSTEM_PROMPT]`, `[AVAILABLE_TOOLS]`, `[MODEL_SETTINGS]`, `[INST]` y etiquetas think para el razonamiento, con niveles `reasoning_effort` (`low`, `high`, `max`) y desactivacion del modo thinking mediante `enable_thinking: false` o `reasoning_effort: "none"`.

## Capacidades

- Generacion de texto conversacional multi-turno con conservacion del razonamiento en `reasoning_content` y reutilizacion de estado entre turnos (`cached_tokens` > 0).
- Razonamiento configurable con tres niveles de esfuerzo (`low`, `high`, `max`) y modo thinking desactivable.
- Tool calling / function calling con renderizado `[AVAILABLE_TOOLS]`, llamadas `[TOOL_CALLS]name[ARGS]arguments`, resultados `[TOOL_RESULTS]` y parseo a `tool_calls` en formato OpenAI.
- Bucles de agente con razonamiento, llamada a herramienta, resultado y turno siguiente (verificado con 179 tokens de prompt en el formato esperado).
- Contexto largo de hasta 1 048 576 tokens con atencion dispersa top-2048 para prompts por encima de 2 048 tokens.
- Multilingue en ingles, frances y espanol.
- Variante sin censura (uncensored) del modelo base.
- Compatibilidad con el endpoint `/v1/chat/completions` estilo OpenAI de `loom-serve`.

## Casos de uso

- Asistente conversacional local con contexto largo: el modelo mantiene 1 048 576 posiciones de contexto con atencion dispersa, lo que permite ingerir documentacion extensa o historiales de conversacion muy largos sin truncar, con reutilizacion de KV cache entre turnos.
- Agentes con herramientas en produccion: el soporte nativo de `[AVAILABLE_TOOLS]` y el parseo a `tool_calls` OpenAI permiten integrarlo en orquestadores de agentes que encadenan razonamiento, llamada a funcion y sintesis del resultado.
- Generacion de codigo asistida en entornos con GPU AMD: el prefill de 1 254-1 407 tok/s en prompts de 2 000-8 000 tokens hace viable la autocompletacion y el analisis de repositorios en hardware Strix Halo sin GPU dedicada.
- Procesamiento de documentos multilingues (ingles, frances, espanol): resumen, extraccion de entidades y preguntas y respuestas sobre corpus mezclados en los tres idiomas soportados.
- Razonamiento por niveles de esfuerzo: usar `reasoning_effort: low` para tareas de baja latencia (clasificacion, extraccion) y `high` o `max` para problemas matematicos o de planificacion multi-paso.
- Despliegue en servidor de inferencia autoalojado: `loom-serve` expone una API compatible con OpenAI en `127.0.0.1:8160` con control de presupuesto de memoria (`--memory_bytes`), adecuado para entornos con requisitos de privacidad de datos.
- Experimentacion con modelos sin censura: la variante uncensored permite estudiar comportamientos del modelo sin filtros de rechazo en investigacion de alineamiento, con las cautelas de licencia y sesgo correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El model card incluye mediciones locales de desarrollo sobre Strix Halo (Radeon 8060S) con `--memory_bytes=90000000000`:

| Medicion | Resultado |
|---|---|
| Greedy vs llama.cpp CPU, prompt `<s>[INST]Hello[/INST]`, 16 tokens | 16/16 identicos |
| Greedy vs llama.cpp CPU, prompt largo 2072 tokens (ruta sparse activa), 16 tokens | 16/16 identicos |
| Tokenizacion prompt chat `Hello` | 17 tokens = render Jinja oficial + etiquetas think |
| Prompt con 2 herramientas | 148 tokens = render Jinja oficial + etiquetas think |
| Reutilizacion de historial (2 turnos) | 56 tokens, `cached_tokens: 44` |
| Prefill 2 044 tokens | TTFT 1,45 s, 1 407 tok/s |
| Prefill 4 022 tokens | TTFT 2,88 s, 1 396 tok/s |
| Prefill 8 020 tokens | TTFT 6,39 s, 1 254 tok/s |
| Decodificacion corta | ~19,2 tok/s |
| Decodificacion con contexto 2k | ~14,3 tok/s |
| Noyos GDP / embed / HC / matvecs | max abs 1,6e-4 / 2,4e-7 / 3,8e-6 vs referencias |
| Atencion sparse (2048/2048 indices exactos) | 1,1e-5 max vs numpy |

## Requisitos de hardware

- VRAM/RAM estimada: 55,0 GiB de pesos Q4_K_M, 15,0 GiB de KV pool (1 310 720 posiciones), 9,1 GiB de workspace y 34,7 MiB de estado recurrente por fila; presupuesto de servicio documentado de 86 GB.
- Hardware de referencia: AMD Strix Halo con 122 GiB de RAM unificada y Radeon 8060S; backend AMDGPU de hrx-loom 0.3.0.
- No cabe en GPU de consumo con VRAM dedicada estandar (24 GB o menos); el despliegue documentado depende de memoria unificada de gran capacidad.
- Opciones de despliegue: `loom-serve` con `--device='amdgpu://?completion_spin_ns=4294967295'`, `--listen=127.0.0.1:8160` y `--memory_bytes=86000000000`; los pesos GGUF Q4_K_M tambien pueden ejecutarse con llama.cpp (usado como referencia de paridad).
- Ajuste de memoria: si `serve.sh` aplica el plafon por defecto del 60 % de la RAM, usar `LOOM_MEMORY_CAP_GIB=100` y `LOOM_MEMORY_HEADROOM_GIB=14`.
- Latencia y throughput: TTFT de 1,45 s a 8 020 tokens de prefill; decodificacion de ~19,2 tok/s en contexto corto y ~14,3 tok/s con 2k de contexto.
- Gestion de errores: un prompt que excede la capacidad devuelve HTTP 400 `input exceeds the available context size` y el servidor permanece sano.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-Loom (este) | 95,2 B | 6,7 B | 1 048 576 | mistral-5-ecosystem-open-weight-license | GGUF Q4_K_M + paquete Loom | Backend AMDGPU/Strix Halo, atencion sparse, tool calling |
| AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF | 95,2 B | 6,7 B | no disponible | mistral-5-ecosystem-open-weight-license | GGUF | Modelo base del que este paquete es cuantizacion/port |
| Mistral 5 Nano (arquitectura base) | no disponible | no disponible | no disponible | no disponible | no disponible | Arquitectura `nemochonk` referenciada en el model card |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Variante uncensored: al eliminar filtros de rechazo, aumenta el riesgo de generar contenido sensible o inapropiado; requiere moderacion adicional en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados de fidelidad factual en la informacion disponible.
- Idiomas limitados a ingles, frances y espanol; el rendimiento fuera de esos idiomas no esta documentado.
- Licencia `mistral-5-ecosystem-open-weight-license` (campo `license: other`): es necesario revisar el texto completo en el enlace del model card antes de cualquier uso comercial.
- Dependencia de hardware especifico: el paquete Loom esta orientado a AMDGPU/Strix Halo; en otras plataformas habria que usar los GGUF con llama.cpp u otro runtime compatible.
- El repositorio no contiene los pesos: requiere ejecutar `loom-fetch` con acceso al repositorio base y a la revision fijada.
- Mediciones de rendimiento de desarrollo, no de produccion: el model card indica explicitamente que la curva de contexto es una serie de medidas de desarrollo.
- El contexto nativo de 1 048 576 tokens esta construido en `model.json`, pero el KV pool documentado (1 310 720 posiciones) y el presupuesto de memoria condicionan el contexto efectivo en la practica.
- No se documentan datos de entrenamiento ni proceso de alineamiento (RLHF/DPO), lo que impide evaluar sesgos sistematicos.

## Enlaces

- Hugging Face: https://huggingface.co/ziouf/NemoChonk-Nano-95B-A7B-Uncensored-Loom
- Modelo base: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF
- Licencia: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF/blob/main/LICENSE.md
