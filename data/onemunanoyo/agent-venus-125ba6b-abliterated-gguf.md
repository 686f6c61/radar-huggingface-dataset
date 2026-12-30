# onemunanoyo/Agent-Venus-125BA6B-Abliterated-GGUF

## Resumen

Agent-Venus-125BA6B-Abliterated-GGUF es un conjunto de cuantizaciones en formato GGUF de un derivado "abliterated" (eliminacion de la direccion de rechazo) del modelo inclusionAI/Agent-Venus-125BA6B, un modelo multimodal de tipo Mixture-of-Experts (MoE) orientado a tareas de agente. Lo publica el usuario onemunanoyo y se distribuye con una innovacion practica: la tabla de embeddings n-gram por capa (PLE, `per_layer_token_embd.weight`) se separa del cuerpo del modelo, de modo que cualquier cuantizacion del cuerpo puede combinarse con cualquier cuantizacion del PLE sin volver a descargar decenas de gigabytes.

El modelo base pesa 51.200.245.760 parametros (unos 51,2 mil millones) y el repositorio completo ocupa 778,5 GB, con cuerpo dividido en 6 shards, PLE independiente y proyector multimodal (`mmproj`) opcional. La arquitectura es `qwen4exp` con capas MoE y una capa MTP (multi-token prediction) en `blk.48`. La licencia es `qwen-community-1.0` (etiquetada como `other` en el Hub). Es relevante porque permite ejecutar un modelo MoE multimodal de gran tamano en `llama.cpp` con combinaciones de cuantizacion que van de 359,25 GB (BF16) hasta 78,73 GB (IQ2_XS + PLE-IQ4_NL), ajustando el compromiso entre fidelidad y requisitos de disco y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), con capa MTP en `blk.48` |
| Parametros totales | 51.200.245.760 (51,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, IQ3_S, IQ2_XS (cuerpo); BF16, Q8_0, IQ4_NL (PLE); BF16, F16, Q8_0 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF (split-PLE, 6 shards de cuerpo + PLE + mmproj) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con una tabla de embeddings n-gram por capa (PLE) de dimension 160 (`embedding_length_per_layer_input`) y una capa MTP (`blk.48`) que permite decodificacion especulativa o multi-token. La variante "abliterated" se obtiene eliminando la direccion de rechazo `r` con `alpha = 1.0` mediante proyeccion ortogonal en FP32, aplicada sobre 144 de 1.658 tensores en 34 de 163 shards, con un residual medio de `||r^T W_new|| / ||r^T W_old|| = 0.00655` y maximo de 0.00942. La similitud coseno de las matrices editadas se mantiene por encima de 0,9997, con una concordancia Top-1 pre-bake del 93,50 % y una KLD media de 0,0215.

La cuantizacion se realizo con `ggml-org/llama.cpp` (`convert_hf_to_gguf.py` y `llama-quantize` 1.2.0-dev, build 13494, commit 22089e2be). Las cuantizaciones Q4_K_M, IQ3_S e IQ2_XS reutilizan la `imatrix` de `bartowski/Agent-Venus-125BA6B-GGUF` (`calibration-v6`, 758 entradas, 583 chunks), justificado por la alta similitud de activaciones tras la ablacion. Se aplican overrides explicitos: `output_hc_down.weight` y `output_hc_up.weight` a `q8_0`, `blk.48.*` a `q4_0` y `blk.48.indexer.{q,k}_proj.weight` a `q8_0`. Los tensores cuyas filas no son divisibles por 256 (`per_layer_token_embd` 160, `ffn_down_exps` 640, `hc_*_up` 320) usan los tipos de fallback automaticos de `llama-quantize` (`iq4_nl` / `q8_0`). El PLE se cuantizo con `--pure` a Q8_0 e IQ4_NL. Los tensores MoE sin tocar (`gate_up_proj`, `down_proj`) se pasaron de BF16 a BF16 bit-exacto (`uint16 → BF16`) durante la conversion.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es `image-text-to-text`, con proyector de vision `mmproj` opcional.
- Soporte de tool calling y function calling: etiquetado como modelo de agente (`agent`, `agent-venus`).
- Razonamiento multi-paso y flujos de agente, segun la orientacion del modelo base.
- Modo sin censura ("abliterated / uncensored"): se ha eliminado la direccion de rechazo, lo que reduce las negativas a peticiones.
- Capa MTP (`blk.48`) para decodificacion multi-token.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes autonomos con tool calling: el modelo puede encadenar llamadas a funciones y razonamiento multi-paso en pipelines de automatizacion, aprovechando su orientacion a agente y la capa MTP para reducir latencia de generacion.
- Analisis de documentos con imagenes: con el `mmproj` cargado, se pueden procesar capturas, diagramas o formularios y extraer texto estructurado en un flujo image-text-to-text.
- Asistentes de codigo en produccion: integrado via `llama-server` con API compatible con OpenAI (`endpoints_compatible`), puede servir como backend de autocompletado o revision de codigo en un pipeline de CI/CD.
- Despliegue en hardware con disco limitado: la separacion del PLE permite mantener la tabla de embeddings en un disco distinto y combinar cuantizaciones (por ejemplo, Q4_K_M + PLE-IQ4_NL, 114,30 GB) para ajustar el modelo a la capacidad disponible.
- Investigacion sobre alineacion y rechazo: la variante abliterated permite estudiar el comportamiento del modelo sin la direccion de rechazo, comparando con el modelo base inclusionAI/Agent-Venus-125BA6B.
- Prototipado de agentes multimodales en local: con IQ2_XS + PLE-IQ4_NL (78,73 GB) se puede ejecutar una version compacta en estaciones de trabajo con GPU de gran memoria o con offload a CPU via `llama.cpp`.
- Generacion de contenido sin restricciones de rechazo: para casos donde el filtrado del modelo base interfiere con tareas legitimas de redaccion o analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas cuantitativas de rechazo, PPL y KLD del modelo BF16 se midieron pre-bake sobre `bartowski/Agent-Venus-12...` (referencia truncada en la informacion proporcionada) y no se reproducen aqui. Los unicos datos cuantitativos disponibles son de la ablacion: concordancia Top-1 pre-bake del 93,50 % y KLD media de 0,0215.

## Requisitos de hardware

- VRAM/disco estimados segun la combinacion (cuerpo + PLE + mmproj):
  - BF16 + PLE-BF16: 359,25 GB (sin mmproj).
  - Q8_0 + PLE-Q8_0: 191,00 GB.
  - Q4_K_M + PLE-Q8_0: 139,90 GB.
  - Q4_K_M + PLE-IQ4_NL: 114,30 GB.
  - IQ3_S + PLE-IQ4_NL: 90,44 GB.
  - IQ2_XS + PLE-IQ4_NL: 78,73 GB.
  - Proyector `mmproj`: 0,62 GB (Q8_0), 0,90 GB (F16), 0,91 GB (BF16).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, las combinaciones compactas (78-114 GB) requieren GPU de clase A100/H100 de 80 GB o varias GPU, o bien offload parcial a CPU.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) ni siquiera en la combinacion mas pequena sin offload masivo a CPU/RAM.
