# Pearcenator/NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD

## Resumen
NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD es un contenedor de pesos en formato `.rad` publicado por Pearcenator para ejecutar el modelo multimodal Mistral 5 NemoChonk Nano (95B-A7B) sobre GPUs AMD RDNA4 (gfx1201) mediante el runtime Radiance v2.13.0 con paralelismo tensorial TP4. El modelo base, `mistralai/NemoChonk-Nano-95B-A7B-Preview`, es un transformer de mezcla de expertos (MoE) de 95,2B parámetros totales y 6,7B activos por token, con torre de visión Pixtral de 30 capas y pipeline `image-text-to-text`. El paquete resuelve un problema muy concreto: hacer viable la inferencia de un MoE de ~95B en cuatro GPUs de consumo profesional como las AMD Radeon R9700 de 32 GB, mediante cuantización rotada IQ8R, expertos enrutados en MXFP4 nativo y decodificación especulativa MTP con vocabulario reducido.

La relevancia es de infraestructura: el autor publica receta de conversión, plantilla de chat, presets de servicio TP2/TP4 y un banco de pruebas con latencias, throughput y acuerdo exacto frente a un oráculo BF16. El contenedor principal ocupa 54,93 GiB (58.977.361.920 bytes) y el repositorio completo 118 GB. La licencia es la `mistral-5-ecosystem-open-weight-license`, de tipo "other" y con condiciones propias que deben revisarse antes de uso comercial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con torre de vision Pixtral de 30 capas y decodificacion especulativa MTP |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (modelo base, MoE) |
| Longitud de contexto | 512K segun los presets de servicio del autor (KV en FP8) |
| Tipos de cuantizacion | IQ8R rotado (`w8a8`, FWHT128) en tronco y bloques MTP, grupo 256; `output.weight` en int8 sin rotar con grupo 128; expertos enrutados en MXFP4 nativo bit-exact |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; el tokenizador Tekken v15 tiene 262.144 tokens) |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`, enlace LICENSE.md) |
| Formato de pesos | Contenedor `.rad` (`nemochonk-nano-iq8r-head-tp4.rad`), mas `nemochonk-draft-vocab.txt` y `SHA256SUMS.txt` |

## Arquitectura y entrenamiento
El modelo base es un MoE preentrenado por Mistral con 95,2B de parámetros totales y 6,7B activos, orientado a entrada multimodal imagen-texto. Esta ficha no documenta la composición del corpus de entrenamiento, el número de tokens ni si hubo RLHF o DPO: esos datos corresponden al autor del modelo base y no están en la información disponible. El autor de este repositorio no reentrena el modelo; distribuye una conversión y optimización de inferencia.

La aportación técnica del paquete es la cuantización "IQ8R head": quantización de 8 bits con actividad de 8 bits (`w8a8`) y rotación FWHT de 128 en las lineales del tronco y del bloque MTP, con grupo 256, y una rotación específica en `*blk.*.gdp_out.weight` a grupo 128 para que K/4 = 384 divida de forma exacta en TP1, TP2 y TP4. La cabeza LM (`output.weight`) queda en int8 sin rotar con grupo 128 y kernel `logits_gemm_i8`, mientras que los expertos enrutados conservan MXFP4 nativo. Encima se usa un borrador MTP con lista corta de vocabulario: de 262.144 tokens se seleccionan los 65.536 más frecuentes por rango, con una porción por defecto de 49.152 durante servicio, lo que reduce unas 10,7 veces las lecturas de la cabeza de borrador mientras el tronco principal verifica sin pérdida. Frente a un oráculo BF16 puro se reporta KLD medio de 0,008149 nats, 94,25% de acuerdo top-1 y perplejidad 14,2059 frente a 14,0727 (1,0095x).

## Capacidades
- Generación de texto multimodal: pipeline `image-text-to-text`, con reconocimiento de imágenes mediante la torre de visión Pixtral de 30 capas verificada por el autor.
- Razonamiento y modo de esfuerzo configurable: la plantilla `mistrallarge5.jinja` acepta `low`, `high` o `max` en `reasoning_effort`; el preset añade un mapeo para valores por defecto de clientes OpenAI.
- Generación de código y edición de ficheros: es una de las cargas medidas en su banco de pruebas (categorías `code` y `file_edit`).
- Matemáticas, resumen, JSON estructurado, prosa y chat: todas aparecen como cargas evaluadas en BetterBench.
- Llamada a herramientas: el autor confirma estructura `[TOOL_CALLS]` y capacidades multimodales y de herramientas verificadas.
- Generación asistida por decodificación especulativa MTP acoplada en TP1, TP2 y TP4, con coincidencia exacta reportada `spec 3/4 == spec 0`.
- Contexto largo: 512K tokens con KV en FP8 en la configuración TP4 con todo residente en VRAM.
- Servicio concurrente: hasta c=8 y c=16 en las pruebas del autor.
- Multi-step reasoning y agentes: no hay evidencia específica declarada en la información disponible más allá de las cargas de razonamiento y de la verificación de tool calling.

## Casos de uso
- Atención al cliente automatizada: con 512K tokens de contexto y KV en FP8 en cuatro R9700, el modelo sostiene conversaciones multi-turno largas con historial extenso; el modo `reasoning_effort` permite bajar a `low` en atención ordinaria y subir a `high` en reclamaciones complejas.
- Edición de código asistida en producción: la carga `file_edit` rinde 410,0 tok/s en la configuración ponderada medida por el autor, y el tokenizador de 262.144 tokens cubre vocabulario de programación sin fragmentar en exceso; encaja en flujos de parcheo automático de ficheros con verificación posterior.
- Generación de código y pruebas en CI: con soporte de `[TOOL_CALLS]` y hasta 943,6 tok/s agregados en c=8, el modelo puede atender peticiones concurrentes de varios jobs de integración sin saturar.
- Análisis documental con imágenes: al recibir imagen y texto, sirve para extraer datos de capturas, diagramas o facturas escaneadas en pipelines de digitalización, aprovechando la torre Pixtral.
- Resumen de documentos largos: la carga `summarization` mide 404,6 tok/s y el prefill en frío a 64K alcanza 13.490,1 tok/s, lo que hace practicable resumir contratos, actas o informes extensos sin troceado agresivo.
- Razonamiento estructurado para salida JSON: la carga `json` es la más rápida (431,0 tok/s) y el modelo admite mapeo de `reasoning_effort` para clientes OpenAI, útil en backends que devuelven objetos validados.
- Despliegue sobre hardware AMD sin CUDA: el contenedor permite inferencia en GPUs RDNA4 gfx1201 con ROCm y Radiance, escenario relevante en entornos donde no hay acceso a CUDA ni a GPUs NVIDIA de gran memoria.
- Prototipado de agentes con decodificación especulativa: el borrador MTP con lista corta de vocabulario reduce lecturas de cabeza y valida tareas de generación larga a latencias controladas (update p99 de 9,6 ms).

## Benchmarks y rendimiento
Calidad frente al oráculo BF16 puro (539 posiciones, 16 documentos retenidos, vocabulario completo de 262.144 tokens):

| Metrica | Valor |
|---|---|
| KLD media | 0,008149 nats |
| Acuerdo top-1 | 94,25% |
| Perplejidad | 14,2059 frente a 14,0727 (1,0095x) |
| Determinismo TP4 | 300/300 respuestas codiciosas bit-idénticas |
| Coincidencia especulativa | `spec 3/4 == spec 0` exacta |

Throughput en Radiance v2.13.0 + TP4-Lab, BetterBench 26.12.2.2, 4x R9700 TP4 con límite estricto de 210 W y -70 mV, contexto 512K:

| Metrica | Valor |
|---|---|
| Decodificación ponderada combinada | 382,1 tok/s (update p99 9,6 ms, TTFT p50 43,4 ms) |
| JSON / file_edit / summarization | 431,0 / 410,0 / 404,6 tok/s |
| Math / code | 403,4 / 397,6 tok/s |
| Reasoning / chat / prose | 337,5 / 335,8 / 328,2 tok/s |
| Concurrencia c=8 | 943,6 tok/s agregados |
| Prefill en frío 2K / 8K / 16K / 32K / 64K | 11.018,9 / 13.402,0 / 13.607,5 / 13.749,5 / 13.490,1 tok/s |

Comparativa histórica v2.10.1 (BetterBench 0.6.1, 4x R9700 TP4 a 210 W) entre referencia BF16-trunk, base IQ8R-Head EP4 y Width-Split con `spec=4`:

| Metrica | BF16-trunk TP4 | IQ8R-Head EP4 | Width-Split `spec=4` |
|---|---:|---:|---:|
| Decode combinado ponderado | 214,7 tok/s | 232,5 tok/s | 319,2 tok/s (+48,7% frente a BF16) |
| Math / JSON | 237,5 / 254,5 | 255,3 / 254,0 | 352,8 / 359,0 |
| Summarization / file_edit | 227,8 / 239,1 | 243,4 / 260,2 | 362,2 / 353,5 |
| Code / chat | 208,9 / 189,1 | 246,4 / 224,5 | 325,1 / 291,6 |
| Reasoning / prose | 210,0 / 167,8 | 207,5 / 191,1 | 293,8 / 249,7 |
| TTFT p50 / update p99 | 54 / 13,2 ms | 45 / 11,2 ms | 41 / 9,1 ms |
| Concurrencia c1 / c4 | — / 485,0 tok/s | 220,0 / 561,7 | 294,9 / 694,8 |
| Concurrencia c8 / c16 | — | 792,0 / 1.006,1 | 861,8 / 998,7 (938,5 / 1.059,8 con `spec=3`) |
| Prefill 8K / 16K / 32K / 64K | — | 8.636 / 8.540 / 8.329 / 7.891 | 9.924 / 10.011 / 9.848 / 9.279 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU) en la información disponible; las cifras anteriores miden calidad de cuantización y rendimiento de inferencia.

## Requisitos de hardware
- Tarjeta principal: 4x AMD Radeon R9700 de 32 GB en colocación `all_vram`, con unos 13,0 GiB de pesos por tarjeta y la torre de visión en RAM fijada; el contenedor pesa 54,93 GiB.
- Configuración alternativa: 2x R9700 de 32 GB más 128 GB de RAM en modo `expert_tiered`, con un coste estimado de 50,0 tok/s y 7,83 GiB por tarjeta de KV en TP2 con 192 GiB.
- Soporte de GPUs: el contenedor apunta a RDNA4 gfx1201 con ROCm y Radiance; no se declara compatibilidad con NVIDIA, A100, H100 ni con GPUs de consumo tipo RTX 4090.
- Opciones de despliegue: servidor Radiance v2.13.0 con TP4-Lab (ABI 53), usando la configuración `configs/nemochonk-nano-tp4-allvram.yaml`, kernels `libr4d,spechub,libavx,libgeneric,libref`, `gpu-headroom-mib: 96`, `tp: 4` y alias `mistral-5-nano` o `nemochonk-nano-95b`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Ajustes obligatorios en multi-GPU RDNA4: `mistrallarge5.shortcut-overlap: "off"` y `mistrallarge5.weight-prefetch: "off"` para evitar bloqueos de arbitraje de cola dual en MES. El mapeo `reasoning-effort-map` es necesario si el cliente envía valores como `off`, `none`, `minimal`, `medium`, `auto` o `xhigh`, porque la plantilla solo acepta `low`, `high` y `max`.
- Latencia y throughput: TTFT p50 de 43,4 ms, update p99 de 9,6 ms, 382,1 tok/s ponderados en un solo flujo, 943,6 tok/s agregados en c=8 y prefill en frío de 13.490,1 tok/s a 64K, siempre sobre la configuración TP4 de cuatro R9700 limitadas a 210 W.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD | 95,2B totales / 6,7B activos | 512K (preset FP8 KV) | 382,1 tok/s ponderado, c=8 943,6 tok/s, TTFT p50 43,4 ms (4x R9700 TP4) | mistral-5-ecosystem-open-weight-license | Hugging Face, formato `.rad`, Radiance v2.13.0 |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (modelo base) | 95,2B totales / 6,7B activos | No disponible | No aplica cuantización del contenedor; referencia BF16-trunk 214,7 tok/s en el mismo test | Licencia Mistral de pesos abiertos | Hugging Face, pesos originales |
| `Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD` | 422B-A24B (poda sin pérdida) | No disponible | 162,0 tok/s ponderado, 371,6 tok/s en c=8, prefill frío 64K de 4.668,4 tok/s en TP4; 50,0 tok/s en TP2 con 192 GiB | Licencia Mistral de pesos abiertos | Hugging Face, contenedor GPTQ de 165,60 GiB |

No hay disponibles comparaciones con modelos de arquitectura equivalente fuera del ecosistema de contenedores del mismo autor.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos específicos en la información disponible; el modelo hereda los del modelo base y de su corpus, no descrito.
- Alucinación: no hay evaluaciones de fidelidad factual publicadas; los únicos indicadores de calidad son métricas de cuantización frente al oráculo BF16 (KLD 0,008149 nats, 94,25% top-1) y no miden tasa de alucinación.
- Idiomas: la model card no declara lista de idiomas soportados, por lo que no puede garantizarse calidad multilingüe fuera del uso habitual del tokenizador Tekken v15 de 262.144 tokens.
- Licencia: `mistral-5-ecosystem-open-weight-license` con `license: other`; no es una licencia permisiva estándar y debe revisarse LICENSE.md antes de cualquier uso comercial o redistribución.
- Dependencia fuerte de hardware y runtime: el formato `.rad` y el servidor Radiance v2.13.0 con ABI 53 no son estándar; no hay soporte declarado para vLLM, llama.cpp, Ollama ni GPUs NVIDIA, lo que limita la portabilidad.
- Restricciones de configuración: con `reasoning_effort` fuera de `low`, `high` o `max` el servidor puede devolver HTTP 400 si no se aplica el mapeo; los ajustes de `shortcut-overlap` y `weight-prefetch` deben estar desactivados en RDNA4 multi-GPU para no sufrir bloqueos.
- Extremos de concurrencia: en la comparativa histórica, c=16 con `spec=4` (998,7 tok/s) rinde ligeramente menos que con `spec=3` (1.059,8 tok/s), lo que indica un punto de saturación concreto que conviene calibrar antes de fijar el despliegue.
- Decodificación especulativa: el borrador MTP usa una lista corta de 65.536 de los 262.144 tokens, con porción por defecto de 49.152; en dominios con vocabulario poco frecuente la tasa de aceptación puede caer, aunque el tronco principal verifica sin pérdida.
- Trazabilidad de resultados: todas las cifras de throughput provienen del banco de pruebas del propio autor (BetterBench 26.12.2.2 y 0.6.1), sin replicación independiente disponible.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime y configuraciones: https://github.com/Pearcenator/RadianceTP4-Lab
- Configuración TP4 usada: https://github.com/Pearcenator/RadianceTP4-Lab/blob/main/configs/tp4-nemochonk-nano-allvram.yaml
- Contenedor hermano de 422B: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Fichero de checksums: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Nano-95B-IQR-V4-RAD/blob/main/LICENSE.md
