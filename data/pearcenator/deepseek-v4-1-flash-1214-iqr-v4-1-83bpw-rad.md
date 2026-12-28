# Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-1.83bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-IQR-V4-1.83bpw-RAD es una cuantizacion de terceros del checkpoint multimodal `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por Pearcenator en un contenedor propio en formato `.rad` (runtime Radiance). El paquete combina un tronco MoE cuantizado a una tasa mixta ponderada por trafico de 1,83 bits por peso (esquema IQR-V4) con un drafter especulativo DSpark en MXFP4 nativo sin perdida, torre de vision completa en BF16 y una tabla Engram en IQ4_NL, todo en 236,20 GiB (253.613.703.168 bytes).

El interes practico es que permite ejecutar un modelo de la clase DeepSeek-V4.1-Flash en hardware consumer/prosumer AMD RDNA4 de 32 GiB por tarjeta: el autor lo verifica en 4x R9700 (128 GiB de VRAM) y en 2x R9700 (64 GiB de VRAM), sin spill a NVMe y con la tabla Engram residente en RAM. Al estar publicado bajo licencia MIT y con receta de cuantizacion reproducible, es relevante para desarrolladores que quieren desplegar en local un modelo multimodal con contexto de hasta 512K y decodificacion especulativa, aunque con las cautelas propias de una cuantizacion agresiva a 1,83 bpw.

La pipeline declarada es `image-text-to-text` y la libreria de ejecucion es `radiance`; no es un checkpoint compatible con Transformers, vLLM ni llama.cpp de forma directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con MLA y expertos compartidos; tronco `blk.0..39` + drafter especulativo DSpark `blk.40..42` + torre de vision + tabla Engram), segun la model card |
| Parametros totales | no disponible (el repo ocupa 253,6 GB en pesos cuantizados; no se declara el numero de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 512K configurado en el preset de produccion TP4 (16 secuencias); 128K en el preset verificado de 2x R9700 (4 secuencias) |
| Tipos de cuantizacion | Tronco IQR-V4 a tasa mixta de 1,83 bpw; drafter DSpark en MXFP4 nativo (sin perdida); MLA y expertos compartidos en INT8 rotado (`i8a8h`); cabeza LM en IQ8R; tabla Engram en IQ4_NL; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor Radiance `.rad` (`deepseek-v4.1-flash-1214-tp4-phaseb-b5-mxfp4.rad`), mas ficheros auxiliares `dspark-conf.bin`, plantilla Jinja minja y recetas |

## Arquitectura y entrenamiento

La ficha no contiene informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). Lo que documenta el autor es la arquitectura de despliegue y la composicion de la cuantizacion: un tronco MoE con atencion multi-cabeza latente (MLA) y expertos compartidos, organizado en 40 bloques (`blk.0..39`) cuantizados con IQR-V4 a tasa mixta ponderada por trafico (1,83 bpw de media), y 3 bloques adicionales (`blk.40..42`) que forman el drafter especulativo DSpark conservado en MXFP4 nativo para no degradar la aceptacion de la decodificacion especulativa.

Entre las innovaciones tecnicas declaradas destacan: la cuantizacion a tasa mixta (distintas tasas por capa/seccion asignadas segun el perfil de enrutamiento de expertos de 43 capas, `ds41-1214-live-expert-profile-43l.json`), los expertos compartidos y la MLA en INT8 rotado, el uso de `IQ8R` en la cabeza de lenguaje, la tabla Engram en `IQ4_NL`, una cabeza de confianza estatica entrenada (`dspark-conf.bin`) para profundidad adaptativa de verificacion por token en DSpark, y un conjunto de optimizaciones de runtime Radiance (`PREFETCH_KB=16384`, `CHAIN_MAX_ROWS=64`, `DEC_MAP_MIN=64`, `ENGRAM_AHEAD`, `ENGRAM_ASYNC`, `ROUTER_FUSE`, `EP_BALANCE`) activadas por defecto en RadianceTP4-Lab. La model card advierte de que la palanca GLP v3 (`hc_fold_pre_engram`) de Radiance v2.13.0 exige `num-speculative-tokens: 0` y no puede convivir con DSpark.

