# Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD

## Resumen

NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD es una cuantización de precisión mixta del modelo MoE latente mistralai/NemoChonk-Flash-422B-A24B-Preview (422B de parámetros totales, 24B activos), publicada por el usuario Pearcenator. El repositorio distribuye un contenedor propietario del runtime Radiance (`.rad`) de 165,60 GiB de pesos activos, con poda sin pérdida de once capas MoE dispersas, cuantización `IQ3R`/`IQR-V4` (mezcla de `u3`, `u4` e `i8` con GPTQ calibrado por Hessian) y un drafter MTP-3 en `u3` para decodificación especulativa.

Incluye además el proyector de visión Pixtral en BF16, por lo que el pipeline es `image-text-to-text`, y viene acompañado de ficheros auxiliares (vocabulario del drafter, plantilla Jinja, configuración TP4/TP2/1M y licencia). El interés inmediato es que reduce el peso de 176,27 GiB (variante stock `IQ3R-S`) a 165,60 GiB manteniendo una divergencia de calidad del 0,0117 de KLD medio frente a su oráculo Tier-0, y que ofrece configuraciones listas para servir el modelo en 4x AMD Radeon AI PRO R9700 (128 GiB de VRAM) con decodificación de 162 tok/s.

La relevancia práctica es doble: por un lado, demuestra una receta de cuantización reproducible (poda + `IQ3R` GPTQ) para modelos MoE de gran tamaño; por otro, su despliegue está atado al runtime Radiance, no a vLLM, llama.cpp o Ollama.

## Especificaciones tecnicas

| Parametros | Valor |
|---|---|
| Arquitectura | Transformer MoE latente con visión (Pixtral BF16) y drafter MTP-3; cuantización mixta `IQ3R` (`IQR-V4`) |
| Parametros totales | 422B (modelo base) |
| Parametros activos | 24B (MoE; solo en modelos MoE) |
| Longitud de contexto | No disponible en la información proporcionada (las configs mencionan un preset de 256K y otro de 1M) |
| Tipos de cuantizacion | `u3` (`IQR-V4`), `u4` (`IQR-V4` con `EXPCALIB` Hessian GPTQ), `i8` (`IQ8R`/int8) y BF16 para visión y embeddings |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (campo `license: other`) |
| Formato de pesos | Contenedor Radiance `.rad` (177.944.342.528 bytes; 165,60 GiB de pesos activos) |

Datos adicionales: SHA-256 `de23ea87b6b70d9531da53665167c5d945bbf7dd874be78fec5b9a1af337a282`; tamaño del repositorio 177,9 GB; 7.943 descargas y 1 like en el momento de la ficha.

## Arquitectura y entrenamiento

El modelo base es un MoE latente de 422B de parámetros totales con 24B activos, según la nomenclatura del repositorio. La ficha del autor no describe la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO: esa información no está disponible. Lo que sí detalla es el proceso de cuantización aplicado sobre el checkpoint `mistralai/NemoChonk-Flash-422B-A24B-Preview`:

- Poda sin pérdida (umbral `< 2^-15`) de once capas MoE dispersas: `blk.5, 7, 12, 14, 16, 19, 21, 23, 26, 28, 30`.
- Sesenta y ocho matrices en `u3` (`IQR-V4`, `tcq=16 tcq_code=mad`, 4 reglas de receta): 25 `gate_up` y 20 `ffn_down` no podadas, 11 `gate_up` podadas y el bloque `mtp.blk.92`.
- Once matrices `ffn_down_exps` (`w2`) podadas promovidas a `u4` con GPTQ `EXPCALIB` (`tcq_rows=512`, `block=1x*`, `scale=f32`, `transform=fwht128`, `tcq_gain=1.12`, `tcq_colf=1`, `damp=0.01`, `tcq_order=0`), más cinco capas clave de salida (`blk.77, 79, 81, 84, 86`).
- `i8` (`IQ8R`/int8, 12 reglas) para las proyecciones del tronco, la cabeza LM `output.weight` (`group=128`) y la visión Pixtral en BF16.

La decisión técnica destacada es mantener las once capas `w2` podadas uniformemente en `u4`: según el autor, elimina el sumidero de ruido `fwht128` de neuronas muertas (1,17x–3,50x más MSE de salida a igual tasa), evita un fallo de `libquant/lq_registry.cpp:209` con `tcq_order=1`, y colapsa clases de slab mixtas en el planificador, subiendo la residencia de expertos en VRAM del 81% al 85% y el prefill en frío entre un 48% y un 50%.

## Capacidades

