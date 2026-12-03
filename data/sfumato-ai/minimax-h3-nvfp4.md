# sfumato-ai/MiniMax-H3-NVFP4

## Resumen

MiniMax-H3-NVFP4 es una cuantización de los pesos del modelo de difusión MiniMax-H3, desarrollada por el usuario sfumato-ai para su propio runtime `tela`. El modelo base, MiniMax-H3, es un sistema generativo multimodal de MiniMax que cubre generación de vídeo, audio-vídeo e imagen (text-to-image e image-to-video) mediante un transformer de difusión (DiT). Esta variante concreta no es un modelo nuevo, sino un conjunto de checkpoints DiT precalibrados en formato NVFP4 nativo para GPUs Blackwell.

El interés de esta ficha reside en que permite ejecutar un modelo generativo de gran tamano en hardware de consumo de gama alta con un consumo de VRAM muy contenido: el autor reporta 14,3 GiB de VRAM pico para renderizar una imagen fija de 16,82 MP en un RTX PRO 6000, con un tiempo de 7,3-8,2 s para el paso DiT. El repo pesa 151,3 GB e incluye tres checkpoints (Ref2VA, FL2VA e Image) más componentes auxiliares.

La relevancia actual es doble: por un lado, demuestra una cadena de cuantización FP4 completa (SmoothQuant + AWQ + SVDQuant rank-32 + GPTQ con Four-Over-Six) aplicada a un DiT de vídeo; por otro, restringe el uso a arquitecturas Blackwell (sm_120 y sm_121), lo que la convierte en una opción específica para RTX 5090, RTX PRO 6000 y DGX Spark GB10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) del modelo base MiniMax-H3; pesos cuantizados en NVFP4 (E2M1 con escala UE4M3 por bloque de 16 elementos y escala FP32 por tensor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4-FP), NVFP4A8 (W4A8-FP con activaciones MXFP8), INT8 para VAE de vídeo; el autor remite a MiniMax-H3-INT4 para RTX 30/40 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-license (licencia propia del modelo base, etiquetada como `other`) |
| Formato de pesos | safetensors (tres checkpoints DiT: `minimax-h3-ref2va-nvfp4`, `minimax-h3-fl2va-nvfp4`, `minimax-h3-image-nvfp4`) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un sistema de difusión para generación de vídeo, audio-vídeo e imagen. Esta variante no reentrena el modelo: parte de los pesos del modelo base (y de un checkpoint INT8 pruned de la comunidad, `Minimax-h3_Singularity_ref2va_Pruned_v1.3_int8`) y aplica un pipeline de cuantización post-entrenamiento ejecutado íntegramente en C++ y CUDA dentro de `tela`, sin dependencias de Python. Los checkpoints cubren tres tareas: `Ref2VA` (referencia a vídeo+audio), `FL2VA` (primer/último fotograma a vídeo+audio) e Image (generación de imagen).

La cadena de cuantización combina cuatro técnicas. Primero, un layout FP4 de doble nivel nativo de Blackwell: cada matriz de pesos se almacena en E2M1 con una escala UE4M3 por bloque de 16 elementos y una escala FP32 por tensor. Segundo, una búsqueda de escalas SmoothQuant y AWQ que normaliza las RMS empíricas de activaciones y pesos por sus medias geométricas para minimizar el error FP4 conjunto; las `smooth_scale` por canal (1,6 MB en total) se fusionan en los kernels de normalización y cuantización sin lanzamientos adicionales. Tercero, una rama de bajo rango BF16 de rango 32 según SVDQuant y HSVDQuant, que absorbe las 32 direcciones singulares principales ponderadas por la Hessiana antes del redondeo a 4 bits (+300 MB en 200 capas). Cuarto, GPTQ con realimentación de error Cholesky a lo largo de las columnas, extendiendo Four-Over-Six por bloque de 16 elementos, usando Hessianas `[K x K]` capturadas en denoising real (`H_bal = H_v / tr(H_v) + 0.15 * H_a / tr(H_a)` para los checkpoints de vídeo+audio).

## Capacidades

