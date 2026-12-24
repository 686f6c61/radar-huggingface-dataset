# staccs/ds4-winhip

## Resumen

`staccs/ds4-winhip` no es un modelo de pesos, sino un repositorio de código fuente y binarios que empaqueta un port funcional a Windows + HIP 7.2 del runtime **ds4** (derivado de `Baekpica/ds4-dfm-rs`, licencia MIT), junto con los scripts de compilación, el lanzador y el supervisor necesarios para servir los GGUF vector-cuantizados de **DeepSeek-V4.1-Flash-1017 lecore VQ** en GPUs AMD. El objetivo es cubrir un hueco concreto: llama.cpp, vLLM y Ollama no pueden cargar estos blobs VQ, porque los expertos enrutados están almacenados como codebooks vectoriales (`vq8x4096/1024`) y solo el runtime ds4 conoce ese formato.

El autor lo ha validado sobre una Radeon 8060S (gfx1151, HIP SDK 7.2, 128 GB de memoria unificada), con un GGUF de 106,8 GB más un directorio Engram de ~203 GB mapeado desde disco, y reporta cifras medidas de prefill (135–190 tok/s) y decode (14–17 tok/s en un stream, 21 tok/s con el drafter DSpark; 46–54 tok/s en una H200 NVL). El repositorio es relevante ahora porque documenta el formato VQ, los presupuestos de bytes por capa y la receta de re-cuantización, es decir, la única vía práctica conocida para ejecutar estos builds fuera del stack CUDA de referencia.

