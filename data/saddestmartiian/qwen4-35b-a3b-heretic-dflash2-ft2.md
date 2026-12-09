# saddestmartiian/Qwen4-35B-A3B-Heretic-DFlash2-ft2

## Resumen

Qwen4-35B-A3B-Heretic-DFlash2-ft2 es un modelo borrador (draft model) de decodificacion especulativa, no un modelo generativo autonomo. Lo publica el usuario saddestmartiian como complemento del modelo objetivo `Qwen4-35B-A3B-Heretic-GPTQ-NVFP4` (pack `.basalt` v0.7), y su funcion es acelerar la inferencia de dicho modelo mediante el mecanismo DFlash 2 implementado en el runtime `jesdga95/basalt`. Resuelve el coste de latencia de un modelo grande (35B totales, 3B activos, arquitectura MoE) en GPUs de consumo, proponiendo un borrador pequeno que propone tokens que el modelo objetivo verifica.

El checkpoint se distribuye en dos formatos: una seccion externa lista para cargar en Basalt (`dflash2-heretic-ft2.section`, 524 MiB) y un checkpoint estandar de Hugging Face en BF16 (`model.safetensors`, 754 MiB) con 5 capas causales GQA y 81 tensores. El dato real de safetensors reporta 395.158.784 parametros, coherente con un borrador ligero y no con los 35B del modelo base.

Es relevante porque demuestra una via practica de aceleracion lossless (sin perdida de distribucion) sobre un modelo cuantizado en NVFP4, con ganancias medidas de throughput y de tasa de aceptacion en una RTX 5090. Su utilidad esta acotada al ecosistema Basalt y al modelo objetivo concreto para el que fue destilado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador DFlash 2 (5 capas causales GQA, `DFlash2DraftModel`) con capas auxiliares del objetivo `[19, 23, 27, 31, 35]` |
| Parametros totales | 395.158.784 (segun safetensors) |
| Parametros activos | no aplica (el borrador no es MoE; el modelo objetivo es 35B-A3B) |
| Longitud de contexto | no disponible (el barrido de profundidad de pensamiento llega a 512K tokens en el objetivo) |
| Tipos de cuantizacion | BF16 para el checkpoint estandar; el modelo objetivo usa GPTQ-NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) y seccion propietaria `.section` para Basalt |

## Arquitectura y entrenamiento

El borrador es un transformer pequeno de 5 capas causales con atencion GQA, disenado para leer estados intermedios del modelo objetivo en las capas `[19, 23, 27, 31, 35]` y proponer tokens candidatos. Se entrena por autodestilacion sobre trazas de pensamiento del modelo objetivo `Qwen4-35B-A3B-Heretic-GPTQ-NVFP4`: 1,21M tokens de finalizacion y 1,50M filas de taps. El entrenamiento se realiza de forma nativa con `draw_temp=1.0` y una KL unaria con decaimiento por slot, con el objetivo de preservar la amplitud del selector de candidatos top-16.

La verificacion se apoya en muestreo de rechazo especulativo exacto (implementado en `basalt#1842`), lo que garantiza que la distribucion de salida del modelo objetivo se mantiene intacta: el autor reporta 24/24 coincidencias en modo greedy respecto al DFlash 2 de serie. El borrador no ha sido evaluado sobre el modelo base sin el ajuste Heretic, por lo que su tasa de aceptacion fuera de ese objetivo es desconocida.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre el modelo objetivo.
- Verificacion lossless mediante muestreo de rechazo exacto (distribucion del objetivo preservada).
- Integracion directa con el runtime Basalt mediante `--exp df2_section=PATH`.
- Carga como checkpoint estandar de Hugging Face (`DFlash2DraftModel`).
- Soporte de KV cache en int8 y modo vision dinamico en el runtime (segun configuracion de ejemplo).
- No es un modelo conversacional: no responde instrucciones por si mismo.
- No dispone de tool calling, agentes ni capacidades multilingues propias.

## Casos de uso

