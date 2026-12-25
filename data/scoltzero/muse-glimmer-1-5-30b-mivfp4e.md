# scoltzero/Muse-Glimmer-1.5-30B-MIVFP4e

## Resumen

Muse-Glimmer-1.5-30B-MIVFP4e es un checkpoint cuantizado del modelo denso `meta-models/Muse-Glimmer-1.5-30B` (30,5B parametros, 52 capas, contexto nativo de 1M tokens), preparado por el autor scoltzero para su motor de inferencia `ninfer-metal`, escrito en C++20/Objective-C++ sobre Metal 4 y disenado en exclusiva para Apple Silicon M5 o superior (NAX, Compute ICB, sin runtime de Python ni MLX).

El artefacto emplea el formato propietario MIVFP4e, una cuantizacion de 4,75 bits por peso efectivos que combina objetos FP4 gaussianos con rotacion FWHT-64, proteccion Q8 en las proyecciones `k_proj`/`v_proj` y una torre de vision VLM mantenida en BF16 sin perdida. El resultado es un unico fichero `model.miv` de 18,99 GiB (20.385.011.712 bytes) con 30,47 dB de SQNR agregado, pensado para ejecutarse en una M5 Ultra con memoria unificada.

Su relevancia radica en que demuestra inferencia local de un VLM de 30B con ventana de 1M tokens en hardware de consumo de Apple, con decodificacion especulativa mediante un borrador DFlash2 companion, soporte de tool calling con canal de razonamiento ATEM y velocidades verificadas de hasta 2.501 tok/s en prefill a 32K y 328-516 tok/s en decodificacion segun longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida: 52 capas (39 SWA-2048 + 13 Global NoPE), hidden_size=6656, head_dim=128, GQA=16, Sandwich CenteredRMSNorm, ATEM channelized reasoning, torre de vision VLM |
| Parametros totales | 30,5B (modelo base denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens nativo (verificado hasta 262K con 89,51 GiB de pico UMA) |
| Tipos de cuantizacion | MIVFP4e (4,75 bpw efectivos totales; 4,56 bpw en el tronco de texto), con objetos `mivfp4_gauss_g64_s16_v1`, `oq_affine_q8_g64_bf16_v1`, `oq_affine_q4_g64_bf16_v1` y `direct_bf16_v1` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.miv` v2 (NAX pre-tiled, unico `model.miv` de 18,99 GiB; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30,5B parametros y 52 capas que alterna 39 capas con sliding-window attention de 2048 tokens y 13 capas globales sin positional encoding (NoPE). Usa GQA con 16 grupos de cabezas, dimension de cabeza de 128 y normalizacion Sandwich CenteredRMSNorm. Sobre esa arquitectura, el autor aplica el esquema de razonamiento ATEM con canales (`to=self` antes de `to=user`) controlados por el parametro `reasoning_effort` del chat template.

La cuantizacion MIVFP4e descompone el modelo en 1.436 objetos: 304 matrices FP4 con rotacion FWHT-64 (416 objetos rotados en total), 113 matrices Q8 afin (104 de ellas protegen `k_proj` y `v_proj`), 1 matriz Q4 y 1.018 pesos en BF16 directo que conservan sin perdida la torre de vision y los pesos sensibles. No se aplica SpinQuant R1. No hay informacion disponible sobre el dataset de entrenamiento original del modelo base, numero de tokens, ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con canal de razonamiento explicito controlable mediante `reasoning_effort` en `{"low", "medium", "high", "xhigh"}` (por defecto `xhigh`).
- Capacidades de vision al ser un VLM, con la torre de percepcion mantenida en BF16 sin cuantizar.
- Tool calling / function calling verificado: 3/3 llamadas en modo no streaming, 1/1 en streaming y 4/4 con `reasoning_effort` sin fuga de cabeceras.
- Razonamiento multi-turno y uso como agente: 11/11 tool calls en prueba de agente W3 con 90,9% de acierto de prefijo en cache.
- Recuerdo fiable en contextos largos: 9/9 en Passkey Needle Recall a 32K/70K/128K y 3/3 a 256K (100%).
- Decodificacion especulativa con borrador DFlash2 companion (`block_size=16`, `is_causal=false`) y micro-arboles Tree16 con `M=16` lossless.
- Determinismo: dos ejecuciones en frio reproducen exactamente el SHA-256 de salida (64/64 tokens identicos a 512p+64g).
- Contexto de hasta 1M tokens nativo (probado operativamente hasta 262K).

## Casos de uso

- Agente de codigo local en Mac M5 Ultra: el modelo soporta tool calling y contextos de 131K-262K tokens, suficiente para cargar un repositorio mediano en el prompt y encadenar llamadas a herramientas de edicion y ejecucion con latencias p50 de 460 ms por turno de agente.
- Asistente de soporte con historial largo: la ventana de 1M tokens permite mantener conversaciones multi-turno con documentacion interna extensa; el recall 100% en Passkey hasta 256K garantiza que los datos clave no se pierdan.
- Analisis de documentos con vision: la torre de vision BF16 permite pasar imagenes o capturas de pantalla junto al texto; util en revision de contratos, capturas de error o diagramas tecnicos.
- Pipeline de razonamiento verificado en local: el control de `reasoning_effort` permite degradar a `low` para tareas rutinarias o subir a `xhigh` en problemas complejos, manteniendo la trazabilidad del canal `to=self` sin fuga al usuario.
- Servidor de inferencia multiusuario en un solo equipo Apple: con `--max-concurrency 4` y KV hibrido BF16+Affine4, el modelo sirve 267-319 tok/s agregados a B=4 en 8K, suficiente para un equipo de desarrollo pequeno.
- Evaluacion de seguridad y analisis reproducible: la inferencia 0-bit determinista con match exacto de SHA-256 permite verificar respuestas en auditorias y comparativas de versiones.
- Prototipado de agentes con decodificacion especulativa: combinando el draft DFlash2 (1,74 GiB) se obtienen 300-500 tok/s en decodificacion segun contexto, adecuado para iterar rapidamente en bucles de razonamiento.

## Benchmarks y rendimiento

### Accuracy y recall (M5 Ultra, Stage 6 Frozen Binary)

| Metrica | Resultado | Referencia |
|---|---|---|
| PPL n=512 (Hybrid KV) | 9,409 | 9,524 en BF16 all (-1,20%), cosine 0,99813, top1 match |
| PPL n=8192 (Hybrid KV) | 1,808 | 1,931 en BF16 all (-6,35%), cosine 0,99681, JS 9,11e-7, top1 match |
| Passkey Needle Recall | 9/9 a 32K/70K/128K, 3/3 a 256K | 100% |
| ATEM Tool Calling | 3/3 no-stream, 1/1 stream, 4/4 con reasoning_effort | Sin fuga de cabeceras |
| Determinismo 0-bit | Match exacto SHA-256 | 64/64 tokens identicos |

### Rendimiento de inferencia (M5 Ultra 80-GPU, 256 GiB UMA)

| Escenario | Metrica |
|---|---|
| Prefill 32K | 2.501 tok/s |
| Prefill 131K | 1.729 tok/s |
| Prefill 262K | 1.217 tok/s (pico 89,51 GiB UMA) |
| Decode B=1, 8K | 401,3 tok/s (T=0,0) / 422,7 tok/s (T=0,6) |
| Decode B=1, 16K | 516,0 tok/s (T=0,0) / 381,5 tok/s (T=0,6) |
| Decode B=1, 262K | 328,9 tok/s (T=0,0) / 327,6 tok/s (T=0,6) |
| Agente multi-turno W3 | 459,9 ms p50 |
| Concurrencia B=4, 8K, T=0,6 | 267,5-319,3 tok/s agregados |
| Concurrencia B=4, 2K, T=0,0 | 534,6 tok/s agregados |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/UMA estimada: el artefacto pesa 18,99 GiB; el pico medido en prefill a 262K es de 89,51 GiB de memoria unificada, por lo que se recomienda un equipo con al menos 128 GiB UMA para contexto maximo y algo menos (64 GiB o superior) para contextos cortos.
- GPU: exclusivamente Apple M5 o superior con familia `MTLGPUFamilyApple10+`, NAX y Compute ICB. Los benchmarks verificados se tomaron en una M5 Ultra de 80 nucleos GPU con 256 GiB UMA.
- No cabe en GPU de consumo convencionales (RTX, A100, H100) porque el formato `.miv` solo lo interpreta `ninfer-metal` en Apple Silicon.
- Despliegue: servidor `ninfer-metal-serve` con flags recomendadas `--kv-dtype bf16 --spec-backend auto --prefill-linear-mode w4a8 --max-concurrency 4 --max-context 262144`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.217 a 2.501 tok/s segun contexto; decodificacion de 328 a 516 tok/s por peticion; 459,9 ms p50 por turno en modo agente; 267-534 tok/s agregados con concurrencia 4.
- Borrador especulativo: anadir el companion `scoltzero/Muse-Glimmer-1.5-30B-MIVFP4e-DFlash2-MIVFP4` (1,74 GiB) para activar la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware de destino |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MIVFP4e | 30,5B denso | 1M | MIVFP4e (4,75 bpw) | Apache 2.0 | Apple M5+ (Metal 4 NAX) |
| Muse-Glimmer-1.5-30B base | 30,5B denso | 1M | BF16 | Apache 2.0 | GPU generica |
| Muse-Glimmer-1.5-30B-MIVFP4e-DFlash2-MIVFP4 | Borrador 1,74 GiB | - | MIVFP4 | Apache 2.0 | Apple M5+ (companion especulativo) |

No se dispone de datos de rendimiento comparativo frente a otras familias cuantizadas (por ejemplo, GGUF Q4_K_M o MLX 4-bit) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en Apple M5 o superior con Metal 4, NAX y Compute ICB; sin utilidad en GPUs x86 ni en Macs con M1-M4.
- Ecosistema propietario: el formato `.miv` no es compatible con vLLM, llama.cpp, MLX ni Ollama; la portabilidad a otros entornos exige convertir a partir del modelo base.
- Advertencia sobre `reasoning_effort`: el chat template no tiene `enable_thinking`; no debe enviarse Anthropic `thinking={"type": "disabled"}` porque deja activo `xhigh` y omite el parser de razonamiento. Usar OpenAI `reasoning_effort="low"` o Anthropic `thinking={"type": "adaptive"}`/`{"type": "enabled"}`.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue del base ni del checkpoint.
- Riesgo de alucinacion: no hay datos especificos de evaluacion de factualidad; como cualquier VLM de 30B, puede inventar en tareas abiertas.
- La cuantizacion FP4 introduce una perdida no nula: las PPL de referencia muestran -1,20% a n=512 y -6,35% a n=8192 frente a BF16, aunque con correlacion muy alta.
- Descargas y validacion de la comunidad muy bajas (13 descargas, 0 likes en el momento de la consulta): el checkpoint no cuenta con verificacion externa extendida.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero conviene verificar licencias del modelo base y de los pesos originales antes de un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scoltzero/Muse-Glimmer-1.5-30B-MIVFP4e
- Motor de inferencia: https://github.com/scoltzero/ninfer-metal
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Borrador especulativo companion: https://huggingface.co/scoltzero/Muse-Glimmer-1.5-30B-MIVFP4e-DFlash2-MIVFP4
