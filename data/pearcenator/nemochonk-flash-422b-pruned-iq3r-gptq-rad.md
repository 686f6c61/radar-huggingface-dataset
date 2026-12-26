# Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD

## Resumen

NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD es una cuantización comunitaria de tipo "lossless prune" realizada por el usuario Pearcenator sobre el modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un modelo MoE latente con 422.000 millones de parámetros totales y 24.000 millones activos, orientado a tareas de razonamiento, generación de texto y visión (componente Pixtral en BF16). El paquete redistribuye los pesos en un contenedor nativo del motor de inferencia Radiance (`.rad`), no en safetensors ni en GGUF.

El trabajo combina poda sin pérdida de 11 capas MoE dispersas (por debajo de `2^-15`) con una mezcla de rates cuantizados propios del formato IQR-V4 (`u3` y `u4`, con GPTQ Hessiano de calibración por expertos en las capas `w2` podadas) e `i8` para proyecciones del tronco y la cabeza LM. El resultado pesa 165,60 GiB activos (frente a los 176,27 GiB de la variante sin podar) y está verificado sobre 4 GPU AMD Radeon AI PRO R9700 en ROCm 7.2 con tensor parallelism TP4.

Su relevancia ahora es acotada pero técnica: demuestra un pipeline de compresión agresivo que reduce el tamaño del checkpoint un 6 % manteniendo métricas de calidad casi idénticas (KLD media 0,011739 frente a 0,010360 del stock), y con un throughput de decodificación de 145,2 tok/s en TP4. Es un artefacto experimental de una semana de antigüedad, con 1.519 descargas y sin licencia declarada en el repositorio, orientado a investigadores que quieran reproducir cuantizaciones extremas de MoE grandes en hardware RDNA4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con componente de visión Pixtral BF16 y drafter MTP-3 |
| Parametros totales | 422.000 millones (422B) |
| Parametros activos | 24.000 millones (24B) |
| Longitud de contexto | No disponible en la información proporcionada (el benchmark evalúa prefill hasta 64K tokens, pero no se declara contexto máximo) |
| Tipos de cuantizacion | IQR-V4 mixto: `u3` (25 matrices gate_up y 20 ffn_down sin podar, 11 gate_up podadas + `mtp.blk.92`), `u4` (11 `ffn_down_exps` podadas con GPTQ Hessiano + 5 capas keystone de salida `blk.77, 79, 81, 84, 86`), `i8` (proyecciones del tronco y `output.weight` LM head con `group=128`), BF16 para visión Pixtral y embeddings |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Contenedor Radiance (`.rad`, archivo `nemochonk-flash-422b-pruned-iq3r-gptq.rad`, 165,72 GiB), SHA-256 `de23ea87b6b70d9531da53665167c5d945bbf7dd874be78fec5b9a1af337a282` |

## Arquitectura y entrenamiento

El modelo base es un MoE latente de 422B parámetros totales y 24B activos, con embebido de visión Pixtral en BF16 y un drafter de decodificación especulativa MTP-3 cuantizado en `u3`. El proceso de cuantización sobre el que se ha trabajado es el siguiente: partiendo del check `IQ3R-S` sin podar (176,27 GiB), se han podado sin pérdida 11 capas MoE dispersas (`blk.5, 7, 12, 14, 16, 19, 21, 23, 26, 28, 30`) y se han recuantizado las matrices de expertos con tasa `u3` o `u4` según recipe rules específicas del formato IQR-V4 (`tcq=16, tcq_code=mad`).

La innovación técnica más destacable es el tratamiento diferencial de las matrices `w2` (`ffn_down_exps`) de las capas podadas: al eliminar el sumidero de ruido de neuronas muertas (`fwht128`), la MSE de salida es 1,17x-3,50x mayor a tasa equivalente, por lo que todas ellas se promueven a `u4` con calibración Hessiana `EXPCALIB` (TCQ con `transform=fwht128`, `tcq_gain=1.12`, `damp=0.01`, `tcq_order=0`). Mantener `tcq_order=0` con `tcq_colf=1` evita un bug conocido en `libquant/lq_registry.cpp:209`. Además, dicha uniformidad en `u4` colapsa las clases mixtas de slabs en el planificador y eleva la residencia de expertos en VRAM del 81 % al 85 %. No se detalla en la información disponible el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto en inglés en formato chat, prosa, resumen y razonamiento.
- Generación y edición de código (`code`, `file_edit`, `json`) verificada con BetterBench.
- Razonamiento matemático (`math` en el benchmark).
- Capacidad de visión: componente Pixtral en BF16 heredado sin modificar del check original.
- Decodificación especulativa con drafter MTP-3 cuantizado en `u3` (aceptación del 68,7 % global sin draft-suffix, hasta 88-98 % con SuffixDecoding activado).
- Robustez en peticiones técnicas de sysadmin: 12/12 pruebas limpias en SSH, rotación de claves, `sudoers`, `nftables`, `seccomp`, WireGuard, NVMe AER, `LoadCredential`, TLS, `journalctl`, `curl` y ZFS rollback.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible explícitamente en la model card.
- Multilingüismo: no; el tag de idioma declarado es únicamente inglés.