- Despliegue: `llama.cpp` (build reciente con soporte `qwen4exp` split-PLE; `--ple` es alias de `--shard`), mediante `llama-server` con `-m`, `--ple`, `--mmproj` y `-c`. Los 6 shards del cuerpo se cargan automaticamente al apuntar `-m` al primer shard.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-Abliterated-GGUF (este) | 51,2 B (MoE) | no disponible | qwen-community-1.0 | GGUF split-PLE | Multimodal, abliterated, 5 cuantizaciones de cuerpo |
| inclusionAI/Agent-Venus-125BA6B (base) | 51,2 B (MoE) | no disponible | no disponible | BF16 (Hub) | Modelo original sin ablacion |
| onemunanoyo/Agent-Venus-125BA6B-Abliterated | 51,2 B (MoE) | no disponible | no disponible | BF16 | Checkpoint BF16 abliterated del que deriva este GGUF |
| bartowski/Agent-Venus-125BA6B-GGUF | 51,2 B (MoE) | no disponible | no disponible | GGUF | Cuantizaciones del base; fuente de la imatrix reutilizada |

## Limitaciones y advertencias

- La ablacion elimina la direccion de rechazo: el modelo puede producir contenido que el base rechazaria; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay benchmarks publicados de este GGUF.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- La licencia `qwen-community-1.0` (etiquetada como `other`) impone condiciones que deben revisarse antes de uso comercial; el texto de la licencia no se incluye en la informacion proporcionada.
- Requiere un build reciente de `llama.cpp` con soporte de `qwen4exp` split-PLE; builds antiguos no cargaran el modelo.
- El tamano minimo (78,73 GB) sigue siendo muy superior a la VRAM de GPU de consumo; el despliegue exige hardware de servidor o offload a CPU/RAM.
- Las metricas de rechazo, PPL y KLD del BF16 se midieron pre-bake y sobre una referencia truncada en la informacion; no deben extrapolarse directamente a este GGUF.
- La cuantizacion IQ2_XS (3,11 BPW) puede degradar la calidad respecto a Q4_K_M o Q8_0; la model card no aporta evaluaciones comparativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/onemunanoyo/Agent-Venus-125BA6B-Abliterated-GGUF
- Modelo BF16 abliterated: https://huggingface.co/onemunanoyo/Agent-Venus-125BA6B-Abliterated
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- GGUF del base (fuente de la imatrix): https://huggingface.co/bartowski/Agent-Venus-125BA6B-GGUF
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
