# scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2

## Resumen

`scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2` es un modelo borrador (draft model) de decodificacion especulativa para Apple Silicon, empaquetado en formato `.miv` v2.1 con cuantizacion Q8 y disenado para funcionar junto a `Qwen4-35B-A3B-MIVFP4e` dentro del runtime `ninfer-metal` (`miv`). No es un modelo de lenguaje autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica, acelerando la generacion sin alterar la distribucion de salida del objetivo (`KL == 0`, integridad verificada con Passkey 9/9 y SHA-256 identico en dos ejecuciones en frio con T=0).

El artefacto deriva de una cadena de ajuste fino: parte de `RadixArk/Qwen4-35B-A3B-Dflash2`, pasa por `incoai/Qwen4-35B-A3B-DFlash2` y por el checkpoint madre BF16 autodestilado `scoltzero/Qwen4-35B-A3B-DFlash2-v2` (Stage 9C), entrenado sobre 30.000 trayectorias nativas de razonamiento (etiquetas think), codigo y llamadas a herramientas generadas por el propio `Qwen4-35B-A3B-MIVFP4e`. El empaquetado es sin perdida (SQNR de 45,188 dB, 0 objetos FWHT64) y ocupa unos 524 MiB en disco.

Su relevancia es practica: permite decodificacion especulativa con arbol hibrido de 16 filas y `DraftAhead` sobre hardware Apple M5 Ultra con memoria unificada, alcanzando 428,37 tok/s en tareas de codigo y matematicas y 478,1 tok/s en modo determinista. La arquitectura del draft son 5 capas GQA causales con `block_size = 8`, ventana deslizante de 2048 y selector de rango 256 con top-k 16, reutilizando `embed_tokens` y `lm_head` congelados del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de decodificacion especulativa DFlash2: 5 capas GQA causales (`is_causal = true`), ventana deslizante de 2048, `block_size = 8`, selector de rango 256 con top-k 16, `embed_tokens` y `lm_head` congelados del objetivo |
| Parametros totales | No disponible (el repo ocupa 0,5 GB; el contenedor `.miv` mide 549.538.304 bytes, ~524 MiB) |
| Parametros activos | No disponible (no se indica que el draft sea MoE; el modelo objetivo asociado es 35B-A3B) |
| Longitud de contexto | No disponible para el draft; el ejemplo de despliegue configura `--max-context 262144` en el servidor con el modelo objetivo |
| Tipos de cuantizacion | Q8 en contenedor `.miv` v2.1 NAX pre-tiled: 36 objetos `oq_affine_q8_g64_bf16_v1` en `oq_nax_lane_g64_v2` y 45 objetos `direct_bf16_v1`; `effective_bpw = 8.5`; SQNR agregado de 45,188 dB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.miv` v2.1 (contenedor propietario de `ninfer-metal`), pre-tiled para NAX; SHA-256 de `model.miv`: `f73919e41e2bbe984a67e178915c070d80a9d9ed12bfaf3287200d7ff69a176d` |

## Arquitectura y entrenamiento

El draft sigue el contrato SpecForge / DFlash2: cinco capas de atencion GQA causales con ventana deslizante de 2048 tokens y tamano de bloque de 8, que leen caracteristicas de las capas objetivo `[19, 23, 27, 31, 35]` (en la numeracion de SpecForge `L_i + 1`, correspondientes a las capas reales post-PLE `attn_hc_read` `[20, 24, 28, 32, 36]`). Incorpora un selector con `selector_rank = 256` y `selector_top_k = 16`, y comparte con el modelo objetivo los embeddings de entrada y la cabeza de salida (`embed_tokens` y `lm_head` congelados). El empaquetado Q8 se realiza sin perdida desde el checkpoint BF16 madre, con `fwht64_objects = 0` y `spinquant_r1_applied = false`.

El entrenamiento parte de `RadixArk/Qwen4-35B-A3B-Dflash2` (SpecForge) y pasa por `incoai/Qwen4-35B-A3B-DFlash2` antes de llegar al checkpoint madre autodestilado `scoltzero/Qwen4-35B-A3B-DFlash2-v2` (Stage 9C). Este ultimo se ajusto sobre 30.000 trayectorias nativas generadas por `Qwen4-35B-A3B-MIVFP4e`, cubriendo razonamiento con etiquetas think, codigo y flujos de llamada a herramientas. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Decodificacion especulativa para el modelo objetivo `Qwen4-35B-A3B-MIVFP4e`: propone tokens candidatos que el objetivo verifica, manteniendo la distribucion de salida 100% sin perdidas (`KL == 0`).
- Arbol hibrido de 16 filas con `DraftAhead` para generar multiples candidatos por paso de verificacion.
- Aceleracion verificada en tareas de codigo y matematicas (428,37 tok/s), razonamiento extendido (290,9 tok/s de media global) y flujos de llamadas a herramientas tipo Claude Code (11,35 s, 11/11 exitos).
- Modo determinista con T=0: 478,1 tok/s y copia de contexto de 16K por encima de 1015 tok/s.
- Soporte de lotes concurrentes: B=4 con 554,6 tok/s agregados (155,0 tok/s por flujo).
- Prefill de hasta 256K tokens a 10.151 tok/s.
- No es un modelo autonomo: no genera texto por si mismo ni soporta tool calling, agentes o capacidades multilingues de forma independiente; su comportamiento depende del modelo objetivo.

## Casos de uso

- Servidor de inferencia local en Apple Silicon: desplegar `Qwen4-35B-A3B-MIVFP4e` con este draft como companero por defecto en `ninfer-metal-serve` o `MIV.app`, reduciendo la latencia de decodificacion sin cambiar la salida del modelo objetivo.
- Asistentes de programacion en estacion de trabajo: con 428,37 tok/s en tareas de codigo y matematicas y TTFT de ~655 ms, el par objetivo-draft es adecuado para autocompletado y generacion de codigo interactiva sobre un M5 Ultra.
- Flujos de agentes con llamadas a herramientas: el rendimiento medido en el flujo de Claude Code (11,35 s para 11/11 tareas, p50 de 169,6 ms) lo hace apto para pipelines de agentes que encadenan tool calls.
- Razonamiento extendido con modo thinking: 290,9 tok/s de media global y 288,3 tok/s en razonamiento extendido permiten sesiones largas de analisis sin penalizacion excesiva de latencia.
- Procesamiento de contextos muy largos: prefill de 10.151 tok/s a 256K tokens y copia de 16K por encima de 1015 tok/s sirven para resumen y analisis de documentos extensos.
- Servicio multiusuario de baja concurrencia: con B=4 y 554,6 tok/s agregados, es viable atender a varios usuarios simultaneos en un solo equipo con memoria unificada.
- Evaluacion reproducible y benchmarking: el modo T=0 con SHA-256 bit-identico permite comparar configuraciones de cuantizacion y versiones del draft con resultados deterministas.

## Benchmarks y rendimiento

Mediciones verificadas en Apple M5 Ultra (80-GPU, 256 GiB) con `Qwen4-35B-A3B-MIVFP4e`, KV `affine4_g128` y `DFlash2-Q8-v2`:

| Metrica | Resultado | Notas |
|---|---|---|
| Integridad sin perdidas | Passkey 9/9, KL == 0 | SHA-256 bit-identico en 2x Cold T=0 (nothink y think) |
| W1 Codigo y matematicas | 428,37 tok/s | mediana 442,5; TTFT ~655 ms |
| W2 Thinking principal (temp=0.6) | 285,7 (ABAB) / 297,9 (H2H) | media de 4 tramos: th 289,5 / ans 292,7 / ovr 291,8; gap 14,8 ms |
| w2_extra razonamiento extendido | 290,9 ovr / 288,3 th | +11,6 tok/s frente a incoai-Q8 (275,7) |
| W3 flujo de herramientas Claude Code | 11,35 s (11/11) | p50 169,6 ms; 90,9% de aciertos L2/L3; gap 32,3 ms |
| W4 determinista T=0 / copia | 478,1 tok/s | 204,4 AR; copia de 16K >1015 tok/s |
| Decodificacion agregada Conc B=4 | 554,6 tok/s (155,0/s) | stack `ddcc06c8`: 555-590 tok/s |
| Prefill 4K / 32K / 70K / 256K | 12.251 / 11.527 / 10.903 / 10.151 tok/s | 64K: 11.105 tok/s |
| UMA residente / pico | 41,1-47,2 GiB en un flujo | pico B=4: 52,04 GiB |

Ganancias de longitud de aceptacion con trayectoria fija frente a `incoai-Q8`: Val150 th_AL 5,0388 -> 5,0987; ValLong60 th_AL 4,8891 -> 5,0102 (+0,1211); ValLong60 code_t00 5,1828 -> 5,2375; w1_rust AL_t00 4,167 -> 4,350; w2_raft 3,293 -> 3,446; zh_think 2,383 -> 2,450.

## Requisitos de hardware

- Memoria unificada (UMA) residente de 41,1 a 47,2 GiB en un flujo con el modelo objetivo y KV `affine4_g128`; pico de 52,04 GiB con B=4.
- Hardware de referencia: Apple M5 Ultra con 256 GiB de memoria unificada (configuracion de 80 GPU). El draft usa Metal 4 y extensiones NAX.
- El draft en si ocupa ~524 MiB (549.538.304 bytes), pero no funciona sin el modelo objetivo `Qwen4-35B-A3B-MIVFP4e` cargado.
- No hay datos de despliegue en GPU NVIDIA ni en consumer GPU de otra plataforma; el formato `.miv` es especifico de `ninfer-metal`.
- Opciones de despliegue: `ninfer-metal-serve` (con `--draft-dir`, `--spec-backend dflash2`, `--kv-dtype affine4_g128`, `--max-context 262144`) y `MIV.app`. El servidor autodescubre la carpeta si se coloca junto a `Qwen4-35B-A3B-MIVFP4e` con el nombre `Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2`.
- Throughput y latencia medidos: 428,37 tok/s en codigo y matematicas, 478,1 tok/s en T=0, 554,6 tok/s agregados con B=4, TTFT ~655 ms y prefill de 10.151-12.251 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2` | Draft Q8 para `ninfer-metal` | No disponible (~524 MiB en disco) | No disponible | 428,37 tok/s W1; +11,6 tok/s en razonamiento extendido frente a incoai-Q8 | Apache 2.0 |
| `incoai/Qwen4-35B-A3B-DFlash2` | Draft base | No disponible | No disponible | Referencia: 275,7 tok/s en w2_extra; longitudes de aceptacion inferiores | No disponible en la informacion proporcionada |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Draft original (SpecForge) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |
| `scoltzero/Qwen4-35B-A3B-DFlash2-v2` | Checkpoint madre BF16 autodestilado | No disponible | No disponible | Fuente del empaquetado Q8 (SQNR 45,188 dB) | No disponible en la informacion proporcionada |