## Casos de uso

- Inferencia de un MoE de 422B en hardware RDNA4 con 4 GPU: caso central para el que está pensado el artefacto; el contenedor `.rad` está verificado en 4x Radeon AI PRO R9700 (128 GiB VRAM) con 4,04 GiB/card de KV.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia reproducible para estudiar el impacto de podar capas MoE dispersas y promocionar `w2` a `u4` con GPTQ Hessiano frente a la variante stock.
- Servicio de chat interactivo de baja latencia: con TTFT p50 de 107,6 ms en TP4 y 145,2 tok/s ponderados, es viable como motor de chat en un rig dedicado.
- Generación de código en pipelines de desarrollo: la categoría `code` alcanza 147,2 tok/s en TP4 y `file_edit` 160,6 tok/s, con salida JSON a 161,6 tok/s, útil para tareas de edición y generación estructurada.
- Procesamiento de documentos grandes: el prefill alcanza 4.596,4 tok/s en 32K y 4.528,2 tok/s en 64K, lo que permite resumir y analizar contenido extenso (categoría `summarization` a 154,4 tok/s).
- Atención al cliente automatizada multi-turno: la concurrencia en TP4 soporta hasta 294,5 tok/s agregados con c=8 sin degradar la calidad de servicio, apto para un servicio con varios usuarios simultáneos.
- Razonamiento matemático y resolución de problemas: la categoría `math` es la más rápida (170,7 tok/s) en TP4, indicado para pipelines de cálculo simbólico o verificación formal.
- Despliegue en 2 GPU con presupuesto reducido: la configuración TP2 (2x R9700, 64 GiB) ofrece 50,0 tok/s y prefill de 2.005,9 tok/s en 32K, suficiente para usos internos o demos.

## Benchmarks y rendimiento

Calidad (KLD evaluada sobre el conjunto `kld-pruned-tier0`, 85.836 tokens / 61 documentos):

| Modelo | Tamano activo | KLD media | KLD p99 | Top-1 | PPL (ref 3.3999) |
|---|---:|---:|---:|---:|---:|
| Stock `IQ3R-S` (sin podar) | 176,27 GiB | 0,010360 | 0,10974 | 96,421 % | 3,4222 (1,0066x) |
| **Pruned IQ3R GPTQ** | **165,60 GiB** | **0,011739** | **0,12386** | **96,245 %** | **3,4187 (1,0055x)** |
| `gostar77` IQ3R-Pruned (RTN) | 160,46 GiB | 0,014639 | 0,15541 | 95,698 % | 3,4192 (1,0057x) |

Throughput y latencia (BetterBench v26.12.2.2, `draft-suffix: "on"`, `prefill-staging: "off"`):

| Métrica | TP4 (4x R9700, 128 GiB) | TP2 (2x R9700, 64 GiB) |
|---|---:|---:|
| Decode ponderado (temp=0,7) | 145,2 tok/s | 50,0 tok/s |
| TTFT p50 | 107,6 ms | 705 ms |
| Update p99 | 26,4 ms | 93,8 ms |
| KV por tarjeta | 4,04 GiB | 7,83 GiB |
| Prefill 32K | 4.596,4 tok/s | 2.005,9 tok/s |
| Prefill 64K | 4.528,2 tok/s | 2.002,3 tok/s |
| Concurrencia c=8 (agregado) | 294,5 tok/s | — |
| Aceptación MTP-3 temp=1,0 | 68,7 % global (88-98 % con SuffixDecoding) | — |

Verificación con `v2.13.0 + TP4-Lab` en TP4: 143,4 tok/s decode, `code 144,3`, `reasoning 135,1`, `p99 25,7 ms`, `TTFT 105 ms`, 16K PF 4.557,7 tok/s y 64K PF 4.563,4 tok/s, con 4,04 GiB/card de KV.

## Requisitos de hardware

