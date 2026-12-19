# Pearcenator/NemoChonk-Flash-422B-IQ3R-S-RAD

## Resumen

NemoChonk-Flash-422B-IQ3R-S-RAD es una cuantización comunitaria del modelo Mistral 5 NemoChonk Flash Preview (422,1B de parámetros totales y 24,1B activos, arquitectura MoE) empaquetada en el formato `.rad` de Radiance para GPUs AMD RDNA4 (`gfx1201`). La publica el usuario Pearcenator y está pensada para servir el modelo en configuraciones tensor-parallel de 4 vías (TP4) sobre 4x Radeon AI PRO R9700 de 32 GiB, con reparto de expertos entre VRAM y RAM del host.

El paquete incluye un contenedor de pesos cuantizados IQ3R-S (trellis IQR-V4 con calibración Hessiana), un tronco IQ8R rotado, cabeza de salida en int8 y una cabeza MTP (multi-token prediction) que habilita decodificación especulativa. También aporta recetas de conversión, plantilla de chat, presets de servicio TP4 y una lista de vocabulario compartida para el borrador especulativo.

Su relevancia radica en que demuestra que un MoE de 422B puede servirse en hardware AMD consumer/prosumer de 32 GB por tarjeta con calidad cercana al oráculo nativo MXFP4 (KLD mediana de 0,009472 nats) y un rendimiento medido de 138,4 tok/s en decodificación de un solo flujo sobre 4x R9700.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Mistral 5 NemoChonk Flash) con vision encoder Pixtral de 30 capas y cabeza MTP |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 256K por defecto; 1M (1.048.576 tokens) con preset de 8 carriles y `--kv-streaming on` |
| Tipos de cuantizacion | IQ3R-S (trellis IQR-V4, `tcq=16`, `fwht128`; `u4` en bandas de entrada/salida `blk.1..11` y `blk.82..91`, `u3` en capas intermedias `blk.12..81`), tronco IQ8R rotado (`group=128`), cabeza LM en int8 sin rotar (`group=128`), cabeza MTP en IQ8R |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | Contenedor `.rad` de Radiance v2.10.1 (ABI 51); tamano 176,27 GiB (189.270.589.440 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 422,1B de parámetros totales con 24,1B activos, derivado de `mistralai/NemoChonk-Flash-422B-A24B-Preview`. Incluye un encoder de visión Pixtral de 30 capas (pipeline `image-text-to-text`) y una cabeza MTP para decodificación especulativa. La cuantización IQ3R-S aplica un esquema trellis IQR-V4 con `tcq=16`, `tcq_code=mad` y transformada FWHT de 128 puntos sobre los expertos, con bandas diferenciadas: `u4` en las capas de entrada y salida (`blk.1..11` y `blk.82..91`) y `u3` en las capas intermedias (`blk.12..81`). Los expertos se calibraron con `EXPCALIB` (Hessiano) frente al oráculo nativo MXFP4 Tier-0.

El tronco se cuantiza a IQ8R rotado con `group=128` en `gdp_out` para TP4, la cabeza de salida `output.weight` queda en int8 sin rotar (`group=128`) y la cabeza MTP en IQ8R. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-dominio (categorías medidas: math, json, file_edit, summarization, code, reasoning, chat, prose).
- Procesamiento de imagen y texto (`image-text-to-text`) mediante el encoder de visión Pixtral de 30 capas.
- Decodificación especulativa mediante cabeza MTP con vocabulario borrador reducido a 49.152 tokens (de 262.144 totales), con verificación sin pérdida en el tronco.
- Servicio en tensor-parallel TP1, TP2 y TP4 con `expert-split: width`.
- Contexto largo: 256K por defecto y hasta 1M tokens con streaming de KV en 8 carriles.
- Determinismo bit a bit en decodificación greedy bajo TP4 (300/300 respuestas idénticas medidas).
- Soporte de tool calling / function calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia de contexto largo en hardware AMD: desplegar el modelo con 256K de contexto por defecto en 4x R9700 + 256 GB de RAM permite atender documentos extensos (informes, contratos, bases de código) sin truncar, con TTFT p50 de 127 ms y prefill de 3.405 tok/s a 64K.
- Asistente multimodal sobre documentos escaneados: el pipeline `image-text-to-text` con encoder Pixtral permite extraer y razonar sobre texto en imágenes junto con el contexto textual en la misma conversación.
- Generación y edición de código en pipelines internos: la categoría `code` rinde 139,3 tok/s y `file_edit` 153,4 tok/s en un solo flujo, suficiente para asistentes de edición de ficheros y revisión de parches.
- Procesamiento batch de resúmenes y extracción JSON: `summarization` (149,1 tok/s) y `json` (154,1 tok/s) son las cargas más rápidas medidas, adecuadas para pipelines de extracción estructurada sobre grandes volúmenes.
- Razonamiento matemático asistido: `math` alcanza 163,6 tok/s, el mejor resultado de la batería, útil para tutores o validadores de cálculos con verificación paso a paso.
- Servicio concurrente de chat: con `c8` el agregado es de 221,8 tok/s (31,6 tok/s medianos por petición) y con `c16` de 218,7 tok/s (16,1 tok/s por petición), viable para equipos pequeños con varias sesiones simultáneas.
- Evaluación de cuantizaciones y reproducibilidad: el paquete incluye recetas de conversión, hashes SHA-256 y métricas KLD frente al oráculo MXFP4, lo que permite auditar la pérdida de calidad de IQ3R-S en despliegues propios.

## Benchmarks y rendimiento

Calidad frente al oráculo nativo MXFP4 Tier-0 (224,5 GiB), medida con `kld_paired.py` sobre 16 documentos multi-dominio, vocabulario completo de 262.144 tokens, `tp=4`, `tp-wire: exact`, `expert-split: width`:

| Metrica | Valor |
|---|---|
| KLD mediana vs oraculo MXFP4 | 0,009472 nats |
| KLD media / p99 | 0,015013 / 0,087173 nats |
| Perplejidad (16/16 docs) | 11,7768 |
| Consistencia width-split `s4` vs `s1` | 0,001651 nats |
| Determinismo greedy TP4 | 300/300 respuestas identicas |
| Paridad de decodificacion especulativa | `num-speculative-tokens: 3` coincide token a token con `spec: 0` |

Rendimiento medido con BetterBench 0.6.1 en 4x AMD Radeon AI PRO R9700 (32 GiB GDDR6, PCIe 4.0 x16, 210 W / -70 mV, `expert_tiered`, `kv-cache-dtype: fp8`, `num-speculative-tokens: 3`, `draft-vocab-rows: 49152`):

| Carga | Rendimiento |
|---|---|
| Decodificacion combinada de un flujo (mediana ponderada) | 138,4 tok/s |
| `math` / `json` / `file_edit` / `summarization` | 163,6 / 154,1 / 153,4 / 149,1 tok/s |
| `code` / `reasoning` / `chat` / `prose` | 139,3 / 127,3 / 123,2 / 118,8 tok/s |
| TTFT p50 / update p99 | 127 ms / 22,1 ms |
| Concurrencia `c1` / `c4` / `c8` / `c16` agregada | 118,0 / 193,2 / 221,8 / 218,7 tok/s |
| Decodificacion mediana por peticion a `c4` / `c8` / `c16` | 52,7 / 31,6 / 16,1 tok/s |
| Prefill en frio 8K / 16K / 32K / 64K | 3.112 / 3.097 / 3.174 / 3.405 tok/s |

## Requisitos de hardware

- VRAM: el contenedor ocupa 176,27 GiB en disco; en la configuración medida con `expert_tiered` se usan aproximadamente 118 GiB de VRAM activa (con préstamo elástico de VMM) y unos 58 GiB en DDR4 fijada en el host.
- Configuración de referencia: 4x Radeon AI PRO R9700 de 32 GiB (RDNA4, `gfx1201`) + 256 GB de RAM del host, sin uso de NVMe, con contexto de 256K por defecto o 1M en 8 carriles con `--kv-streaming on`.
- Configuración reducida: 4x R9700 + 128 GB de RAM permite 131K de contexto con 0 B de tier en disco.
- No cabe en una GPU consumer individual; requiere el conjunto TP4 de cuatro tarjetas de 32 GiB.
- Despliegue: Radiance v2.10.1 (ABI 51) con el repositorio Pearcenator/RadianceNemoChonk; no se mencionan soportes para vLLM, llama.cpp, Ollama o TGI.
- Rendimiento de referencia: 138,4 tok/s en un flujo, 221,8 tok/s agregados a `c8`, TTFT p50 de 127 ms y prefill de 3.405 tok/s a 64K.
- Ajuste crítico en RDNA4: mantener `shortcut-overlap: "off"` y `weight-prefetch: "off"`; abrir un segundo carril de hardware (`lane1`) provoca bloqueos del planificador MES y reduce la decodificación de 138,4 a 59,2 tok/s y `c=8` de 221,8 a 81,1 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-IQ3R-S-RAD (este) | 422,1B totales / 24,1B activos | 256K (1M con streaming KV) | 138,4 tok/s single-stream en 4x R9700; KLD 0,009472 vs oraculo MXFP4 | mistral-5-ecosystem-open-weight-license | Hugging Face, contenedor `.rad` para Radiance |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422,1B totales / 24,1B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD | 95B (A7B) | no disponible | no disponible | no disponible | Hugging Face, 54,93 GiB en 4x 32 GB |

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license` (`license: other`): es necesario revisar `LICENSE.md` antes de cualquier uso comercial; no se detallan aquí sus restricciones.
- La cuantización IQ3R-S introduce una pérdida medible frente al oráculo MXFP4 (KLD mediana de 0,009472 nats), aceptable según el umbral del autor (0,035) pero no nula.
- Requiere hardware AMD RDNA4 (`gfx1201`) y el runtime Radiance v2.10.1 con ABI 51; no es portable a ecosistemas CUDA ni a otros formatos sin reconversión.
- El rendimiento publicado depende de ajustes concretos de servicio (`expert_tiered`, `expert-split: width`, un solo carril `lane0`); configuraciones alternativas pueden degradar el throughput hasta un 57 % según las mediciones del autor.
- El modelo es una vista previa (`Preview`) del modelo base; puede haber cambios en versiones posteriores.
- Idiomas soportados no disponibles en la información proporcionada; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-IQ3R-S-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Repositorio de integración: https://github.com/Pearcenator/RadianceNemoChonk
- PRs de integración: https://github.com/constantix/radiance-nemochonk/pull/1 y https://github.com/constantix/radiance-nemochonk/pull/2
- Repositorio base de integración: https://github.com/constantix/radiance-nemochonk
- Variante Nano 95B-A7B: https://huggingface.co/Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD
