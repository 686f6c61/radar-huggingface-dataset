# s1mply-parad0x1cal/Qwen4-35B-A3B-IDP-PDX

## Resumen

Qwen4-35B-A3B-IDP-PDX es un contenedor de pesos cuantizados en formato propietario `.pdx v2` para el modelo base Qwen/Qwen4-35B-A3B de Alibaba Cloud, publicado por el usuario s1mply-parad0x1cal bajo licencia Apache 2.0. No es un checkpoint de Hugging Face Transformers ni un GGUF: requiere el runtime `paradox-run` (version >= 0.5.1, y >= 0.5.3 para las funciones Q4, demand-paged y VRAM) del proyecto Paradox Engine, un motor de inferencia alternativo orientado a comprimir modelos MoE grandes para ejecutarlos en GPUs de consumo.

El paquete combina una arena estatica `.pdx v2` de 12.418.711.552 bytes (2,77 bits por peso, 64K de contexto) con dos sidecars `.pdxe` de tipo "Layer-1 Engram" (160.003.584 x 128) en precision Q6 (16,64 GB) y Q4 (11,52 GB). El objetivo es ejecutar un modelo de 35B parametros totales y 3B activos (MoE) con 64K de contexto en GPUs de 16 GiB o 24 GiB de VRAM, algo que el autor documenta como inviable con `llama.cpp` en cuantizacion IQ3_XXS.