- En TP4 (4 GPU) se requieren 128 GiB de VRAM (32 GiB por tarjeta) y hay que disponer de al menos 4,04 GiB/card extra para cache KV; el rig verificado lleva 256 GiB de RAM de sistema, ROCm 7.2, PCIe 4.0 x16 y un consumo calibrado de 210 W / -70 mV.
- En TP2 (2 GPU) el rig verificado tiene 64 GiB de VRAM y 192 GiB de RAM, con `weights-disk-tier: true` obligatorio por un desbordamiento de ~31,9 GiB de expertos fríos desde un pool de 80 GiB. Sobrevive con 128 GiB de RAM solo con paging a disco.
- GPU recomendadas: AMD Radeon AI PRO R9700 en número de 4 (TP4) o 2 (TP2). No hay datos de despliegue en A100, H100 ni RTX 4090.
- Consumo de VRAM por tarjeta (KV): 4,04 GiB en TP4 con 128 GiB de rig; 7,83 GiB en TP2, 3,2 veces el stock.
- Opciones de despliegue: exclusivamente el motor Radiance (`Pearcenator/RadianceTP4-Lab`, release v2.13.0 + TP4-Lab, PR #54, ABI 53, con fix `vram_budget.cpp`/`engine_bringup.cpp` de ring-skip y guards TP4). No hay soporte de vLLM, llama.cpp, Ollama ni TGI documentado.
- Latencia y throughput: ver la tabla de benchmarks; obliga a `prefill-staging: "off"` en PCIe 4.0 x16 para obtener los mejores valores de KV y prefill.
- Runner de benchmark: BetterBench v26.12.2.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD media) | Tamano activo | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| **Pruned IQ3R GPTQ (este)** | 422B totales / 24B activos | No disponible | 0,011739 | 165,60 GiB | No disponible | HF, 1.519 descargas |
| Stock `IQ3R-S` (sin podar) | 422B / 24B | No disponible | 0,010360 | 176,27 GiB | No disponible | HF (`Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD`) |
| `gostar77` IQ3R-Pruned (RTN) | 422B / 24B | No disponible | 0,014639 | 160,46 GiB | No disponible | HF (no se detalla el repo) |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` (base) | 422B / 24B | No disponible | No disponible | No disponible | No disponible | HF (modelo original) |

## Limitaciones y advertencias

- El checkpoint es un artefacto cuantizado por la comunidad: cualquier cambio en el formato IQR-V4 o en el motor Radiance puede invalidar la reproducibilidad de las métricas.
- No se declara licencia en el repositorio; no es posible usar comercialmente el artefacto con seguridad jurídica sin consultar primero la licencia del modelo base de Mistral.
- Solo soporta inglés (tag `en`); no está documentado el rendimiento multilingüe.
- La cuantización con poda introduce una pequeña pérdida de calidad: KLD media pasa de 0,010360 a 0,011739 (+13,3 %) y Top-1 cae de 96,421 % a 96,245 %. No es un artefacto sin pérdida en sentido estricto.
- El formato `.rad` y el motor Radiance son específicos y poco extendidos; no hay soporte en stacks habituales (vLLM, llama.cpp, transformers). El despliegue depende de un fork concreto del autor (`RadianceTP4-Lab` v2.13.0 + PR #54).
- Requiere hardware AMD RDNA4 con ROCm 7.2; en otras arquitecturas (NVIDIA, otros RDNA) no se ha verificado.
- Restricción documentada en el modelo base: la cuantización `tcq_order=1` tiene un bug en `libquant/lq_registry.cpp:209` que deja `scale.col` sin despermutar (fix pendiente en el PR #1668 de Codeberg).
- Posible sesgo hacia respuestas permisivas en dominios de sysadmin: el modelo respondió 12/12 peticiones sin rechazo, lo que implica que el fine-tuning de seguridad es limitado en ese ámbito. Riesgo alto de alucinación en tareas fuera de ese dominio no documentado.
- En TP2 con 128 GiB de RAM hace falta forzar `weights-disk-tier: true` para no fallar por falta de memoria, lo que introduce paging a disco y empeora la latencia.
- No se han publicado especificaciones de longitud de contexto soportada ni del entrenamiento del modelo base (dataset, número de tokens, RLHF/DPO).
- Descargas muy bajas (1.519) y un solo "like": el artefacto es experimental y no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Contenedor sin podar de la misma serie: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD
- Motor de inferencia recomendado (RadianceTP4-Lab): https://github.com/Pearcenator/RadianceTP4-Lab
- Configuración TP4 recomendada: https://github.com/Pearcenator/RadianceTP4-Lab/blob/main/configs/tp4-nemochonk-flash-256gib.yaml
- Configuración TP2 recomendada: https://github.com/Pearcenator/RadianceTP4-Lab/blob/main/configs/tp2-nemochonk-flash-192gib.yaml
- PR de corrección del bug de cuantización: https://codeberg.org/StillDeadcode/radiance/pulls/1668
- Modelo base referenciado en la model card: `mistralai/NemoChonk-Flash-422B-A24B-Preview` (no se incluye URL directa en la información proporcionada)