- Generación de texto en inglés con pipeline `image-text-to-text` (vision-language): visión Pixtral en BF16 integrada.
- Razonamiento y matemáticas (la evaluación de velocidad incluye categorías `reasoning` y `math`).
- Generación y edición de código (`code`, `file_edit`).
- Salida estructurada tipo JSON (`json` en los benchmarks de decodificación).
- Decodificación especulativa mediante drafter MTP-3 en `u3` (acceptance del 79,9% / 78,6% / 79,4% por posición en posición 0/1/2 con `temp=1.0`).
- Soporte de `think`/razonamiento si la plantilla `mistrallarge5.jinja` lo expone; no se detalla en la información disponible.
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la información proporcionada.

## Casos de uso

- Resumen de documentos largos: el modelo admite presets de 256K de contexto y el benchmark `summarization` rinde 182,8 tok/s en TP4, lo que lo hace adecuado para resúmenes de contratos o informes extensos con una sola pasada.
- Asistentes de código en entornos controlados: la categoría `code` alcanza 164,3 tok/s en TP4 y 47,4 tok/s en TP2, con entrada multimodal si se necesita adjuntar capturas de errores.
- Edición de ficheros y parches: la categoría `file_edit` (169,8 tok/s en TP4) y la salida JSON permiten integrarlo en herramientas que apliquen diffs estructurados.
- Atención con imagen: al ser `image-text-to-text` con visión Pixtral en BF16, sirve para responder preguntas sobre diagramas, capturas de pantalla o documentación escaneada.
- Despliegue en clústeres AMD sin CUDA: el autor lo valida en 4x Radeon AI PRO R9700 (gfx1201, ROCm 7.2) con 128 GiB de VRAM y un límite estricto de 210 W, un escenario poco cubierto por los formatos mainstream.
- Razonamiento matemático y análisis técnico: la categoría `math` rinde 182,3 tok/s en TP4 y 56,6 tok/s en TP2, con el drafter MTP-3 amortiguando la latencia de decodificación.
- Auditoría de prompts de administración: la sonda de rechazo del autor (12 prompts de tipo SSH, rotación de API keys, `sudoers`, `nftables`, `seccomp`, WireGuard, TLS, `journalctl`, `curl`, ZFS) obtuvo 12/12 respuestas limpias sin negativas.

## Benchmarks y rendimiento

Calidad (`kld-pruned-tier0`, 85.836 tokens / 61 documentos), medida contra el oráculo híbrido Tier-0 (`IQ8R` trunk + `int8` output + expertos `MXFP4` nativos), no contra BF16 puro:

| Modelo | Tamano activo | KLD medio | KLD p99 | Top-1 | PPL (ref 3.3999) |
|---|---:|---:|---:|---:|---:|
| Stock `IQ3R-S` (sin podar) | 176,27 GiB | 0,010360 | 0,10974 | 96,421% | 3,4222 (1,0066x) |
| **Pruned `IQ3R` GPTQ** | **165,60 GiB** | **0,011739** | **0,12386** | **96,245%** | **3,4187 (1,0055x)** |
| `gostar77` `IQ3R-Pruned` (RTN) | 160,46 GiB | 0,014639 | 0,15541 | 95,698% | 3,4192 (1,0057x) |

Velocidad (BetterBench `26.12.2.2`, Radiance v2.13.0 + TP4-Lab, ABI 53, tope 210 W, `tp-wire: exact`):

| Metrica | TP4 (4x R9700, 128 GiB) | TP2 (2x R9700, 64 GiB) |
|---|---|---|
| Decode ponderado | 162,0 tok/s | 50,0 tok/s |
| TTFT p50 | 102,3 ms | 705 ms |
| Update p99 | 20,7 ms | 93,8 ms |
| Prefill en frío 64K | 4.668,4 tok/s | 2.002,3 tok/s |
| Concurrencia | c=4: 300,4 tok/s; c=8: 371,6 tok/s | no disponible |
| KV por tarjeta | no disponible | 7,83 GiB (3,2x stock) |