## Capacidades

- Generacion de texto y razonamiento multi-paso, gracias al tronco MoE del modelo base.
- Generacion y edicion de codigo (la evaluacion del autor incluye categorias `code` y `file_edit`).
- Entrada multimodal imagen-texto: torre de vision completa en BF16 y pipeline `image-text-to-text`.
- Generacion de JSON estructurado (categoria `json` en la evaluacion BetterBench).
- Tareas de matematicas, resumen y prosa (categorias de la evaluacion).
- Decodificacion especulativa nativa mediante el drafter DSpark en MXFP4, con profundidad adaptativa por token controlada por `dspark-conf.bin`.
- Contexto largo de hasta 512K con KV en `fp8` y hasta 16 secuencias concurrentes en el preset TP4.
- Soporte multilingue: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo frontier en 4x Radeon AI PRO R9700: el contenedor esta verificado para 128 GiB de VRAM con 256 GiB de RAM y cero spill de expertos a NVMe, con 130,2 tok/s de decodificacion combinada; sirve para prototipado y evaluacion en laboratorio.
- Despliegue en estacion de trabajo con 2x R9700 (64 GiB de VRAM) y 128 GiB de RAM: ofrece 58,3 tok/s de decodificacion combinada y 3.127-3.629 tok/s de prefill en 16K-64K, suficiente para asistencia interactiva y revision de codigo en local.
- Atencion con contexto largo: con 512K de contexto configurado y KV en `fp8`, es adecuado para resumen y analisis de documentos extensos o repositorios completos en un solo turno.
- Analisis de imagen y texto: la torre de vision en BF16 permite OCR, descripcion de capturas y extraccion de informacion de diagramas en flujos internos.
- Generacion de JSON y edicion de ficheros en pipelines automatizados: las categorias `json` (69,2 tok/s) y `file_edit` (69,4 tok/s) medidas en 2x R9700 sugieren uso para reescritura estructurada de configuraciones y aplicaciones de parches asistidos.
- Servicio concurrente de baja latencia: con concurrencia c=8 alcanza 232,4 tok/s agregados en TP4 y p99 de 27,5 ms en el pase de referencia, apto para servir varios usuarios internos sobre un mismo nodo.
- Reproduccion de experimentos de cuantizacion: el repo incluye receta completa (`ds41-phaseb-tp4-mxfp4-draft.recipe`), matriz de presets de 20 celdas y JSONs de BetterBench para validar resultados y comparar tasa de cuantizacion frente a calidad.

## Benchmarks y rendimiento

La model card presenta dos bloques. El primero mide **solo el delta de cuantizacion de la tabla Engram** (IQ4_NL frente a E4M3 nativo sobre el mismo tronco de 1,83 bpw), con 16.812 posiciones de token en 13 documentos de contexto largo; el autor advierte explicitamente de que no es un KLD contra el checkpoint nativo completo.

| Metric (Engram IQ4_NL vs E4M3 nativo, mismo tronco 1,83 bpw) | Valor |
|---|---|
| Mean KLD | 0,011615 |
| p99 KLD | 0,089795 |
| Top-1 token agreement | 94,71% |
| Perplexity | 6,0148 (0,99789x respecto a E4M3) |

El segundo bloque recoge throughput de BetterBench 26.12.2.2 con temperatura 1.0, limite estricto de 210 W, -70 mV y PCIe 4.0 x16:

| Escenario | Decode combinado | Prefill frio 16K/32K/64K | Concurrencia | Notas |
|---|---|---|---|---|
| 4x R9700, 128 GiB VRAM, 256 GiB RAM (v2.13.0 + TP4-Lab, ABI 53) | 130,2 tok/s (ultimo apilado sin perdida); 127,7 tok/s en pase de referencia de 5 | 6.640 / 7.213 / 7.620-7.710 tok/s | c=4: 214,1 tok/s; c=8: 232,4 tok/s (240,3 en el pase de 20) | p99 27,5 ms, TTFT 91,6 ms; perfil de 20 pases: 121,9 tok/s, p99 26,8 ms, TTFT 91,2 ms |
| 2x R9700, 64 GiB VRAM, 128 GiB RAM (v2.12.0/2.12.1) | 58,3 tok/s (59,4 tok/s con page cache) | 3.127 / 3.569 / 3.629 tok/s | c=1: 56,7; c=2: 64,6; c=4: 60,4 tok/s | Desglose por categoria en TP2: math 70,6; file_edit 69,4; json 69,2; summarization 63,1; code 60,8; reasoning 48,0; chat 46,3; prose 45,7 tok/s; 120/120 ok, cero spill a NVMe |

No se publican resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible; la verificacion KLD frente al checkpoint nativo completo estaba en curso segun la model card.

## Requisitos de hardware

- VRAM: el contenedor ocupa 236,20 GiB en disco; los presets verificados son 4x 32 GiB (128 GiB de VRAM con 256 GiB de RAM) y 2x 32 GiB (64 GiB de VRAM con 128 GiB de RAM), ambos sin spill de expertos a NVMe.
- GPUs recomendadas: AMD Radeon AI PRO R9700 (RDNA4, 32 GiB) en configuracion de 2 o 4 unidades. No hay datos de ejecucion en A100, H100 ni RTX 4090; el runtime esta orientado a RDNA4 y el autor no documenta soporte para CUDA.
- GPU consumer: cabe en dos Radeon R9700 (64 GiB), que son tarjetas de gama profesional; no se documenta ejecucion en tarjetas consumer de 24 GiB o menos.
- Software de despliegue: Radiance v2.13.0 junto con RadianceTP4-Lab (`ABI 53`), imagen `ghcr.io/pearcenator/radiance-tp4-lab:latest`. No es compatible de forma directa con vLLM, llama.cpp, Ollama ni TGI.
- Configuraciones incluidas: `configs/tp4-ds41-256gib.yaml` (512K de contexto, 16 secuencias, Engram en RAM, `prefill-staging: off`, `draft-suffix: on`) y `configs/tp2-2x32gb-128gib-128k.yaml` (128K de contexto, 4 secuencias), ademas de una matriz de 20 presets para tp1..tp4 con 64, 96, 128, 192 y 256 GiB de RAM.
- Latencia y throughput: ver la tabla de benchmarks; en TP4, p99 de 26,8-27,5 ms y TTFT de 91,2-91,6 ms; en TP2, 56,7-64,6 tok/s segun concurrencia.
- Nota de red y energia: todas las mediciones se hicieron con `tp-wire: exact`, limite de 210 W por tarjeta, -70 mV y PCIe 4.0 x16; el rendimiento puede variar fuera de esas condiciones.

## Comparativa con modelos similares

No se dispone de datos especificos del checkpoint original ni de cuantizaciones alternativas publicadas del mismo modelo en la informacion proporcionada. La comparativa se limita a lo que el propio autor reporta de la version V1 frente a la V2.