El repositorio tiene 0 descargas y 0 likes, un tamaño de 0,0 GB (el binario y el código ocupan poco; los pesos viven en otros repos) y no declara idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer; el runtime ds4 implementa atención, capas MoE con expertos cuantizados y un módulo Engram de visión |
| Parámetros totales | No disponible en el repositorio (los pesos de referencia son de DeepSeek-V4.1-Flash-1017, el repo no publica el desglose) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita; los ejemplos del lanzador usan prompts de 14k tokens y checkpoints KV de ~30 MB para esa longitud |
| Tipos de cuantización | VQ vectorial con codebook (`vq8x4096/1024`) para expertos enrutados; build VQ `vq11cal` de 106,8 GB; build `vq10sh12`; FP4 (`solar_e2m1_decode` con parche en `serve/patch_ds4.py`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (blobs VQ propietarios del runtime ds4); sidecars de visión en formato propio; Engram en safetensors (`model-00047-of-00048.safetensors`, `model-00048-of-00048.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento del modelo base (DeepSeek-V4.1-Flash-1017), solo la arquitectura de ejecución del runtime. Según los ficheros de código, el runtime `ds4` está forkeado de `Baekpica/ds4-dfm-rs` en el commit `331b8a7b` e incluye `ds4.c`, `ds4.h`, ficheros `ds4_*.c/.inc/.cuh`, un directorio `crates/` (crate `ds4-server`) y kernel CUDA/HIP en `cuda/`. La parte específica del modelo es una arquitectura MoE en la que los expertos enrutados residen como codebooks vectoriales de 8 bits con 4096 entradas y 1024 dimensiones (`vq8x4096/1024`), lo que reduce el tamaño del GGUF a 106,8 GB frente a los ~203 GB del checkpoint original.

El repositorio incluye además `ds4_win_compat.h` y shims POSIX/vDSO para el enlazado en Windows, scripts `build_gpu.cmd`, `build_host.cmd`, `build_repack.cmd` y `link_server.ps1`, y documentos técnicos (`docs/`, `HANDOFF-requant.md`) con la disposición del formato VQ, los presupuestos de bytes por capa, las restricciones de kernel (tamaño del codebook en LDS) y la receta de re-cuantización. El lanzador `hip/win/run_ds41.ps1` añade componentes de inferencia que no son puramente MoE: un sidecar de visión de 0,9 GiB, un directorio Engram, decodificación especulativa con drafter **DSpark** (MTP), almacén KV en disco y un presupuesto de tokens para el bloque de razonamiento (etiquetas think, controlado por `DS4_SERVER_THINK_BUDGET_FILE`).

## Capacidades

- Generación de texto mediante una API compatible con OpenAI en `http://127.0.0.1:8008/v1`.
- Razonamiento de varios pasos con bloque think y presupuesto de tokens configurable por petición (0 = ilimitado).
- Decodificación especulativa con el drafter DSpark, que eleva el decode de ~8,7 a ~21 tok/s cuando no se aplica penalización de repetición.
- Visión: soporte de entrada de imagen mediante un sidecar de visión de 0,9 GiB situado junto al GGUF.
- Razonamiento con agentes y tool turns largos (el autor documenta prompts reales de agentes de 14k tokens y loops de repetición en turnos largos de herramientas).
- Persistencia de estado KV en disco: un checkpoint de 14k tokens ocupa ~30 MB y se restaura en ~2 s en lugar de re-prefillar durante ~190 s.
- Gestión de repetición: el lanzador fija por defecto temperatura 0,6, top-p 0,95, min-p 0,05, `max_tokens` 4096 y `freq_penalty` 0,05.
- Multilingüismo: no disponible (el repositorio no declara idiomas).

## Casos de uso

- **Servicio local de agentes en Windows con GPU AMD**: el binario `ds4-server.exe` y los scripts de `serve/` permiten levantar un servidor compatible con OpenAI desatendido en una Radeon 8060S, con supervisor que readopta o relanza el proceso y un watchdog de atasco.
- **Ejecución de builds VQ no soportados por otros runners**: dado que llama.cpp, vLLM y Ollama no cargan estos blobs, este repositorio es la vía práctica para servir DeepSeek-V4.1-Flash-1017 lecore VQ sin re-cuantizar a un formato estándar.
- **Automatización agéntica sobre prompts de 14k tokens**: el almacén KV en disco en `kvdisk` restaura checkpoints de 14k tokens en ~2 s, lo que hace viables bucles de agente con prefijos repetidos en lugar de re-prefillar durante ~190 s.
- **Prototipado multimodal con visión**: el lado sidecar de visión (0,9 GiB) y el flag `run_ds41.ps1` permiten arrancar vision junto al modelo en un único directorio, sin infraestructura adicional.
- **Ajuste de cuantización y re-cuantización VQ**: `HANDOFF-requant.md` y `docs/` documentan la disposición VQ, los presupuestos de bytes por capa y la receta de re-cuantización, útiles para quien necesite derivar nuevos builds (`vq10sh12`, `vq11cal`) con distintos compromisos de tamaño y velocidad.
- **Despliegue en servidores Linux con H100/H200**: el repositorio incluye `serve/ds4_boot.sh` y el parche FP4 `solar_e2m1_decode` para CUDA/HIP, usados en las máquinas H100/H200 donde registran 46–54 tok/s de decode.
- **Compilación reproducible del runtime en Windows**: los tres pasos (`build_gpu.cmd`, `build_host.cmd`, `link_server.ps1`) documentan un flujo conocido, incluido el fallo de enlace esperado tras `cargo build`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los datos que sí aparecen son mediciones de rendimiento de este árbol de código:

| Métrica | Valor |
|---|---|
| Carga hasta la primera respuesta (8060S) | ~6 min (copia de pesos + ~110 s de warm-up de kernel/grafo) |
| Prefill (8060S, gfx1151) | 135–190 tok/s (prompts reales de agente frente a sintéticos) |
| Decode, un stream (8060S) | 14–17 tok/s; 21 tok/s con drafter DSpark sin penalización de repetición |
| Decode, 1× H200 NVL | 46–54 tok/s (build `vq10sh12`) |
| Concurrencia | una petición a la vez; la segunda entra en cola |

## Requisitos de hardware

- **VRAM / memoria unificada**: el GGUF de ejemplo ocupa 106,8 GB; con `DS4_CUDA_COPY_MODEL=1` se copian los pesos a memoria (~92 GiB de commit en Windows, requiere un límite de commit por encima de ~100 GB). Con `-NoCopy` se mapean desde host, sin commit, a costa de menor velocidad por token. El directorio Engram mapea ~203 GB desde disco.
- **GPU validadas**: Radeon 8060S (gfx1151, HIP SDK 7.2, 128 GB de memoria unificada) y NVIDIA H200 NVL. El repositorio menciona también H100 en los scripts.
- **GPU de consumo**: no hay datos de funcionamiento en tarjetas de consumo; el modelo completo no cabe en una RTX 4090 (24 GB) ni en Consumer AMD con menos de ~107 GB de memoria agregada.
- **Opciones de despliegue**: `ds4-server.exe` (Windows x64, HIP 7.2) con API OpenAI en el puerto 8008; `serve/serve_ds41.ps1` como supervisor; `serve/ds4_boot.sh` para Linux. vLLM, llama.cpp y Ollama no son opciones para estos blobs VQ.
- **Latencia y throughput**: prefill 135–190 tok/s y decode 14–17 tok/s en la 8060S; decode 46–54 tok/s en H200 NVL; restauración de checkpoint KV de 14k tokens en ~2 s.
- **Límite de concurrencia**: un solo checkpoint KV vivo; cualquier petición intermedia sobrescribe el estado anterior, por lo que las peticiones se serializan.

## Comparativa con modelos similares

No disponible. El repositorio no compara el modelo con alternativas de la misma categoría ni publica métricas de calidad que permitan una comparación con otros modelos del mismo tamaño. A nivel de ejecución, la diferencia relevante frente a llama.cpp, vLLM y Ollama es que estos no cargan los blobs VQ.

## Limitaciones y advertencias

- **No es un modelo**: es código de runtime más un binario. Quien busque pesos descargables debe ir a `deepseek-ai/DeepSeek-V4.1-Flash-1017` y a `staccs/ds41-sidecars`; los ficheros Engram se mapean desde disco y no se copian.
- **Cuantización frágil en generación**: con temperatura 1,0 sin truncar el autor reporta "word salad" en prompts de 14k o más; con decodificación greedy aparecen bucles deterministas en turnos largos de herramientas.
- **Bucles de repetición**: sin penalización de frecuencia se observan loops de repetición que alcanzan el final del contexto (19,5k tokens, 22 minutos). Cualquier penalización de repetición desactiva el drafter DSpark y reduce el decode de ~21 a ~8,7 tok/s.
- **Concurrencia nula**: un único checkpoint KV vivo; la segunda petición se encola y la primera puede ser sobrescrita por peticiones intermedias.
- **Uso de memoria en Windows**: la copia por defecto exige un límite de commit superior a ~100 GB; sin él hay que recurrir a `-NoCopy`, con menor throughput.
- **Fallo de enlace esperado**: `cargo build -p ds4-server` falla en el enlace tras compilar; el binario solo se genera ejecutando `link_server.ps1`.
- **Sesgos y alucinación**: el repositorio no incluye evaluación de sesgos ni tasas de alucinación; al ser un build re-cuantizado por un tercero y no el checkpoint oficial, el riesgo de degradación frente al original no está medido.
- **Licencia**: el código del runtime es MIT, pero la licencia y las condiciones de uso de los pesos de DeepSeek-V4.1-Flash-1017 y de los sidecars dependen de sus respectivos repositorios.
- **Idiomas y contexto**: no declarados; el tamaño máximo de contexto debe deducirse de los builds y del almacén KV, no de una especificación oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/ds4-winhip
- Sidecars y vision sidecar: https://huggingface.co/staccs/ds41-sidecars
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Runtime upstream (ds4-dfm-rs, MIT): https://github.com/Baekpica/ds4-dfm-rs
- Documentación upstream incluida en el repo: `docs/README-upstream-ds4.md`
- Nota de re-cuantización: `HANDOFF-requant.md`
- Sección de serving de las model cards: `hf-card-serving.md`
- Logs de benches: `bench/`
