# rickybrent/Ergo-EXL3-3.08bpw-v2-HYPERFLARE

## Resumen

Ergo-EXL3-3.08bpw-v2-HYPERFLARE es un paquete de ejecucion precompilado para el motor Hyperflare 0.7.8 (NVIDIA) que empaqueta la cuantizacion EXL3 mixta de 3,08 bits por peso (`ergoq-2`) del modelo Ergo de Amazon-FMR, junto con un cabezal de borrador (draft) DSpark cuantizado a 4 bits destinado a decodificacion especulativa. Lo publica el usuario `rickybrent` en Hugging Face y no es un modelo entrenado desde cero, sino un artefacto de despliegue optimizado para servir inferencia sobre NVIDIA DGX Spark (GB10, arquitectura `sm_121`).

El paquete esta dimensionado para un despliegue con paralelismo tensorial en 4 nodos (TP4) sobre anillo RoCE, con cache KV paginada en NVFP4 (`nvfp4_4o6k`) y un head de borrador podado de 152.064 tokens orientado a ingles y codigo. El modelo subyacente es un transformer con mezcla de expertos (MoE), segun indican las etiquetas del repositorio, y el paquete ocupa 420,6 GiB distribuidos en 277 ficheros nucleares (282 con metadatos), alojados en la rama `gb10` del repositorio.

