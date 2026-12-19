# scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v1

## Resumen

`scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v1` es un modelo borrador (*draft model*) para decodificacion especulativa, derivado de `incoai/Qwen4-35B-A3B-DFlash2` y cuantizado en Q8 para su uso con el runtime `ninfer-metal` (`miv`) sobre Apple Silicon de la serie M5 (`MTLGPUFamilyApple10+`). No es un modelo generativo independiente, sino el companero de especulacion que acelera la inferencia del modelo objetivo `scoltzero/Qwen4-35B-A3B-MIVFP4e`.

El artefacto ocupa 524 MiB (`model.miv`, 549.538.304 bytes) y se ha convertido directamente desde el maestro BF16 de `incoai`, aplicando 36 capas en formato `oq_affine_q8_g64_bf16_v1` dentro de `oq_nax_lane_g64_v2` y 45 capas en `direct_bf16_v1`, con una relacion senal-ruido de cuantizacion (SQNR) de 45,188 dB. Su relevancia radica en que la decodificacion especulativa permite reducir la latencia de generacion en hardware Apple sin sacrificar fidelidad, algo critico para despliegues locales de modelos MoE de 35B parametros.

La variante `v1` esta optimizada para cargas de codigo y matematicas sin modo *thinking*, decodificacion determinista con `T=0` y concurrencia multiple (`B>=2`), segun los datos del autor. La variante `v2` del mismo autor se recomienda para `B=1` con modo *thinking* activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con decodificacion especulativa (DFlash 2); `is_causal: true`, `sliding_window: 2048` |
| Parametros totales | No disponible de forma explicita (el modelo base se denomina 35B-A3B, lo que sugiere 35B totales y 3B activos) |
| Parametros activos | No disponible de forma explicita; el nombre del modelo base indica A3B (aproximadamente 3B activos, arquitectura MoE) |
| Longitud de contexto | No disponible; ventana deslizante de 2048 tokens en el contrato del borrador |
| Tipos de cuantizacion | Q8 (`oq_affine_q8_g64_bf16_v1` en `oq_nax_lane_g64_v2`, 36 capas) + `direct_bf16_v1` (45 capas); SQNR 45,188 dB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.miv` (formato propietario de `ninfer-metal` / `miv`) |
| Capas objetivo | `target_layer_ids: [19, 23, 27, 31, 35]` |
| Tamano del artefacto | 524 MiB (549.538.304 bytes) |
| SHA-256 (`model.miv`) | `74215685f319004c934802042b80f922df744e011c5fdbd90f515dc22b533f65` |
| `spinquant_r1_applied` | `false` |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa DFlash 2, convertido desde `incoai/Qwen4-35B-A3B-DFlash2`, que a su vez es un ajuste fino de `RadixArk/Qwen4-35B-A3B-Dflash2`. La arquitectura subyacente es de tipo transformer causal con ventana deslizante de 2048 tokens y cinco capas objetivo (`19, 23, 27, 31, 35`) sobre las que opera el mecanismo especulativo. El borrador predice multiples tokens que el modelo objetivo verifica en paralelo, reduciendo el numero de pasos secuenciales por token generado.

La cuantizacion aplicada combina dos esquemas: 36 capas en `oq_affine_q8_g64_bf16_v1` dentro del layout `oq_nax_lane_g64_v2` (cuantizacion afina de 8 bits con grupo de 64) y 45 capas mantenidas en `direct_bf16_v1` (BF16 directo). El resultado es un SQNR de 45,188 dB, que indica una degradacion muy contenida respecto al maestro BF16. No se aplica `spinquant_r1` (`spinquant_r1_applied: false`). El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si el ajuste fino del borrador empleo RLHF o DPO.

## Capacidades

- Decodificacion especulativa para acelerar la generacion del modelo objetivo `Qwen4-35B-A3B-MIVFP4e` en `ninfer-metal` sobre Apple M5.
- Prediccion multi-token verificable por el modelo objetivo, con ventana deslizante de 2048 tokens.
- Optimizado para cargas de codigo y matematicas en modo sin *thinking* con temperatura 0 (copia determinista).
- Soporte de concurrencia multiple (`B>=2`), con mejora reportada de +37,3% en `W4 AL` y +4,7% en `Conc B=4` (572,60 tok/s).
- Flujo de *tool call* (`W3`) empatado con la variante `v2` (11,30 s frente a 11,35 s, ambos 11/11 aciertos).
- No es un modelo autonomo: no genera texto por si solo, requiere el modelo objetivo emparejado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia local en Apple M5: emparejar este borrador con `Qwen4-35B-A3B-MIVFP4e` en `ninfer-metal` para reducir la latencia por token generado en un Mac con GPU de la familia Apple10+, aprovechando la decodificacion especulativa.
- Generacion de codigo en local con latencia reducida: en escenarios de autocompletado o generacion de funciones con `T=0`, el borrador `v1` esta optimizado para copia determinista y cargas de codigo, lo que permite respuestas reproducibles sin penalizacion de velocidad.
- Razonamiento matematico en entornos sin conexion: el emparejamiento `v1` esta recomendado para matematicas sin modo *thinking*, adecuado para asistentes de calculo simbólico o resolucion de problemas paso a paso en local.
- Servicio multi-usuario en un solo equipo: con `B>=2`, el autor reporta +37,3% en `W4 AL` y 572,60 tok/s en `Conc B=4`, lo que lo hace apto para servir varios clientes concurrentes desde un mismo Mac.
- Pipelines de agentes con *tool calling*: el flujo `W3` obtiene 11/11 aciertos en 11,30 s, por lo que el borrador puede integrarse en agentes que invocan funciones en un bucle de varios pasos.
- Evaluacion y benchmarking de decodificacion especulativa: al estar documentados los hashes SHA-256 y el contrato de cuantizacion, sirve como referencia reproducible para comparar configuraciones `v1` frente a `v2` en cargas concretas.
- Despliegue de bajo consumo de memoria: el artefacto ocupa solo 524 MiB, por lo que el coste adicional de memoria del borrador es minimo frente al modelo objetivo.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no se especifica el conjunto de evaluacion ni el hardware exacto mas alla de Apple M5):

| Carga | Variante `v1` | Variante `v2` | Diferencia |
|---|---|---|---|
| `W1_SEEDED AL` | 4,5823 (+4,8%) | no disponible | `v1` superior |
| `W2_SEEDED AL` (thinking, B=1) | no disponible | 3,0274 (+4,4%) | `v2` superior |
| `W3` tool-call flow | 11,30 s, 11/11 | 11,35 s, 11/11 | empate |
| `W4 AL` | 6,1021 (+37,3%) | no disponible | `v1` superior |
| `Conc B=4` | 572,60 tok/s (+4,7%) | no disponible | `v1` superior |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/VRAM unificada: el artefacto `model.miv` ocupa 524 MiB; debe sumarse la memoria del modelo objetivo `Qwen4-35B-A3B-MIVFP4e` (no disponible en esta ficha).
- GPU requerida: Apple Silicon de la serie M5 con `MTLGPUFamilyApple10+`; el runtime `ninfer-metal` (`miv`) no esta pensado para GPU NVIDIA ni AMD.
- No cabe en GPU consumer NVIDIA/AMD mediante este formato; el formato `model.miv` es especifico de `ninfer-metal`.
- Opciones de despliegue: exclusivamente `ninfer-metal` (`miv`) sobre Apple M5; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput reportado: 572,60 tok/s en `Conc B=4` (con el modelo objetivo emparejado).
- Latencia reportada: 11,30 s en el flujo `W3` de *tool calling* (11/11 aciertos).
- Memoria unificada recomendada: no disponible de forma explicita; depende del modelo objetivo.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v1` (este) | Borrador especulativo Q8 | No disponible (base 35B-A3B) | Ventana deslizante 2048 | Apache 2.0 | `model.miv` | Optimizado para codigo/matematicas sin thinking, `T=0` y `B>=2` |
| `scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2` | Borrador especulativo Q8 | No disponible (base 35B-A3B) | Ventana deslizante 2048 | Apache 2.0 | `model.miv` | Optimizado para `B=1` con thinking activado |
| `incoai/Qwen4-35B-A3B-DFlash2` | Maestro BF16 del borrador | No disponible (base 35B-A3B) | No disponible | No disponible | safetensors | Fuente BF16 de la variante `v1` |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Base upstream del borrador | No disponible (base 35B-A3B) | No disponible | No disponible | No disponible | Origen del ajuste fino |
| `scoltzero/Qwen4-35B-A3B-MIVFP4e` | Modelo objetivo | No disponible | No disponible | No disponible | `model.miv` | Modelo principal que el borrador acelera |

