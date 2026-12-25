# spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.50bpw

## Resumen

Qwen4-35B-A3B-EXL3-KFC-3.50bpw es una cuantizacion EXL3 de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario spiritbuun en Hugging Face. Se trata de un modelo de lenguaje de tipo mixture-of-experts (MoE) con aproximadamente 35.000 millones de parametros totales, disenado para generacion de texto, conversacion y tareas de razonamiento, que ha sido comprimido a 3,50 bits por peso (bpw) mediante una tecnica propia denominada EXL3-KFC (Kronecker-Fisher Calibrated EXL3).

La relevancia de esta ficha radica en que exprime la arquitectura MoE de Qwen4-35B-A3B para ofrecer un equilibrio preciso entre uso de VRAM y calidad de salida: el nucleo del modelo ocupa 14,86 GiB de VRAM en GPU y 38,95 GB en disco (incluida la tabla PLE), lo que lo hace viable en GPUs de gama alta consumer y de centro de datos. Ademas, incorpora una cabeza de decodificacion especulativa MTP destilada de 254 MiB, una tabla PLE `ng8` sin perdida que reside en RAM de host (20,80 GB) y mantiene intactos los pesos `embed_tokens` y el codificador visual en BF16.

El modelo se publica bajo licencia Apache 2.0 y esta orientado a desarrolladores e investigadores que quieran desplegar un MoE de gran tamano de forma local o en produccion con requisitos de VRAM reducidos, sin renunciar a la calidad de cuantizaciones de mayor precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con MTP speculative head y vision encoder |
| Parametros totales | ~35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | A3B (~3B activos, por la nomenclatura del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3-KFC a 3.50 bpw (`mul1`, trellis, expertos con `K` fraccionario `2.5`/`3.5`); `lm_head` en `K=8` (`hK8`); BF16 para `embed_tokens` y `model.visual`; PLE en `ng8` sin perdida |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria EXLlamaV3) |
| Tamano del repo | 39,0 GB |
| Descargas | 328 |
| Likes | 4 |
| Fecha de creacion | 2026-12-15 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE que combina una torre de decodificacion de texto de 40 capas con una cabeza de decodificacion especulativa MTP (multi-token prediction) y un codificador visual (`model.visual`). Sobre esa base, la cuantizacion aplica la tecnica propietaria EXL3-KFC, que reune dos componentes: un proceso BlockLDLQ con doble aproximacion Kronecker-Fisher y una asignacion fraccionaria de bits por experto globalmente optima (`K ∈ {2.0, 2.5, 3.0, 3.5, 4.0, 5.0}`, `mul1`), junto con calibracion `svh` de logit-KL sin coste adicional en bytes.

Se incorporan asimismo tres elementos adicionales: una tabla PLE `ng8` sin perdida residente en host (20,80 GB en RAM), una cabeza MTP `c93e56` destilada on-policy de 254 MiB y la preservacion integra en BF16 de `embed_tokens` y del codificador visual. El autor declara que, en una evaluacion retenida de 39 modelos y 12 familias (conjunto `sealed_v3_140`, 286.580 tokens en 7 dominios), esta cuantizacion supera a EXL3, EXLR8, REXL3, FITQ 1.0/2.0, ATX y TQ en ~0,5-0,8 bpw para equal calidad, y empata con Unsloth `UD-Q4_K_M`/`UD-Q4_K_XL` usando 6,3-7,3 GiB menos de VRAM.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto.
- Razonamiento multi-paso y tareas de codigo y matematicas (heredadas del modelo base Qwen4-35B-A3B; no se detallan capacidades especificas en la informacion disponible).
- Decodificacion especulativa integrada mediante la cabeza MTP `c93e56` (activable con `--spec-type draft-mtp`).
- Capacidad multimodal: incluye codificador visual `model.visual` en BF16.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el autor no declara idiomas).
- Modo thinking / etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un MoE de ~35B en GPUs consumer de gama alta: con 14,86 GiB de VRAM para el nucleo GPU, el modelo cabe en tarjetas de 16-24 GB (por ejemplo RTX 4090 o similares) siempre que se acepte la carga de la tabla PLE en RAM de host (20,80 GB).
- Servidores de inferencia con presupuesto de VRAM ajustado: al ocupar ~16,88 GiB totales en GPU, permite alojar el modelo en GPUs de 24 GB junto con otros servicios y aprovechar la decodificacion especulativa MTP para reducir latencia.
- Generacion de codigo y asistencia conversacional en entornos de desarrollo: la naturaleza MoE activa ~3B parametros, lo que reduce coste por token frente a modelos densos de tamano equivalente.
- Investigacion sobre cuantizacion: el modelo sirve como caso de estudio de tecnicas EXL3-KFC, comparables con ELXR8, REXL3, FITQ y TQ en evaluaciones controladas.
- Prototipado de aplicaciones multimodal: el codificador visual en BF16 permite experimentar con entradas de imagen sin reentrenar el modelo base.
- Evaluacion de pipelines de decodificacion especulativa: la cabeza MTP destilada `c93e56` (254 MiB) permite medir ganancias de throughput de forma aislada.
- Entornos con cuantizacion variable por experto: para desarrolladores que necesiten experimentar con mezclas de precisiones `K` en MoE.

