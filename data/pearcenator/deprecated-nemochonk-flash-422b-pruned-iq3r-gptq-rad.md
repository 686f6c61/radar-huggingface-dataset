# Pearcenator/Deprecated-NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD

## Resumen

Deprecated-NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD es una cuantización y poda de `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un modelo MoE latente de 422B parámetros totales y 24B activos con visión Pixtral en BF16 y un drafter MTP-3. Lo publica el usuario Pearcenator en Hugging Face dentro del formato propietario Radiance, con precisión mixta IQ3R/IQ4R/IQ8R y poda sin pérdida de 11 capas MoE dispersas. El problema que resuelve es la inferencia de un modelo de 422B en hardware de consumo profesional: el contenedor activo ocupa 165,60 GiB, un 6% menos que el IQ3R-S sin podar, y está calibrado con GPTQ Hessian `EXPCALIB` sobre las capas `w2` podadas.

El autor lo marca explícitamente como obsoleto: existe una v2 de 3,60 bpw y 173,56 GB con un 14,7% menos de KLD y 4,5 GB menos de tamaño, por lo que esta ficha describe una release histórica de diciembre de 2026. El modelo solo soporta inglés y se ejecuta con el motor Radiance (versión 2.13.0 + TP4-Lab, ABI 53), no con vLLM, llama.cpp ni Ollama. Los benchmarks de calidad están medidos contra un oráculo Tier-0 híbrido y no contra un trunk BF16 puro, detalle que hay que tener en cuenta al interpretar las cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) latente, con visión Pixtral en BF16 y drafter MTP-3; cuantización GPTQ tipo IQ3R/IQR-V4 |
| Parametros totales | 422B (según el nombre del modelo base `NemoChonk-Flash-422B-A24B-Preview`) |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | No disponible explícitamente; los benchmarks de prefill y el KV documentan hasta 64K tokens |
| Tipos de cuantizacion | IQ3R (u3) e IQ4R (u4) con GPTQ Hessian `EXPCALIB`, más IQ8R/int8 para el trunk; BF16 para visión |
| Idiomas soportados | Inglés (en) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (licencia propietaria "other") |
| Formato de pesos | Contenedor Radiance `.rad` (`nemochonk-flash-422b-pruned-iq3r-gptq.rad`); no son safetensors ni GGUF estándar |
| Tamano activo de pesos | 165,60 GiB (177,94 GB, 177.944.342.528 bytes) |
| Tamano del repo | 177,9 GB |
| SHA-256 | `de23ea87b6b70d9531da53665167c5d945bbf7dd874be78fec5b9a1af337a282` |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Sobre el modelo base: `NemoChonk-Flash-422B-A24B-Preview` es un MoE latente con 422B parámetros totales y 24B activos por token, acompañado de un módulo de visión Pixtral en BF16 y un drafter MTP-3 (Multi-Token Prediction de 3 posiciones) que sirve para decodificación especulativa. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esos datos deben consultarse en la model card del modelo base.

La release de Pearcenator aplica dos transformaciones técnicas. Primero, poda sin pérdida (`< 2^-15`) sobre 11 capas MoE dispersas (blocks 5, 7, 12, 14, 16, 19, 21, 23, 26, 28 y 30). Segundo, cuantización por capas: 58 matrices en `u3` (el grueso de los `gate_up` y `ffn_down`), las 11 capas `ffn_down_exps` podadas más 5 capas clave de salida (`blk.77, 79, 81, 84, 86`) en `u4`, y el trunk, la `output.weight` y la visión Pixtral sin tocar en int8/BF16. El autor documenta dos decisiones técnicas destacables: mantener `tcq_order=0` con `tcq_colf=1` para evitar un bug de `libquant/lq_registry.cpp:209` (PR #1668) que deja `scale.col` sin despermutar con `tcq_order=1`, y uniformar `w2` en `u4` para colapsar clases de slab mixtas, lo que eleva la residencia de expertos en VRAM del 81% al 85% y mejora el prefill en frío entre un 48% y un 50%. La calibración usa `EXPCALIB` Hessian GPTQ con `tcq_rows=512`, `block=1x*`, `scale=f32`, transformada `fwht128`, `tcq_gain=1.12` y `damp=0.01`.

## Capacidades

- Generación de texto en inglés y razonamiento de múltiples pasos.
- Comprensión de imágenes (pipeline `image-text-to-text`, visión Pixtral en BF16).
- Generación de código, edición de ficheros y matemáticas (evaluados en el benchmark de velocidad por categorías: código, `file_edit`, `math`, `json`, `reasoning`, `chat`, `prose`, `summarization`).
- Decodificación especulativa mediante drafter MTP-3, con aceptación del 68,7% global a `temp=1.0` y hasta 88–98% con `draft-suffix: "on"` y SuffixDecoding.
- Capacidad distribuida con paralelismo tensorial TP4 y TP2 sobre GPU AMD RDNA4 (`gfx1201`).
- Soporte de agentes mediante recetas de sistema (prueba de sysadmin con 12/12 prompts técnicos sin rechazos), aunque la model card no detalla explícitamente tool calling/function calling estructurado.

## Casos de uso

- Asistentes de administración de sistemas y operaciones: la prueba de sysadmin (SSH, rotación de claves, `sudoers`, `nftables`, `seccomp`, WireGuard, ZFS, `journalctl`) con 12/12 respuestas correctas sugiere utilidad para generación de comandos y auditorías técnicas, siempre con revisión humana.
- Edición de código y refactor de ficheros: en TP4 alcanza 169,8 tok/s en `file_edit` y 164,3 tok/s en `code`, adecuado para bucles agénticos de aplicación de parches en repositorios medianos.
- Resumen y análisis documental largo: con 64K tokens de contexto operativo en prefill a 4.668,4 tok/s en TP4, permite resumir contratos, informes o registros sin trocear en exceso.
- Extracción de JSON estructurado: la categoría `json` mantiene 177,5 tok/s en TP4, útil para pipelines de etiquetado, extracción de entidades y validación de payloads.
- Análisis de imágenes combinado con texto (diagramas, capturas de error, documentación escaneada): el módulo Pixtral en BF16 conserva visión sin cuantizar pese a la poda del trunk.
- Razonamiento matemático asistido: la categoría `math` registra 182,3 tok/s en TP4 y 56,6 tok/s en TP2, útil para tutores internos o resolución guiada con verificación.
- Servicio de chat en producción de baja concurrencia: con `c=4` el modelo alcanza 300,4 tok/s agregados y con `c=8` 371,6 tok/s en TP4, suficiente para equipos internos.

## Benchmarks y rendimiento

Calidad: `kld-pruned-tier0` sobre 85.836 tokens / 61 documentos, comparado contra un oráculo Tier-0 híbrido (trunk IQ8R, `output.weight` int8 y expertos enrutados MXFP4 nativos), no contra BF16 puro.

| Modelo | Tamano activo | KLD medio | KLD p99 | Top-1 | PPL (ref 3,3999) |
|---|---:|---:|---:|---:|---:|
| Stock IQ3R-S (sin podar) | 176,27 GiB | 0,010360 | 0,10974 | 96,421% | 3,4222 (1,0066x) |
| Pruned IQ3R GPTQ (esta release) | 165,60 GiB | 0,011739 | 0,12386 | 96,245% | 3,4187 (1,0055x) |
| `gostar77` IQ3R-Pruned (RTN) | 160,46 GiB | 0,014639 | 0,15541 | 95,698% | 3,4192 (1,0057x) |

Nota: la comparativa de prefill y throughput está en Radiance v2.13.0 + TP4-Lab con cap estricto de 210 W por tarjeta.

| Escenario | Config | Decode ponderado | Prefill en frío (64K) | Concurrencia |
|---|---|---:|---:|---:|
| TP4 (4x R9700, 128 GiB VRAM) | `max-num-seqs: 8`, `prefill-staging: "off"` | 162,0 tok/s | 4.668,4 tok/s | c=4: 300,4 tok/s; c=8: 371,6 tok/s |
| TP2 (2x R9700, 64 GiB VRAM) | `weights-disk-tier: true` en 128 GiB RAM | 50,0 tok/s | 2.002,3 tok/s | no disponible |

Por categoría en TP4 (tok/s): summarization 182,8; math 182,3; json 177,5; file_edit 169,8; code 164,3; reasoning 151,4; chat 143,3; prose 137,0. TTFT p50 de 102,3 ms en TP4 y 705 ms en TP2. KV en TP2: 7,83 GiB por tarjeta. Aceptación MTP-3 a `temp=1.0`: 79,9% / 78,6% / 79,4% en posiciones 0/1/2 (68,7% global).

## Requisitos de hardware

- VRAM: TP4 necesita 4 GPU con 128 GiB totales (4x Radeon AI PRO R9700, 32 GiB cada una), más 256 GiB de RAM de sistema. TP2 funciona con 64 GiB de VRAM y 192 GiB de RAM, pero exige `weights-disk-tier: true` (unos 31,9 GiB de expertos cold desbordan un pool de host de 80 GiB) y avisa de que 128 GiB de RAM no bastan.
- GPU recomendadas: AMD Radeon AI PRO R9700 (`gfx1201`, ROCm 7.2). La model card está verificada en 4x R9700 con cap de 210 W y -70 mV; no se reportan pruebas en NVIDIA A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No en el sentido habitual: 165,60 GiB de pesos exigen una estación multi-GPU profesional. Una RTX 4090 (24 GiB) queda muy lejos del requisito.
- Despliegue: motor Radiance (`ghcr.io/pearcenator/radiance-tp4-lab:latest`) con configuraciones listas para TP4, TP2 y 1M en `configs/`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada, porque el formato `.rad` es propietario.
- Latencia y throughput estimados: incluidos en la tabla de benchmarks (TTFT p50 102,3 ms en TP4, `update p99` 20,7 ms). Usar dos GPU duplica aproximadamente el tiempo por token (50,0 tok/s frente a 162,0 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Tamano activo | Contexto | Rendimiento (KLD) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Deprecated-NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD | 422B (24B activos) | 165,60 GiB | hasta 64K documentado | 0,011739 | mistral-5-ecosystem-open-weight-license | HF, formato Radiance |
| Stock IQ3R-S (mismo modelo base, sin podar) | 422B | 176,27 GiB | no disponible | 0,010360 | mistral-5-ecosystem-open-weight-license | HF |
| `gostar77` IQ3R-Pruned (RTN) | 422B (pruned) | 160,46 GiB | no disponible | 0,014639 | no disponible | HF |
| `Pearcenator/...-4R-3.60bpw-Radiance` (v2) | 422B | 173,56 GB / 3,60 bpw | no disponible | 0,011417 | mistral-5-ecosystem-open-weight-license | HF, recomendada |

La comparativa relevante es dentro de la propia familia de cuantizaciones del mismo modelo: la v2 (`Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-4R-3.60bpw-Radiance`) domina a esta release con 0,011417 de KLD nativo exacto y 96,56% de Top-1, un 14,7% menos de KLD y 4,5 GB menos de tamaño. No hay modelos de 422B activos comparables en la información proporcionada.

## Limitaciones y advertencias

- Release obsoleta: el autor indica que debe usarse la v2 en su lugar.
- Idiomas: solo inglés; no hay cobertura documentada de otros idiomas.
- Licencia `mistral-5-ecosystem-open-weight-license`, que no es una licencia de código abierto estándar; revisar `LICENSE.md` antes de uso comercial o de redistribución.
- Formato no estándar: los pesos son un contenedor Radiance `.rad` atado al motor Radiance y a la ABI 53; no se pueden cargar en vLLM, llama.cpp, Ollama ni TGI.
- La métrica de calidad se mide contra un oráculo Tier-0 híbrido, no contra BF16 puro, por lo que no es directamente comparable con números publicados contra BF16 de otros cuantizadores.
- Requisito de hardware muy alto: 4 GPU R9700 y 256 GiB de RAM para TP4; TP2 necesita 192 GiB de RAM y paginación parcial a disco.
- Riesgo de alucinación propio de un modelo de este tamaño sin verificación automática; el autor no documenta pruebas de sesgo ni de seguridad más allá de la de sysadmin.
- La prueba de sysadmin (12/12) es una sonda reducida y no sustituye una evaluación de seguridad completa.
- El proceso de cuantización depende de `tcq_order=0` por un bug pendiente de arreglo upstream (PR #1668); recetas diferentes pueden degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pearcenator/Deprecated-NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Modelo base: `mistralai/NemoChonk-Flash-422B-A24B-Preview` (no se proporciona URL directa en la información disponible)
- Release v2 recomendada: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-4R-3.60bpw-Radiance
- Motor RadianceTP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Imagen de contenedor: `ghcr.io/pearcenator/radiance-tp4-lab:latest`
- PR upstream relacionado con el bug de `tcq_order`: https://codeberg.org/StillDeadcode/radiance/pulls/1668
- Ficheros auxiliares incluidos en el repo: `SHA256SUMS.txt`, `nemochonk-draft-vocab.txt`, `mistrallarge5.jinja`, `LICENSE.md` y `configs/`
