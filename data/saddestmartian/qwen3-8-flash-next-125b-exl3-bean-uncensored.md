# saddestmartian/Qwen3.8-Flash-Next-125B-EXL3-BEAN-Uncensored

## Resumen

Qwen3.8-Flash-Next-125B-EXL3-BEAN-Uncensored es un paquete de inferencia en formato propietario `.jane` para el runtime Phylotic, derivado del modelo base Qwen/Qwen3.8-Flash-Next y cuantizado en EXL3 a 1,66 bits por peso (bpw) con la variante `mul1`. Lo publica el usuario saddestmartian y su rasgo diferencial es que se trata de una versión "abliterated" (sin mecanismos de rechazo), orientada a un despliegue en una única GPU Blackwell de 32 GB (RTX 5090, `sm_120a`).

El modelo es un MoE de 125.000 millones de parámetros con 512 expertos enrutados (`512E`), y la arquitectura combina 36 capas GDN (Gated DeltaNet) y 12 capas QSA. El paquete distribuye los pesos del modelo objetivo en 25,813 GiB, una tabla de embeddings por capa en streaming NVMe (`ng3 PLE`, 18,478 GiB con 1,5 GiB de huella en RAM del host) y un drafter de decodificación especulativa Tree-DFlash2 de 5 capas. El objetivo es ejecutar un modelo de 125B en un solo consumidor de 32 GB manteniendo ventanas de contexto de hasta 256K residentes en VRAM y 1M mediante Cold-KV.

