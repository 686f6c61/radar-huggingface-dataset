# Pearcenator/DeepSeek-V4.1-Flash-1214-V1-Legacy-IQR-V4-2.08bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214 V1 (Legacy 2.08 bpw) es un contenedor cuantizado del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario Pearcenator para el motor de inferencia Radiance (C++/HIP) sobre GPU AMD RDNA4 (gfx1201). El modelo base es un transformer Mixture-of-Experts de 763B parametros totales con aproximadamente 32B activos, arquitectura YOCO-RCO con MLA disperso de 40 capas, 384 expertos por capa, dos capas Engram PLE, un drafter DSpark de tres etapas y una torre de vision ViT nativa de 32 capas.

El contenedor ocupa 251,94 GiB en un unico fichero `.rad` y aplica cuantizacion multi-tasa IQR-V4: expertos en Trellis GPTQ con tres cohortes (u4/u3/u2), atencion y componentes compartidos en INT8 rotado, coeficientes residuales y routers en F32, y la tabla n-gram Engram (~103 GiB) en `iq4_nl`. Es relevante porque demuestra inferencia de un modelo de 763B en 4 GPU AMD de 32 GB (128 GiB de VRAM) mediante tiering en RAM fijada y NVMe, algo inusual en el ecosistema CUDA.

La model card indica que la evaluacion KLD frente a los pesos nativos esta en curso; el unico recibo disponible compara contra un contenedor cuantizado anterior, no contra el checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts YOCO-RCO (MLA disperso) + Engram PLE + DSpark drafter + ViT |
| Parametros totales | 763B (modelo base) |
| Parametros activos | ~32B (MoE top-8 + 1 experto compartido, 384 expertos por capa) |
| Longitud de contexto | Hasta 131.072 en TP2 (2x32 GB) y 400.000 en TP4 (4x32 GB); 65.536 en TP1 (1x32 GB) |
| Tipos de cuantizacion | IQR-V4 multi-tasa: Trellis GPTQ u4/u3/u2 (expertos), INT8 rotado (atencion, shared expert, indexer), F32/BF16 (routers, normas, mHC), ggml iq4_nl (Engram), ggml q8_0 (embeddings, lm_head), BF16/F32 (torre ViT) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | Contenedor unico `.rad` (Radiance); 251,94 GiB / 270.517.260.288 bytes |

## Arquitectura y entrenamiento

El modelo base combina un tronco de 40 capas con atencion MLA disperso YOCO-RCO (20 capas de self-attention y 20 de reutilizacion de KV), una capa MoE con 384 expertos por capa (top-8 enrutados mas un experto compartido), dos capas Engram PLE con tabla n-gram de ~103 GiB (`blk.1` y `blk.14`), un drafter DSpark de tres etapas (`blk.40..42`, 96 unidades expertas en TP4) con shortlist Markov de 32 candidatos, y una torre de vision ViT de 32 capas (`v.blk.0..31`) mas proyector.

La cuantizacion usa calibracion con 1214 matrices Hessian: las filas de expertos mas sensibles a KLD se asignan a `u4` (tcq=16, gain=1,12) y `u3` (tcq=16, gain=1,08), y la cola fria a `u2` (tcq=15, gain=1,04). Las capas de atencion, experto compartido, compresor e indexer usan INT8 rotado (i8a8h, fwht128, escalas de busqueda bf16 por grupo de 128). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento con modo think conmutable (etiquetas `think` en la plantilla Jinja de chat).
- Procesamiento multimodal image-text-to-text mediante la torre ViT nativa de 32 capas (TTFT multimodal reportada de 0,91 s).
- Tool calling mediante el formato DeepSeek DSML (`function_calls`) soportado por la plantilla Minja.
- Enrutamiento MoE con 384 expertos por capa y top-8, orientado a tareas de alta capacidad con coste de computo reducido (~32B activos).
- Manejo de contexto largo hasta 400.000 tokens en configuracion TP4.
- Capacidad de prediccion especulativa integrada via drafter DSpark de tres etapas con shortlist Markov de 32 candidatos.
- N-gram former Engram en dos capas PLE de ~103 GiB para mejora de continuidad local.

## Casos de uso

- **Inferencia de modelos de 763B en hardware AMD RDNA4**: desplegado sobre 4 GPU de 32 GB (128 GiB VRAM) con tiering de expertos en 80 GiB de RAM fijada y Engram en NVMe, alcanzando una tasa de acierto de VRAM del 95,3–96,1%. Adecuado para equipos sin acceso a H100/A100.
- **Analisis multimodal de documentos extensos**: la combinacion de torre ViT de 32 capas con contexto de hasta 400.000 tokens permite procesar imagenes y texto en una sola pasada, util para revision de contratos, informes tecnicos o expedientes con imagenes adjuntas.
- **Asistentes de codigo con tool calling**: la plantilla Minja con DSML permite integrar el modelo en pipelines de agentes que invocan herramientas (ejecucion de codigo, busqueda, edicion de ficheros), con reasoning activado o desactivado segun la tarea.
- **Investigacion sobre cuantizacion extrema**: el contenedor sirve como referencia para estudiar el impacto de 2,08 bpw en un MoE de 763B con multi-tasa Trellis GPTQ; util en estudios sobre trade-offs bits/calidad.
- **Despliegue en produccion con licencia MIT**: la licencia MIT del contenedor y del modelo base permite uso comercial sin restricciones de copyleft, siempre que se respete la redistribucion del copyright.
- **Experimentos de decodificacion especulativa**: el drafter DSpark de tres etapas con shortlist Markov de 32 candidatos permite medir aceleraciones de decodificacion sobre el tronco principal.
- **Servicio de chat multimodal en castellano**: si el modelo base soporta castellano (dato no confirmado en la informacion disponible), se podria usar para atencion al cliente con imagenes adjuntas y contexto largo, aprovechando el modo think para razonamiento visible.

