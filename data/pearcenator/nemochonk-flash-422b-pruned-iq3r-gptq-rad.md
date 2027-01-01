# Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD

## Resumen

NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD es una cuantización de precisión mixta (IQ3R/IQR-V4 con GPTQ Hessian) del modelo moe latente mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Pearcenator. El modelo base tiene 422.000 millones de parámetros totales con 24.000 millones activos por token, incluye una torre de visión Pixtral en BF16 y un drafter MTP-3 empaquetado en formatos `u3`/`u4`. El contenedor resultante ocupa 165,60 GiB activos (177,9 GB de repositorio) y está pensado para ejecutarse en GPUs AMD Radeon AI PRO R9700 (gfx1201, ROCm 7.2) con el motor Radiance.

La relevancia de esta ficha es doble. Por un lado, demuestra que es viable servir un MoE de 422B en 128 GiB de VRAM mediante poda sin pérdida de 11 capas MoE dispersas y una asignación selectiva de tasas de bits (`u3` en la mayoría de matrices y `u4` con GPTQ `EXPCALIB` en `ffn_down_exps` podadas y capas de salida). Por otro, la model card advierte explícitamente de que esta versión ha sido reemplazada por la v2 (`3.60 bpw`, `173,56 GB`, KLD 0,011417 y Top-1 96,56%), por lo que cualquier despliegue nuevo debería evaluar la v2 antes de adoptar esta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente (transformer) con torre de visión Pixtral en BF16 y drafter MTP-3 |
| Parametros totales | 422B (según el modelo base NemoChonk-Flash-422B-A24B-Preview) |
| Parametros activos | 24B |
| Longitud de contexto | no disponible (la model card menciona configuraciones de hasta 1M en `configs/`, pero no fija una longitud oficial) |
| Tipos de cuantizacion | IQ3R / IQR-V4 (`u3` y `u4`) con GPTQ Hessian `EXPCALIB`, más `i8` (IQ8R/int8) en proyecciones del tronco y cabeza LM, BF16 en visión y embeddings |
| Idiomas soportados | en |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`, ver `LICENSE.md`) |
| Formato de pesos | Contenedor Radiance (`.rad`), fichero `nemochonk-flash-422b-pruned-iq3r-gptq.rad` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint mistralai/NemoChonk-Flash-422B-A24B-Preview, un MoE latente de 422B parámetros totales y 24B activos, con torre de visión Pixtral y un drafter MTP-3 para decodificación especulativa. Sobre ese base, el autor aplica una poda sin pérdida (umbral `< 2^-15`) en 11 capas MoE dispersas (`blk.5, 7, 12, 14, 16, 19, 21, 23, 26, 28, 30`) y una asignación de precisión mixta: `u3` (IQR-V4 `tcq=16 tcq_code=mad`, 4 reglas de receta) para 58 matrices `gate_up`/`ffn_down` y `mtp.blk.92`; `u4` con GPTQ Hessian `EXPCALIB` (21 reglas de receta, `tcq_rows=512`, `transform=fwht128`, `damp=0.01`, `tcq_colf=1`, `tcq_order=0`) para las 11 capas `ffn_down_exps` podadas y cinco capas de salida `blk.77, 79, 81, 84, 86`; e `i8` para proyecciones del tronco, la cabeza LM (`group=128`) y la torre de visión.

La decisión técnica clave es que, al podar `w2`, se elimina el sumidero de ruido `fwht128` procedente de neuronas muertas (con un MSE de salida entre 1,17x y 3,50x mayor a igual tasa), por lo que promover todas las `w2` podadas a `u4` recupera calidad sin aumentar demasiado el tamaño. Mantener las 11 capas uniformemente en `u4` colapsa las clases de slabs mixtas del planificador, elevando la residencia de expertos en VRAM del 81% al 85% y mejorando el prefill en frío entre un 48% y un 50%. El autor también documenta un error en `libquant/lq_registry.cpp:209` con `tcq_order=1`, que deja `scale.col` sin despermutar, y por eso fija `tcq_order=0`. No hay información sobre el proceso de entrenamiento del modelo base ni sobre datos de RLHF/DPO.

## Capacidades

- Generación de texto en inglés con razonamiento multi-step y decodificación especulativa mediante el drafter MTP-3 empaquetado.
- Entrada image-text-to-text: la torre de visión Pixtral en BF16 se conserva sin recuantizar.
- Capacidad de código y edición de ficheros: la benchmark propia del autor reporta tasas de decodificación para tareas de `code` y `file_edit`.
- Salidas estructuradas tipo JSON y respuestas matemáticas, con velocidad medida específicamente para esos dominios.
- Resumen y redacción de prosa, con tasas de decodificación también medidas para `summarization` y `prose`.
- Gestión de contextos largos: la benchmark reporta prefill en frío desde 2K hasta 64K tokens, y existen configuraciones para 1M en la carpeta `configs/`.
- Concurrencia: la benchmark documenta hasta `c=8` con throughput agregado de 371,6 tok/s en TP4.
- No se menciona soporte de tool calling, function calling ni agentes en la model card.

## Casos de uso

- Servicio de asistencia técnica con contexto largo: con prefill en frío de 4.668,4 tok/s a 64K y una ventana configurable, el modelo puede atender conversaciones multi-turno extensas con documentación de referencia larga.
- Generación y edición de código en pipelines internos: la benchmark propia reporta 164,3 tok/s en `code` y 169,8 tok/s en `file_edit` en TP4, lo que permite integraciones interactivas de edición asistida.
- Automatización de tareas de administración de sistemas: la sonda de rechazo (`sysadmin refusal probe`) obtuvo 12/12 peticiones atendidas en tareas de SSH, rotación de claves API, `sudoers`, `nftables`, `seccomp`, WireGuard, NVMe AER, `LoadCredential`, TLS, `journalctl`, `curl` y rollbacks de ZFS, lo que apoya su uso en asistentes de operaciones cuando no se requiere denegación selectiva.
- Extracción de datos estructurados y JSON: la velocidad medida en `json` (177,5 tok/s en TP4) facilita pipelines que convierten documentos o imágenes en JSON canónico.
- Análisis de documentos con imágenes: la torre Pixtral permite procesar capturas, diagramas o tablas junto con texto para transcripción y resumen.
- Inferencia en clústeres de GPUs AMD RDNA4 de gama profesional: el contenedor está verificado en 4x Radeon AI PRO R9700 con 128 GiB, lo que lo hace apto para organizaciones con stack ROCm que quieran servir un MoE de 422B sin GPUs NVIDIA.
- Entrenamiento o destilación de modelos pequeños con el drafter MTP-3: las tasas de aceptación de 68,7% globales a `temp=1.0` ofrecen una base para pipelines de decodificación especulativa propios.

## Benchmarks y rendimiento

Calidad (`kld-pruned-tier0`, 85.836 tokens, 61 documentos). Nota del autor: las métricas se han medido contra un oráculo híbrido Tier-0 (tronco IQ8R + cabeza `output.weight` int8 + expertos enrutados MXFP4 nativos), no contra un tronco BF16, por lo que aíslan principalmente la divergencia de cuantización y poda de expertos.

| Modelo | Tamano activo | KLD media | KLD p99 | Top-1 | PPL (ref 3,3999) |
|---|---:|---:|---:|---:|---:|
| Stock `IQ3R-S` (sin poda) | 176,27 GiB | 0,010360 | 0,10974 | 96,421% | 3,4222 (1,0066x) |
| **Pruned `IQ3R` GPTQ (esta ficha)** | **165,60 GiB** | **0,011739** | **0,12386** | **96,245%** | **3,4187 (1,0055x)** |
| `gostar77` `IQ3R-Pruned` (RTN) | 160,46 GiB | 0,014639 | 0,15541 | 95,698% | 3,4192 (1,0057x) |

Velocidad con BetterBench 26.12.2.2, Radiance v2.13.0 + TP4-Lab, ABI 53, límite estricto de 210 W y `tp-wire: exact`:

| Configuración | Decode ponderado | Prefill en frío 64K | Concurrencia |
|---|---:|---:|---:|
| TP4, 4x R9700, 128 GiB VRAM, 256 GiB RAM | 162,0 tok/s (TTFT p50 102,3 ms) | 4.668,4 tok/s | c=4 300,4 tok/s; c=8 371,6 tok/s |
| TP2, 2x R9700, 64 GiB VRAM, 192 GiB RAM | 50,0 tok/s (TTFT p50 705 ms) | 2.002,3 tok/s | no disponible |

Desglose por dominio en TP4 (tok/s): `summarization 182,8`, `math 182,3`, `json 177,5`, `file_edit 169,8`, `code 164,3`, `reasoning 151,4`, `chat 143,3`, `prose 137,0`. Aceptación MTP-3 en vivo a `temp=1.0`: 79,9% / 78,6% / 79,4% en posiciones 0/1/2 y 68,7% global con `draft-suffix: "off"`; con `draft-suffix: "on"`, el SuffixDecoding profundo alcanza 88-98%.

## Requisitos de hardware

- VRAM estimada: 165,60 GiB de pesos activos. En TP4 el autor reserva 128 GiB de VRAM totales (32 GiB por tarjeta) con `host-pool-mib: 147456`; en TP2 necesita 64 GiB (7,83 GiB/card de KV, 3,2x respecto al stock).
- GPUs validadas: 4x AMD Radeon AI PRO R9700 (`gfx1201`, ROCm 7.2, límite de 210 W y -70 mV) en TP4 y TP2.
- RAM del host: 256 GiB en TP4; en TP2 con 192 GiB exige `weights-disk-tier: true` porque unos 31,9 GiB de expertos en frío desbordan un pool de 80 GiB.
- GPUs de consumo: el autor no documenta ejecución en RTX 4090 ni en GPUs de consumo; con 165,60 GiB de pesos requiere al menos 192-256 GiB de memoria combinada, lo que descarta una única tarjeta de consumo.
- Opciones de despliegue: motor Radiance v2.13.0 + TP4-Lab (ABI 53), repositorio `Pearcenator/RadianceTP4-Lab` o imagen `ghcr.io/pearcenator/radiance-tp4-lab:latest`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TP4 162,0 tok/s de decodificación ponderada con p99 de actualización de 20,7 ms y TTFT p50 de 102,3 ms; TP2 50,0 tok/s con p99 de 93,8 ms y TTFT p50 de 705 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD media / Top-1) | Tamano activo | Licencia |
|---|---|---|---|---|---|
| Stock `IQ3R-S` (unpruned) | 422B totales / 24B activos | no disponible | 0,010360 / 96,421% | 176,27 GiB | mistral-5-ecosystem-open-weight-license |
| **Pruned `IQ3R` GPTQ (esta ficha)** | 422B / 24B | no disponible | 0,011739 / 96,245% | 165,60 GiB | mistral-5-ecosystem-open-weight-license |
| `gostar77` `IQ3R-Pruned` (RTN) | 422B / 24B | no disponible | 0,014639 / 95,698% | 160,46 GiB | no disponible |
| Pruned `IQ3R-4R` v2 (`3.60 bpw`, reemplazo) | 422B / 24B | no disponible | 0,011417 / 96,56% | 173,56 GB | mistral-5-ecosystem-open-weight-license |

En la comparación, esta ficha equilibra tamaño y calidad: frente al stock reduce 10,67 GiB con una pérdida de 0,001379 puntos de KLD media; frente a la variante RTN de `gostar77` sacrifica 5,14 GiB a cambio de 0,002900 puntos de KLD. La v2 recomendada por el autor mejora esta versión en KLD (0,011417) y Top-1 (96,56%), aunque ocupa 4,5 GB más que la v2 y 8 GB más que esta ficha.

## Limitaciones y advertencias

- Versión superada: la propia model card indica que debe usarse la v2 (`Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-4R-3.60bpw-Radiance`), más pequeña y con menor KLD, por lo que esta ficha solo debería emplearse para reproducir resultados anteriores.
- Cobertura de idioma: solo inglés (`en`); no se documenta calidad multilingüe.
- Sesgos: la model card no documenta análisis de sesgos; al tratarse de un modelo base sin evaluación de seguridad declarada, se recomienda auditoría propia.
- Riesgo de alucinación: no se reportan tasas de alucinación. Las métricas se midieron contra un oráculo Tier-0 híbrido, no contra BF16, lo que limita la comparabilidad con evaluaciones externas.
- Licencia: `mistral-5-ecosystem-open-weight-license` con archivo `LICENSE.md` incluido; hay que revisar las condiciones para uso comercial y de redistribución antes de producción.
- Compatibilidad de motor: el contenedor `.rad` requiere Radiance v2.13.0+ (ABI 53). No hay soporte documentado en llama.cpp, vLLM, Ollama ni TGI, lo que reduce la portabilidad.
- Estabilidad numérica: el autor documenta una errata en `libquant/lq_registry.cpp:209` con `tcq_order=1` (upstream PR #1668 abierto); esta cuantización fija `tcq_order=0` para evitarla, por lo que cambios en la receta GPTQ pueden degradar la calidad.
- Despliegue en TP2 con 192 GiB: obliga a `weights-disk-tier: true` porque los expertos en frío desbordan el pool de host, lo que puede degradar la latencia.
- Punto de fricción de ecosistema: la licencia se clasifica como `other` y la librería no es estándar, lo que complica el cumplimiento y la integración en plataformas de inferencia gestionadas.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Versión v2 recomendada: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-4R-3.60bpw-Radiance
- Motor de inferencia Radiance TP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Imagen de contenedor: ghcr.io/pearcenator/radiance-tp4-lab:latest
- Pull request upstream de la errata `tcq_order`: https://codeberg.org/StillDeadcode/radiance/pulls/1668
- Ficheros incluidos en el repo: `SHA256SUMS.txt`, `nemochonk-draft-vocab.txt`, `mistrallarge5.jinja`, `LICENSE.md`, `configs/`
