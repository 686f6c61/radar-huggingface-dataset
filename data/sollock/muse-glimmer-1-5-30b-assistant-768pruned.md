# Sollock/Muse-Glimmer-1.5-30B-assistant-768Pruned

## Resumen

Muse-Glimmer-1.5-30B-assistant-768Pruned es un borrador (drafter) de decodificacion especulativa DFlash 2 publicado por el usuario Sollock, derivado de `meta-models/Muse-Glimmer-1.5-30B-assistant`. No es un modelo de lenguaje autonomo: se usa junto al modelo objetivo congelado de 30B, que verifica cada token emitido, por lo que la calidad de salida no se degrada. Su funcion es acelerar la inferencia reduciendo el numero de pasos de verificacion del modelo grande.

El artefacto es un recorte agresivo del drafter oficial: se ha podado el 96,2% del ancho de las MLP SwiGLU (`intermediate_size` de 19968 a 768), pasando de 2,77B a 855M parametros (0,85B) y de 5,16 GiB en BF16 a 1,59 GiB. El modelo se destila en aproximadamente 87 minutos sobre una H200 y se exporta a GGUF empaquetado nativo con lineales densos en `Q4_0`, `CandidateSelector` en `Q8_0` y normas/conv bases en `F32`, con un tamano final de 510 MiB.