## Benchmarks y rendimiento

Segun la model card del autor, en el conjunto `sealed_v3_140` (140 documentos retenidos x 2.048 tokens = 286.580 tokens, 7 dominios), los resultados propios de este checkpoint son:

| Metrica | Valor |
|---|---|
| Median KLD | 0,009935 |
| Mean KLD | 0,03819 |
| Flips con `p>=0,90` | 0,065 % |
| Core GPU VRAM | 14,86 GiB |
| Full GPU VRAM | 16,88 GiB |
| Disco (pesos / +PLE) | 18,15 GB / 38,95 GB |

Comparativas proporcionadas por el autor:

| Referencia | VRAM core (GiB) | Median KLD | Mean KLD | Flips `p>=0,90` |
|---|---:|---:|---:|---:|
| EXL3-KFC-3.50 (este) | 14,86 | 0,009935 | 0,03819 | 0,065 % |
| EXLR8-4.00 (kindlingai) | 17,46 | 0,010372 | NO DISPONIBLE | 0,062 % |
| EXLR8-3.50 (kindlingai) | 15,58 | 0,014483 | NO DISPONIBLE | NO DISPONIBLE |
| TurboDerp-4.17 | 17,50 | 0,011315 | 0,03948 | NO DISPONIBLE |
| aktor-FITQ-4.00 | 16,54 | 0,011141 | NO DISPONIBLE | 0,095 % |
| EXL3-KFC-3.00 | 12,72 | 0,014517 | 0,05495 | 0,141 % |
| EXL3-KFC-3.25 | 13,86 | 0,011656 | 0,04449 | 0,109 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM core GPU: 14,86 GiB (torre de decodificacion de 40 capas + `lm_head`).
- VRAM total GPU: 16,88 GiB (core + `embed_tokens` BF16 + codificador visual BF16 + cabeza MTP de 254 MiB).
- RAM de host: ~21 GiB recomendados para la tabla PLE `ng8` (20,80 GB), que no consume VRAM de GPU.
- Disco: 39,0 GB totales de repositorio (18,15 GB de pesos, 38,95 GB con PLE).
- GPUs recomendadas: no se especifican modelos concretos; por la VRAM requerida caben en GPUs de 24 GB (p. ej. RTX 4090) y en GPUs de centro de datos como A100/ H100 con holgura. El autor recomienda motores que soporten `mul1` con `K` mixto por experto y `K` fraccionario (2,5 / 3,5) en expertos MoE.
- Opciones de despliegue: `buun-llama-cpp` (recomendado por el autor, con `-ngl 99 -fa on --spec-type draft-mtp`), `llamAmpere`, `REXL3`; ExLlamaV3 `v1.7.4` requiere soporte adicional de `MultiLinear` con `K` mixto por experto en `BlockSparseMLP`. Ollama, vLLM y TGI no se mencionan en la documentacion.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Median KLD | VRAM core (GiB) | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-KFC-3.50bpw (este) | ~35B totales / ~3B activos | No disponible | 0,009935 | 14,86 | Apache 2.0 |
| Qwen4-35B-A3B-EXL3-KFC-3.25bpw (mismo autor) | ~35B / ~3B | No disponible | 0,011656 | 13,86 | Apache 2.0 |
| EXLR8-4.00 (kindlingai) | Qwen4-35B-A3B cuantizado | No disponible | 0,010372 | 17,46 | No disponible |
| TurboDerp-4.17 | Qwen4-35B-A3B cuantizado | No disponible | 0,011315 | 17,50 | No disponible |
| aktor-FITQ-4.00 | Qwen4-35B-A3B cuantizado | No disponible | 0,011141 | 16,54 | No disponible |
| Unsloth UD-Q4_K_M / UD-Q4_K_XL | ~35B | No disponible | No disponible | +6,3-7,3 GiB extra segun autor | No disponible |

## Limitaciones y advertencias

- No se declaran idiomas soportados; la cobertura multilingue debe validarse en cada caso de uso.
- El recuento de parametros no esta verificado; el tamano de pesos y la VRAM deben tomarse de la model card, no inferidos.
- La cuantizacion es incompatible con motores EXL3 estandar que no soporten `mul1` con `K` mixto por experto y expertos MoE con `K` fraccionario; el autor menciona compatibilidad en `buun-llama-cpp`, `llamAmpere` y `REXL3`, y una nota sobre ExLlamaV3 que requiere implementacion adicional.
- La tabla PLE `ng8` (20,80 GB) requiere RAM de host; sin ella, el modelo no cargara o perdera calidad.
- No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras de KLD son evaluaciones propias del autor.
- El riesgo de alucinacion, sesgos y otros caveats tipicos de modelos cuantizados no estan documentados en la informacion disponible.
- El repo tiene pocas descargas (328) y likes (4), y fue creado recientemente (2026-12-15); el ecosistema de soporte puede ser limitado.

## Enlaces

- Hugging Face: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion 3.00 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.00bpw
- Cuantizacion 3.25 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.25bpw
- Motor `buun-llama-cpp`: https://github.com/spiritbuun/buun-llama-cpp
- Motor `llamAmpere`: https://github.com/JakeATX/llamAmpere
- Motor `REXL3`: https://github.com/REXL3/REXL3