No se dispone de datos comparativos frente a drafts de otras familias (por ejemplo, EAGLE o Medusa) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede usarse para generar texto sin `Qwen4-35B-A3B-MIVFP4e`; el campo `inference: false` de la model card lo confirma.
- Dependencia de runtime: el formato `.miv` v2.1 y las extensiones NAX/Metal 4 solo funcionan con `ninfer-metal` en Apple Silicon; no hay pesos en safetensors ni GGUF para vLLM, llama.cpp, Ollama o TGI.
- Los benchmarks estan medidos exclusivamente en Apple M5 Ultra con 256 GiB y 80 GPU; no hay datos de rendimiento en otros chips.
- El rendimiento depende de la compatibilidad con el modelo objetivo: las capas lectoras `[19, 23, 27, 31, 35]` y los `embed_tokens`/`lm_head` congelados estan ligados a `Qwen4-35B-A3B-MIVFP4e`.
- Riesgo de alucinacion: no aplica de forma directa porque la verificacion la realiza el modelo objetivo, pero una aceptacion excesiva de candidatos incorrectos degradaria la latencia; el autor reporta `KL == 0` en las pruebas realizadas.
- Idiomas soportados: no disponibles; hay una metrica aislada en `zh_think` (longitud de aceptacion 2,450), pero no se documenta cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero las dependencias upstream (`incoai/Qwen4-35B-A3B-DFlash2`, `RadixArk/Qwen4-35B-A3B-Dflash2`, `z-lab/dflash`) no tienen licencia detallada en la informacion disponible; conviene verificarlas antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion comunitaria amplia.
- El contenedor esta pre-tiled para NAX, lo que limita su portabilidad a otras arquitecturas o versiones de Metal.

## Enlaces

- Hugging Face: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2
- Modelo objetivo: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e
- Checkpoint madre BF16: https://huggingface.co/scoltzero/Qwen4-35B-A3B-DFlash2-v2
- Draft upstream intermedio: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Draft upstream original (SpecForge): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime: https://github.com/scoltzero/ninfer-metal
- Repositorio DFlash: https://github.com/z-lab/dflash
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