| Modelo | Formato / cuantizacion | Tamano en disco | Hardware verificado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 IQR-V4 1.83 bpw RAD (V2, este repo) | Contenedor Radiance `.rad`, tronco IQR-V4 tasa mixta 1,83 bpw + drafter DSpark MXFP4 | 236,20 GiB (253.613.703.168 B) | 4x R9700 128 GiB VRAM; 2x R9700 64 GiB VRAM | MIT | Hugging Face, 24.243 descargas, 5 likes |
| DeepSeek-V4.1-Flash-1214 RAD V1 (referencia del autor) | Contenedor Radiance `.rad`, tronco 2,08 bpw | 251,94 GiB (15,74 GiB mayor que V2) | no disponible en detalle | MIT (segun este repo) | mencionado en la model card |
| Checkpoint nativo `deepseek-ai/DeepSeek-V4.1-Flash-1214` | Pesos nativos sin cuantizar | no disponible | no disponible | no disponible | Hugging Face (modelo base referenciado) |
| Otras cuantizaciones de terceros (GGUF, AWQ, GPTQ, MLX) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 1,83 bpw es muy agresiva: la unica metrica de calidad publicada es el delta KLD de la tabla Engram (mean KLD 0,011615), no una verificacion KLD frente al checkpoint nativo completo; el propio autor reconoce que esa verificacion estaba pendiente.
- Riesgo de alucinacion y degradacion de calidad tras la cuantizacion no cuantificado en tareas de razonamiento o codigo; los benchmarks publicados son de throughput, no de exactitud.
- No hay datos sobre idiomas soportados ni sobre tool calling/funcionamiento en agentes; no conviene asumir estas capacidades sin validacion propia.
- Dependencia estricta de stack no estandar: Radiance v2.13.0 + RadianceTP4-Lab, ABI 53, unica libreria declarada (`radiance`). No es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI, y requiere recompilar plugins fuera del arbol contra ABI 53.
- Restriccion de funcionalidades: la palanca GLP v3 (`hc_fold_pre_engram`) exige `num-speculative-tokens: 0` y no puede ejecutarse junto a DSpark, por lo que hay que elegir entre ambas optimizaciones.
- Requisitos de memoria poco comunes: aunque el modelo cabe en 64 GiB de VRAM, exige RAM del sistema de 128-256 GiB para mantener la tabla Engram residente y evitar spill a NVMe; ademas, la matriz de configuraciones solo cubre tp1..tp4 con 64-256 GiB de RAM.
- Rendimiento dependiente de condiciones muy concretas (limite de 210 W, -70 mV, `tp-wire: exact`, PCIe 4.0 x16, ajustes de cache `v2.12.0`/`v2.12.1`); en TP2, desactivar `O_DIRECT` mejora el prefill un 31% segun el autor, lo que indica sensibilidad al almacenamiento.
- Compatibilidad de GPU limitada a RDNA4 (R9700); no hay soporte documentado para NVIDIA ni para GPUs consumer.
- La model card no documenta sesgos conocidos, restricciones de uso comercial especificas ni datos de entrenamiento; la licencia declarada es MIT, pero la redistribution del modelo base subyacente y el uso de su torre de vision deben considerarse con la licencia del checkpoint original.
- La plantilla de chat es una plantilla minja fija (`deepseek41-1214-minja.jinja`) embebida en el contenedor; cualquier modificacion de prompts debe ajustarse a esa plantilla para garantizar el formato correcto.
- La fecha de creacion del repo es 2026-12-21 y la ultima actualizacion 2026-12-27; el proyecto esta en ebullicion y los resultados de benchmark pueden cambiar entre versiones de runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-1.83bpw-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio RadianceTP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Config de produccion TP4: https://github.com/Pearcenator/RadianceTP4-Lab/blob/main/configs/tp4-ds41-256gib.yaml
- Imagen de contenedor: ghcr.io/pearcenator/radiance-tp4-lab:latest
- Ficheros incluidos en el repo (referenciados en la model card): `deepseek-v4.1-flash-1214-tp4-phaseb-b5-mxfp4.rad`, `dspark-conf.bin`, `SHA256SUMS.txt`, `deepseek41-1214-minja.jinja`, `ds41-1214-live-expert-profile-43l.json`, `ds41-phaseb-tp4-mxfp4-draft.recipe`, `configs/tp4-ds41-256gib.yaml`, `configs/tp2-2x32gb-128gib-128k.yaml`, `configs/matrix/`, `benchmarks/` (JSONs de BetterBench 26.12.2.2 y `benchmarks/kld-w7c-b5mx-vs-e4m3-long16k.json`)
- Checksum SHA-256 del contenedor `.rad`: `74bc19845a50c344f7bf1986024e7af53ec766e95415918075057564e26af281`
- Checksum SHA-256 de `dspark-conf.bin`: `17c15eada98032d3f87f1a34f71309a300958577066318ff1ea1f3fa12b23837`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