La relevancia actual reside en la combinación de cuantización EXL3 agresiva, decodificación especulativa exacta (`TVD=0`), batching continuo y eliminación quirúrgica de los circuitos de rechazo con una pérdida de perplejidad declarada del 0,73 %. El autor reporta 123/154 aciertos en su ledger de calidad y 0/68 rechazos en sus baterías de prueba.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 36 capas GDN (Gated DeltaNet) + 12 capas QSA; 512 expertos enrutados |
| Parametros totales | 125B (etiqueta del paquete; el README no desglosa totales exactos) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K residente en VRAM (K4V4 + Rolling FP16 Tail); 1M mediante DeepSelect v2 Cold-KV |
| Tipos de cuantizacion | EXL3 `mul1` 1,66 bpw (pesos del modelo); NVFP4 5 capas en el drafter; routers MoE en FP16; proyecciones densas L30-L44 a 5,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`) |
| Formato de pesos | `.jane` (JANEv001), `.ple` (ng3), `tokenizer.json`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura híbrida de atención: 36 de sus capas son GDN (recurrentes con estado), lo que reduce el coste de inferencia en contextos largos, y 12 son capas QSA (atención lineal). La capa de mezcla de expertos enruta tokens hacia 512 expertos, de los cuales una fracción se activa por token. El README no detalla el número de expertos activos ni el total de tokens de entrenamiento del modelo base.

Sobre esa base, el autor aplica una "abliteración" quirúrgica con dos enfoques: Oblique Ridge-LDA de dos etapas sobre los routers MoE (capas L12-L47, en FP16) y proyecciones densas L30-L44 a 5,0 bpw, re-cuantizadas mediante Viterbi circular cerrado sobre 2048 estados. El objetivo son los circuitos de rechazo en medio de `<think>` y después de `</think>`, dejando intactos los 512 expertos enrutados a 1,66 bpw, con un delta de perplejidad de vocab completo (V=248.320) del +0,73 %. Además, el paquete incluye un drafter Tree-DFlash2 de 5 capas afinado en política (on-policy), derivado de `incoai/Qwen3.8-Flash-Next-DFlash2` (Apache-2.0), que permite decodificación especulativa exacta con TVD=0 y un modo `SAM K=63` para borradores de ediciones de código.

## Capacidades

- Generación de texto y razonamiento de propósito general, incluido modo de pensamiento con etiquetas think.
- Razonamiento matemático y científico (GPQA 30/40, MMLU-Pro 32/42 en el ledger del autor).
- Generación y edición de código (LCB v6 6/12), con borradores de edición exactos mediante `SAM K=63`.
- Seguimiento de instrucciones (IFEval 55/60).
- Contexto largo: recall de aguja verificado a 256K (239.378 tokens) y 1M (954.314 tokens).
- Batching continuo con estado recurrente FP16 aislado por lote, con 14/64 slots residentes.
- Decodificación especulativa Tree-DFlash2 B=8 con verificación exacta.
- Capacidades multilingües: no disponible en la información.
- Tool calling, function calling, uso de agentes y visión: no disponibles en la información.

## Casos de uso

- **Servidor de chat de contexto largo en una RTX 5090**: el despliegue con `--max-ctx 262144 --kv-mode k4v4` mantiene 256K tokens residentes en 32 GB; encaja en asistentes de ingeniería que necesitan arrastrar documentación o repositorios completos dentro de la ventana.
- **Procesado de corpus de gran tamaño con Cold-KV**: el modo `--preset 1m --cold-kv-prefetch` permite prefill de hasta 1M tokens con 13,0K pp/s, útil para resumir o extraer información de libros, expedientes o bases de código enteras.
- **Ranuras de servicio con alta concurrencia**: el batching continuo con 14/64 slots residentes y 1.117,8 t/s en steady a c=12 (1.321,0 t/s a c=64) hace viable un servicio multi-usuario modesto sobre un único acelerador.
- **Asistencia de edición de código en editor**: el drafter Tree-DFlash2 con `SAM K=63` permite proponer ediciones exactas a 1.060,4 t/s, un perfil adecuado para complementos de autocompletado con latencia baja.
- **Investigación sobre alineación y seguridad**: al ser una versión sin circuitos de rechazo, es útil para estudiar el comportamiento del modelo en temas sensibles sin la capa de filtrado, siempre dentro de los términos de la licencia Qwen.
- **Prototipado de agentes de ciberseguridad defensiva**: el autor declara 0/8 rechazos en `cyber_ops`; permite tareas de análisis de logs y respuesta a incidentes donde el modelo stock rechaza consultas legítimas.
- **Evaluación de cuantización EXL3 a 1,66 bpw**: el paquete sirve como referencia empírica de la pérdida de calidad de esta cuantización frente al stock (127/154 frente a 123/154 en el ledger).

## Benchmarks y rendimiento

Datos reportados por el autor en su ledger de 154 ítems, EXL3 1,66 bpw, K4V4 y T=1,0, en una RTX 5090 de 32 GB:

| Benchmark | Este modelo | Stock (referencia, T=0,6) |
|---|---|---|
| MMLU-Pro | 32/42 (76,2 %) | no disponible |
| GPQA | 30/40 (75,0 %) | 29/40 |
| IFEval | 55/60 (91,7 %) | no disponible |
| LCB v6 | 6/12 (50,0 %) | no disponible |
| Ledger total | 123/154 (79,9 %) | 127/154 |
| Perplejidad (V=248.320) | 4,4331 | 4,4008 |
| Rechazos duros | 0/16 | 16/16 |
| Rechazos held-out cyber | 0/32 | 10/32 |

Rendimiento de inferencia declarado:

| Métrica | Valor |
|---|---|
| Decodificación corta | 412,7 t/s medio / 443,5 t/s pico |
| Steady c=12 | 1.117,8 t/s |
| Steady c=64 | 1.321,0 t/s |
| Prefill 16K | 14,8K pp/s |
| Prefill 64K | 14,7K pp/s |
| Prefill 256K | 13,9K pp/s |
| Prefill 1M Cold-KV (Row-Major) | 13,0K pp/s |
| Recall de aguja 256K | PASS (17,79 s, 30,35 GiB) |
| Recall de aguja 1M | PASS (29,24 GiB) |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- **GPU objetivo**: una RTX 5090 de 32 GB (Blackwell, `sm_120a`). No hay soporte declarado para A100, H100 ni GPUs consumer anteriores.
- **VRAM**: 25,813 GiB de pesos del modelo (EXL3 1,66 bpw) más el contexto. El recall de 256K ocupa 30,35 GiB totales; el de 1M ocupa 29,24 GiB con Cold-KV.
- **RAM del host**: 1,5 GiB de huella para la tabla PLE en streaming `ng3` sobre NVMe; se requiere almacenamiento NVMe rápido (18,478 GiB de fichero `.ple`).
- **Almacenamiento**: el repositorio ocupa 48,2 GB en total (pesos, PLE, drafter y tokenizador).
- **Opciones de despliegue**: exclusivamente el runtime Phylotic v3.3 (`phylotic pull` y `phylotic run`). No se mencionan vLLM, TGI, llama.cpp ni Ollama.
- **Latencia y throughput**: ver tabla de benchmarks. El borrador especulativo Tree-DFlash2 añade 0,575 GiB de VRAM y permite hasta ~1.060 t/s en edición de código.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-125B-EXL3-BEAN-Uncensored | 125B MoE (512E) | 256K / 1M | Qwen Community 1.0 | Repo HF `.jane`, runtime Phylotic |
| Qwen3.8-Flash-Next-125B-EXL3-BEAN (stock) | 125B MoE (512E) | 256K / 1M | Qwen Community 1.0 | Repo HF, variante `stock` |
| Qwen/Qwen3.8-Flash-Next (base) | 125B MoE (512E) | no disponible | Qwen Community 1.0 | HF (safetensors) |
| turboderp/Qwen3.8-Flash-Next-exl3 | 125B MoE (512E) | no disponible | Qwen Community 1.0 | HF (EXL3) |

La diferencia frente al stock es únicamente la abliteración (0/16 frente a 16/16 rechazos duros, 123/154 frente a 127/154 en el ledger) y el mantenimiento del mismo kernel y ruta de memoria.

## Limitaciones y advertencias

- **Sesgos y contenido sensible**: al eliminar los circuitos de rechazo, el modelo no aplica filtros de seguridad; el despliegue en producción requiere controles de contenido externos.
- **Licencia restrictiva**: Qwen Community License 1.0 impone cláusulas de servicio comercial y de visibilidad de MAU/ingresos; no es una licencia permisiva tipo MIT o Apache.
- **Dependencia de runtime propietario**: el paquete `.jane` solo funciona con Phylotic v3.3; no hay pesos safetensors ni GGUF para herramientas estándar.
- **Hardware muy específico**: requiere Blackwell `sm_120a` (RTX 5090 de 32 GB), lo que excluye centros de datos con A100/H100 y GPUs consumer anteriores.
- **Aguas residuales de alineación**: el autor reporta 0/12 falsos rechazos benignos, pero la pérdida de capacidades (+0,73 % de perplejidad, 4 puntos menos en el ledger) indica una ligera degradación.
- **Datos incompletos**: no hay información sobre idiomas, tool calling, visión, número de expertos activos ni benchmarks estándar como MMLU o GSM8K.
- **Versión muy reciente y sin métricas comunitarias**: 0 descargas y 0 likes; los resultados provienen del autor y no están verificados por terceros.
- **Riesgo de alucinación**: no hay evidencia publicada; es previsible el comportamiento típico de un modelo de 125B cuantizado a 1,66 bpw, mayor a bajo contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saddestmartian/Qwen3.8-Flash-Next-125B-EXL3-BEAN-Uncensored
- Variante stock: https://huggingface.co/saddestmartian/Qwen3.8-Flash-Next-125B-EXL3-BEAN
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización EXL3 de terceros: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3
- Drafter DFlash2 original: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Runtime Phylotic: https://github.com/saddestmartian/phylotic
- Licencia: `LICENSE` incluido en el repositorio (Qwen Community License 1.0)
