# niketh-keshavan/pion-2

## Resumen

Pion-2 ("py-on") es un modelo derivado de `thinkingmachines/Inkling-2-Mini`, especializado en Python 3.11+ y en flujos de trabajo cientificos con Jupyter, publicado por el usuario de Hugging Face niketh-keshavan el 27 de diciembre de 2026 bajo licencia Apache 2.0. Se distribuye exclusivamente en formato GGUF y esta pensado para funcionar con `llama.cpp` sin modificar, lo que incluye un borrador especulativo companion (DSpark) y un imatrix calibrado especificamente para Python.

El modelo elimina el torre de vision del original, poda los expertos MoE de 128 a 80 mediante un perfilado de router en tres pasadas y cura el modelo resultante con LoRA de destilacion (Teacher-KL mas entropia cruzada sobre Python). Conserva ~16,95B de parametros totales con ~3,4B activos y ofrece variantes cuantizadas desde 33,87 GB (BF16) hasta 6,19 GB (mini), lo que permite ejecutarlo en GPUs consumer de 8 GB y en Apple Silicon de 16-24 GB.

Su relevancia para desarrolladores e investigadores radica en que combina una ventana de contexto configurable (hasta 64k con KV en f16), decodificacion especulativa integrada y un rendimiento medido en tareas ejecutables de Python cientifico, todo bajo licencia permisiva y sin dependencias de infraestructura propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (MoE con capas recurrentes), text-only |
| Parametros totales | ~16,95B (16.894.786.944 segun metadatos del Hub) |
| Parametros activos | ~3,4B (top-8 de 80 expertos enrutados) |
| Longitud de contexto | Hasta 65.536 tokens (configurado en `llama.cpp` con KV en f16) |
| Tipos de cuantizacion | BF16, Q5_0/Q5_1 (nucleo bucleado), Q6_K/Q8_0 (atencion), IQ3_S/IQ3_XXS (mini), Q4_K_M (borrador DSpark); sin tensores de 2 bits |
| Idiomas soportados | Ingles (`en`); modelos derivados orientados a codigo Python |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas imatrix `.imatrix` |

## Arquitectura y entrenamiento

La arquitectura `inkling2_loop` utiliza 24 capas fisicas con las capas 6-17 bucleadas tres veces, resultando en 48 capas logicas. El bloque MoE dispone de 80 expertos enrutados con top-8 activos. Respecto al modelo base, se ha eliminado completamente el componente de vision (`visual.*`) y se ha reducido el numero de expertos de 128 a 80 mediante un perfilado del router en tres pasadas sobre Python, reteniendo el 91,48% de la masa de enrutado en Python (92,51% en el nucleo bucleado tres veces).

La cura del modelo podado se realizo sobre 655k tokens combinando un 70% de KL Top-32 respecto al profesor de 128 expertos y un 30% de entropia cruzada especifica de Python, con LoRA por experto (`r=16`), LoRA de atencion y compuertas de router. Los datos de entrenamiento provienen de divisiones disjuntas de `bigcode/self-oss-instruct-sc2-exec-filter-50k` y `m-a-p/CodeFeedback-Filtered-Instruction`, con una ponderacion del 60% para Python cientifico/Jupyter (numpy, scipy, matplotlib, pandas, sympy, pytest, dataclasses, h5py) y un 40% para Python 3.11 moderno. La variante `pion-2-mini.gguf` aplica ademas poda Wanda ponderada por activaciones, que reduce `expert_feed_forward_length` de 1152 a 1024 (reteniendo el 97,15% de la energia de activacion de la FFN) para habilitar bloques de 256 en `IQ3_S`/`IQ3_XXS` en `ffn_down_exps` sin recurrir a `Q2_0`. El modelo incluye un borrador especulativo DSpark que actua como draft model en `llama.cpp` mediante `--spec-type draft-dspark`.

## Capacidades

- Generacion de texto y codigo Python 3.11+ con enfasis en librerias cientificas y notebooks de Jupyter.
- Razonamiento multi-paso configurable mediante `reasoning_effort` en la plantilla de chat (valores `minimal`, `low` y `high`, por defecto `0.9`).
- Soporte de plantilla de chat Jinja (`--jinja`), lo que permite integracion con el servidor OpenAI-compatible de `llama.cpp`.
- Capacidad de ejecucion de tareas ejecutables: las pruebas del autor verifican el codigo generado con aserciones `exec` sobre `curve_fit`, `scipy.signal.welch`, pandas, SymPy y NumPy.
- Multilingue: no disponible; la model card solo declara `en`.
- Vision: eliminada respecto al modelo base.
- Decodificacion especulativa nativa con el borrador DSpark (aceptacion medida entre 57,4% y 83,0% segun configuracion).

