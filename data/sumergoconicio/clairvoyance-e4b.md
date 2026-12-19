# sumergoconicio/Clairvoyance-e4b

## Resumen

Clairvoyance-e4b es un fork verbatim de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` (commit `45cdd367`) publicado por el usuario `sumergoconicio`, que mantiene congelados y bit-identicos todos los pesos del modelo base y anade adaptadores LoRA desmontables ("zero-drift") para tareas especificas. El modelo subyacente se apoya en la arquitectura Gemma 4 E4B y esta disenado para entrada omnimodal nativa: texto, vision y audio en un unico checkpoint.

El objetivo del proyecto Clairvoyance es convertir un modelo multimodal de proposito general en un "proveedor unico de inferencia util": asistencia conversacional, uso de herramientas, OCR con grounding, decisiones multimodales calibradas, etc., todo desde una misma base, restaurando el comportamiento exacto del modelo original al desactivar los adaptadores. Se distribuye en multiples formatos de ejecucion (Safetensors BF16, GGUF, ONNX Runtime y MLX) con paridad verificada frente a PyTorch BF16.

La relevancia actual radica en su enfoque de adaptadores ligeros y desmontables sobre un modelo multimodal ya entrenado, junto con la inclusion de un drafter de decodificacion especulativa DFlash (360M parametros) que acelera la generacion en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E4B (transformer multimodal con codificadores de vision y audio); modelo base NVIDIA Nemotron-3.5-Bolt-E4B |
| Parametros totales | No disponible de forma verificada (el recuento del Hub no esta verificado; el drafter DFlash tiene 360M) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (Safetensors), F16, Q8_0, UD-Q4_K_XL (GGUF); FP16 y Q8 (ONNX); F16 y 8-bit/8.98 bpw (MLX); LoRAs en FP32 PEFT |
| Idiomas soportados | en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | Safetensors (BF16), GGUF, ONNX, MLX, PEFT LoRA |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y ha sido afinado por NVIDIA como `NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, usando los datasets `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`. Clairvoyance-e4b no reentrena estos pesos: los conserva bit-identicos y anade adaptadores LoRA desmontables entrenados para tareas concretas (`typed-decisions` y `ocr-bbox`), con la garantia de que al retirar el adaptador se recupera el comportamiento exacto de stock ("zero-drift").

La arquitectura es multimodal omnimodal (texto, vision y audio) con codificadores dedicados de vision y audio, segun el layout de pesos ONNX (`vision_encoder`, `audio_encoder`, `decoder`, `embed_tokens`). Incluye un drafter de decodificacion especulativa DFlash de 360M parametros basado en difusion por bloques (paper arXiv:2602.06036), empaquetado en GGUF Q8_0 (381 MB) para acelerar la generacion en llama.cpp. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension multimodal: vision (imagenes) y audio, con entrada nativa.
- OCR con grounding: el LoRA `ocr-bbox` produce Markdown con cajas delimitadoras normalizadas `0..1000`, tablas, HTML y modos de texto plano.
- Decisiones multimodales calibradas: el LoRA `typed-decisions` cubre `choice`, `noul`, `score`, triaje de mensajes y estimacion de dificultad/confianza.
- Soporte multilingue en 34 idiomas, incluido espanol.
- Capacidad de razonamiento y uso de herramientas segun el modelo base Nemotron.
- Decodificacion especulativa mediante el drafter DFlash para reducir latencia.
- Portabilidad entre runtimes: PyTorch/transformers, llama.cpp, ONNX Runtime y MLX (Apple Silicon).

## Casos de uso

