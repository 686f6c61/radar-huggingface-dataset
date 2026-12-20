# oneiron-dev/Qwen3-4B-DFlash2-GGUF

## Resumen

Qwen3-4B-DFlash2-GGUF es un modelo borrador (draft model) para decodificación especulativa sobre el modelo objetivo Qwen/Qwen3-4B, publicado por el usuario oneiron-dev en formato GGUF y compatible con llama.cpp. No es un modelo generativo autonomo: su funcion es proponer secuencias de tokens que el modelo objetivo verifica en paralelo, acelerando la inferencia sin alterar la distribucion de salida.

La version v2 introduce un backbone ALL-SWA-2048 de 5 capas con ventana deslizante de 2048 tokens, `block_size=16`, cinco taps objetivo `[1, 9, 17, 25, 33]` y `mask_token_id=151669`, adaptado on-policy en BF16 sobre trayectorias de Qwen3-4B. Incluye cuantizacion mixta Q4_0-mix / Q4_0_D2 y cabezas VocaTrim `d2t` de 65536 y 98304 tokens para reducir el `lm_head` de 151936 tokens.

El resultado declarado en la model card es de 464,16 tok/s en una RTX 4090 con Qwen3-4B-Q4_K_M como objetivo, frente a 242,99 tok/s sin borrador (1,910x), con 4422 MiB de VRAM pico y una longitud de aceptacion media de 3,75 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador DFlash2 con backbone ALL-SWA (sliding window 2048), 5 capas, `block_size=16`, 5 target taps `[1, 9, 17, 25, 33]` |
| Parametros totales | 632.360.192 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 2048 tokens en el borrador; el contexto efectivo lo fija el modelo objetivo (ejemplo de la model card con `-c 4096`) |
| Tipos de cuantizacion | Q4_0-mix (backbone Q4_0, selector y convolucion causal en Q8_0), Q4_0_D2 (backbone Q4_0, selector y convolucion en F16), cabezas VocaTrim `d2t` en Q4_0 y Q8_0 |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, para llama.cpp) |

## Arquitectura y entrenamiento

El borrador es un transformer de 5 capas con atencion de ventana deslizante fija de 2048 tokens (ALL-SWA), lo que mantiene constante el coste de la KV cache del borrador incluso a contextos largos. Se inicializa (warm-start) desde RedHatAI/Qwen3-4B-speculator.dflash2 y se adapta con `block_size=16` sobre trayectorias on-policy generadas con Qwen/Qwen3-4B en BF16 completo. El entrenamiento emplea un selector de candidatos residual con delta compartido y destilacion KL dispersa top-64. La decodificacion especulativa se apoya en un esquema DFlash2 con taps en las posiciones 1, 9, 17, 25 y 33 y un token de mascara con id 151669.

Sobre esa base se aplica cuantizacion mixta: el backbone del borrador pasa a Q4_0 mientras el selector de candidatos y las proyecciones de convolucion causal se conservan en Q8_0 (variante Q4_0-mix) o F16 (variante Q4_0_D2). Ademas, las cabezas `lm_head` se recortan mediante VocaTrim `d2t` a 65536 o 98304 tokens, reduciendo el coste de la proyeccion de vocabulario de 151936 a esas tallas.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre Qwen3-4B en llama.cpp.
- Verificacion en paralelo por parte del modelo objetivo, con correccion de tokens erroneos en una sola pasada.
- Aceptacion de secuencias de hasta 11 tokens por paso (`--spec-draft-n-max 11`).
- Compatible con decodificacion greedy y con muestreo probabilistico (`--spec-draft-sampling probabilistic`).
- No es un modelo conversacional ni de razonamiento autonomo: no genera respuestas finales por si mismo.
- No dispone de tool calling, capacidades de agente, vision ni audio propias.

## Casos de uso

- Servicio de inferencia de Qwen3-4B en produccion con llama-server: cargar el borrador con `-md` y `--spec-type draft-dflash2` para casi duplicar el throughput en un solo usuario, manteniendo la misma distribucion de salida que el modelo objetivo.
- Generacion de codigo asistida en IDE o pipelines de CI/CD: la model card reporta 489,51 tok/s (2,013x) en la categoria de coding con el borrador ganador, lo que reduce la latencia percibida en autocompletado y generacion de parches.
- Razonamiento matematico y extraccion estructurada: las categorias math y extraction alcanzan 700,83 tok/s (2,882x) y 604,03 tok/s (2,493x) respectivamente, utiles en tareas de parsing y calculo donde la salida es predecible.
- Despliegue en estaciones de trabajo con una sola RTX 4090: el conjunto objetivo Q4_K_M mas borrador ocupa 4422 MiB de VRAM con KV cache q8_0 a `-c 4096`, lo que permite servir Qwen3-4B en hardware consumer con margen para el sistema.
- Evaluacion comparativa de tecnicas de aceleracion: el repositorio incluye un protocolo A/B/B/A con dos lineas base en frio y una dispersion de repeticion del 0,02%, util para reproducir mediciones de decodificacion especulativa.
- Integracion en endpoints compatibles con OpenAI: los tags del Hub incluyen `endpoints_compatible`, de modo que el servidor llama.cpp con el borrador puede exponerse tras una capa compatible sin cambios en el cliente.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre `question.jsonl` (80 prompts de MT-Bench, 8 categorias equilibradas, decodificacion greedy, un solo usuario, `-c 4096`, KV cache `q8_0`, RTX 4090, llama.cpp upstream):