## Casos de uso

- Asistente de cuadernos Jupyter para investigacion cientifica: el modelo esta afinado sobre 60% de Python cientifico (numpy, scipy, matplotlib, pandas, sympy) y mantiene contexto de hasta 65k tokens, adecuado para pegar celdas, trazas y documentacion previa en una misma conversacion.
- Generacion de codigo de analisis de datos con validacion ejecutable: los benchmarks del autor evaluan directamente codigo que debe ejecutarse con aserciones, por lo que encaja en pipelines que generan scripts de analisis y los validan antes de fusionarlos.
- Autocompletado y refactorizacion en entornos de desarrollo integrados: la cuantizacion `pion-2-mini.gguf` (6,19 GB) cabe en GPUs de 8 GB y en portatiles Apple Silicon de 16 GB, lo que permite uso local sin infraestructura de servidor.
- Servicio de codigo para uso educativo o de prototipado: el servidor OpenAI-compatible de `llama.cpp` permite exponer el modelo como endpoint local para plataformas tipo JupyterHub o entornos de formacion.
- Procesado de scripts largos con contexto extendido: con `-c 65536` y KV en f16, es viable analizar repositorios medianos o scripts de decenas de miles de tokens en una sola pasada.
- Generacion de pruebas y aserciones para codigo cientifico: la combinacion de `pytest` en el dataset de entrenamiento y la evaluacion con `exec` sugiere buen comportamiento en la produccion de tests unitarios para funciones numericas.
- Investigacion en tecnicas de poda y curacion de MoE: las variantes `pion-2`, `compact` y `mini` documentan el impacto de la poda de expertos y de la poda Wanda con metricas de perplejidad, utiles como referencia academica.

## Benchmarks y rendimiento

Perplejidad sobre documentos de Python/Jupyter no vistos, medida con `llama-perplexity` sobre 25 fragmentos a `c=2048` (300 documentos):

| Modelo | Tamano | Perplejidad | Delta vs BF16 |
|---|---:|---:|---:|
| `pion-2-bf16.gguf` | 33,87 GB | 1,7096 ± 0,0136 | 0,0000 |
| `pion-2.gguf` | 9,96 GB (9,28 GiB) | 1,7126 ± 0,0136 | +0,0030 |
| `pion-2-compact.gguf` | 7,55 GB (7,03 GiB) | 1,7127 ± 0,0137 | +0,0031 |
| `pion-2-mini.gguf` | 6,19 GB (5,76 GiB) | 1,7228 ± 0,0139 | +0,0132 |

Suite de 6 tareas ejecutables de Python cientifico con aserciones `exec`, `temp=0.1`:

| Modelo | `minimal` (0,1) | `low` (0,2) |
|---|---:|---:|
| `pion-2.gguf` + DSpark Q8_0 | 5/6 | 5/6 (6/6 combinado) |
| `pion-2-compact.gguf` + DSpark Q8_0 | 4/6 | 6/6 |
| `pion-2-mini.gguf` + DSpark Q8_0 | 3/6 | 5/6 |

Rendimiento en Apple M5 (24 GB) con Metal, `llama.cpp`, `-fa on`, `c=16384` y KV en f16:

| Configuracion | RSS | Prefill (tok/s) | Decode (tok/s) | Aceptacion DSpark |
|---|---:|---:|---:|---:|
| `pion-2` `llama-bench` (`pp512`/`tg128`) | n/a | 302,1 | 21,2 | n/a |
| `pion-2` servidor standalone | 10,74 GiB | 81,0 | 19,7 | n/a |
| `pion-2` + DSpark Q8_0 | 11,18 GiB | 79,3 | 25,8-33,8 | 57,4%-83,0% |
| `pion-2-mini` `llama-bench` | n/a | 320,0 | 23,7 | n/a |
| `pion-2-mini` servidor standalone | 7,23 GiB | 80,9 | 20,8 | n/a |
| `pion-2-mini` + DSpark Q8_0 | 7,87 GiB | 91,9 | 28,8 | 62,5% |

