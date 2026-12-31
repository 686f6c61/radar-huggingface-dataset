# wize-1/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-ko-loom

## Resumen

`wize-1/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-ko-loom` es un paquete de despliegue para Loom (runtime de ROCm para aceleradores AMD, específicamente Strix Halo / gfx1151) de una cuantizacion GGUF Q4_K_XL de un modelo Qwen4 de 35B de parametros totales y 3B activos (MoE, segun la nomenclatura A3B). El autor, wize-1, adapta el trabajo upstream de `loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom` (sobre cuantizacion UD3.1 de Unsloth) a la cuantizacion UD3.5 de `nanpuhaha/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-KoLangFix-GGUF`, incluyendo la correccion del idioma coreano ("KoLangFix") y la eliminacion de rechazos ("abliterated"). El paquete no aporta filtros de seguridad adicionales.

La relevancia practica es doble: por un lado, permite ejecutar un modelo mixto de 35B con vision y contexto de hasta 1M tokens en un mini-PC con Ryzen AI Max+ 395 y 128 GB de memoria unificada; por otro, detalla los cambios de kernel necesarios para portar una cuantizacion concreta y verifica la correccion respecto a un runtime de referencia (llama.cpp ROCm b12973). El repo ha tenido 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida de la nomenclatura Qwen4-35B-A3B; detalhes internos no disponibles) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun la nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.487 tokens admitidos en configuracion `vision-mtp` (1M) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Unsloth Dynamic 3.5); `token_embd.weight` y `output.weight` en Q8_0 dentro de esta variante |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF, empaquetado como paquete Loom (programas Loom + `llm_config.json` + `tokenizer.json`); pesos remotos verificados por sha256 |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 con 35B de parametros totales y 3B activos, lo que implica una arquitectura MoE con enrutamiento disperso: en cada token se activa una fraccion del total, reduciendo el coste computacional por token frente a un denso de 35B. La arquitectura detallada (numero de capas, cabezales, expertos, tipo de atencion) no esta disponible en la informacion proporcionada. El paquete incorpora soporte de vision (pipeline `image-text-to-text`), decodificacion especulativa basada en MTP (multi-token prediction) y DFlash2 (sketch y rescore), ademas de un modo "thinking" controlable mediante `enable_thinking` en el chat template.

No hay informacion disponible sobre el dataset de entrenamiento, numero de tokens, composicion de datos ni si hubo RLHF o DPO. La variante "abliterated" indica que sus autores redujeron el comportamiento de rechazo (probablemente mediante alguna tecnica de abliteration de direcciones de rechazo), y la variante "KoLangFix" sugiere un ajuste especifico para corregir el coreano, aunque los detalles tecnicos no estan disponibles.

Como innovaciones del paquete Loom destacan: kernels portados para `token_embd.weight` (IQ4_NL -> Q8_0) y `output.weight` (Q6_K -> Q8_0), incluyendo el head exacto (`program/kernel/head_q8_0.loom`), el head con screening, el head compacto de MTP y el sketch/rescore de DFlash2. Se valida que las cabezas y embeddings son exactos respecto a una referencia numpy en float64 (head dentro de 0.52 ulp bf16) y que se detecta un byte de peso alterado.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles, con un modo de razonamiento activable o desactivable (`enable_thinking`).
- Procesamiento de imagenes en entrada (`image-text-to-text`, gate `vision` con 6 imagenes superado).
- Tool calling y funcionamiento como agente: el gate `agent` y `agent_think_off` superan el bucle de llamadas a herramientas.
- Decodificacion especulativa con MTP: 16/16 respuestas con draft identicas a las no draft, 71 % de tokens draft aceptados (gate `spec`).
- Contexto largo: 1.048.487 tokens admitidos; el gate `golden`/`compare` incluye documentos de 1k a 33k tokens.
- Concurrencia consistente: 4 peticiones simultaneas iguales a las mismas en solitario (gate `consistency`).
- Generacion de codigo y matematicas (los prompts de prueba incluyen codigo y matematicas).

## Casos de uso

- Atencion al cliente multilingue coreano-ingles: aprovechando la ventana de ~1M tokens, se pueden cargar historiales, politicas y bases de conocimiento extensas en el prompt sin recorte.
- Analisis de documentos largos (hasta 33k+ tokens verificados): resumen y extraccion sobre informes o normativa cargados completos en contexto.
- Asistente de vision para capturas o imagenes: el pipeline image-text-to-text permite describir imagenes, extraer texto de capturas y responder preguntas visuales.
- Agente con herramientas en local: el gate `agent` demuestra bucles de tool calling; util para automatizar consultas a APIs internas o tareas multi-paso en un entorno sin datos saliendo a la nube.
- Generacion y revision de codigo en coreano e ingles con razonamiento opcional activado o desactivado segun la tarea.
- Despliegue en hardware AMD Strix Halo (Ryzen AI Max+ 395): un mini-PC de 128 GB puede servir un modelo de 35B con vision y 1M de contexto en local para prototipado o I+D.
- Experimentacion con modelos sin rechazo (abliterated) en investigacion de seguridad: utilidad para estudiar comportamiento de rechazo y alineamiento, con la advertencia de que el modelo puede generar contenido danino o falso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican metricas propias del runtime y de velocidad.