Su relevancia radica en que demuestra una via de despliegue de modelos MoE grandes con memoria muy restringida, con telemetria de rendimiento y calidad publicada (WikiText-2 PPL, HumanEval, GSM8K, ToolUse-24) y verificacion especulativa `Hot K=6` que preserva la distribucion objetivo del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4-35B-A3B (transformer con mezcla de expertos; detalles internos no disponibles) |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | `.pdx v2` IDP-Trellis a 2,77-3,12 bpw; sidecar Engram en Q6 (104 B/row) y Q4 (72 B/row) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pdx v2` (arena estatica de 12,42 GB) + `.pdxe` (sidecar Engram); NO es GGUF, safetensors ni checkpoint Transformers/vLLM |
| Tamano del repo | 40,6 GB |
| Biblioteca de inferencia | `paradox-engine` (runtime `paradox-run` >= 0.5.1; >= 0.5.3 para Q4, demand-paged y VRAM) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento

El modelo es un fine-tune/cuantizacion del checkpoint Qwen/Qwen4-35B-A3B, una arquitectura MoE con 35B parametros totales y 3B activos. La informacion disponible no detalla la arquitectura interna del transformer base, los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; solo se indica que deriva del modelo Qwen4-35B-A3B publicado por el equipo Qwen de Alibaba Cloud.

La innovacion tecnica del paquete reside en el formato `.pdx v2` de Paradox Engine: compresion ahead-of-time "IDP-Trellis" a 2,77-3,12 bits por peso, con una arena estatica de 64K de contexto, y un sidecar "Layer-1 Engram" (160.003.584 x 128) en dos precisiones (Q6 y Q4). El autor advierte que esta compresion es con perdida respecto al checkpoint BF16 a 16,00 bpw; el termino "lossless" se refiere unicamente a la verificacion especulativa `Hot K=6` (paridad exacta con el objetivo greedy y estocastico frente a `K=0`) y a la transcodificacion `.pdx v1 -> v2`. El runtime incluye decodificacion especulativa con verificacion `Hot K=6`, reutilizacion de prefijo QSA/GDN (>= 99,1%) y modos de sidecar `PDXE_HOST_Q6`, `PDXE_HOST_Q4`, `--pdxe-demand-paged` y `--pdxe-vram`.

## Capacidades

- Generacion de texto autoregresiva con ventana de 65.536 tokens.
- Razonamiento en dos modos: "thinking" (temperatura T=1.0) y "non-thinking" (T=0.7), con rendimiento estocastico distinto documentado.
- Generacion de codigo: HumanEval pass@1 de 90,24% (Q6) y 90,85% (Q4) en modo no-think.
- Matematicas: GSM8K exact match de 100,00% (Q6) y 98,00% (Q4) en test[0:100], modo no-think.
- Tool calling / function calling: benchmark ToolUse-24 con 18 llamadas y 6 abstenciones, 95,83% (Q6) y 100,00% (Q4).
- Razonamiento agente multi-paso: cubierto por ToolUse-24 y la reutilizacion de prefijo QSA/GDN.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.
- Verificacion especulativa `Hot K=6` con paridad de distribucion objetivo.

## Casos de uso

- Atencion al cliente automatizada: con 65.536 tokens de contexto y tool calling verificado (ToolUse-24 al 95-100%), el modelo puede gestionar conversaciones multi-turno largas e invocar APIs de consulta de pedidos o tickets en un servidor `paradox-run --serve`.
- Generacion de codigo en produccion: HumanEval pass@1 superior al 90% y soporte de function calling permiten integrarlo en pipelines de CI/CD para autocompletar, revisar o generar tests, siempre que el entorno soporte el runtime `paradox-run` en lugar de vLLM.
- Resolucion de problemas matematicos: GSM8K al 98-100% en modo no-think lo hace adecuado para tutoria o verificacion de calculos en entornos educativos, con la salvedad de que el benchmark es de 100 ejercicios.
- Agentes autonomos con herramientas: el benchmark ToolUse-24 (llamadas y abstenciones) y la reutilizacion de prefijo QSA/GDN (>= 99,1%) favorecen flujos multi-paso con contexto largo en los que se reutiliza el mismo prefijo entre llamadas.
- Despliegue en hardware de consumo: la arena de 13,68 GB cabe en GPUs de 16 GiB (RX 6900 XT, GTX 1070 FE) y el sidecar Q4 permite 100% en VRAM en GPUs de 24 GiB (RTX 3090/4090, RX 7900 XTX) con 0 B de transferencia H2D, habilitando asistentes locales de 64K de contexto.
- Servidores de bajo consumo: el worker residente `--serve --coexist` baja a 4,894 W en reposo en GTX 1070 FE con drivers NVIDIA 580.196.07, util para nodos de inferencia siempre encendidos.
- Analisis de documentos largos: 64K de contexto permiten resumir o extraer informacion de contratos, informes o codebases completos en una sola pasada, en modo thinking o non-thinking segun la precision requerida.
- Entornos WSL2 o con poca RAM: el modo `--pdxe-demand-paged` admite hosts con >= 512 MiB de `MemAvailable` para 16 GB de RAM, facilitando pruebas en portatiles.

## Benchmarks y rendimiento

Rendimiento medido en RX 6900 XT (16 GiB):

| Contexto | pp512 | Greedy K=0 | Hot K=6 Greedy | Energia Hot K=6 | Estocastico 64K --serve |
|---:|---:|---:|---:|---:|---|
| 4.096 | 543,84 tok/s | 84,32 tok/s | 127,06 tok/s | 1,5371 J/tok | Thinking (T=1.0): 174,26 tok/s |
| 32.768 | 534,87 tok/s | 82,07 tok/s | 123,58 tok/s | 1,5958 J/tok | Non-Thinking (T=0.7): 241,6 tok/s |
| 65.536 | 523,53 tok/s | 79,54 tok/s | 148,89 tok/s | 1,3398 J/tok | >= 99,1% reutilizacion QSA/GDN |

Calidad y fidelidad de compresion:

| Metrica | .pdx v2 + Q6 | .pdx v2 + Q4 | llama.cpp UD-IQ3_XXS |
|---|---:|---:|---:|
| 64K all-GPU en 16 GiB VRAM | Si (13,68 GB arena, 0 GTT) | Si (13,68 GB arena, 0 GTT) | No (OOM; ~31 tok/s con n_cpu_moe=8..14) |
| 24 GiB GPU 100% VRAM (0 B H2D) | Requiere >= 32 GiB (28,24 GiB arena) | Si (23,47 GiB arena) | No (55,36 GB total) |
| KL(BF16 || Model) sellado 16.384 tok | 0,00050 mediana / 0,05954 media | +0,00115 nats NLL vs Q6 | 0,03966 media nats |
| WikiText-2 PPL (ctx=512) | 7,7901 (7,7850 conv. llama.cpp) | 7,7991 (7,7942 conv. llama.cpp) | No disponible |
| HumanEval pass@1 (164/164, T=0, no-think) | 90,24% (148/164 @ 138,2 tok/s) | 90,85% (149/164 @ 138,9 tok/s) | No disponible |
| GSM8K test[0:100] exact match (T=0, no-think) | 100,00% (100/100 @ 120,2 tok/s) | 98,00% (98/100 @ 125,9 tok/s) | No disponible |
| ToolUse-24 (18 llamadas + 6 abstenciones) | 95,83% (23/24) | 100,00% (24/24) | No disponible |

## Requisitos de hardware

- VRAM para inferencia: arena estatica de 13,68 GB para 64K de contexto; el sidecar Engram Q6 (16,64 GB) se aloja en host con >= 18,5 GiB de `MemAvailable` en modo `host`, o requiere una arena GPU de 28,24 GiB en modo `--pdxe-vram` (GPUs >= 32 GiB).
- Sidecar Q4 (11,52 GB): reduce el requisito de host a >= 12,48 GiB de `MemAvailable`, admite `--pdxe-demand-paged` con >= 512 MiB para hosts de 16 GB de RAM o WSL2, y cabe 100% en VRAM con una arena de 23,47 GiB en GPUs de 24 GiB.
- GPUs recomendadas: RX 6900 XT (16 GiB, referencia de benchmarks), RTX 3090/4090 y RX 7900 XTX (24 GiB, 100% VRAM con Q4), GTX 1070 FE (sm_61, 5,17 GiB de arena en modo coexist), GPUs >= 32 GiB para Q6 en VRAM.
- Cabe en GPU de consumo: si, en 16 GiB con Q6 en host y en 24 GiB con Q4 totalmente en VRAM.
- Opciones de despliegue: exclusivamente `paradox-run --serve` (modos `--coexist`, `--pdxe-mode auto`, `--pdxe-demand-paged`, `--pdxe-vram`). No es compatible con llama.cpp, Ollama, LM Studio, Transformers ni vLLM.
- Throughput: pp512 de 523-544 tok/s; generacion greedy K=0 de 79-84 tok/s; Hot K=6 de 123-149 tok/s; estocastico 64K de hasta 241,6 tok/s en non-thinking.
- Consumo en reposo: 4,894 W en GTX 1070 FE con driver NVIDIA 580.196.07 tras 23,02 s de bajada P2->P5->P8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-IDP-PDX (este) | 35B totales / 3B activos | 65.536 | `.pdx v2` + `.pdxe`, `paradox-run` | Apache 2.0 | Hugging Face, repo de 40,6 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Checkpoint Transformers/vLLM | Apache 2.0 | Hugging Face |
| Mismo modelo en llama.cpp UD-IQ3_XXS | 35B totales / 3B activos | 64K | GGUF, llama.cpp | Apache 2.0 | Requiere 55,36 GB; OOM en 16 GiB, ~31 tok/s con offload de expertos a CPU |

No se dispone de datos comparativos frente a otros modelos de la misma categoria distintos del modelo base y de la cuantizacion IQ3_XXS de llama.cpp citada por el autor.

## Limitaciones y advertencias

- La compresion IDP-Trellis a 2,77-3,12 bpw es con perdida respecto al BF16 a 16,00 bpw; el autor lo advierte explicitamente.
- El formato `.pdx v2` solo es ejecutable con `paradox-run` >= 0.5.1 (>= 0.5.3 para Q4, demand-paged y VRAM); no funciona en llama.cpp, Ollama, LM Studio, Transformers ni vLLM.
- El sidecar Q4 introduce +0,00115 nats de NLL frente a Q6 y +0,0090 de PPL en WikiText-2, con GSM8K cayendo de 100% a 98% en la muestra evaluada.
- Los benchmarks de calidad se han medido en muestras pequenas (GSM8K test[0:100], ToolUse-24 con 24 casos, HumanEval 164 problemas); no hay evaluaciones a gran escala ni en otros idiomas.
- No hay informacion sobre sesgos, idiomas soportados, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de alucinacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual, no el equipo Qwen; conviene verificar integridad con `SHA256SUMS` y `paradox-probe` antes de usarlo en produccion.
- El rendimiento depende del driver y de la GPU: en drivers NVIDIA 590+ con Ada/Blackwell puede requerirse `CUDA_DISABLE_PERF_BOOST=1 CUDA_DROP_TO_IDLE=1000` para alcanzar el estado de reposo P8.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir tambien sus propios terminos y atribuciones (ver `LICENSE` y `NOTICE`).

## Enlaces

- Hugging Face: https://huggingface.co/s1mply-parad0x1cal/Qwen4-35B-A3B-IDP-PDX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Paradox Engine: https://github.com/s1mply-parad0x1cal/paradox-engine
- Metodologia de evaluacion de calidad: https://github.com/s1mply-parad0x1cal/paradox-engine/blob/main/docs/quality-evaluation.md
- Ajuste de consumo en reposo: https://github.com/s1mply-parad0x1cal/paradox-engine/blob/main/docs/power-tuning.md
