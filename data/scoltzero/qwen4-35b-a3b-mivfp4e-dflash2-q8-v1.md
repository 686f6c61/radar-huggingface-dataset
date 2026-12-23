# scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v1

## Resumen

`scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v1` es un modelo borrador (draft) companion para decodificacion especulativa, derivado de `incoai/Qwen4-35B-A3B-DFlash2` (a su vez fine-tune de `RadixArk/Qwen4-35B-A3B-Dflash2`). No es un modelo generativo autonomo: es un artefacto auxiliar disenado para acelerar la inferencia del modelo objetivo `scoltzero/Qwen4-35B-A3B-MIVFP4e` mediante el backend de decodificacion especulativa DFlash 2.

El artefacto se distribuye en formato propietario `model.miv` (524 MiB) y esta pre-tileado en cuantizacion Q8 (`oq_affine_q8_g64_bf16_v1` dentro del layout `oq_nax_lane_g64_v2`), pensado para ejecutarse con `ninfer-metal` (`miv`) sobre Apple Silicon de la serie M5 (`MTLGPUFamilyApple10+`). Su relevancia actual radica en que forma parte de un ecosistema emergente de aceleracion de inferencia local en Mac, con politicas de seleccion de borrador por carga de trabajo (`v1` frente a `v2` y `--draft-policy auto`).

