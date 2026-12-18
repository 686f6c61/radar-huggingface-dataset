# yunsooJ/Qwen4-35B-A3B-FP8

## Resumen

yunsooJ/Qwen4-35B-A3B-FP8 es un paquete de despliegue para Tenstorrent Blackhole QuietBox 2 que sirve el checkpoint Qwen/Qwen4-35B-A3B-FP8 (revisión 4d35041f) del equipo Qwen. No es un modelo entrenado desde cero, sino una integración optimizada del checkpoint FP8 de Qwen4-35B-A3B sobre el motor tt-metal/TTNN para Blackhole, derivado de changh95/Qwen4-35B-A3B (Apache-2.0). El checkpoint FP8 ocupa 60,2 GB frente a los 113,6 GB del BF16, prácticamente la mitad, manteniendo paridad de aceptación greedy 96/96 frente a la referencia CPU BF16.

El modelo es un MoE de 35B parámetros totales con 3B activos, con arquitectura que combina mecanismos GDN (gated delta network), QSA (indexador de atención) y PLE (n-gram lookup), además de una cabeza MTP de una capa para decodificación especulativa. El paquete incluye 23 kernels C++ Tensix personalizados, un cargador nativo de FP8 con dequantización por bloques [128, 128] en float8_e4m3fn, sharding de estado oculto TP4 con reduce_scatter y MoE EP4 sin all-to-all. Soporta contexto de hasta 262.144 tokens (1M según la model card en uso previsto) y perfiles de servicio con MTP-4 que alcanzan 104,5 tok/s en coding.

Su relevancia radica en demostrar la viabilidad de servir un modelo MoE grande en hardware no-GPU (Tenstorrent Blackhole) con un stack compatible con OpenAI, parser nativo de tool calls y modo de razonamiento separado, lo que permite integrarlo en flujos de agentes y coding sin depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con GDN, QSA, PLE y cabeza MTP de 1 capa |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | 262.144 tokens (perfil ctx-256k); hasta 1M en uso previsto según model card |
| Tipos de cuantizacion | FP8 (float8_e4m3fn con escalas por bloques [128, 128]); BF4 compacto para expertos MoE en Blackhole |
| Idiomas soportados | No disponible (la model card menciona coreano y multilingüe en el contexto del escudo CJK) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint FP8 de Qwen/Qwen4-35B-A3B-FP8; cachés convertidas a BF4 en primer arranque |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B parámetros totales y 3B activos. La integración en Blackhole aprovecha mecanismos específicos del checkpoint: GDN (gated delta network) para estado recurrente, QSA (indexador y selección de atención) y PLE (n-gram lookup con tablas escaladas por F8_E4M3). El paquete añade 23 kernels Tensix C++ fusionados que cubren el paso/scan de GDN, el indexador y post-atención de QSA, el recíproco diferido de GR (`gr_recip_last`), las rutas dense/router/shared/post del MoE, PLE y un sampler en dispositivo con LUT de 18 bits.

La carga del checkpoint FP8 se hace con dequantización on-the-fly por bloques [128, 128] (`weight * weight_scale_inv`, coseno 0,99963 frente a BF16) para las 40 capas backbone más 1 capa MTP de expertos MoE enrutados, empaquetadas en layout BF4 compacto de Blackhole. Las tablas PLE usan una LUT de 256 entradas `uint8 -> uint16 (BF16)` residente en L1 de 512 bytes, con lecturas `os.pread` que reducen el I/O de disco a ~20 GB frente a ~40 GB. El MoE EP4 se implementa sin all-to-all mediante `moe_compute` local (`cluster_axis=0`), empaquetado compacto de expertos y un packer BF4 en host. El prefill usa slabs de 2048 filas con `chunk_gated_delta_rule` y caché de prefijo con snapshot al final del prompt, con reutilización bit-exacta de estado recurrente GDN/PLE/QSA (36,9x más rápido en TTFT con 30k cacheados).

La decodificación especulativa MTP-4 usa la cabeza MTP nativa de 1 capa del checkpoint con profundidad 4, soportando muestreo greedy y especulativo exacto. No se dispone de datos sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto en modo chat de un solo usuario y multi-turno.
- Razonamiento con modo thinking separado: `reasoning_effort` admite `off`, `low`, `high` (por defecto) y `xhigh`; el contenido de razonamiento se devuelve en `reasoning_content`.
- Coding agéntico con tool calling nativo: parser de `tools`/`tool_calls` con la plantilla `<tool_call><function=...>` de Qwen4.
- Soporte de agentes y razonamiento multi-paso mediante tool calling y contexto largo.
- Capacidades multilingües, con mención explícita a coreano y un escudo CJK opcional (`QWEN_BLOCK_CJK=1`) que enmascara 55.328 tokens de ideogramas Han para evitar caracteres extraños en respuestas en coreano y multilingües.
- Long-document QA hasta 1M tokens según uso previsto (perfil por defecto 262.144 tokens).
- Decodificación especulativa MTP-4 nativa con perfiles `ctx-256k-mtp` y `ctx-32k-mtp`.
- Servidor compatible con OpenAI: `/v1/chat/completions` en streaming SSE y no streaming.
- Visión: no servida (la torre de visión del checkpoint no se despliega; el modelo es solo texto).

## Casos de uso