La relevancia practica es el ahorro de VRAM: frente al drafter oficial, reduce el consumo adicional en una RTX 3090 con contexto de 131k de +1,95 GiB a +0,80 GiB (1,15 GiB menos), manteniendo una aceleracion de 1,5x a 1,67x sobre la decodificacion sin especulacion en el benchmark del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash 2 drafter (modelo auxiliar de decodificacion especulativa) sobre transformer; lee hidden states de 5 capas del objetivo (L1, L13, L25, L37, L49) y comparte su `lm_head` |
| Parametros totales | 855.231.744 (0,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como drafter; el contexto lo fija el modelo objetivo (benchmark con `--ctx 131072`) |
| Tipos de cuantizacion | GGUF `Q4_0` (lineales densos) + `Q8_0` (`CandidateSelector`) + `F32` (normas y conv bases); BF16 disponible en `model.safetensors` (1,59 GiB) |
| Idiomas soportados | no disponible (heredados del modelo objetivo) |
| Licencia | no disponible |
| Formato de pesos | GGUF (510,07 MiB) y safetensors (BF16, 1,59 GiB) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash 2 que no genera la respuesta final, sino candidatos que el modelo objetivo de 30B verifica en paralelo. A diferencia de un drafter clasico, lee directamente hidden states de cinco capas del objetivo con un patron de 5 taps (`L1, L13, L25, L37, L49`) y reutiliza el `lm_head` del modelo grande, lo que reduce drasticamente los parametros necesarios. Incluye dos codebooks `CandidateSelector` de rango 256 que seleccionan candidatos durante el barrido especulativo.

La innovacion central es la poda de las cinco MLP SwiGLU, que concentraban el 71,9% (3,71 GiB en BF16) del drafter oficial: se reduce su ancho de 19968 a 768 (96,2%), eliminando 3,57 GiB de pesos BF16. El modelo se destilo en unos 87 minutos en 1x H200 y conserva las 81/81 claves de tensor estandar sin kernels personalizados. El autor advierte que, al re-cuantizar desde BF16, el `CandidateSelector` debe mantenerse en `Q8_0` o BF16: cuantizarlo a `Q4_0` multiplica por 16 el RMSE del codebook y pierde un 11,7% de reduccion de barrido a cambio de solo ~49 MiB.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa en modo greedy (`T=0.0`) y con muestreo (`T=0.7`).
- Aceleracion de decodificacion del modelo objetivo `Muse-Glimmer-1.5-30B` en dominios de codigo, matematicas/SQL, chat/Q&A y creativo.
- Integracion con el runtime `strata-glimmer` mediante los flags `--draft`, `--draft-k` y `--host-selector`.
- Reduccion del ancho de verificacion del objetivo (de 16 a 9 tokens con `--draft-k 8`).
- Soporte de cuantizacion selectiva por componente (lineales en `Q4_0`, selector en `Q8_0`).
- No es un modelo autonomo: no genera respuestas por si solo ni tiene capacidades de vision, audio o tool calling propias; estas dependen del modelo objetivo.

## Casos de uso

- Servicio de chat de baja latencia en GPU de consumo: en una RTX 3090 con el objetivo de 30B en `Q4_K` y contexto de 131k, el drafter eleva la decodificacion de 45,4 a 75,7 tok/s con muestreo (`T=0.7`), un 1,67x, con solo +0,80 GiB de VRAM adicional.
- Generacion de codigo asistida en produccion: el benchmark del autor reporta 1,66x en prompts de codigo a `T=0.7` (75,2 tok/s) y hasta 2,04x a `T=0.0` (100,0 tok/s), adecuado para autocompletado y generacion de funciones en IDE o pipelines.
- Razonamiento matematico y consultas SQL: es el dominio con mayor ganancia (3,09x a `T=0.7`, 141,7 tok/s; 2,44x a `T=0.0`), util para asistentes de analisis de datos y resolucion de problemas paso a paso.
- Despliegue en equipos con VRAM ajustada: frente al drafter oficial, ahorra 1,15 GiB en RTX 3090, lo que permite mantener el 30B completo en GPU con contexto largo sin recurrir a offload de capas.
- Evaluacion comparativa de borradores especulativos: el repo incluye scripts de entrenamiento, exportador GGUF y JSON de benchmarks, util para reproducir el head-to-head frente al drafter denso oficial en splits externos (HumanEval, GSM8K, MiniPile, UltraChat, OASST2).
- Ajuste de hiperparametros de especulacion: permite barrer `--draft-k` (8 frente a 15) y `--host-selector` para equilibrar throughput y huella de VRAM segun la GPU disponible.
- Re-cuantizacion controlada: sirve como referencia para estudiar la sensibilidad a cuantizacion del selector y de los lineales (tabla de `bf16 → Q8 → Q4 → Q3 → Q2`).

## Benchmarks y rendimiento

Benchmark nativo en `strata-glimmer` sobre RTX 3090 24 GiB con `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`, `--ctx 131072`, 8 prompts, `max_tokens=256`:

| Config | `--draft-k` | Temp | Decode agregado | Speedup | Avg Acc / Sweep | VRAM `nvidia-smi` |
|---|---:|---:|---:|---:|---:|---:|
| Baseline (DFlash OFF) | — | 0.0 | 49,6 tok/s | 1,00x | 0,00 | 16.104 MiB |
| Pruned768 ON | 15 | 0.0 | 74,6 tok/s | 1,50x | 1,50 | 16.964 MiB |
| Pruned768 ON | 8 | 0.0 | 77,3 tok/s | 1,56x | 1,44 | 16.956 MiB |
| Baseline (DFlash OFF, serve) | — | 0.7 | 45,4 tok/s | 1,00x | 0,00 | 16.104 MiB |
| Pruned768 ON (muestreo) | 15 | 0.7 | 75,7 tok/s | 1,67x | 1,39 | 16.964 MiB |

Speedups por prompt a `T=0.7`: matematicas 3,09x (141,7 tok/s), codigo 1,66x (75,2 tok/s), creativo 1,45x (66,2 tok/s), chat 1,29x (57,5 tok/s), sin regresiones. A `T=0.0` con `k=8`: hasta 2,44x en matematicas (123,9 tok/s) y 2,04x en codigo (100,0 tok/s).

Comparativa controlada frente al drafter denso oficial (1x H200 NVL, PyTorch eager, 60 prompts x 128 tokens, `T ∈ {0.0, 0.7}`):

| Metrica | Denso oficial (19968) | Pruned 768 | Retenido |
|---|---:|---:|---:|
| Reduccion de barrido del objetivo (media 5 dominios) | 3,323x | 2,861x | 86,1% |
| Speedup wall en PyTorch eager (media 5 dominios) | 1,957x | 1,681x | 85,9% |
| Regresiones wall (< 1,0x) | 0 / 10 | 0 / 10 | — |

Sensibilidad a cuantizacion simulada (`bf16 → Q8 → Q4 → Q3 → Q2`, 5 splits externos):

| Precision | Tamano empaquetado est. | Sweep cut medio | vs BF16 | Acc media | Acc vs BF16 |
|---|---:|---:|---:|---:|---:|
| `bf16` referencia | 1.631 MiB | 3,043x | 100,0% | 2,061 | 100,0% |
| `Q8_0` todo | ~867 MiB | 2,974x | 97,7% | 1,991 | 96,6% |
| `Q4_0` lineales + `Q8_0` selector (este GGUF) | 510 MiB | 2,915x–2,942x | 95,8% | 1,931–1,957 | 93,7% |
| `Q3_0` lineales + `Q8_0` selector | 419 MiB | 2,866x | 94,2% | 1,882 | 91,3% |
| `Q4_0` lineales + `Q4_0` selector | ~461 MiB | 2,560x | 84,1% | 1,575 | 76,4% |

## Requisitos de hardware

- VRAM del drafter: 510,07 MiB en GGUF (`Q4_0` + `Q8_0` selector) o 1,59 GiB en BF16.
- VRAM adicional medida en RTX 3090 con `ctx=131k`: +0,80 GiB (15,94 GiB totales frente a 15,14 GiB sin drafter); el drafter oficial consume +1,95 GiB.
- VRAM del objetivo: el modelo de 30B en `INT4-Q4_K` ocupa 15,14 GiB en RTX 3090 con contexto de 131k; el conjunto cabe en 24 GiB.
- GPU probadas: RTX 3090 24 GiB (benchmark nativo) y H200 NVL (comparativa controlada). Otras GPU no estan documentadas.
- Opcion para reducir VRAM: `--host-selector 1` mueve los dos codebooks `CandidateSelector` (~197 MiB en BF16 sin empaquetar) a RAM del sistema.
- Despliegue: runtime `strata-glimmer` con `--draft`, `--draft-k` y `--host-selector`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 74,6–77,3 tok/s a `T=0.0` y 75,7 tok/s a `T=0.7` en RTX 3090 con el objetivo de 30B; latencia por token no desglosada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano BF16 | Tamano GGUF | VRAM extra (RTX 3090, ctx 131k) | Speedup medido | Licencia |
|---|---:|---:|---:|---:|---:|---|
| DFlash 2 oficial (`intermediate_size=19968`) | 2,77B | 5,16 GiB | ~1,50 GiB | +1,95 GiB | referencia (1,957x eager) | no disponible |
| **Este modelo (Pruned 768)** | **0,85B** | **1,59 GiB** | **510,07 MiB** | **+0,80 GiB** | **1,681x eager / 1,67x nativo** | **no disponible** |
| Sin drafter (solo objetivo) | — | — | — | 0 GiB | 1,00x | — |

No se dispone de datos de otros borradores especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere `meta-models/Muse-Glimmer-1.5-30B` como objetivo y el runtime `strata-glimmer`; no puede usarse con vLLM, llama.cpp u Ollama segun la documentacion disponible.
- Licencia no disponible: no se puede confirmar si permite uso comercial; el modelo base tampoco declara licencia en la informacion proporcionada.
- Idiomas no disponibles: las capacidades multilingues dependen del objetivo y no estan verificadas para el drafter.
- Rendimiento inferior al drafter oficial: retiene el 86,1% de reduccion de barrido y el 85,9% de speedup wall en la comparativa controlada, con una perdida de ~1,5 puntos de aceptacion media.
- Sensibilidad del selector: cuantizar `CandidateSelector` a `Q4_0` provoca un cliff de rendimiento (RMSE 16x, -11,7% de sweep, -23,6% de aceptacion).
- Riesgo de alucinacion: no aplica de forma directa porque el objetivo verifica cada token, pero la calidad final depende del modelo de 30B y de su propia cuantizacion.
- Contexto: la ventana efectiva la determina el objetivo (131k en el benchmark); no hay datos propios del drafter.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte limitados.
- La model card indica que el modelo esta "Verified on" (texto truncado en la informacion disponible); no se detalla el alcance de la verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/Sollock/Muse-Glimmer-1.5-30B-assistant-768Pruned
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio con codigo, scripts de entrenamiento, exportador GGUF y JSON de benchmarks: https://github.com/Sollockk/dflash2-prune