## Benchmarks y rendimiento

| Benchmark | V1 (2,08 bpw, 251,94 GiB) | Notas |
|---|---|---|
| microBenchmark V2 | 85,96 (#1) | Segun model card, primer puesto en microBenchmark V2 |
| KLD vs pesos nativos | Pendiente | Evaluacion en curso contra DeepSeek-V4.1-Flash-1214 nativo |
| KLD vs contenedor anterior (258,13 GiB) | Disponible en `benchmarks/kld-wave3.json` | Solo compara frente a contenedor cuantizado previo, no frente a nativo |
| Comparacion V1 vs V2 (1,83 bpw, 236,20 GiB) | En curso | Comparacion KLD con referencia nativa |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: 128 GiB para TP4 (4 GPU de 32 GB) con ~80 GiB de RAM fijada para tiering de expertos; 64 GiB para TP2 (2 GPU de 32 GB) con contexto de 131.072; 32 GiB para TP1 (1 GPU de 32 GB) con contexto de 65.536 y tiering NVMe.
- **RAM del host**: 192–256 GiB recomendados; 256 GiB permite mantener la tabla Engram en RAM (`ngram-placement: ram`) en lugar de NVMe.
- **GPU recomendadas**: AMD RDNA4 (gfx1201) de 32 GB; el motor Radiance es C++/HIP, por lo que no es compatible con CUDA en el estado actual.
- **Cabe en GPU consumer**: si, en GPUs consumer con 32 GB de VRAM (RX 9070 XT u equivalentes), siempre que se cumplan los requisitos de RAM del host y se use TP1 con contextos reducidos.
- **Opciones de despliegue**: Radiance v2.13.0 + TP4-Lab (repositorio `Pearcenator/RadianceTP4-Lab`, ABI 53) o contenedor `ghcr.io/pearcenator/radiance-tp4-lab:latest`. No se soporta vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- **Latencia y throughput**: TTFT multimodal de 0,91 s segun la model card; no hay datos de throughput de generacion.
- **Configuraciones listas**: `tp4-4x32gb-400k.yaml`, `tp2-2x32gb-131k.yaml`, `tp1-1x32gb-65k.yaml`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 V1 (2,08 bpw) | 763B totales / ~32B activos | Hasta 400.000 | MIT | `.rad` | Contenedor Radiance multi-tasa |
| DeepSeek-V4.1-Flash-1214 V2 (1,83 bpw) | 763B totales / ~32B activos | No disponible | MIT | `.rad` | Contenedor mas pequeno (236,20 GiB), en comparacion KLD |
| DeepSeek-V4.1-Flash-1214 (nativo) | 763B totales / ~32B activos | No disponible | No disponible | No disponible | Checkpoint original de DeepSeek, referencia KLD |
| Contenedor Wave 0–2 (258,13 GiB) | 763B totales / ~32B activos | No disponible | No disponible | `.rad` | Version previa de cuantizacion, base del recibo kld-wave3 |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores o familias.

## Limitaciones y advertencias

- **Evaluacion de calidad incompleta**: la KLD frente a los pesos nativos esta pendiente; el unico recibo disponible compara con un contenedor cuantizado anterior, no con el checkpoint original.
- **Dependencia de hardware especifico**: el motor Radiance requiere GPU AMD RDNA4 (gfx1201) y HIP; no hay soporte documentado para CUDA ni eliminacion de dependencias del ecosistema AMD.
- **Version del motor**: no usar el parche de codigo v2.9.0; se requiere Radiance v2.13.0 + TP4-Lab (ABI 53).
- **Cuantizacion muy agresiva**: 2,08 bpw sobre un MoE de 763B; se espera degradacion frente al nativo en tareas sensibles, aunque no cuantificada todavia.
- **Tiering obligatorio**: sin 192–256 GiB de RAM y NVMe el modelo no cabe en VRAM; el rendimiento dependera del tiering de expertos y de la tabla Engram.
- **Idiomas**: la model card no declara idiomas soportados; no hay garantia documentada de calidad en castellano.
- **Dependencia de la plantilla Jinja**: el tool calling DSML y el modo think dependen de `deepseek41-1214-minja.jinja`; usos fuera de Minja pueden romper el formato.
- **Repositorio de gran tamano**: 270,5 GB de espacio en disco para almacenar el contenedor unico.
- **Licencia MIT**: sin restricciones de uso comercial documentadas, pero se debe verificar la licencia del modelo base de DeepSeek, no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-V1-Legacy-IQR-V4-2.08bpw-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Contenedor V2 (1,83 bpw): https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- TP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Presets TP1–TP4: https://github.com/Pearcenator/RadianceTP4-Lab/tree/main/configs
- Contenedor OCI: ghcr.io/pearcenator/radiance-tp4-lab:latest
- Recibo KLD: benchmarks/kld-wave3.json (en el propio repositorio)
