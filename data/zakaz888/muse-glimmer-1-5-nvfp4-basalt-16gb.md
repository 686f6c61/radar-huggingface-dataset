# Zakaz888/muse-glimmer-1.5-nvfp4-basalt-16gb

## Resumen

Este repositorio no contiene un modelo de pesos, sino un binario de inferencia (`basalt.exe`) y un parche de codigo fuente para el motor Basalt, compilados para Windows x64 a partir del PR #3679 de `jesdga95/basalt` (commit `2f2928bee`). El objetivo del build es ejecutar el modelo `muse-glimmer-1.5` de 30B parametros cuantizado en NVFP4 sobre una unica GPU RTX 5080 de 16 GB en Windows con WDDM, un escenario de VRAM muy ajustada.

El parche introduce dos optimizaciones clave: un flag `--no-vision` que omite la asignacion de VRAM y las copias H2D del codificador de vision ViT-G/14 (~1,8B parametros, ~1,6 GiB de ahorro) cuando solo se usa texto, y un offload a RAM del host fijada (`cudaHostAllocMapped`) para `output.weight` (lm_head, 721,65 MiB) y `token_embd.weight` cuando la VRAM es insuficiente. Con ello se alcanza una ventana de contexto verificada de 111.000 tokens (111.500 como maximo, con OOM a partir de 111.501).