En perplejidad BF16 tras la cura, el modelo podado y curado alcanza 1,9077 frente a 1,9842 antes de curar y 1,9410 del modelo sin podar con 128 expertos. No se han publicado resultados estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: `pion-2-mini.gguf` 6,19 GB (7,23 GiB RSS en servidor con c=16384), `pion-2-compact.gguf` 7,55 GB (7,03 GiB), `pion-2.gguf` 9,96 GB (9,28 GiB), `pion-2-bf16.gguf` 33,87 GB.
- GPU recomendadas: RTX 2000 Ada (16 GB) para `pion-2` con offload parcial o `pion-2-compact` totalmente en GPU; GPUs de 8-12 GB para `pion-2-mini` y `pion-2-compact`; Apple Silicon de 16-24 GB como hardware de referencia medido (M5 24 GB).
- Cabe en GPU consumer: si, hasta `pion-2-compact.gguf` (7,03 GiB) en GPUs de 8 GB y `pion-2.gguf` en GPUs de 12 GB o superiores; con `pion-2-compact.gguf` en una RTX de 16 GB quedan ~6-7 GB libres.
- Opciones de despliegue: `llama.cpp` (version `b13728` o superior), `llama-server` con plantilla Jinja y API compatible con OpenAI, `llama-bench`, y cualquier frontend compatible con llama.cpp (por ejemplo, Ollama si se importa el GGUF).
- Latencia y throughput medidos: en Apple M5 24 GB, prefill 302,1 tok/s y decode 21,2 tok/s con `llama-bench`; con DSpark Q8_0 en servidor, decode 25,8-33,8 tok/s en `pion-2` y 28,8 tok/s en `pion-2-mini`. Latencia en GPU NVIDIA no disponible.
- Offload de expertos a CPU: `-ot "blk\.([0-5]|1[89]|2[0-3])\.ffn_.*_exps\.weight=CPU"` mantiene en GPU el nucleo bucleado (blk.6-17), toda la atencion y el borrador DSpark con KV de 64k en f16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Pion-2 (`niketh-keshavan/pion-2`) | 16,95B totales / 3,4B activos | Hasta 65.536 | PPL 1,7126 en Python/Jupyter; 6/6 en suite ejecutable | Apache 2.0 | GGUF en Hugging Face, llama.cpp |
| Inkling-2-Mini (`thinkingmachines/Inkling-2-Mini`) | 128 expertos enrutados | No disponible | PPL BF16 1,9410 (128 expertos, sin curar) | No disponible en la informacion | Hugging Face |
| Pion-2-compact | 16,95B totales / 3,4B activos | Hasta 65.536 | PPL 1,7127; 6/6 en suite ejecutable | Apache 2.0 | GGUF en Hugging Face |
| Pion-2-mini | ~16,9B totales / 3,4B activos (n_ff 1024) | Hasta 65.536 | PPL 1,7228; 5/6 en suite ejecutable | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos comparativos con modelos de codigo de proposito general (Meta Llama, Qwen-Coder, CodeLlama) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo orientado exclusivamente a texto e ingles (`en`); la vision del original se ha eliminado. Idiomas distintos del ingles no estan declarados.
- El dataset de afinado cubre principalmente Python y librerias cientificas; el comportamiento en otros lenguajes o en codigo de sistemas no esta documentado.
- El borrador especulativo DSpark solo funciona con versiones recientes de `llama.cpp` (`b13728`+) y con la opcion `--spec-type draft-dspark`; sin el, el rendimiento de decodificacion cae a ~20 tok/s en Apple M5.
- El ajuste por defecto de la plantilla de chat es `reasoning_effort=0.9` ("high"), lo que puede aumentar latencia y consumo de tokens; conviene configurarlo explicitamente en produccion.
- Riesgo de alucinacion en codigo: las pruebas del autor muestran tasas de exito inferiores al 6/6 en modo `minimal`, por lo que la validacion ejecutable sigue siendo recomendable antes de desplegar codigo generado.
- La poda de expertos reduce el modelo a 80 de 128 expertos; aunque retiene ~91,5% de la masa de enrutado en Python, el comportamiento en otras distribuciones de codigo no se ha medido.
- `pion-2-mini` aplica poda Wanda sobre la FFN; retiene 97,15% de la energia de activacion, pero es la variante con mayor degradacion de perplejidad (+0,0132 frente a BF16) y menor tasa de exito en la suite ejecutable.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion, pero conviene verificar los terminos del modelo base (`thinkingmachines/Inkling-2-Mini`), cuya licencia no aparece en la informacion disponible.
- El tipo de tarea declarado es `text-generation` y el modelo no ofrece cabeceras de tool calling verificadas; su uso como agente depende de la plantilla Jinja y del harness que lo invoque.
- Las cifras de throughput medidas corresponden a Apple M5 con Metal; no hay mediciones publicadas en GPUs NVIDIA o AMD para estimar latencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niketh-keshavan/pion-2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento 1: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset de entrenamiento 2: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