- Aceleracion de inferencia en produccion: cargar la seccion externa con `--exp df2_section` para reducir latencia del modelo objetivo sin reempaquetar el archivo `.basalt` de 34 GB.
- Despliegue en GPU de consumo: en una RTX 5090 el borrador anade cero VRAM adicional y cero sobrecoste de ronda (21.264 MiB en solitario), lo que permite servir el modelo 35B-A3B en una unica GPU.
- Razonamiento de contexto largo: el barrido de 1K a 512K tokens muestra un mantenimiento del throughput (669,1 tok/s a 1K, 383,9 tok/s a 512K), adecuado para tareas de pensamiento extendido.
- Generacion estructurada: el benchmark reporta 1.281 tok/s en modo estructurado, util para salidas JSON o formatos fijos en pipelines de datos.
- Redaccion de prosa a gran escala: 444 tok/s en modo prosa, apropiado para generacion de contenido por lotes.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible para medir tasa de aceptacion y throughput frente al borrador de serie.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Tasa de aceptacion (216 peticiones emparejadas, 3,6 sigma) | +0,118 ± 0,033 acc/rd (+3,8%) | Deriva de control 0,000 |
| Coincidencia greedy | 24/24 identicas | DFlash 2 de serie |
| Throughput conversacional (`basalt-bench`) | 608 tok/s (+8,4%) | 561 tok/s de serie |
| Throughput estructurado | 1.281 tok/s | no disponible |
| Throughput prosa | 444 tok/s | no disponible |
| Barrido 1K-512K (media) | 503,6 vs 479,4 tok/s (+5,05%) | 479,4 tok/s de serie |
| Profundidad 1K (mediana) | 669,1 tok/s | no disponible |
| Profundidad 128K | 501,3 tok/s | no disponible |
| Profundidad 256K | 449,4 tok/s (+4,1%) | no disponible |
| Profundidad 512K | 383,9 tok/s | no disponible |

Mediciones realizadas en RTX 5090 con Windows 11, `--kv int8 --vision dynamic`.

## Requisitos de hardware

- VRAM del borrador: sin incremento medible sobre el objetivo (21.264 MiB en solitario en la configuracion verificada).
- GPU verificada: RTX 5090 (Windows 11). No se han publicado pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, segun la verificacion del autor en RTX 5090.
- Despliegue: exclusivamente mediante el runtime Basalt, requiriendo `basalt#1844` para la carga de seccion externa.
- Throughput estimado: 608 tok/s conversacional, 1.281 tok/s estructurado, 444 tok/s prosa en la configuracion citada.
- Latencia: sin sobrecoste de ronda reportado; el borrador no anade tiempo adicional por ronda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-DFlash2-ft2 | 395M (borrador) | no disponible | Decodificacion especulativa DFlash 2 | Apache-2.0 | Hugging Face |
| DFlash 2 de serie (incluido en pack v0.7) | no disponible | no disponible | Decodificacion especulativa | Apache-2.0 | Incluido en Basalt |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | MoE generativo | Apache-2.0 | Hugging Face |

No se dispone de datos publicos de otros borradores comparables para este objetivo concreto.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo funciona como borrador de decodificacion especulativa dentro de Basalt.
- Destilado especificamente sobre `Qwen4-35B-A3B-Heretic-GPTQ-NVFP4`; su tasa de aceptacion sobre el `Qwen4-35B-A3B` de serie no ha sido evaluada.
- Requiere una version concreta del runtime (`basalt#1844`) y el pack `.basalt` v0.7; no es portable a otros motores de inferencia.
- El checkpoint esta marcado con `inference: false` en la model card, lo que refleja que no esta pensado para uso directo.
- Sin datos de sesgos, alucinacion o cobertura idiomatica propios; hereda las caracteristicas del modelo objetivo.
- Resultados medidos unicamente en RTX 5090 con Windows 11; el rendimiento en otras plataformas es desconocido.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia del runtime y del pack concreto condiciona su explotacion practica.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartiian/Qwen4-35B-A3B-Heretic-DFlash2-ft2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR Basalt #1844 (carga de seccion externa): https://github.com/jesdga95/basalt/pull/1844
- PR Basalt #1842 (muestreo de rechazo exacto): https://github.com/jesdga95/basalt/pull/1842
- PR Basalt #1843 (grafo CUDA DFlash 2 por lotes): https://github.com/jesdga95/basalt/pull/1843
