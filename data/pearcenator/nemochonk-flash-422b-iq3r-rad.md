# Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD

## Resumen

NemoChonk-Flash-422B-IQ3R-RAD es una conversión cuantizada del modelo multimodal Mistral 5 NemoChonk Flash Preview (422,1B parámetros totales, 24,1B activos) publicada por Pearcenator en formato `.rad`, el contenedor propio del motor de inferencia Radiance v2.10.1. El modelo base, desarrollado por Mistral AI, es un transformer de mezcla de expertos (MoE) con capacidad de visión (pipeline `image-text-to-text`) y cabeza MTP (multi-token prediction) para decodificación especulativa.

La conversión aplica cuantización IQ3R (3,52 bits por peso en texto, 3,59 bpw en total) con calibración Hessiana EXPCALIB frente a un oráculo MXFP4 de referencia, reduciendo el peso del modelo de 224,5 GiB a 176,27 GiB. El objetivo declarado es ejecutar el modelo en configuraciones TP4 sobre 4 GPU AMD Radeon AI PRO R9700 (RDNA4, `gfx1201`, 32 GiB cada una) con reparto de expertos entre VRAM y RAM del host.

Es relevante porque demuestra inferencia de un MoE de 422B parámetros en hardware de consumo profesional AMD, con métricas de calidad (KLD mediana de 0,009472 nats frente al oráculo) y rendimiento medidos (138,4 tok/s de decodificación en un solo stream, 221,8 tok/s agregados a concurrencia 8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (visión Pixtral de 30 capas + cabeza MTP) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 256K por defecto; hasta 1M con `--kv-streaming on` (8 carriles) |
| Tipos de cuantizacion | IQ3R (3,52 bpw texto / 3,59 bpw total), IQ8R en el tronco, int8 en `output.weight`, MXFP4 nativo en el oráculo Tier-0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.rad` (contenedor Radiance v2.10.1, `RAD_ABI_VERSION` 51) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Mistral AI con 422,1B parámetros totales y 24,1B activos por token. Incluye un codificador de visión Pixtral de 30 capas, una cabeza MTP (multi-token prediction) usada para decodificación especulativa y un vocabulario Tekken v15 de 262.144 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La conversión de Pearcenator introduce varias innovaciones técnicas: cuantización IQ3R con trellis `tcq=16 tcq_code=mad` y transformada `fwht128`, usando `u4` en las bandas de entrada y salida (`blk.1..11` y `blk.82..91`) y `u3` en las capas intermedias (`blk.12..81`), con calibración Hessiana EXPCALIB contra el oráculo MXFP4 Tier-0. El tronco usa IQ8R rotado (`group=128` en `gdp_out` para TP4) y la cabeza de salida int8 sin rotar. Se acompaña de una lista de vocabulario compartida (`nemochonk-draft-vocab.txt`, 49.152 IDs por defecto) que reduce las lecturas de la cabeza de borrador MTP en un factor de 10,7x. El reparto de expertos es `expert-split: width` con columnas alineadas a 512 (`2048/1536` por tarjeta) y `expert_tiered` para combinar VRAM y RAM del host.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Comprensión de imagen y texto (pipeline `image-text-to-text`, codificador Pixtral de 30 capas).
- Decodificación especulativa mediante cabeza MTP con vocabulario de borrador compartido (`num-speculative-tokens: 3`).
- Modo de razonamiento: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Inferencia en paralelo de tensores TP1/TP2/TP4 con determinismo bit a bit en greedy (300/300 respuestas idénticas verificadas).

## Casos de uso

- Inferencia local de un MoE de 422B en estaciones de trabajo AMD: el contenedor está diseñado para 4x Radeon AI PRO R9700 (32 GiB cada una) más 256 GB de RAM, con `expert_tiered` que mantiene ~118 GiB en VRAM activa y ~58 GiB en DDR4 fijada, sin necesidad de almacenamiento NVMe.
- Atención al cliente multimodal: el modelo acepta entradas de imagen y texto con contexto de 256K tokens por defecto, lo que permite conversaciones multi-turno con historial extenso y capturas o documentos adjuntos.
- Procesamiento de documentos largos: con 1M de contexto mediante `--kv-streaming on` (8 carriles), es adecuado para resumen y extracción sobre contratos, informes o expedientes de gran tamaño.
- Generación de código y edición de ficheros: los benchmarks BetterBench miden 139,3 tok/s en `code` y 153,4 tok/s en `file_edit` en un solo stream, lo que lo hace viable para asistentes de edición interactiva.
- Razonamiento matemático y JSON estructurado: 163,6 tok/s en `math` y 154,1 tok/s en `json` con TTFT p50 de 127 ms, apto para pipelines que requieren salida estructurada de baja latencia.
- Servicio concurrente en producción: a concurrencia 8 sostiene 221,8 tok/s agregados (31,6 tok/s medianos por petición) y a concurrencia 16, 218,7 tok/s agregados, suficiente para un servidor de inferencia compartido por un equipo.
- Prefill de contextos largos: 3.405 tok/s medianos a 64K tokens (3.401 tok/s en el percentil 1), útil para tareas de análisis sobre entradas extensas.
- Despliegue con decodificación especulativa: la cabeza MTP con vocabulario de borrador de 49.152 IDs reduce las lecturas de la cabeza de borrador sin pérdida de exactitud en la verificación del tronco.

## Benchmarks y rendimiento

Calidad frente al oráculo MXFP4 Tier-0 (224,5 GiB), medida con `kld_paired.py` sobre 16 documentos multi-dominio, vocabulario completo de 262.144 tokens, `tp=4`:

| Metrica | Valor |
|---|---|
| KLD mediana vs oraculo MXFP4 | 0,009472 nats (3,7x por debajo del umbral de 0,035) |
| KLD media / p99 | 0,015013 / 0,087173 nats |
| Perplejidad (16/16 docs) | 11,7768 |
| Consistencia width-split s4 vs s1 | 0,001651 nats |
| Determinismo TP4 greedy | 300/300 respuestas identicas |
| Paridad decodificacion especulativa | 3 tokens especulativos identicos a `spec: 0` en greedy |

Rendimiento medido con BetterBench 0.6.1 en 4x R9700 (`gfx1201`, 32 GiB, PCIe 4.0 x16, 210 W / -70 mV, `kv-cache-dtype: fp8`, `num-speculative-tokens: 3`):

| Carga (BetterBench 0.6.1, 4x R9700 TP4) | Valor |
|---|---|
| Decodificacion single-stream (mediana ponderada) | 138,4 tok/s |
| `math` / `json` / `file_edit` / `summarization` | 163,6 / 154,1 / 153,4 / 149,1 tok/s |
| `code` / `reasoning` / `chat` / `prose` | 139,3 / 127,3 / 123,2 / 118,8 tok/s |
| TTFT p50 / update p99 | 127 ms / 22,1 ms |
| Agregado concurrencia c1 / c4 / c8 / c16 | 118,0 / 193,2 / 221,8 / 218,7 tok/s |
| Decodificacion mediana por peticion c4 / c8 / c16 | 52,7 / 31,6 / 16,1 tok/s |
| Prefill frio 8K / 16K / 32K / 64K | 3.112 / 3.097 / 3.174 / 3.405 tok/s |

Nota de ajuste del autor: en `gfx1201` con múltiples rangos hay que mantener `shortcut-overlap: "off"` y `weight-prefetch: "off"`; abrir una segunda cola AQL (`lane1`) provoca bloqueos del planificador MES de RDNA4 y baja la decodificación single-stream de 138,4 a 59,2 tok/s y c=8 de 221,8 a 81,1 tok/s.

## Requisitos de hardware

- VRAM: el contenedor pesa 176,27 GiB en disco. En configuración `expert_tiered` sobre 4x R9700 se usan ~118 GiB de VRAM activa más ~58 GiB de DDR4 fijada en el host.
- Configuración de referencia: 4x AMD Radeon AI PRO R9700 (32 GiB GDDR6, `gfx1201`) + 256 GB de RAM para 256K de contexto y 16 secuencias concurrentes, sin tier de disco. Con 128 GB de RAM el contexto baja a 131K.
- No cabe en GPU de consumo NVIDIA ni en una única tarjeta; requiere el motor Radiance v2.10.1 (`RAD_ABI_VERSION` 51) y el stack `Pearcenator/RadianceTP4-Lab` con los PR apilados sobre `constantix/radiance-nemochonk`.
- Opciones de despliegue: Radiance v2.10.1 con presets TP4 en `configs/` (`nemochonk-flash-tp4-256gib.yaml` por defecto; `nemochonk-flash-tp4-1m-8lane-256gib.yaml` para 1M de contexto). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento estimado: 138,4 tok/s single-stream, 221,8 tok/s agregados a c=8, TTFT p50 de 127 ms y prefill de 3.405 tok/s a 64K en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD | 422,1B totales / 24,1B activos | 256K (1M con kv-streaming) | `.rad`, 4x R9700 + 256 GB RAM | mistral-5-ecosystem-open-weight-license |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (oraculo Tier-0 MXFP4) | 422,1B totales / 24,1B activos | no disponible | MXFP4, 224,5 GiB | mistral-5-ecosystem-open-weight-license |
| Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD | 95B (variante Nano) | no disponible | `.rad`, 54,93 GiB, 4x 32 GB | no disponible |

La comparativa se limita a variantes del mismo linaje NemoChonk; no se dispone de datos de modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other": hay que revisar `LICENSE.md` antes de cualquier uso comercial.
- El formato `.rad` está atado a Radiance v2.10.1 (`RAD_ABI_VERSION` 51) y al stack de PRs de Pearcenator; no es portable a otros motores sin conversión.
- El hardware objetivo es exclusivamente AMD RDNA4 (`gfx1201`) con TP4; no hay soporte documentado para CUDA ni para GPU de consumo individual.
- La cuantización IQ3R introduce una divergencia medible frente al oráculo MXFP4 (KLD mediana de 0,009472 nats, p99 de 0,087173 nats); en tareas sensibles a la exactitud conviene validar contra el modelo base.
- El ajuste de inferencia es frágil: activar `shortcut-overlap`, `weight-prefetch` o una segunda cola AQL degrada el rendimiento entre 2 y 3 veces.
- No se dispone de información sobre sesgos, idiomas soportados, riesgo de alucinación ni comportamiento en tool calling o agentes.
- El repositorio tiene 0 descargas y 6 likes en el momento de la consulta: es una conversión reciente y poco validada por la comunidad.
- El contexto de 1M requiere `--kv-streaming on` con 8 carriles y 256 GB de RAM; con 128 GB el límite práctico es 131K.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante Nano: https://huggingface.co/Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Stack TP4: https://github.com/Pearcenator/RadianceTP4-Lab
- Repositorio de integración: https://github.com/constantix/radiance-nemochonk
- PRs apilados: https://github.com/constantix/radiance-nemochonk/pull/1 y https://github.com/constantix/radiance-nemochonk/pull/2