Su relevancia es acotada pero tecnica: demuestra una ruta de despliegue funcional de cuantizacion EXL3 de muy baja precision (3,08 bpw) combinada con decodificacion especulativa y cache KV en 4 bits sobre hardware Blackwell para estaciones de trabajo, usando `flare 0.7.8` sin parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun etiquetas del repositorio; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el head de borrador tiene 152.064 tokens) |
| Tipos de cuantizacion | EXL3 mixta `ergoq-2` a 3,08 bpw (modelo principal); EXL3 4 bits (head de borrador DSpark); cache KV NVFP4 (`nvfp4_4o6k`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `amazon-ergo-open-weight-license` (etiqueta de Hugging Face: `other`) |
| Formato de pesos | Paquete de runtime Hyperflare (rama `gb10`), 420,6 GiB en 277 ficheros nucleares; variantes safetensors/GGUF no disponibles |

## Arquitectura y entrenamiento

No se dispone de informacion sobre el entrenamiento del modelo base Ergo (volumen de tokens, composicion del dataset, uso de RLHF o DPO). Las etiquetas del repositorio indican que el modelo base es un MoE y que procede de `Amazon-FMR/Ergo` y `Amazon-FMR/Ergo-bf16`, cuantizados por `HawkBearPig` a EXL3 mixta mediante el formato `ergoq-2` con layout `exact_exponents_v1`.

El artefacto anade tres elementos tecnicos sobre la cuantizacion: (1) decodificacion especulativa mediante un head de borrador DSpark cuantizado a 4 bits y podado a un vocabulario efectivo de 152.064 tokens para ingles y codigo; (2) cache KV paginada en NVFP4 con el esquema `nvfp4_4o6k`; y (3) soporte de paralelismo tensorial TP4 con reduccion de anillo sobre RoCE, documentado en el PR `#649` del repositorio `hyperflare-blackwell-recipes`. La exportacion depende de kernels `b12x`/FlashInfer para MoE EXL3 sin puerta (`clamped_relu2`, MUL1 de anchura mixta) y de optimizaciones especificas para `sm_121`: `trellis_linear`, carga SMEM de medio bit y rotacion completa W4A16.

## Capacidades

- Generacion de texto en ingles, con el pipeline declarado `text-generation`.
- Decodificacion especulativa mediante head DSpark (multi-token prediction) para acelerar la generacion.
- Atencion con cache KV paginada en NVFP4, pensada para reducir la huella de memoria en contextos largos.
- Ejecucion distribuida con paralelismo tensorial TP4 en anillo RoCE sobre DGX Spark.
- Perfil de cuantizacion EXL3 de 3,08 bits por peso con precision mixta, orientado a maximizar densidad de parametros en memoria unificada.
- Especializacion del head de borrador en codigo y texto en ingles.
- Soporte de tool calling, agentes, vision, audio u otras modalidades: no disponible.

## Casos de uso

- **Servicio de generacion de texto en ingles en estacion de trabajo DGX Spark:** el paquete se sirve directamente con `flare 0.7.8` sobre 4 nodos en TP4, lo que permite atender inferencia de un MoE de gran tamano cuantizado a 3,08 bpw sin portar kernels a medida.
- **Investigacion sobre cuantizacion de baja precision en MoE:** el repositorio sirve como referencia reproducible de un pipeline EXL3 `ergoq-2` con precision mixta y ejecucion TP4 funcional sobre `sm_121`.
- **Benchmarking de decodificacion especulativa:** la combinacion de head DSpark 4 bits con el modelo principal permite medir ganancias de throughput de MTP frente a decodificacion autoregresiva convencional en un hardware concreto y documentado.
- **Prototipado de inferencia con cache KV NVFP4:** util para evaluar el impacto de `nvfp4_4o6k` en calidad y memoria frente a caches FP8 o BF16 en modelos MoE.
- **Aplicaciones de generacion de codigo asistida en ingles:** el head de borrador esta podado a un vocabulario de ingles y codigo, lo que lo hace adecuado para entornos de autocompletado y generacion de codigo siempre que la infraestructura sea GB10 multinodo.
- **Reproduccion de despliegues Blackwell en granja interna:** el repositorio documenta las versiones exactas de Hyperflare, `torch 2.14.1+cu132`, `triton 3.8.0` y los PRs abiertos necesarios, lo que facilita replicar el entorno de exportacion en otras instalaciones con las mismas dependencias.
- **Evaluacion de requisitos de memoria para servir MoE EXL3:** el tamano de 420,6 GiB del paquete permite planificar la asignacion de memoria unificada y el reparto por shard en despliegues TP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye una carpeta `bench/` con artefactos de benchmark, pero no se han incluido sus valores en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 420,6 GiB en disco; la inferencia en TP4 sobre DGX Spark reparte estos pesos entre los 4 nodos.
- GPU objetivo: NVIDIA DGX Spark con GB10 y arquitectura `sm_121`, en configuracion de 4 nodos unidos por anillo RoCE.
- GPU consumer: no aplica; el paquete esta empaquetado y firmado para `gb10-tp4-202612222040` y no se distribuyen variantes para A100, H100, RTX 4090 u otras tarjetas.
- Opciones de despliegue: `flare` 0.7.8 oficial sin modificar (`flare-linux-arm64`); vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Version de runtime: Hyperflare 0.7.8 (Orbit), `torch 2.14.1+cu132`, `triton 3.8.0`, con kernels FlashInfer/`b12x` compilados para `sm_121`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rickybrent/Ergo-EXL3-3.08bpw-v2-HYPERFLARE | no disponible | no disponible | EXL3 3,08 bpw | amazon-ergo-open-weight-license | Paquete Hyperflare para GB10 TP4 |
| HawkBearPig/Ergo-EXL3-3.08bpw-v2 | no disponible | no disponible | EXL3 3,08 bpw | no disponible | Pesos cuantizados en Hugging Face |
| HawkBearPig/Ergo-dspark-EXL3-4bit-english-code | no disponible | no disponible | EXL3 4 bits | no disponible | Head de borrador en Hugging Face |
| Amazon-FMR/Ergo-bf16 | no disponible | no disponible | BF16 | amazon-ergo-open-weight-license | Pesos en BF16 en Hugging Face |

No se dispone de datos de rendimiento (MMLU, HumanEval, GSM8K u otros) para ninguno de los modelos comparados en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo principal cuantizado a 3,08 bits por peso: la precision muy baja puede degradar tareas sensibles a exactitud numerica; no se reportan evaluaciones de calidad frente al modelo en BF16.
- Solo ingles: el modelo y, especialmente, el head de borrador estan orientados a ingles y codigo; no se garantiza rendimiento multilingue.
- Hardware muy especifico: el paquete esta preparado para GB10/`sm_121` en TP4; ejecutarlo en otras plataformas requiere reexportar con el stack de PRs abiertos indicados.
- Dependencia de PRs no fusionados: la exportacion y reproduccion dependen de PRs abiertos en Hyperflare (`#1345`, `#1353`) y `hyperflare-blackwell-recipes` (`#698`, `#637`, `#649`), lo que hace el pipeline fragil a cambios upstream.
- Licencia restrictiva: `amazon-ergo-open-weight-license`; antes de uso comercial hay que revisar los terminos concretos del fichero `LICENSE.md`.
- El paquete no esta afiliado ni respaldado por Amazon, NVIDIA ni `HawkBearPig`; es un proyecto personal del publicador.
- Versionado del artefacto: el paquete se exporto justo antes de la limpieza final del PR `#1353`; segun el autor, ningun cambio altera el flujo de exportacion correcto, pero no se verifica en la informacion disponible.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad ni de tasas de alucinacion.
- Sin datos de contexto maximo ni de parametros activos, lo que impide estimar coste por token y planificacion de memoria en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rickybrent/Ergo-EXL3-3.08bpw-v2-HYPERFLARE
- Modelo base: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw-v2
- Modelo base (draft): https://huggingface.co/HawkBearPig/Ergo-dspark-EXL3-4bit-english-code
- Modelo original: https://huggingface.co/Amazon-FMR/Ergo
- Modelo original en BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Head de borrador original: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- PR Hyperflare `#1345`: https://github.com/NVIDIA/hyperflare-inference/pull/1345
- PR Hyperflare `#1353`: https://github.com/NVIDIA/hyperflare-inference/pull/1353
- PR FlashInfer/`b12x` `#644`: https://github.com/local-inference-lab/flashinfer/pull/644
- PR FlashInfer/`b12x` `#698`: https://github.com/local-inference-lab/flashinfer/pull/698
- PR `hyperflare-blackwell-recipes` `#596`: https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/596
- PR `hyperflare-blackwell-recipes` `#637`: https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/637
- PR `hyperflare-blackwell-recipes` `#649`: https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/649
