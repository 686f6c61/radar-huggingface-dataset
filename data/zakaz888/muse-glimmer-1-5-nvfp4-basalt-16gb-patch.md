# Zakaz888/muse-glimmer-1.5-nvfp4-basalt-16gb-patch

## Resumen

`Zakaz888/muse-glimmer-1.5-nvfp4-basalt-16gb-patch` no es un modelo de lenguaje en sentido estricto, sino un parche de codigo fuente (`pr3679-working-tree.patch`) que permite compilar el runtime Basalt con soporte para ejecutar el modelo Muse-Glimmer-1.5 de 30.000 millones de parametros en cuantizacion NVFP4 sobre una GPU consumer de 16 GB de VRAM en Windows. El parche se aplica sobre el PR #3679 (commit `2f2928bee`) del repositorio `jesdga95/basalt`.

El objetivo del parche es doble: por un lado, anade un flag `--no-vision` que evita reservar VRAM y realizar copias H2D para el codificador visual ViT-G/14 de aproximadamente 1.800 millones de parametros cuando la inferencia es solo de texto; por otro, mapea en RAM fijada del host (`cudaHostAllocMapped`) los tensores `token_embd.weight` y `output.weight` (`lm_head`) cuando la VRAM es escasa. Con ello se consigue cargar un modelo denso de 30B en NVFP4 en una RTX 5080 de 16 GB.

El repositorio no contiene binarios precompilados ni pesos `.basalt`: solo el diff. Es relevante para usuarios que quieran reproducir en Windows un despliegue de Muse-Glimmer-1.5 de 30B en una unica tarjeta de 16 GB, con contexto configurable hasta 111.000 tokens y KV cache tambien en NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo Muse-Glimmer-1.5) con codificador visual ViT-G/14 de ~1,8B parametros; runtime Basalt en C++/CUDA |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 111.000 tokens (via `--max-context 111000` en la configuracion de ejemplo) |
| Tipos de cuantizacion | NVFP4 (pesos y KV cache) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (segun metadatos del repo; el README remite a la licencia del repositorio Basalt) |
| Formato de pesos | `.basalt` (pack propietario del runtime Basalt); el repo solo distribuye un `.patch` |
| Tamano del pack de pesos | 16 GiB (`Muse-Glimmer-1.5-30B-NVFP4-nodraft.basalt`) |
| Plataforma | Windows 10/11, CUDA 13.5, MSVC 19.44, Ninja, Python 3.x |

## Arquitectura y entrenamiento

El parche no entrena ni modifica el modelo, sino el runtime de inferencia. Sobre el codigo de Basalt en el commit `2f2928bee` del PR #3679, introduce dos cambios principales: (1) un flag `--no-vision` que omite la asignacion de VRAM y las transferencias H2D del codificador visual ViT-G/14 (~1,8B parametros) cuando solo se necesita texto; y (2) la asignacion de `token_embd.weight` y `output.weight` (`lm_head`) en RAM fijada del host mediante `cudaHostAllocMapped`, de modo que estos tensores no compiten por la VRAM cuando el modelo completo no cabe en 16 GB.

El modelo subyacente Muse-Glimmer-1.5 es un transformer denso de 30B en cuantizacion NVFP4 con soporte de razonamiento interno (el README menciona 29 tokens de razonamiento generados antes del primer token visible, incluso con `reasoning_effort: "none"`). El parche tambien incluye el empaquetado de pesos por capa y el mapeo de `token_embd` para cargas ajustadas en una sola tarjeta. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, ya que el repositorio solo contiene el diff del runtime.

## Capacidades

- Generacion de texto con el modelo Muse-Glimmer-1.5 de 30B en cuantizacion NVFP4.
- Razonamiento interno con un presupuesto de tokens de razonamiento configurable (`reasoning_effort`); por defecto se observan ~29 tokens de razonamiento antes del primer token visible.
- Inferencia solo texto mediante `--no-vision`, que desactiva el codificador visual ViT-G/14.
- Contexto largo: la configuracion de ejemplo admite `--max-context 111000`.
- KV cache cuantizada en NVFP4 (`--kv nvfp4`), lo que reduce el consumo de VRAM en contextos largos.
- Despliegue en servidor local via `basalt.exe serve` con archivo de configuracion JSON.
- Soporte de decodificacion especulativa desactivable (`--spec 0`); el pack de pesos usado es `nodraft`.
- Ajuste de reserva de VRAM (`--vram-reserve-mib 256`).
- No se documentan capacidades de tool calling, function calling, agentes, audio ni multilingues en la informacion disponible.

## Casos de uso

- Inferencia local de un modelo de 30B en una RTX 5080 de 16 GB en Windows: el parche permite cargar el pack NVFP4 de 16 GiB mapeando embeddings y `lm_head` en RAM fijada del host, evitando el OOM que se produce al intentar cargar todo en VRAM.
- Servidor de chat solo texto en estacion de trabajo Windows: con `--no-vision` se liberan los ~1,8B parametros del ViT-G/14 y las copias H2D asociadas, dejando mas VRAM para KV cache y contexto largo.
- Procesamiento de documentos largos (hasta 111.000 tokens): el prefill marginal medido de ~8,3-8,6k tok/s y la KV cache en NVFP4 hacen viable analizar prompts muy extensos en una sola tarjeta consumer.
- Reproduccion de builds de Basalt para investigacion: el repositorio sirve como patch reproducible sobre el commit `2f2928bee` del PR #3679, util para validar el comportamiento del runtime en Windows con CUDA 13.5.
- Evaluacion de latencia y throughput en hardware consumer: el README documenta mediciones concretas (decode ~12,4 tok/s, TTFT ~3,55 s para 805 tokens) que sirven como referencia para comparar configuraciones.
- Despliegue en entornos con VRAM muy limitada y CPU con RAM fijada disponible: el offload de `token_embd.weight` y `output.weight` a `cudaHostAllocMapped` permite operar aunque el pack completo no quepa en la GPU.
- Pruebas de configuracion de KV cache NVFP4 y presupuesto de razonamiento: util para ajustar `reasoning_effort` y `--vram-reserve-mib` en funcion del contexto objetivo.

