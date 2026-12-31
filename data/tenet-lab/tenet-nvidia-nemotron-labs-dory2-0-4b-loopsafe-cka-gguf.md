# tenet-lab/Tenet-NVIDIA-Nemotron-Labs-Dory2.0-4B-LoopSafe-CKA-GGUF

## Resumen

Tenet-NVIDIA-Nemotron-Labs-Dory2.0-4B-LoopSafe-CKA-GGUF es una coleccion de cuantizaciones GGUF en formato llama.cpp del modelo nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario tenet-lab el 24 de diciembre de 2026. El modelo subyacente es un LM hibrido de 4.116.202.816 parametros que combina subcapas recurrentes Gated DeltaProduct (GDP) con atencion completa y ejecucion en bucle, una arquitectura denominada `dory2` por NVIDIA. El problema que resuelve esta reedicion es de ingenieria de cuantizacion: los pipelines GGUF estandar de llama.cpp no calibrcan las compuertas `loop_*` y colapsan los anclas de atencion por debajo de 4 bits a lo largo de los bucles `K=1..4`.

La aportacion principal de tenet-lab es una receta "LoopSafe" con una matriz de importancia iMatrix desplegada en `K=4` y asignacion CKA por capa: mantiene `loop_*` y `ssm_{alpha,beta}` en `Q8_0`, las proyecciones GDP en `Q5_K` y los anclas de atencion completa en `Q6_K`. Ademas, incluye un `tokenizer.chat_template` reparado para serializacion de primitivas JSON (`true`/`false`/`null`) que NVIDIA integro en sus cuatro repositorios oficiales el 31 de diciembre de 2026. La variante recomendada `Q4_K_M` ocupa 2,53 GiB (5,28 BPW) y reduce el error maximo en probabilidad de token a `27,89%` en `K=4`, frente al `45,49%` de cuantizaciones dinamicas comunitarias.

La ficha describe el artefacto GGUF distribuido y, por extension, el modelo base Dory2.0-4B del que deriva; todos los datos de arquitectura y rendimiento provienen de la model card y de la informacion publicada por el autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `dory2`: Gated DeltaProduct (GDP) recurrente + atencion completa, con 14 subcapas de entrada, 24 subcapas recurrentes ejecutadas `K=1..4` veces y 14 subcapas de salida (124 capas virtuales en `K=4`) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (no es MoE); en `K=4` se ejecutan 24 subcapas recurrentes adicionales por bucle |
| Longitud de contexto | Hasta 32.768 tokens en la configuracion recomendada de llama-server; la model card menciona escenarios de 128K-256K con modo `last_loop` |
| Tipos de cuantizacion | GGUF: `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0` (LoopSafe CKA) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW-1.1 (OpenMDW License Agreement, version 1.1) |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento

Dory2.0-4B emplea una arquitectura hibrida que mezcla atencion lineal recurrente de tipo Gated DeltaProduct con capas de atencion completa. El esquema `dory2` define tres bloques: 14 subcapas de entrada, 24 subcapas recurrentes que se ejecutan en bucle `K` veces (de 1 a 4) y 14 subcapas de salida, lo que da hasta 124 capas virtuales en `K=4`. El estado recurrente se gestiona mediante compuertas `loop_gate`, `loop_gamma`, `loop_beta` y `loop_adapter_gate` que condicionan la iteracion, y el KV-cache efectivo se reparte entre 15 capas en modo `per_loop` y 6 capas en modo `last_loop`.

