# timbuksu/Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE

## Resumen

Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE es una compilación de inferencia de un modelo Qwen4-35B-A3B (arquitectura MoE, 35.000 millones de parámetros totales y 3.000 millones activos) empaquetada por el usuario timbuksu para el runtime propietario Flare. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue que fusiona tres componentes: una cuantización MXFP8 del modelo base, un drafter de decodificación especulativa DFlash2 y un sidecar de steering de activaciones WARMIND de rango 2.

El resultado está optimizado para servir en una única GPU NVIDIA Blackwell de 96 GiB (SM120, gb202, como la RTX PRO 6000 Blackwell Server Edition), con capacidad declarada de 32 peticiones concurrentes y un tamaño de núcleo publicado de 56,34 GiB. Incluye además una tabla de embeddings n-gram PLE de 19,07 GiB en FP8 que puede residir en RAM del host o en disco.

Su relevancia es fundamentalmente práctica: demuestra un patrón de empaquetado (cuantización MXFP8 selectiva, decodificación especulativa integrada, steering por petición mediante `core_parameters.steering_scale`) orientado a maximizar el rendimiento por GPU en cargas multimodales de contexto largo. Es un artefacto de nicho, dependiente del runtime Flare y sin métricas de calidad publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención QSA (indexadores QSA), 40 capas, 256 expertos por capa con top-8 enrutados; torre de visión; tabla PLE n-gram en capa 1; drafter de difusión por bloques causal (DFlash2) |
| Parámetros totales | 35B (según nombre del modelo; no se detalla desglose exacto) |
| Parámetros activos | 3B (según nombre del modelo; no se detalla desglose exacto) |
| Longitud de contexto | No disponible (etiqueta `long-context`; `prefill_chunk_size = 4096`) |
| Tipos de cuantización | MXFP8 (E4M3 + escalas E8M0 de grupo 32) en expertos enrutados y atención densa/ expertos compartidos (capas 4-39); BF16 en capas densas 0-3, indexadores QSA, embeddings, `lm_head`, hiperconexiones, normas y torre de visión; FP8_E4M3_GLOBAL en tabla PLE; KV cache FP8 E4M3 con claves selectoras BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 60,5 GB), empaquetado para runtime Flare |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 40 capas con 256 expertos por capa y enrutamiento top-8, sobre el que se aplica una cuantización selectiva: los expertos enrutados y las capas densas de atención y expertos compartidos (capas 4 a 39) usan MXFP8 con escalas E8M0 de grupo 32 y modo de activación `auto` (w8a8_mx o w8a16 BF16 según el tamaño de lote); las capas 0 a 3, los indexadores QSA, embeddings, `lm_head`, hiperconexiones, normas y torre de visión se mantienen en BF16. La tabla PLE n-gram de la capa 1 se almacena en FP8 E4M3 global con 19,07 GiB.