- Coding agéntico interactivo: con el perfil `ctx-32k-mtp` el modelo alcanza ~104,5 tok/s en coding (121,2 tok/s en JSON estructurado), adecuado para asistentes tipo OpenCode que necesitan baja latencia por token en bucles de edición y tool calling.
- Atención al cliente automatizada multi-turno: el contexto de 262.144 tokens y el modo de razonamiento configurable permiten gestionar conversaciones largas con historial extenso y derivar a herramientas internas mediante `tool_calls`.
- QA sobre documentos largos: el prefill de 1.726-2.755 tok/s con caché de prefijo (36,9x más rápido en TTFT con 30k cacheados) hace viable consultar contratos, manuales o informes de cientos de páginas en una sola pasada.
- Pipelines de agentes con razonamiento multi-paso: el modo thinking con `reasoning_effort` ajustable y el parser nativo de tool calls permiten encadenar llamadas a funciones y mantener trazas de razonamiento separadas del texto final.
- Generación de JSON estructurado en producción: el rendimiento de 121,2 tok/s en JSON estructurado y la paridad 96/96 en la puerta de aceptación greedy lo hacen apto para extracción de datos y salidas con esquema fijo.
- Despliegue en hardware no-GPU: la integración en Tenstorrent Blackhole QuietBox 2 (2x P300c, malla TP4/EP4) permite servir un MoE de 35B sin depender de GPUs NVIDIA, útil en entornos con restricciones de suministro o de coste energético.
- Asistente multilingüe en coreano y otros idiomas: con el escudo CJK activado se evitan ideogramas Han espurios en respuestas en coreano, manteniendo la paridad de aceptación 96/96.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento disponibles son de inferencia en hardware Tenstorrent Blackhole:

| Metrica | Valor |
|---|---|
| Decode (ctx-256k, por defecto) | 52,5 tok/s |
| Prefill (ctx-256k, por defecto) | 1.726 tok/s |
| TTFT con 30k cacheados | ~482 ms |
| Decode (ctx-256k-mtp) | 66-91 tok/s (79 tok/s en coding/coreano) |
| Prefill (ctx-256k-mtp) | 1.480 tok/s |
| Decode (ctx-32k-mtp) | ~104,5 tok/s en coding; 121,2 tok/s en JSON estructurado |
| Prefill (rango general) | 1.726-2.755 tok/s |
| Aceleración de TTFT con caché de prefijo (30k) | 36,9x |
| Paridad de aceptación greedy frente a BF16 CPU | 96/96 |

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole QuietBox 2 con 2x P300c (malla TP4/EP4, `p300x2`).
- Disco: ~60,2 GB para el checkpoint FP8 de Qwen/Qwen4-35B-A3B-FP8 más ~27 GB para cachés BF4 de expertos y componentes generadas en el primer arranque.
- RAM de host: 64 GB (las tablas PLE n-gram en FP8 caben en ~20 GB de page cache frente a ~40 GB).
- Primer arranque en frío: ~5,5 minutos (compilación de kernels); reinicios en caliente: ~1,2 minutos.
- No cabe en GPU consumer: el despliegue está pensado exclusivamente para hardware Tenstorrent; no se documenta soporte para RTX 4090, A100, H100 ni similares.
- Opciones de despliegue: `tt serve yunsooJ/Qwen4-35B-A3B-FP8` (Tenstorrent CLI con Docker) o `tt-model serve yunsooJ/Qwen4-35B-A3B-FP8`; servidor HTTP propio en el puerto 20000 (o el siguiente libre) con API compatible con OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Perfiles de servicio: `ctx-256k` (por defecto), `ctx-256k-mtp` y `ctx-32k-mtp`, seleccionables con `--profile`.
- Latencia y throughput: ver la tabla de benchmarks y rendimiento (52,5 tok/s por defecto; hasta 104,5 tok/s en coding con MTP-4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yunsooJ/Qwen4-35B-A3B-FP8 (esta ficha) | 35B totales / 3B activos | 262.144 (hasta 1M en uso previsto) | 52,5 tok/s decode por defecto; 104,5 tok/s coding con MTP-4 en Blackhole | Apache-2.0 | Paquete Tenstorrent Blackhole; checkpoint base en HF |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 35B totales / 3B activos | No disponible en la información | No disponible en la información | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible en la información | No disponible en la información | Apache-2.0 | Hugging Face (113,6 GB) |
| changh95/Qwen4-35B-A3B | No disponible en la información | No disponible en la información | No disponible en la información | Apache-2.0 | Hugging Face (motor base del que deriva) |

## Limitaciones y advertencias

- El paquete está atado a hardware Tenstorrent Blackhole (p300x2); no es portable a GPUs NVIDIA ni a otros aceleradores sin reimplementar el stack de kernels.
- La torre de visión del checkpoint no se sirve: el modelo es solo texto, pese a que el checkpoint original pueda incluir visión.
- El escudo CJK (`QWEN_BLOCK_CJK=1`) enmascara 55.328 tokens de ideogramas Han con penalización -1e4; si se necesita generar texto en chino o japonés, debe desactivarse (`QWEN_BLOCK_CJK=0`) o usarse `"greedy": true` por petición.
- El primer arranque requiere compilar kernels (~5,5 min) y generar ~27 GB de cachés BF4; no es un despliegue instantáneo.
- Requiere 64 GB de RAM de host y ~87 GB de disco totales (checkpoint más cachés).
- No se dispone de datos sobre sesgos, tasa de alucinación ni evaluación de seguridad en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el paquete depende de tt-metal/TTNN y del checkpoint base de Qwen, cuyas condiciones deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete recién publicado sin validación comunitaria.
- Los benchmarks estándar de calidad (MMLU, HumanEval, GSM8K) no están publicados en la información disponible; solo hay métricas de rendimiento de inferencia.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/yunsooJ/Qwen4-35B-A3B-FP8
- Checkpoint base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor base del que deriva: https://huggingface.co/changh95/Qwen4-35B-A3B
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