## Limitaciones y advertencias

- No es un modelo autonomo: no puede generar texto sin el modelo objetivo `Qwen4-35B-A3B-MIVFP4e` emparejado.
- Dependencia de hardware: solo funciona en Apple M5 con `MTLGPUFamilyApple10+` y el runtime `ninfer-metal`; no hay soporte documentado para otras plataformas.
- Formato propietario `model.miv`: no es directamente convertible a GGUF ni a safetensors sin herramientas especificas.
- Ventana deslizante de 2048 tokens en el contrato del borrador: puede limitar la efectividad de la especulacion en contextos muy largos.
- La especializacion por carga implica que `v1` rinde peor que `v2` en `B=1` con thinking activado; elegir la variante incorrecta degrada el rendimiento.
- SQNR de 45,188 dB: aunque alto, existe una perdida de fidelidad respecto al maestro BF16 que puede afectar a tareas muy sensibles.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica; al ser un borrador, los sesgos del modelo objetivo dominan el comportamiento final.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de las dependencias upstream (`incoai`, `RadixArk`) y del runtime `ninfer-metal`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy reciente, sin validacion comunitaria extensa.
- El repositorio legacy `scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8` contiene un transcode anterior de RadixArk y no debe confundirse con esta version.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v1
- Variante `v2`: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2
- Modelo objetivo: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e
- Maestro BF16 `v1`: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Maestro BF16 `v2`: https://huggingface.co/scoltzero/Qwen4-35B-A3B-DFlash2-v2
- Base upstream: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio legacy: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8