- Generación de vídeo a partir de una imagen de referencia con audio asociado (tarea Ref2VA).
- Generación de vídeo a partir de primer y último fotograma con audio (tarea FL2VA).
- Generación de imagen text-to-image de alta resolución (hasta 16,82 MP en el ejemplo del autor, 3552x4736).
- Generación de audio condicionada al vídeo (`--audio forced` en los ejemplos).
- Sustitución de personas en vídeo existente usando una imagen de referencia (`Replace the person in <Video 1> with the woman from <Picture 1>`).
- Soporte de LoRA con fusión en tiempo de cuantización o en tiempo de render (por ejemplo, `pika_h3_flex_ref2va_v1_bf16`).
- Dos modos de precisión de activaciones sobre el mismo checkpoint: `dit=nvfp4` (W4A4) y `dit=nvfp4a8` (W4A8 con activaciones MXFP8).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, function calling y razonamiento multi-paso: no aplica (modelo generativo de medios, no un LLM).

## Casos de uso

- **Retrato fotorrealista de alta resolución:** renderizar una imagen de 16,82 MP a partir de una foto de referencia facial con `minimax-h3-image-nvfp4.safetensors`; el autor documenta 7,3-8,2 s de DiT y 14,3 GiB de VRAM en un RTX PRO 6000, lo que lo hace viable para producción de stills de calidad editorial en una sola GPU.
- **Sustitución de personajes en vídeo:** reemplazar a una persona en un clip existente usando una imagen de referencia y audio forzado, útil en postproducción de bajo presupuesto y en prototipado de VFX sin pipeline de rotoscopia manual.
- **Generación de vídeo con audio sincronizado:** usar la tarea FL2VA para interpolar entre dos fotogramas clave y generar audio asociado, aplicable a animáticas y previsiones de storyboard.
- **Iteración rápida de concepto visual:** gracias al bajo consumo de VRAM (16,2-16,4 GiB pico en Ref2VA), un estudio puede mantener el modelo cargado en una RTX 5090 o RTX PRO 6000 mientras alterna prompts y semillas, reduciendo el coste de cambio de contexto frente a checkpoints INT8 de 21 GB.
- **Cuantización propia de LoRAs y checkpoints:** el pipeline `tela quantize --format nvfp4` permite exportar un checkpoint NVFP4 en unos 19 s en RTX PRO 6000 con LoRA plegada, útil para equipos que quieran ajustar el modelo a un estilo propio y desplegarlo en FP4.
- **Evaluación de fidelidad de cuantización:** los JSON de métricas publicados (`metrics_r18_nvfp4_v2.json`) permiten reproducir la comparación PSNR/SSIM contra el oráculo INT8 de 21 GB y validar si la pérdida de calidad es aceptable para un flujo concreto antes de adoptar FP4.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (PSNR y SSIM) medidas contra un oráculo INT8 de 21 GB en la misma GPU, no benchmarks de calidad generativa absoluta (no hay FVD, CLIP score ni MMLU, que no aplican a este tipo de modelo).

| Tarea y formato | Hardware | PSNR (dB) | SSIM | VRAM pico |
|---|---|---:|---:|---:|
| Ref2VA swaps, NVFP4 (W4A4-FP), media n=4 | RTX PRO 6000 (sm_120) | 24,67 | 0,8152 | 16,2-16,4 GiB |
| Ref2VA swaps, NVFP4A8 (W4A8-FP), media n=4 | RTX PRO 6000 (sm_120) | 25,43 | 0,8387 | 16,2-16,4 GiB |
| Ref2VA swaps, W4A8 (INT4), media n=4 | RTX 4090 (sm_89) | 21,13 | 0,7 (dato truncado en la fuente) | no disponible |
| Night Car (caso concreto) | no disponible | 30,06 | no disponible | no disponible |