El modelo declara licencia Apache 2.0 y un contrato tecnico concreto: `target_layer_ids: [19, 23, 27, 31, 35]`, `sliding_window: 2048`, `is_causal: true` y `spinquant_r1_applied: false`. La calidad de la cuantizacion se reporta con un SQNR de 45.188 dB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model para decodificacion especulativa DFlash 2 (transformer causal, `is_causal: true`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana deslizante de 2048 en el contrato) |
| Tipos de cuantizacion | Q8 pre-tileado: 36 capas `oq_affine_q8_g64_bf16_v1` en `oq_nax_lane_g64_v2` + 45 capas `direct_bf16_v1`; SQNR 45.188 dB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.miv` (formato propietario de `ninfer-metal`), 549.538.304 bytes / 524 MiB |

## Arquitectura y entrenamiento

El artefacto es un draft companion para decodificacion especulativa DFlash 2: un modelo auxiliar que propone tokens candidatos que el modelo objetivo (`Qwen4-35B-A3B-MIVFP4e`) verifica en paralelo, reduciendo el numero de pasos autoregresivos. El contrato tecnico indica `target_layer_ids: [19, 23, 27, 31, 35]`, es decir, el borrador se alinea con cinco capas concretas del modelo objetivo, y una `sliding_window` de 2048 tokens. No se especifica en la informacion disponible el numero de capas del propio borrador ni su dimension oculta.

El entrenamiento procede en cadena: `RadixArk/Qwen4-35B-A3B-Dflash2` como base, `incoai/Qwen4-35B-A3B-DFlash2` como fine-tune (fuente BF16 con SHA-256 `9b707b7f542bedc150929ccaa303f1d9a86214d9ea8dabdb24f09189373881a1`), y este repositorio como transcodificacion cuantizada a Q8. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es el empaquetado pre-tileado `oq_nax_lane_g64_v2` con `spinquant_r1_applied: false`, orientado a las unidades de matriz neuronal del Apple M5.

## Capacidades

- Decodificacion especulativa como borrador en el backend DFlash 2 de `ninfer-metal`.
- Seleccion por carga de trabajo: la variante `v1` (este repositorio) esta recomendada para coding y matematicas, modo no-think, copia determinista con `T=0` y concurrencia `B>=2`; la variante `v2` cubre `B=1` en modo thinking (`enable_thinking=true`).
- Politica dual `--draft-policy auto` para alternar entre `v1` y `v2` segun la carga.
- Flujo de tool-call (`W3`) con rendimiento empatado entre variantes (11,30 s frente a 11,35 s, ambos 11/11).
- Soporte multi-concurrencia (`Conc B=4` a 572,60 tok/s, +4,7 %).
- No es un modelo generativo autonomo: no se le puede pedir generacion de texto, vision, audio ni razonamiento por si mismo.

## Casos de uso

- Aceleracion de inferencia local en Mac M5: usar el borrador junto a `Qwen4-35B-A3B-MIVFP4e` con `--spec-backend dflash2` para elevar el throughput de decodificacion en un equipo de sobremesa Apple, sin GPU dedicada.
- Asistentes de coding en local: con `--draft-policy v1` y `T=0`, el borrador ofrece copia determinista y ganancias reportadas del +4,8 % (W1_SEEDED AL 4,5823) y +37,3 % (W4 AL 6,1021) en cargas de codigo y matematicas.
- Servicio multi-usuario en una estacion Mac: con concurrencia `B=4` el borrador aporta +4,7 % (572,60 tok/s), adecuado para un servidor de desarrollo compartido con `ninfer-metal-serve`.
- Pipelines de agentes con tool calling: el flujo `W3` mantiene 11/11 llamadas correctas con latencia de 11,30 s, valido para orquestacion de herramientas en local.
- Evaluacion de politicas de borrador: usar `v1` y `v2` con `--draft-policy auto` para comparar rendimiento por carga y decidir el despliegue optimo en un entorno M5.
- Despliegue de contexto largo: con `--max-context 262144` y `--kv-dtype affine4_g128`, el borrador acompana al modelo objetivo en ventanas de hasta 256K tokens para tareas de analisis de documentos extensos.

## Benchmarks y rendimiento

Datos reportados en la model card para la variante `v1` (este repositorio) frente a `v2`:

| Carga | v1 (este repo) | v2 | Diferencia |
|---|---|---|---|
| W1_SEEDED AL | 4,5823 | no disponible | +4,8 % |
| W4 AL | 6,1021 | no disponible | +37,3 % |
| Conc B=4 | 572,60 tok/s | no disponible | +4,7 % |
| W2_SEEDED AL | no disponible | 3,0274 | +4,4 % (a favor de v2) |
| W3 tool-call | 11,30 s, 11/11 | 11,35 s, 11/11 | empate |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon serie M5 (`MTLGPUFamilyApple10+`), segun la model card.
- VRAM: no disponible; el artefacto ocupa 524 MiB en disco y se ejecuta en memoria unificada del Mac.
- GPU recomendadas: Apple M5 o superior con familia GPU Apple10+; no se documenta soporte para A100, H100 ni RTX 4090.
- Consumer GPU: no aplica; el backend `ninfer-metal` (`miv`) es especifico de Metal y Apple Silicon.
- Despliegue: `ninfer-metal-serve` con `--spec-backend dflash2`, `--kv-dtype affine4_g128` y `--max-context 262144`; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 572,60 tok/s en concurrencia B=4 y 11,30 s en flujo de tool-call W3, segun la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Notas |
|---|---|---|---|---|
| `scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v1` (este) | Draft Q8 DFlash 2 | `model.miv` | Apache 2.0 | Recomendado para coding, no-think, T=0 y B>=2 |
| `scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2` | Draft Q8 DFlash 2 | `model.miv` | no disponible | Recomendado para B=1 thinking; +4,4 % en W2_SEEDED AL |
| `incoai/Qwen4-35B-A3B-DFlash2` | Draft BF16 maestro | safetensors | no disponible | Fuente BF16 de `v1` |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Draft BF16 base upstream | no disponible | no disponible | Base de la cadena de fine-tune |
| `scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8` | Transcodificacion legacy (RadixArk) | `model.miv` | no disponible | Preservado por enlaces historicos |

No se dispone de comparativas con borradores de otros ecosistemas (por ejemplo, draft models para vLLM o llama.cpp).

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador de decodificacion especulativa junto al modelo objetivo `Qwen4-35B-A3B-MIVFP4e` y el backend DFlash 2.
- Dependencia fuerte de hardware y software: requiere Apple M5 (`MTLGPUFamilyApple10+`) y `ninfer-metal` (`miv`); no es portable a CUDA ni a otros runtimes sin transcodificacion.
- Formato propietario `model.miv`: no compatible con safetensors, GGUF ni herramientas estandar del ecosistema Hugging Face.
- Cobertura de cargas limitada: la variante `v1` no es la recomendada para `B=1` en modo thinking (`v2` rinde mejor ahi, +4,4 % en W2).
- Repositorio con muy baja traccion (40 descargas, 0 likes) y creado el 2026-12-19: ecosistema joven, con riesgo de cambios de contrato en el backend.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue del borrador.
- Riesgo de alucinacion y sesgos: no evaluables a partir de la informacion disponible, al no ser un modelo generativo autonomo.
- Licencia Apache 2.0 declarada, pero los modelos upstream (`incoai`, `RadixArk`) no detallan su licencia en la informacion disponible; conviene verificar antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v1
- Modelo objetivo: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e
- Variante v2: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2
- Fuente BF16 v1: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Base upstream: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Maestro BF16 v2: https://huggingface.co/scoltzero/Qwen4-35B-A3B-DFlash2-v2
- Repositorio legacy: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8