La decodificación especulativa se integra mediante un drafter DFlash2 de 5 capas de difusión por bloques causal, con hasta 7 tokens de borrador por ronda, proyecciones del cuerpo en MXFP8 en línea y cabeza de vocabulario del drafter también en MXFP8; la verificación del objetivo usa el `lm_head` BF16 exacto. El sidecar WARMIND es un conjunto de vectores de steering de activaciones de rango 2 (598,1 KiB) aplicados a las salidas de atención en las capas 3 a 39, activable por petición. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni las fases de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto (pipeline `image-text-to-text`, torre de visión incluida).
- Decodificación especulativa integrada con hasta 7 tokens de borrador por ronda, desactivable en el arranque con `--mtp-draft-tokens 0`.
- Steering de comportamiento por petición mediante `core_parameters.steering_scale` (rango 0,0 a 1,0; por defecto 0,0).
- Soporte de contexto largo (etiqueta `long-context`; valor exacto no disponible).
- Servicio concurrente con `max_concurrency = 32` y `prefill_chunk_size = 4096`.
- Catálogo de 120 grafos CUDA precompilados (5.729 kernels sobre 3.740 módulos) para reducir latencia de arranque.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio multimodal de imagen-texto en una sola GPU: la torre de visión en BF16 y el pipeline `image-text-to-text` permiten desplegar análisis de documentos o capturas en una única RTX PRO 6000 Blackwell de 96 GiB sin paralelismo de tensor (TP=1).
- Atención al cliente concurrente: con `max_concurrency = 32` y grafos CUDA precompilados, el artefacto está pensado para servir hasta 32 conversaciones simultáneas con latencia de arranque reducida.
- Procesamiento de contexto largo: la ventana extendida y el `prefill_chunk_size` de 4096 permiten ingerir documentos extensos en una sola petición, adecuado para resumen de contratos o informes.
- Investigación en steering de activaciones: el parámetro `steering_scale` permite comparar el comportamiento stock (0,0) frente al steerizado (1,0) en la misma instancia de servidor, útil para estudiar alineación y rechazos de seguridad.
- Evaluación de decodificación especulativa: al poder desactivar el drafter en el arranque, sirve para medir la ganancia de throughput de DFlash2 frente a decodificación autoregresiva estándar.
- Despliegue de bajo coste de un MoE de 35B: con solo 3B parámetros activos y cuantización MXFP8, el coste por token es bajo frente a un modelo denso de tamaño comparable, adecuado para prototipos de agentes y generación de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de despliegue: núcleo de 56,34 GiB, mapeos fijos de VRAM de 39.706 MiB (38,78 GiB), tabla PLE externa de 19,07 GiB, 120 grafos CUDA y concurrencia máxima de 32.

## Requisitos de hardware

- GPU: NVIDIA Blackwell SM120/gb202 de 96 GiB (RTX PRO 6000 Blackwell Server Edition); TP=1, sin paralelismo de tensor.
- VRAM del núcleo: 38,78 GiB de mapeos fijos (36,96 GiB de pesos y constantes, 1,09 GiB de pool de grafos CUDA, 574 MiB de tensores auxiliares, 140 MiB de estado persistente).
- RAM del host: 19,07 GiB adicionales si la tabla PLE se mantiene en RAM (`--embedding-table-storage ram`); en modo disco se reduce el uso de RAM a costa de latencia.
- No cabe en GPU de consumo (RTX 4090, 24 GiB) ni en A100/H100 de 80 GiB según los mapeos declarados.
- Despliegue: exclusivamente mediante el runtime Flare (`flare run`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Arranque no interactivo requiere aprobar explícitamente la clave de firma Ed25519 del publicador (`--dangerously-accept-publisher timbuksu --dangerously-approve-key ...`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE | 35B totales / 3B activos | No disponible | MXFP8 + BF16 selectivo | Apache-2.0 | Runtime Flare, GPU Blackwell 96 GiB |
| timbuksu/Qwen4-35B-A3B-MXFP8-FLARE | 35B totales / 3B activos | No disponible | MXFP8 + BF16 selectivo | Apache-2.0 | Runtime Flare, sin sidecar de steering |
| eidonix/Qwen4-35B-A3B-MXFP8 | 35B totales / 3B activos | No disponible | MXFP8 | No disponible | No disponible |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | No disponible | No disponible | No disponible | Incluye drafter DFlash2 |

## Limitaciones y advertencias

- Dependencia total del runtime Flare: no hay pesos en formatos estándar (GGUF, safetensors genéricos) utilizables fuera de ese runtime.
- El steering con `steering_scale > 0.0` puede reducir los rechazos de seguridad estándar y alterar el comportamiento respecto al modelo stock; la propia model card recomienda dejarlo en 0,0 para uso normal.
- Artefacto de empaquetado, no un modelo entrenado: su calidad hereda la del Qwen4-35B-A3B base, sin benchmarks propios publicados.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingüe.
- Requiere hardware Blackwell SM120 de 96 GiB; no es desplegable en GPUs de consumo ni en generaciones anteriores.
- El arranque no interactivo exige aprobar manualmente la clave de firma del publicador; conviene verificar la huella SHA-256 antes de automatizar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE
- Variante sin sidecar de steering: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-FLARE
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización MXFP8 de origen: https://huggingface.co/eidonix/Qwen4-35B-A3B-MXFP8
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Sidecar de steering WARMIND: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-Steering-Sidecar
