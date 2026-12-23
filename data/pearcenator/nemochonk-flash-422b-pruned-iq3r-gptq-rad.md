# Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD

## Resumen

NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD es una cuantizacion y poda de terceros del modelo `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un transformer MoE de Mistral con 422B parametros totales y 24B activos, vision Pixtral en BF16 y un drafter MTP-3. El autor, Pearcenator, publica el modelo en un contenedor propietario de la libreria Radiance (`.rad`), orientado a inferencia en GPUs AMD RDNA4 (Radeon AI PRO R9700, arquitectura `gfx1201`).

La aportacion principal es una poda sin perdida (`< 2^-15`) de 11 capas MoE dispersas, combinada con cuantizacion mixta IQ3R/IQR-V4 y GPTQ con calibracion Hessian `EXPCALIB`. El resultado pesa 165.60 GiB frente a los 176.27 GiB del IQ3R-S sin podar, con una perdida de calidad medida (KLD mean 0.011739 frente a 0.010360) y mejoras de velocidad en prefill y residencia de expertos en VRAM.

Es relevante porque demuestra una via concreta para desplegar modelos MoE de 422B en 4 GPUs de 32 GiB (128 GiB totales) con decodificacion especulativa activa, aunque el formato propietario y la ausencia de licencia explicita limitan su adopcion fuera del ecosistema Radiance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE latente con vision Pixtral BF16 y drafter MTP-3 |
| Parametros totales | 422B (modelo base) |
| Parametros activos | 24B |
| Longitud de contexto | No disponible (se miden prefills de hasta 64K tokens) |
| Tipos de cuantizacion | IQ3R (`u3`/`u4` IQR-V4 con GPTQ Hessian `EXPCALIB`) e `i8` (IQ8R/int8) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Contenedor Radiance `.rad` (`nemochonk-flash-422b-pearce-iq3r-pruned-165g.rad`) |

Datos adicionales del contenedor: tamano de pesos activos 165.60 GiB, fichero 165.72 GiB, repo 177.9 GB, SHA-256 `de23ea87b6b70d9531da53665167c5d945bbf7dd874be78fec5b9a1af337a282`, construido con Radiance v2.12.0 (ABI 52) y evaluado con BetterBench v26.12.2.2.

## Arquitectura y entrenamiento

El modelo base es un MoE latente de Mistral de 422B parametros totales con 24B activos por token, acompanado de un codificador de vision Pixtral en BF16 y un drafter MTP-3 (multi-token prediction) para decodificacion especulativa. La model card no documenta el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO); esa informacion no esta disponible en la fuente.

La contribucion de esta version es el proceso de compresion aplicado sobre el checkpoint stock IQ3R-S:

- Poda sin perdida (`< 2^-15`) de 11 capas MoE dispersas: `blk.5, 7, 12, 14, 16, 19, 21, 23, 26, 28, 30`.
- Cuantizacion `u3` (IQR-V4, `tcq=16 tcq_code=mad`, 4 reglas de receta) para 25 matrices `gate_up` y 20 `ffn_down` no podadas, 11 `gate_up` podadas y `mtp.blk.92`.
- Cuantizacion `u4` (IQR-V4, 21 reglas) para las 11 `ffn_down_exps` podadas con GPTQ Hessian `EXPCALIB` (`tcq_rows=512 block=1x* scale=f32 transform=fwht128 tcq_gain=1.12 tcq_colf=1 damp=0.01 tcq_order=0`) y 5 capas de salida (`blk.77, 79, 81, 84, 86`).
- `i8` (IQ8R/int8, 12 reglas) para proyecciones del tronco, `output.weight` (LM head, `group=128`) y vision Pixtral, reutilizados sin tocar del checkpoint stock.

Innovaciones tecnicas destacadas: la poda de `w2` elimina el sumidero de ruido `fwht128` de neuronas muertas (1.17x-3.50x mas MSE de salida a tasa igual), por lo que promover las 11 `w2` podadas a `u4` restaura calidad. Mantener `tcq_order=0` con `tcq_colf=1` evita un bug en `libquant/lq_registry.cpp:209`. Uniformar las `w2` podadas en `u4` colapsa clases de slabs mixtos en el planificador, subiendo la residencia de expertos en VRAM del 81% al 85% y el prefill en frio un 48-50%.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento (la evaluacion incluye categorias `reasoning`, `math`, `prose`, `summarization`).
- Generacion de codigo y edicion de ficheros (categorias `code` y `file_edit` medidas en BetterBench).
- Salida JSON estructurada (categoria `json` medida).
- Vision: el codificador Pixtral en BF16 se conserva intacto del checkpoint stock.
- Decodificacion especulativa con drafter MTP-3 y SuffixDecoding (`draft-suffix: "on"`), con tasas de aceptacion del 79.9% / 78.6% / 79.4% en posiciones 0/1/2 y 68.7% global.
- Soporte multi-turno y concurrencia (probado hasta `c=8` con 48/48 peticiones correctas por nivel).
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de programacion en produccion: el modelo genera y edita codigo con 142.1 tok/s en `code` y 159.8 tok/s en `file_edit` en TP4, y su ventana de prefill de 64K (4,523 tok/s) permite cargar repositorios o ficheros completos en una sola pasada.
- Generacion de JSON estructurado para pipelines: la categoria `json` rinde 159.0 tok/s en TP4, adecuada para extraccion de campos y respuestas de API con formato fijo.
- Razonamiento matematico y analisis tecnico: 165.3 tok/s en `math` y 132.8 tok/s en `reasoning` en TP4, con decodificacion especulativa que reduce el coste de cadenas de razonamiento largas.
- Resumen de documentacion tecnica: 155.0 tok/s en `summarization` y prefill de 4,523 tok/s a 64K, util para condensar manuales, RFCs o registros extensos.
- Tareas de administracion de sistemas con contenido sensible: la sonda de refusal sysadmin (12 prompts sobre SSH, rotacion de claves, `sudoers`, `nftables`, `seccomp`, WireGuard, NVMe AER, `LoadCredential`, TLS, `journalctl`, `curl`, ZFS) obtuvo 12/12 respuestas limpias y 0 rechazos, lo que permite usarlo en asistentes de operaciones.
- Procesamiento multimodal de documentos: el codificador Pixtral BF16 permite extraer informacion de capturas, diagramas o PDFs renderizados junto con texto.
- Servicio concurrente de chat: con `c=8` alcanza 294.5 tok/s agregados y TTFT de 263.5 ms en TP4, apto para atender varias sesiones simultaneas en un nodo de 4 GPUs.
- Despliegue en hardware AMD RDNA4: es una de las pocas recetas verificadas para Radeon AI PRO R9700 con ROCm 7.2 y `tp-wire: exact`, relevante para entornos sin GPUs NVIDIA.

## Benchmarks y rendimiento

Calidad (`kld-pruned-tier0`, 85,836 tokens / 61 documentos):

| Modelo | Tamano activo | KLD mean | KLD p99 | Top-1 | PPL (ref 3.3999) |
|---|---:|---:|---:|---:|---:|
| Stock IQ3R-S (sin podar) | 176.27 GiB | 0.010360 | 0.10974 | 96.421% | 3.4222 (1.0066x) |
| Pruned IQ3R GPTQ | 165.60 GiB | 0.011739 | 0.12386 | 96.245% | 3.4187 (1.0055x) |
| `gostar77` IQ3R-Pruned (RTN) | 160.46 GiB | 0.014639 | 0.15541 | 95.698% | 3.4192 (1.0057x) |

Velocidad en TP4 (4x R9700, 128 GiB VRAM, 256 GiB RAM, 210 W / -70 mV):

| Metrica | Valor |
|---|---|
| Decode ponderado (`temp=0.7`) | 143.8 tok/s |
| `update p99` / `TTFT p50` | 26.7 ms / 104 ms |
| Por categoria | chat 124.2, code 142.1, file_edit 159.8, json 159.0, math 165.3, prose 128.7, reasoning 132.8, summarization 155.0 tok/s |
| Prefill en frio | 2K 3,513.7; 8K 4,341.7; 16K 4,610.4; 32K 4,598.3; 64K 4,523.0 tok/s |
| Concurrencia `c=1` | 131.6 agg, 143.6 med/req, TTFT 116.4 ms |
| Concurrencia `c=2` | 185.5 agg, 100.6 med/req, TTFT 156.6 ms |
| Concurrencia `c=4` | 238.1 agg, 68.3 med/req, TTFT 192.4 ms |
| Concurrencia `c=8` | 294.5 agg, 42.7 med/req, TTFT 263.5 ms |
| Aceptacion MTP-3 (`draft-suffix: off`) | 79.9% / 78.6% / 79.4% pos 0/1/2, 68.7% global |
| Aceptacion con `draft-suffix: on` | 88-98% en filas profundas (SuffixDecoding) |

Velocidad en TP2 (2x R9700, 64 GiB VRAM, 192 GiB RAM, `--passes 5`):

| Metrica | Valor |
|---|---|
| Decode ponderado (`temp=0.7`) | 49.4 tok/s |
| `update p99` / `TTFT p50` | 93.0 ms / 711 ms |
| Por categoria | chat 43.8, code 46.7, file_edit 56.5, json 52.5, math 56.7, prose 51.1, reasoning 43.7, summarization 53.9 tok/s |
| Prefill en frio | 2K 623.1; 8K 1,189.7; 16K 1,498.2; 32K 1,517.2; 64K 1,503.5 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 165.60 GiB de pesos activos; el despliegue de referencia usa 128 GiB de VRAM en 4x Radeon AI PRO R9700 con 256 GiB de RAM. En TP2 con 64 GiB de VRAM y 192 GiB de RAM funciona sin paginacion a disco.
- Con 128 GiB de RAM en TP2 se requiere `weights-disk-tier: true`, con unos 31.9 GiB de expertos en frio desbordando de un pool de host de 80 GiB.
- GPU recomendadas: 4x AMD Radeon AI PRO R9700 (`gfx1201`, ROCm 7.2) como configuracion verificada. No hay datos de despliegue en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo individual: 165.60 GiB de pesos superan la VRAM de cualquier tarjeta consumer actual.
- Opciones de despliegue: runtime Radiance v2.12.0 con ajustes recomendados `tp-wire: exact`, `kv-cache-dtype: fp8`, `num-speculative-tokens: 3`, `draft-coupling: "on"`, `draft-verify: traversal`, `draft-depth: adaptive`, `draft-suffix: "on"`, `mistrallarge5.draft-vocab-rows: 49152`, `mistrallarge5.expert-split: width`, `temp: 1.0`, `top-p: 1.0`, `min-p: 0.005`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 143.8 tok/s ponderados y TTFT p50 de 104 ms en TP4; 49.4 tok/s y TTFT p50 de 711 ms en TP2.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano activo | KLD mean | Top-1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Pruned IQ3R GPTQ (este) | 422B / 24B activos | 165.60 GiB | 0.011739 | 96.245% | No disponible | Hugging Face, contenedor `.rad` |
| Stock IQ3R-S (sin podar) | 422B / 24B activos | 176.27 GiB | 0.010360 | 96.421% | No disponible | Hugging Face, contenedor `.rad` |
| `gostar77` IQ3R-Pruned (RTN) | 422B / 24B activos | 160.46 GiB | 0.014639 | 95.698% | No disponible | Hugging Face, contenedor `.rad` |

Frente al stock sin podar, este modelo ocupa 10.67 GiB menos con un KLD mean un 13% mayor y una caida de Top-1 de 0.176 puntos. Frente a la variante RTN de `gostar77`, ocupa 5.14 GiB mas pero mejora el KLD mean un 20% y el Top-1 en 0.547 puntos. No se dispone de comparativas con otros modelos de la misma categoria fuera de este ecosistema.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La licencia no esta declarada en la model card ni en los metadatos de Hugging Face, lo que impide verificar si el uso comercial esta permitido. El modelo base es de Mistral, cuya licencia deberia consultarse por separado.
- El formato `.rad` es propietario de la libreria Radiance; no hay conversion documentada a GGUF, safetensors ni otros formatos, lo que ata el despliegue a ese runtime.
- La cuantizacion IQ3R introduce perdida medible frente al modelo en BF16: KLD mean de 0.011739 y Top-1 del 96.245% en la evaluacion interna, con riesgo de degradacion en tareas fuera de la distribucion evaluada.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay benchmarks de verdad factual ni de seguridad general.
- El rendimiento medido corresponde exclusivamente a hardware AMD RDNA4 con ROCm 7.2; el comportamiento en GPUs NVIDIA o en otras configuraciones no esta verificado.
- El despliegue en TP2 con 128 GiB de RAM exige `weights-disk-tier: true` con desbordamiento a disco de unos 31.9 GiB de expertos, lo que anade latencia no medida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Existe una advertencia tecnica documentada sobre el bug en `libquant/lq_registry.cpp:209` con `tcq_order=1`; las recetas deben mantener `tcq_order=0` con `tcq_colf=1`.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Modelo base: `mistralai/NemoChonk-Flash-422B-A24B-Preview` (no se proporciona URL en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