No se dispone de informacion sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni sobre el uso de RLHF o DPO en los datos proporcionados. La innovacion tecnica destaca en el plano de la inferencia cuantizada: la cuantizacion LoopSafe calibra las compuertas de bucle con una iMatrix generada a `K=4`, fija un suelo de `Q8_0` para los tensores `loop_*` y `ssm_{alpha,beta}` y evita que los asignadores dinamicos degraden `blk.5.attn_q/k` a `IQ3_XXS`, un fallo que en pruebas de WikiText-2 induce cambios de probabilidad por token crecientes con el numero de bucles (`31,96%` en `K=1` hasta `45,49%` en `K=4`).

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline: text-generation`, tag `conversational`).
- Razonamiento en bucle con hasta 4 iteraciones de las subcapas recurrentes (`K=4`), configurable en tiempo de ejecucion.
- Tool calling y function calling mediante plantilla de chat XML compatible con el dialecto `qwen3_coder_dialect` de llama.cpp, con serializacion correcta de primitivas JSON `true`/`false`/`null`.
- Soporte de agentes y razonamiento multi-paso, favorecido por el contexto configurable hasta 32.768 tokens y por la gestion de KV-cache recurrente.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Servidores de inferencia local en llama.cpp: la variante `Q4_K_M` (2,53 GiB) permite servir el modelo en una GPU de consumo con `llama-server -ngl 99 --ctx-size 32768`, manteniendo una perplejidad delta de `+0,135` en `K=4` frente al BF16 de NVIDIA.
- Asistentes conversacionales en ingles en entornos sin acceso a la nube: el modelo base es conversacional y la plantilla reparada garantiza que las llamadas a herramientas devuelvan `true`/`false`/`null` con tipos JSON correctos.
- Agentes con llamadas a funciones en pipelines de automatizacion: la plantilla XML compatible con el dialecto de llama.cpp permite integrar el modelo tras un parser de tool calling sin parchear manualmente los argumentos booleanos o nulos.
- Evaluacion y prototipado de arquitecturas hibridas GDP: el repositorio incluye la iMatrix `K=4` (8,1 MiB) y permite inspeccionar cabeceras, presupuesto de KV-cache (`per_loop` frente a `last_loop`) y salud de la plantilla con `tenet-lab inspect` y `tenet-lab fit`.
- Despliegue en contextos largos con restriccion de memoria: activando `recurrent_kv_cache_mode=last_loop` se reduce el KV-cache recurrente de 15 a 6 capas de atencion, lo que habilita ventanas de 128K-256K en GPUs con VRAM limitada.
- Comparativas de cuantizacion reproducibles: las metricas de la model card (`ΔPPL`, `Mean KLD`, `Max KLD`, `Max Δp` sobre WikiText-2 con `16 x 512` y 4.096 tokens puntuados) sirven como referencia para validar cuantizaciones propias.
- Fine-tuning ligeros o evaluaciones de investigacion sobre modelos de 4B con licencia permisiva: OpenMDW-1.1 permite redistribucion y uso comercial con atribucion a NVIDIA.

## Benchmarks y rendimiento

Evaluacion de la cuantizacion frente a `NVIDIA BF16`, sobre WikiText-2 (`16 x 512`, 4.096 tokens puntuados):

| Variante de cuantizacion | Tamano (`BPW`) | `K=1 ΔPPL` | `K=2 ΔPPL` | `K=3 ΔPPL` | `K=4 ΔPPL` | `K=4 Mean KLD` | `K=4 Max KLD` | `K=4 Max Δp` | `chat_template` |
|---|---|---|---|---|---|---|---|---|---|
| Stock `llama.cpp Q4_K_M` (+ `K=4` iMatrix) | 2,50 GiB (5,22) | +0,127 | +0,235 | +0,248 | +0,214 | 0,02651 | 1,479 | 28,29% | corregida |
| Comunidad dinamica `Q4_K_M` (`IQ3_XXS` en `blk.5`) | 2,57 GiB (5,36) | +0,142 | +0,174 | +0,161 | +0,169 | 0,01831 | 1,230 | 45,49% | aviso (`True`/`None`) |
| Tenet GDP-LoopSafe `CKA-Q4_K_M` | 2,53 GiB (5,28) | +0,148 | +0,147 | +0,132 | +0,135 | 0,01903 | 0,909 | 27,89% | correcta |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con los pesos GGUF: aproximadamente 2,53 GiB (`Q4_K_M`), 2,94 GiB (`Q5_K_M`), 3,20 GiB (`Q6_K`) y 4,09 GiB (`Q8_0`), a los que se suma el KV-cache segun la ventana de contexto.
- Con `--ctx-size 32768`, el KV-cache efectivo del modo `per_loop` emplea 15 capas de atencion; el modo `last_loop` lo reduce a 6 capas y es el recomendado para ventanas de 128K-256K.
- Cabe en GPU de consumo desde modelos con 8 GiB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) para contexto corto; con contexto de 32K conviene 12-16 GiB (RTX 4080, RTX 4090). El `Q8_0` con contexto largo necesita al menos 8-12 GiB adicionales.
- GPU de datacenter compatibles: A100, H100 o L40S, aunque el tamano del modelo no justifica ese hardware salvo para servicio de alto throughput con batching.
- Opciones de despliegue: `llama.cpp` (requiere la rama `nemotron-academia`, `shan18/llama.cpp@98738892f8`, hasta que se fusione `ggml-org/llama.cpp#32766`), con `llama-server` y `--override-kv "dory2.num_loops=int:4,dory2.recurrent_kv_cache_mode=str:per_loop"`. No se documenta soporte de vLLM, Ollama ni TGI para la arquitectura `dory2`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la configuracion sugerida por el autor emplea `--temp 1.0 --top-p 0.95`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet Dory2.0-4B LoopSafe CKA GGUF | 4,116 mil millones | hasta 32.768 (hasta 128K-256K en `last_loop`) | `ΔPPL +0,135` en `K=4` frente a BF16 (WikiText-2) | OpenMDW-1.1 | GGUF |
| NVIDIA Nemotron-Labs Dory2.0-4B BF16 | 4,116 mil millones | no disponible en la informacion | referencia BF16 | OpenMDW-1.1 | safetensors/BF16 |
| NVIDIA Nemotron-Labs Dory2.0-4B NVFP4 | no disponible | no disponible | disponible en el Hub de NVIDIA | OpenMDW-1.1 | NVFP4 |
| Stock `llama.cpp Q4_K_M` de Dory2.0-4B | 4,116 mil millones | dependiente del KV-cache | `Max Δp 28,29%` en `K=4`, plantilla con avisos | OpenMDW-1.1 | GGUF |