El autor indica que un PSNR superior a 20 dB se considera una coincidencia visual estrecha en difusión de vídeo. No se han publicado resultados de benchmarks generativos estándar (FVD, CLIP, VBench) en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** 16,2-16,4 GiB pico para Ref2VA en NVFP4 y NVFP4A8; 14,3 GiB para una imagen de 16,82 MP con el checkpoint Image. El repo completo ocupa 151,3 GB en disco, aunque solo se descargan los checkpoints necesarios.
- **GPU compatibles:** exclusivamente Blackwell, es decir, sm_120 (RTX 5090, RTX PRO 6000) y sm_121 (DGX Spark GB10). En RTX 30/40 el autor remite a `sfumato-ai/MiniMax-H3-INT4`.
- **Cabe en GPU de consumo:** sí, en RTX 5090 (sm_120) según la restricción de arquitectura; no es ejecutable en RTX 4090 ni en generaciones anteriores con estos pesos.
- **Despliegue:** el único runtime documentado es `tela` (repositorio `sfumato-ai/tela`), que implementa los kernels de cuantización e inferencia en C++/CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un DiT de vídeo.
- **Latencia y throughput:** 7,3-8,2 s de DiT para un still de 16,82 MP en RTX PRO 6000; exportación NVFP4 con LoRA plegada en unos 19 s en el mismo hardware. No se proporcionan cifras de throughput para vídeo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precisión | Licencia | Hardware |
|---|---|---|---|---|---|
| MiniMax-H3-NVFP4 (esta ficha) | no disponible | no disponible | NVFP4 (W4A4) y NVFP4A8 (W4A8) | minimax-h3-license | Blackwell sm_120/sm_121 |
| MiniMax-H3-INT4 (sfumato-ai) | no disponible | no disponible | INT4 (W4A8) | minimax-h3-license (presumible) | RTX 30/40 (sm_89 y anteriores) |
| MiniMax-H3 base (MiniMaxAI) | no disponible | no disponible | BF16 / INT8 (oráculo de 21 GB) | minimax-h3-license | Ampere y posteriores |
| MiniMax-H3-Image (Comfy-Org) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a variantes del mismo modelo base porque la información proporcionada no incluye otros sistemas de generación de vídeo comparables (por ejemplo, familia Wan, HunyuanVideo o Veo) con datos verificables.

## Limitaciones y advertencias

- **Restricción de hardware severa:** los pesos NVFP4 solo funcionan en GPUs Blackwell (sm_120 y sm_121). No hay retrocompatibilidad con Ampere, Ada ni Hopper.
- **Licencia:** `minimax-h3-license`, etiquetada como `other`. No se detallan en la información disponible las condiciones de uso comercial; es imprescindible revisar el texto completo de la licencia del modelo base antes de un despliegue en producción.
- **Pérdida de fidelidad por cuantización:** el PSNR medio de 24,67 dB en Ref2VA NVFP4 frente al oráculo INT8 implica diferencias perceptibles en detalles finos; el modo NVFP4A8 mejora a 25,43 dB a costa de mayor coste computacional en activaciones.
- **Sesgos:** no disponible. No se documentan sesgos demográficos, culturales ni de representación del modelo base ni de esta cuantización.
- **Alucinación:** no disponible en el sentido de LLM; en generación de medios el riesgo equivalente es la deriva de identidad facial o de contenido respecto a la referencia, que las métricas SSIM (0,8152 en NVFP4) cuantifican parcialmente.
- **Idiomas:** no disponible. No se especifica qué idiomas admiten los prompts.
- **Madurez del ecosistema:** el único runtime es `tela`, un proyecto del mismo autor; no hay integración documentada con ComfyUI, Diffusers ni otros frameworks, lo que limita la portabilidad.
- **Datos truncados en la fuente:** la tabla de calidad del autor aparece cortada en la entrada correspondiente a RTX 4090 (SSIM 0,7...), por lo que esa fila no puede citarse completa.
- **Métrica de referencia limitada:** la evaluación se hace contra un oráculo INT8, no contra el modelo BF16 original, de modo que la fidelidad absoluta respecto al modelo sin cuantizar no se reporta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Checkpoint Image del modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Variante INT4 para RTX 30/40: https://huggingface.co/sfumato-ai/MiniMax-H3-INT4
- Runtime `tela`: https://github.com/sfumato-ai/tela
- Documentación de calibración: https://github.com/sfumato-ai/tela/blob/main/docs/calibration.md
- Prompts de calibración: https://github.com/sfumato-ai/tela/tree/main/docs/calibration
- Métricas de evaluación: https://huggingface.co/datasets/sfumato-ai/tela-showcase/blob/main/metrics/metrics_r18_nvfp4_v2.json
- Resumen de evaluación de cuantización: https://huggingface.co/datasets/sfumato-ai/tela-showcase/blob/main/metrics/quant_eval_summary.json
- SmoothQuant (arXiv:2211.10438): https://arxiv.org/abs/2211.10438
- AWQ (arXiv:2306.00978): https://arxiv.org/abs/2306.00978
- SVDQuant (arXiv:2411.05007): https://arxiv.org/abs/2411.05007
- HSVDQuant (arXiv:2610.11315): https://arxiv.org/abs/2610.11315
- GPTQ (arXiv:2210.17323): https://arxiv.org/abs/2210.17323
- Four Over Six (arXiv:2512.02010): https://arxiv.org/abs/2512.02010