- Extraccion estructurada de documentos con OCR y grounding: usando el LoRA `ocr-bbox`, se convierte una imagen de factura o formulario en Markdown con tablas y cajas delimitadoras, util para pipelines de digitalizacion.
- Triaje de mensajes en atencion al cliente: el LoRA `typed-decisions` clasifica y puntua mensajes entrantes, permitiendo enrutar conversaciones por dificultad o confianza.
- Asistente conversacional multimodal: atender consultas que combinan texto, imagen y audio desde un unico checkpoint, con la ventaja de no cargar varios modelos.
- Decisiones calibradas en sistemas de moderacion: el modo `score`/`choice` con estimacion de confianza permite filtrar contenido con umbrales ajustables.
- Despliegue en Apple Silicon: la variante MLX (F16 o 8-bit) permite inferencia local en Mac con GPU Metal, adecuada para prototipado y demos.
- Servicio de inferencia en produccion con llama.cpp: la combinacion de GGUF cuantizado (Q8_0 o UD-Q4_K_XL) y el drafter DFlash reduce la huella de memoria y la latencia en entornos con GPU limitada.
- Integracion en entornos ONNX Runtime: los pesos ONNX (fp16/q8) con paridad coseno de 0.9991-0.99997 frente a PyTorch BF16 facilitan despliegues en infraestructura no-PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de paridad numerica entre formatos (coseno de 0.9991-0.99997 en ONNX frente a PyTorch BF16, y coincidencia de logits dentro de 0.18 entre MLX f16 y 8-bit), no resultados de tareas como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada: BF16 Safetensors ocupa 16.0 GB en disco; GGUF F16 15.0 GB, Q8_0 7.5 GB y UD-Q4_K_XL 4.8 GB. La VRAM de inferencia sera del orden del tamano del archivo cargado mas el overhead de contexto y los codificadores multimodales.
- GPU recomendadas: no se especifican en la informacion; por tamano, un checkpoint BF16 de 16 GB requiere GPU con al menos ~24 GB (p. ej. A100, H100, RTX 4090) para margen de contexto; las cuantizaciones Q8_0 y Q4_K_XL reducen el requisito.
- Cabe en consumer GPU: con cuantizacion Q4_K_XL (4.8 GB) o Q8_0 (7.5 GB) es plausible en GPUs consumer de 8-24 GB, aunque no hay confirmacion explicita en la informacion.
- Opciones de despliegue: transformers (PyTorch), llama.cpp/alpaca.cpp (GGUF con proyectores multimodales y DFlash), ONNX Runtime, MLX en Apple Silicon.
- Latencia y throughput: no disponibles; se menciona el drafter DFlash como mecanismo de decodificacion especulativa para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Clairvoyance-e4b | No verificado (base Gemma 4 E4B) | No disponible | OpenMDW 1.1 | Fork con LoRAs desmontables; multimodal texto/vision/audio |
| NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | Mismo base | No disponible | OpenMDW 1.1 | Modelo base sin adaptadores Clairvoyance |
| google/gemma-4-E4B-it | Base E4B | No disponible | No disponible | Modelo base original de Google |

La comparativa se limita a los modelos citados en la informacion; no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- El recuento de parametros del Hub no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No hay benchmarks publicados que permitan evaluar la calidad frente a alternativas.
- Los LoRAs son especificos de tarea; su uso indebido o combinacion no documentada puede degradar el comportamiento.
- El OCR requiere usar un numero de tokens de vision dinamico/maximo de 1120 segun la documentacion del LoRA `ocr-bbox`.
- La licencia OpenMDW 1.1 impone condiciones; debe revisarse antes de uso comercial.
- El modelo hereda los sesgos y riesgos de alucinacion del modelo base Nemotron/Gemma 4; no se documentan mitigaciones adicionales.
- La longitud de contexto no esta disponible en la informacion, lo que limita la planificacion de casos de uso con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumergoconicio/Clairvoyance-e4b
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Drafter DFlash NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash
- GGUF Unsloth: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Paper DFlash: https://huggingface.co/papers/2602.06036
- Paper adicional (arXiv:2509.04292): https://arxiv.org/abs/2509.04292
- Informe tecnico Nemotron: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-Technical-Report.pdf
- Blog Nemotron: https://research.nvidia.com/labs/nemotron/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