## Benchmarks y rendimiento

Mediciones publicadas en el README del repositorio, sobre RTX 5080 16 GB con `cached_tokens == 0` y prompts con sal:

| Metrica | Valor |
|---|---|
| Decode | ~12,4 tok/s (GPU al 100%, limitado por ancho de banda en 30B NVFP4 denso) |
| Prefill marginal (805 -> 9.967 tokens) | ~8.640 tok/s |
| Prefill marginal (2.641 -> 9.967 tokens) | ~8.270 tok/s |
| TTFT con 805 tokens | 3,55 s (227 tok/s brutos) |
| TTFT con 2.641 tokens | 3,72 s (710 tok/s brutos) |
| TTFT con 9.967 tokens | 4,61 s (2.163 tok/s brutos) |

El README advierte que la relacion bruta `prompt / TTFT` subestima el rendimiento real porque cada peticion tiene un suelo fijo de ~3,5 s debido a los 29 tokens de razonamiento generados antes del primer token visible, incluso con `reasoning_effort: "none"`.

## Requisitos de hardware

- VRAM: 16 GB (RTX 5080) con pack de pesos NVFP4 de 16 GiB, offload de `token_embd.weight` y `output.weight` a RAM fijada del host y `--vram-reserve-mib 256`.
- GPU recomendada segun el README: RTX 5080 16 GB (arquitectura CUDA 12.0, `-DCMAKE_CUDA_ARCHITECTURES=120`).
- No se documenta compatibilidad con A100, H100 u otras GPU; el parche esta pensado para una unica tarjeta consumer de 16 GB.
- Requisitos de software: Windows 10/11, CUDA 13.5, MSVC 19.44 (VS Build Tools 2022), Ninja, Python 3.x con `pypdf`, `pyyaml` y `regex`.
- Despliegue: runtime Basalt compilado desde fuente (`basalt.exe serve --config muse-glimmer-config.json --max-context 111000 --no-vision --kv nvfp4 --vram-reserve-mib 256 --spec 0`).
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; el formato `.basalt` es especifico de Basalt.
- Throughput estimado: ~12,4 tok/s en decode y ~8,3-8,6k tok/s de prefill marginal en RTX 5080 16 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. El repositorio es un parche de runtime, no un modelo autonomo, por lo que la comparativa natural seria con otras formas de ejecutar Muse-Glimmer-1.5 de 30B (por ejemplo, el binario precompilado `Zakaz888/muse-glimmer-1.5-nvfp4-basalt-16gb`), pero no se han publicado metricas comparativas en la informacion disponible.

| Aspecto | Este repo (patch) | `Zakaz888/muse-glimmer-1.5-nvfp4-basalt-16gb` | Otros runtimes (vLLM, llama.cpp) |
|---|---|---|---|
| Contenido | Solo diff `.patch` | Binario precompilado | No disponible |
| Pesos incluidos | No | No disponible | No disponible |
| Requiere compilacion | Si (CMake + Ninja + CUDA 13.5) | No | No disponible |
| Licencia | Apache 2.0 (metadatos) | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no incluye pesos ni binarios: es solo un parche de codigo fuente. Sin el pack `Muse-Glimmer-1.5-30B-NVFP4-nodraft.basalt` (16 GiB) y sin compilar Basalt, no es funcional.
- Dependencia estricta de una version concreta del codigo: el parche se aplica sobre el commit `2f2928bee` del PR #3679 de `jesdga95/basalt`; cambios posteriores en el repositorio pueden romper la aplicacion del diff.
- Plataforma limitada: Windows 10/11, CUDA 13.5, MSVC 19.44 y arquitectura CUDA 12.0 (RTX 5080). No se documenta soporte para Linux ni para otras GPU.
- El rendimiento en decode (~12,4 tok/s) esta limitado por ancho de banda de memoria al tratarse de un modelo denso de 30B en NVFP4.
- Suelo fijo de ~3,5 s de TTFT por los 29 tokens de razonamiento previos al primer token visible, incluso con `reasoning_effort: "none"`; esto penaliza cargas de trabajo de prompts cortos.
- El offload de `token_embd.weight` y `output.weight` a RAM fijada del host implica dependencia de la RAM del sistema y de su ancho de banda; no se documentan cifras de RAM requerida.
- La licencia Apache 2.0 aparece en los metadatos del repo, pero el README remite a la licencia del repositorio Basalt; conviene verificar ambas antes de uso comercial.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas del modelo Muse-Glimmer-1.5 subyacente en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zakaz888/muse-glimmer-1.5-nvfp4-basalt-16gb-patch
- Binario precompilado relacionado: https://huggingface.co/Zakaz888/muse-glimmer-1.5-nvfp4-basalt-16gb
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR #3679 de Basalt (commit `2f2928bee`): https://github.com/jesdga95/basalt/pull/3679