No se han identificado en la informacion disponible modelos comparables de otros fabricantes con arquitectura GDP recurrente; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- El modelo solo soporta ingles (`language: en`); el rendimiento en otros idiomas no esta documentado.
- Licencia OpenMDW-1.1: permite uso comercial y redistribucion con atribucion a NVIDIA; el autor de la cuantizacion debe mantenerse como redistribuidor del artefacto GGUF.
- Requiere compilaciones no mainline de llama.cpp: hasta la fusion de `ggml-org/llama.cpp#32766` no es compatible con el binario estandar de llama.cpp, lo que bloquea ecosistemas como Ollama o LM Studio.
- Las cuantizaciones por debajo de 4 bits (`IQ3_XXS`, `IQ2_*`) no son recomendables: en el modelo base provocan abortos de `llama-imatrix` y colapso de anclas de atencion con desviaciones de probabilidad de token del 45,49%.
- La cuantizacion introduce degradacion respecto al BF16: `ΔPPL` de `+0,135` a `+0,148` y `Max KLD` de `0,909` en la variante recomendada, ya que el BF16 sigue siendo la referencia.
- Ventanas de contexto de 128K-256K solo son viables con el modo `last_loop`, a costa de reducir la precision del estado recurrente.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad, sesgos ni tasas de alucinacion en la informacion disponible.
- El repositorio no documenta pruebas de seguridad, filtros de contenido ni auditorias de sesgo; para produccion conviene evaluacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tenet-lab/Tenet-NVIDIA-Nemotron-Labs-Dory2.0-4B-LoopSafe-CKA-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Discusion de la plantilla de chat (PR #2): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/discussions/2
- Discusion en el GGUF oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/discussions/1
- Auditoria de llama.cpp (PR `ggml-org/llama.cpp#32766`): https://github.com/ggml-org/llama.cpp/pull/32766
- Fuente de la correccion de llama-imatrix: https://github.com/shan18/llama.cpp/pull/5
- Herramienta de inspeccion tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