Gates de `loom-benchmark` (LEVEL=quick) frente a llama.cpp ROCm b12973 sobre el mismo GGUF:

| Gate | Resultado |
|---|---|
| `golden`, `compare` | Pass: 24 prompts, documentos de 1k a 33k tokens |
| `consistency` | Pass: 4 peticiones concurrentes equivalen a solitario |
| `spec` | Pass: 16/16 replies identicos; 71 % de tokens draft aceptados |
| `agent`, `agent_think_off` | Pass: bucle de tool calling |
| `sampling` | Pass |
| `vision` | Pass: 6 imagenes |
| Context admission | Pass: 1.048.487 tokens admitidos |
| `kl`, `LEVEL=full` | No ejecutados |

Nota: en `compare`, 6 de 24 respuestas coincidieron con llama.cpp en toda su longitud; una diferencia estrecha se cerro con un margen de 2.16 nats frente al limite de 1.50. El paquete upstream con su propio GGUF difiere de llama.cpp con frecuencia y magnitud similares.

Velocidad (dos sesiones alternas, greedy, drafting activo, `vision-mtp`), vibrant en Ryzen AI Max+ 395 (gfx1151):

| Metrica (tok/s) | Este paquete | Upstream |
|---|---:|---:|
| Decode, prompt corto | 102.4 / 102.6 (56 % aceptado) | 95.8 / 93.6 (51 % aceptado) |
| Decode, 2k contexto | 94.4 / 95.4 (62 %) | 99.9 / 96.8 (64 %) |
| Decode, 32k contexto | 98.4 / 96.1 (62 %) | 89.4 / 90.6 (54 %) |
| Prefill, 1k documento | 3169 / 3147 | 3040 / 3142 |
| Prefill, 8k documento | 4072 / 4033 | 3935 / 3974 |
| Prefill, 32k documento | 4122 / 4109 | 4146 / 4101 |

El prefill es paritario; las tasas de decode comparan dos modelos (cada uno con sus propios tokens aceptados), no dos kernels. llama.cpp no fue benchmarkeado en velocidad.

## Requisitos de hardware

- Memoria: el preset `vision-mtp` (1M de contexto, pool fijo) alcanzo un pico de 68.8 GiB de memoria de GPU/memoria unificada en Ryzen AI Max+ 395 con 128 GB (0.6 GiB mas que upstream).
- Descarga de pesos: ~40 GB segun la model card.
- Hardware objetivo: AMD Ryzen AI Max+ 395 (gfx1151), 128 GB, Ubuntu 26.04, hrx-loom 0.3.0.
- No hay informacion sobre GPUs NVIDIA (A100, H100, RTX 4090) ni sobre ejecucion en consumer GPU estandar; el paquete esta pensado para el runtime Loom sobre ROCm.
- Opciones de despliegue: `loom-fetch` + `loom-serve` (servidor compatible con la API OpenAI en `/v1/chat/completions`); tambien se menciona llama.cpp ROCm como referencia de correccion.
- Latencia y throughput: prefill de ~3.100 a ~4.100 tok/s; decode de ~94 a ~103 tok/s en las condiciones de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (wize-1, UD3.5) | 35B totales / 3B activos | Hasta 1.048.487 tokens | Decode 94-103 tok/s en Strix Halo; gates Loom superados | MIT | Hugging Face, runtime Loom |
| `loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom` (upstream, UD3.1) | 35B totales / 3B activos | 1M (mismo preset) | Decode 89-100 tok/s; pico 68.2 GiB | No disponible en la info | Hugging Face, runtime Loom |
| `nanpuhaha/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-KoLangFix-GGUF` (base GGUF) | 35B totales / 3B activos | No disponible | No disponible | No disponible | GGUF generico |
| llama.cpp ROCm como referencia | Mismo GGUF | No disponible | No benchmarkeado | MIT (software) | Runtime generico |

## Limitaciones y advertencias

- Modelo "abliterated": sus autores redujeron el comportamiento de rechazo, por lo que puede producir contenido danino, ofensivo o falso. El paquete no anade ningun filtro de seguridad; se recomienda anadir salvaguardas propias antes de exponerlo a terceros.
- Riesgo de alucinacion no medido formalmente; el mismo checkpoint genera errores ortograficos raros en silabas coreanas (por ejemplo 궁궂 en lugar de 궁궐), que tambien aparecen en llama.cpp y proceden del checkpoint base.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta evaluado.
- Restriccion de licencia: MIT permite uso comercial, pero el modelo base y las cuantizaciones intermedias pueden tener terminos adicionales no disponibles en esta ficha.
- Gates `kl` y `LEVEL=full` no ejecutados; los resultados de upstream aplican solo a su build.
- La ejecucion esta orientada a Loom / ROCm; no hay guia de despliegue para vLLM, TGI o Ollama en la informacion disponible.
- El repo tenia 0 descargas y 0 likes en la consulta; es un paquete recien creado sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wize-1/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-ko-loom
- Modelo base: https://huggingface.co/nanpuhaha/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-KoLangFix-GGUF
- Paquete upstream: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Archivos internos referenciados en la model card: `model.json`, `model.json.lock`, `program/`, `REPORT.md`, `info.json`, `CREDITS.md`, `program/kernel/head_q8_0.loom`