| Arm | Weighted tok/s | vs Plain | Live acc. len | Peak VRAM (MiB) |
|---|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 242,99 | baseline | — | 3248 |
| `ngram-mod` | 244,13 | 1,005x | — | — |
| DFlash v1 `Q4_K_M` | 322,33 | 1,327x | 2,58 | — |
| v2 ALL-SWA Q8_0 (152K full) | 443,72 | 1,826x | 3,76 | 4350 |
| v2 ALL-SWA Q4_K_M (152K full) | 451,51 | 1,858x | 3,70 | 4062 |
| v2 ALL-SWA Q4_0-mix (152K full) | 453,77 | 1,867x | 3,76 | 4094 |
| v2 ALL-SWA Q4_0_D2 (152K full) | 451,91 | 1,860x | 3,76 | 4178 |
| v2 ALL-SWA Q4_0-mix + VocaTrim d2t-65K Q4_0 | 455,06 | 1,873x | 3,66 | 4312 |
| v2 ALL-SWA Q4_0-mix + VocaTrim d2t-98K Q4_0 | 464,16 | 1,910x | 3,75 | 4422 |
| v2 ALL-SWA Q4_0_D2 + VocaTrim d2t-65K Q8_0 | 446,98 | 1,839x | 3,65 | 4478 |
| v2 ALL-SWA Q4_0_D2 + VocaTrim d2t-65K Q4_0 | 454,68 | 1,871x | 3,66 | 4398 |

Desglose por categoria del brazo ganador (Q4_0-mix + VocaTrim d2t-98K Q4_0):

| Categoria | Weighted tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| coding | 489,51 | 2,013x | 3,96 |
| extraction | 604,03 | 2,493x | 5,02 |
| humanities | 379,04 | 1,559x | 3,02 |
| math | 700,83 | 2,882x | 5,83 |
| reasoning | 504,65 | 2,077x | 4,09 |
| roleplay | 369,39 | 1,519x | 2,96 |
| stem | 421,95 | 1,735x | 3,39 |
| writing | 414,41 | 1,707x | 3,33 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores miden exclusivamente velocidad de decodificacion y longitud de aceptacion.

## Requisitos de hardware

- VRAM estimada: 4422 MiB de pico con Qwen3-4B-Q4_K_M como objetivo, borrador ganador y KV cache q8_0 a `-c 4096`; el objetivo solo consume 3248 MiB, por lo que el borrador anade 1174 MiB.
- GPU recomendadas: RTX 4090 (medicion de referencia de la model card). No se han publicado mediciones en A100, H100 ni otras tarjetas.
- Cabe en GPU consumer: si, con al menos unos 4,5 GB de VRAM libres para el conjunto objetivo mas borrador en la configuracion medida.
- Opciones de despliegue: llama.cpp `b12377` o superior con `llama-server` y los flags `-md`, `--spec-type draft-dflash2`, `--spec-draft-n-max 11`, `-ngl 99 -ngld 99`, `-fa on` y KV cache q8_0. No se mencionan vLLM, Ollama ni TGI para este borrador.
- Latencia y throughput: 464,16 tok/s en el brazo ganador frente a 242,99 tok/s sin borrador en RTX 4090, con 3,75 tokens de aceptacion media y 11 tokens maximos por paso.
- Requisito de version: llama.cpp `b12377` o posterior; no requiere parches del motor ni cambios en el cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto del borrador | Rendimiento (tok/s en RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-DFlash2-GGUF v2 (este) | 632.360.192 | SWA 2048 | 464,16 (1,910x vs plain) | apache-2.0 | GGUF en Hugging Face |
| DFlash v1 `Q4_K_M` (Anbeeld) | no disponible | no disponible | 322,33 (1,327x vs plain, acc. len 2,58) | no disponible | no disponible |
| `ngram-mod` (linea base de llama.cpp) | no aplica | no aplica | 244,13 (1,005x vs plain) | no disponible | integrado en llama.cpp |
| RedHatAI/Qwen3-4B-speculator.dflash2 | no disponible | ALL-SWA-2048 | no disponible | no disponible | Hugging Face (origen del warm-start) |

## Limitaciones y advertencias

- Es un modelo borrador: no debe usarse como generador autonomo; sin el modelo objetivo Qwen3-4B cargado con `-md` no produce respuestas validas.
- Los benchmarks de velocidad se han medido unicamente en RTX 4090, con un solo usuario, greedy, `-c 4096` y KV cache q8_0; el rendimiento en otros contextos, tamanos de lote o GPUs no esta documentado.
- Las cifras de aceptacion dependen de la categoria: roleplay (2,96) y humanities (3,02) rinden bastante peor que math (5,83) o extraction (5,02), por lo que la aceleracion es menor en prosa abierta.
- El idioma declarado en los metadatos es solo ingles; no hay evaluacion multilingue publicada.
- Requiere llama.cpp `b12377` o superior; versiones anteriores no reconocen `--spec-type draft-dflash2`.
- Para muestreo no greedy es necesario anadir `--spec-draft-sampling probabilistic`; sin ese flag el comportamiento no esta garantizado.
- La licencia apache-2.0 permite uso comercial, pero las condiciones del modelo objetivo Qwen3-4B deben verificarse por separado.
- El repositorio tiene 0 likes y 2312 descargas en el momento de la consulta, por lo que la validacion comunitaria es limitada.
- No se han publicado evaluaciones de sesgo, alucinacion ni robustez para este borrador.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-4B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- GGUF del modelo objetivo: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Speculator de origen (warm-start): https://huggingface.co/RedHatAI/Qwen3-4B-speculator.dflash2
- llama.cpp (requiere b12377 o superior): https://github.com/ggml-org/llama.cpp