Por categoría en TP4: `summarization 182,8`, `math 182,3`, `json 177,5`, `file_edit 169,8`, `code 164,3`, `reasoning 151,4`, `chat 143,3`, `prose 137,0` tok/s. En TP2: `chat 39,7`, `code 47,4`, `file_edit 56,0`, `json 52,7`, `math 56,6`, `prose 50,2`, `reasoning 45,4`, `summarization 56,5` tok/s. Prefill en frío TP4: 2K 3.741,3; 8K 4.357,1; 16K 4.609,1; 32K 4.661,9 tok/s. Acceptance MTP-3 `temp=1.0`: 79,9% / 78,6% / 79,4% en posiciones 0/1/2 (68,7% agregado); con `draft-suffix: "on"`, SuffixDecoding alcanza 88–98% en filas profundas. No se han publicado benchmarks tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: 165,60 GiB de pesos activos en TP4 sobre 128 GiB de VRAM totales con expertos residentes al 85% (pool de host de 147.456 MiB); en TP2 con 64 GiB de VRAM se requieren `weights-disk-tier: true` porque unos 31,9 GiB de expertos fríos desbordan un pool de host de 80 GiB. El TP2 usa 192 GiB de RAM; con 128 GiB de RAM no es viable.
- GPU validadas: 4x AMD Radeon AI PRO R9700 (`gfx1201`, ROCm 7.2, 210 W, -70 mV) en TP4; 2x R9700 en TP2. No hay datos para A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en ninguna GPU consumer por tamaño (165,60 GiB de pesos activos).
- Despliegue: exclusivamente runtime Radiance (`Radiance v2.13.0 + TP4-Lab`, ABI 53, imagen `ghcr.io/pearcenator/radiance-tp4-lab:latest`). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 162,0 tok/s ponderados en TP4 con TTFT p50 de 102,3 ms; 50,0 tok/s en TP2 con TTFT p50 de 705 ms. En TP4, c=8 agrega 371,6 tok/s. Requiere `prefill-staging: "off"`, `copyless-residents: true`, `draft-vocab-rows: 32768` y `max-num-seqs: 8` para esas cifras.

## Comparativa con modelos similares

| Modelo | Tamano activo | KLD medio | Top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Stock `IQ3R-S` (sin podar) | 176,27 GiB | 0,010360 | 96,421% | no disponible | runtime Radiance |
| **Este modelo (Pruned `IQ3R` GPTQ)** | **165,60 GiB** | **0,011739** | **96,245%** | mistral-5-ecosystem-open-weight-license | contenedor `.rad` en HF |
| `gostar77` `IQ3R-Pruned` (RTN) | 160,46 GiB | 0,014639 | 95,698% | no disponible | no disponible |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` | 422B totales / 24B activos | n/a | n/a | mistral-5-ecosystem-open-weight-license | HF |

Frente a `gostar77` `IQ3R-Pruned` (RTN), este modelo ocupa unos 5,1 GiB más y obtiene mejor KLD (0,0117 frente a 0,0146) y mejor Top-1 (96,245% frente a 95,698%). Frente al stock `IQ3R-S`, sacrifica 0,0014 de KLD y 0,176 puntos de Top-1 a cambio de 10,67 GiB menos de pesos activos y las ganancias de residencia y prefill descritas.

## Limitaciones y advertencias

- Idiomas: solo inglés (`en`). No hay declaración de soporte multilingüe.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Alucinación: no hay evaluación de alucinación publicada; la métrica de calidad es KLD frente a un oráculo híbrido, que mide divergencia de distribución, no veracidad.
- Referencia de calidad engañosa si se compara con BF16: el KLD se calcula contra un oráculo Tier-0 cuantizado (`IQ8R` + `int8` + expertos `MXFP4`), no contra el modelo original en BF16; los números relativos entre variantes son válidos, los absolutos no.
- Licencia: `mistral-5-ecosystem-open-weight-license`, una licencia de pesos abiertos con condiciones del ecosistema Mistral; hay que revisar `LICENSE.md` antes de un uso comercial o de redistribución.
- Formato propietario: el contenedor `.rad` y ABI 53 atan el modelo a un runtime concreto (Radiance), con soporte `tp-wire: exact`; no hay conversión documentada a GGUF o safetensors.
- Bug upstream: el autor advierte que `tcq_order=1` deja `scale.col` sin despermutar en `libquant/lq_registry.cpp:209` (PR #1668 abierta); la receta evita ese valor, pero cualquier recuantización debe respetar `tcq_order=0` y `tcq_colf=1`.
- Requisitos de memoria estrictos: con 2x R9700 y 128 GiB de RAM el modelo hace paging a disco (`~31,9 GiB` de expertos fríos), lo que penaliza la latencia.
- Sonda de rechazo: 12/12 respuestas limpias es una muestra muy pequeña; no garantiza ausencia de respuestas problemáticas en prompts de administración.
- Contexto: no se especifica la longitud de contexto soportada en la ficha; los presets de 256K y 1M indican que la ventana puede ser muy amplia, pero las cifras de velocidad solo cubren hasta 64K.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio del motor RadianceTP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Imagen de contenedor: `ghcr.io/pearcenator/radiance-tp4-lab:latest`
- PR de corrección en Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/1668
- Ficheros del repositorio: `SHA256SUMS.txt`, `nemochonk-draft-vocab.txt`, `mistrallarge5.jinja`, `LICENSE.md`, `configs/tp4-nemochonk-flash-256gib.yaml` (y el resto de configs TP4/TP2/1M)