Es relevante porque documenta con cifras concretas hasta donde se puede estirar un modelo denso de 30B en cuantizacion de 4 bits sobre 16 GB de VRAM consumer, incluyendo tasas de prefill marginal (~8,3-8,6k tok/s) y decode (~12,4 tok/s) medidas en hardware real. El repositorio no incluye los pesos: el usuario debe aportar su propio pack `Muse-Glimmer-1.5-30B-NVFP4-nodraft.basalt` de 16 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con codificador de vision ViT-G/14 (~1,8B parametros) y modo de razonamiento; detalles internos de capas no disponibles |
| Parametros totales | 30B (modelo base `muse-glimmer-1.5`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 111.000 tokens verificado; maximo operativo 111.500; OOM desde 111.501 |
| Tipos de cuantizacion | NVFP4 (pesos y KV cache via `--kv nvfp4`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (segun metadatos del repo); el binario remite a la licencia del repositorio Basalt |
| Formato de pesos | Pack propietario `.basalt` (`Muse-Glimmer-1.5-30B-NVFP4-nodraft.basalt`, 16 GiB); no incluido en el repo |

Datos adicionales del repositorio: tamano del repo 0,0 GB, 0 descargas, 1 like, creado el 2026-12-21, libreria `basalt`, pipeline no disponible.

## Arquitectura y entrenamiento

El objeto de este repositorio es el motor de inferencia, no el entrenamiento del modelo. La informacion disponible indica que `muse-glimmer-1.5` es un modelo denso de 30B parametros con un codificador de vision ViT-G/14 de aproximadamente 1,8B parametros, empaquetado en NVFP4 en modo "drafter-free" (sin modelo borrador para decodificacion especulativa, `--spec 0`). El pack pesa 16 GiB, coherente con pesos de 30B a 4 bits mas overhead.

Las innovaciones tecnicas documentadas pertenecen al parche de Basalt PR #3679: (1) flag `--no-vision` para saltar la asignacion de VRAM y las copias host-to-device del encoder de vision en cargas solo-texto, ahorrando ~1,6 GiB; (2) mapeo de `output.weight` (721,65 MiB) y `token_embd.weight` a RAM del host fijada mediante `cudaHostAllocMapped` cuando la VRAM es escasa, seguro en prompts solo-texto porque el forward del decoder de texto no requiere punteros de vision no nulos; (3) empaquetado de pesos por capas y sincronizacion de configuracion entre Basalt v0.8.0, v0.9.0 y v0.10.0 (max-context 65536, reserva 256 MiB, vision desactivada). No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo solo-texto con el flag `--no-vision`; el codificador de vision existe en el modelo base pero queda desactivado en esta configuracion.
- Razonamiento: el motor genera tokens de razonamiento antes del primer token visible (se observan ~29 tokens de razonamiento y un suelo fijo de ~3,5 s incluso con `reasoning_effort: "none"`).
- Contexto largo: ventana verificada de 111.000 tokens, util para documentos extensos y conversaciones multi-turno largas.
- Cuantizacion NVFP4 de pesos y de KV cache (`--kv nvfp4`), con precision de 4 bits en la cache.
- Servidor local via `basalt.exe serve` con configuracion JSON (`--config`, `--max-context`, `--vram-reserve-mib`, `--spec`).
- Sin soporte documentado de tool calling, function calling, agentes, audio ni multilingueismo.
- Sin decodificacion especulativa en este pack (`nodraft`, `--spec 0`).

## Casos de uso

- Analisis de documentos largos en local: con 111.000 tokens de contexto se pueden cargar contratos, informes o bases de codigo completas en una sola pasada sobre una RTX 5080 de 16 GB, sin depender de la nube.
- Resumen y extraccion de informacion offline en Windows: el binario x64 nativo con CUDA 13.5 permite desplegar un asistente de texto en estaciones de trabajo Windows 10/11 sin Linux ni contenedores.
- Prototipado de aplicaciones de razonamiento en hardware consumer: el modo de razonamiento con ~29 tokens previos al primer token visible sirve para evaluar cadenas de razonamiento en un entorno de 16 GB.
- Evaluacion de cuantizacion NVFP4: el repositorio documenta prefill marginal (~8,3-8,6k tok/s) y decode (~12,4 tok/s) con KV en NVFP4, util como referencia para comparar tecnicas de cuantizacion en GPUs consumer.
- Investigacion sobre offload a RAM del host: el parche de `cudaHostAllocMapped` para lm_head y embeddings es un caso de estudio reproducible para cargar modelos que no caben en VRAM.
- Automatizacion de pipelines de texto por lotes: el servidor local con `--max-context 111000` y reserva de 256 MiB puede procesar lotes de prompts largos en una unica GPU, aunque con throughput de generacion limitado (~11,5-12,4 tok/s).

## Benchmarks y rendimiento

Datos medidos por el autor en RTX 5080 16 GB, Windows WDDM, texto solo, `--kv nvfp4`, `--no-vision`:

| Contexto | VRAM usada | VRAM libre | Prompt tok/s | Gen tok/s |
|---|---|---|---|---|
| 65.536 | ~14,2 GiB | ~1,7 GiB | ~560 | ~11,5 |
| 111.000 | ~14,2 GiB | ~1,7 GiB | ~560 | ~11,5 |

Decode en regimen estable: ~12,4 tok/s (30B denso NVFP4 en 16 GiB, GPU al 100%, limitado por ancho de banda).

Prefill marginal (prompts con sal, `cached_tokens == 0`):
- 805 a 9.967 tokens: ~8.640 tok/s.
- 2.641 a 9.967 tokens: ~8.270 tok/s.

TTFT bruto (incluye un suelo fijo de ~3,5 s por los 29 tokens de razonamiento previos al primer token visible):
- 805 tokens: 3,55 s / 227 tok/s.
- 2.641 tokens: 3,72 s / 710 tok/s.
- 9.967 tokens: 4,61 s / 2.163 tok/s.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~14,2 GiB en uso con contexto de 65.536 a 111.000 tokens; los pesos por capas ocupan 13,18 GiB.
- GPU recomendada: RTX 5080 de 16 GB; el parche mantiene `output.weight` en VRAM en tarjetas con mas margen.
- En RTX 5080 16 GB, incluso con `--no-vision`, `output.weight` (721,65 MiB) se descarga a RAM del host fijada en todos los contextos probados (2.048-111.000).
- Requisitos de sistema: Windows 10/11, runtime CUDA 13.5, pack `.basalt` de 16 GiB.
- Opciones de despliegue: binario `basalt.exe serve` con configuracion JSON; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: decode ~11,5-12,4 tok/s; prefill marginal ~8,3-8,6k tok/s; TTFT con suelo de ~3,5 s.
- Contexto maximo operativo: 111.500 tokens; 111.501 o mas provoca OOM.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de 30B ni con otras implementaciones de inferencia.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo: solo el binario y el parche; sin el pack `.basalt` de 16 GiB no es funcional.
- `basalt.exe` es un binario compilado por la comunidad, sin firmar, y puede ser marcado por Windows Defender u otros antivirus; se recomienda inspeccionar o recompilar desde el parche contra el commit `2f2928bee`.
- El offload de `output.weight` a RAM del host implica latencia adicional y dependencia del ancho de banda PCIe; en tarjetas con mas VRAM el comportamiento cambia.
- Ventana de contexto muy cerca del limite de OOM (111.501 tokens falla), lo que deja poco margen para prompts dinamicos.
- Suelo fijo de ~3,5 s antes del primer token visible por el modo de razonamiento, incluso con `reasoning_effort: "none"`.
- Sin decodificacion especulativa en este pack (`nodraft`), lo que limita el throughput de generacion.
- Capacidades de vision desactivadas en la configuracion recomendada; el comportamiento multimodal no esta verificado en este build.
- Idiomas soportados no documentados.
- Licencia: los metadatos indican Apache 2.0, pero el binario remite a la licencia del repositorio Basalt; conviene verificar ambas antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay evaluacion publicada en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zakaz888/muse-glimmer-1.5-nvfp4-basalt-16gb
- PR de origen: https://github.com/jesdga95/basalt/pull/3679
- Repositorio Basalt: https://github.com/jesdga95/basalt
