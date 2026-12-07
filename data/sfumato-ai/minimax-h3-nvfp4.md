# sfumato-ai/MiniMax-H3-NVFP4

## Resumen

MiniMax-H3-NVFP4 es una versión cuantizada a NVFP4 de los pesos del DiT (Diffusion Transformer) de MiniMax-H3, un modelo generativo de vídeo y audio con variantes Ref2VA, FL2VA e Image. La publicación corre a cargo de sfumato-ai, que distribuye estos pesos precalibrados para su propio runtime `tela`, y el modelo base original es de MiniMaxAI. El objetivo es reducir el peso del DiT hasta unos 12,83 GB manteniendo una fidelidad perceptiva alta frente al oráculo INT8 de 21 GB, de modo que el modelo pueda ejecutarse en GPUs Blackwell de consumo y de estación de trabajo.

La cuantización es nativa Blackwell en formato NVFP4 (E2M1 con escala de bloque de 16 elementos en UE4M3), combinada con una rama de bajo rango BF16 de rango 32 (SVDQuant/HSVDQuant), búsqueda SmoothQuant y AWQ para las escalas de activación, y GPTQ con realimentación de error tipo Cholesky sobre bloques de 16 elementos extendiendo el esquema Four-Over-Six. Según la model card, esto permite alcanzar 24,67 dB de PSNR medio (0,815 de SSIM) en tareas Ref2VA frente al oráculo INT8, con un pico de VRAM de 16,2–16,4 GiB.

Es relevante ahora porque permite ejecutar generación de vídeo con audio y sustitución de referencias (Ref2VA) en hardware Blackwell consumer (RTX 5090, RTX PRO 6000) y en DGX Spark GB10, algo que el modelo en BF16 o INT8 no permite por tamaño. La ficha se centra en los pesos cuantizados; los detalles de arquitectura del modelo base no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) del modelo base MiniMax-H3, cuantizado a NVFP4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4-FP, E2M1 + escala UE4M3 por bloque de 16 + escala FP32 por tensor), NVFP4A8 (W4A8-FP, activaciones MXFP8), rama BF16 de bajo rango (rango 32), VAE vídeo decodificador INT8 opcional |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-and-h3-image-community-licenses (other) |
| Formato de pesos | safetensors (tres checkpoints: ref2va, fl2va, image) |
| Tamano del repo | 151,3 GB |
| Tamano de los pesos DiT NVFP4 | 12,83 GB |
| Hardware objetivo | Blackwell: sm_120 (RTX 5090, RTX PRO 6000) y sm_121 (DGX Spark GB10) |
| Modelo base | MiniMaxAI/MiniMax-H3 y MiniMaxAI/MiniMax-H3-Image |
| Pipeline | image-to-video |
| Runtime | tela (sfumato-ai/tela) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un modelo generativo de vídeo con audio basado en un DiT, con variantes Ref2VA (referencia a vídeo con audio), FL2VA y una variante de imagen (MiniMax-H3-Image). La información disponible no detalla el número de parámetros, la composición del dataset de entrenamiento ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base, que no se incluye aquí.

La innovación de esta publicación está en el pipeline de cuantización, ejecutado íntegramente en C++ y CUDA dentro de `tela`, sin dependencias de Python. Cada matriz de pesos del DiT se almacena en E2M1 de Blackwell con escala por bloque de 16 elementos en UE4M3 y una escala FP32 por tensor. Sobre cada capa se normalizan las RMS empíricas de activación y de peso por sus medias geométricas y se buscan candidatos SmoothQuant y AWQ para minimizar el error FP4 conjunto de pesos y activaciones; la escala por canal resultante (1,6 MB en total) se fusiona en los kernels de normalización y cuantización. Antes del redondeo a 4 bits, cada capa absorbe sus 32 direcciones singulares principales ponderadas por la Hessiana en una rama BF16 de bajo rango (unos 300 MB en 200 capas). Finalmente, con Hessianas reales de denoising capturadas, cada bloque de 16 elementos aplica GPTQ con realimentación de error de Cholesky entre columnas, extendiendo Four-Over-Six; para los checkpoints de vídeo y audio la Hessiana se balancea como H_bal = H_v / tr(H_v) + 0,15 · H_a / tr(H_a).

## Capacidades

- Generación de vídeo a partir de imagen de referencia con audio (Ref2VA), incluyendo sustitución de la persona de un vídeo por la de una imagen de referencia.
- Generación de vídeo first-last frame con audio (FL2VA).
- Generación de imágenes de alta resolución (hasta 16,82 MP en el ejemplo de la model card) con referencia facial.
- Generación conjunta de vídeo y audio, con opción de audio forzado (`--audio forced`).
- Soporte de LoRA en BF16 con fusión en el checkpoint cuantizado (por ejemplo, `pika_h3_flex_ref2va_v1_bf16`).
- Dos modos de precisión sobre el mismo checkpoint: NVFP4 (W4A4) y NVFP4A8 (W4A8 con activaciones MXFP8).
- Captura de Hessianas durante el render para recalibrar y cuantizar checkpoints propios.
- No se documentan en la información disponible capacidades de tool calling, agentes ni razonamiento multi-paso, por tratarse de un modelo generativo multimodal y no de un LLM.

## Casos de uso

- Sustitución de personajes en vídeo (Ref2VA): dado un vídeo guía y una imagen de referencia, el modelo reemplaza la persona del vídeo por la de la imagen manteniendo coherencia temporal y audio; el modo NVFP4A8 ofrece mayor fidelidad (25,43 dB frente a 24,67 dB) al coste de activaciones de 8 bits.
- Retrato fotorrealista de alta resolución: con el checkpoint de imagen se generan retratos de hasta 16,82 MP (3552x4736) en 7,3–8,2 s de DiT y 14,3 GiB de VRAM en Blackwell, adecuado para producción editorial o avatares de alta calidad.
- Generación de vídeo con audio para publicidad o redes: FL2VA permite interpolar entre primer y último fotograma con audio sincronizado, útil para clips cortos con guion visual fijo.
- Prototipado en estación de trabajo Blackwell: con 16,2–16,4 GiB de pico de VRAM en RTX PRO 6000 o RTX 5090, un equipo individual puede iterar prompts, semillas y referencias sin recurrir a clústeres.
- Sustitución facial en postproducción: combinando `--ref face.png` con el checkpoint de imagen se obtienen retratos consistentes con la identidad de referencia, aplicable a doblaje visual o corrección de casting.
- Investigación en cuantización de modelos generativos: el pipeline reproducible (`tela quantize --format nvfp4`) y las Hessianas capturadas permiten estudiar el impacto de NVFP4, SVDQuant y GPTQ en modelos de difusión de vídeo.
- Despliegue en DGX Spark GB10 (sm_121): al ser un formato nativo Blackwell, permite ejecutar el modelo en un dispositivo de sobremesa con memoria unificada, útil para demos y entornos de desarrollo.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos frente al oráculo INT8 de 21 GB en la misma GPU (RTX PRO 6000, sm_120):

| Tarea y formato | Precisión | PSNR (dB) | SSIM | VRAM pico |
|---|---|---:|---:|---:|
| Ref2VA swaps, NVFP4 (W4A4-FP) | n=4 media | 24,67 | 0,8152 | 16,2–16,4 GiB |
| Ref2VA swaps, NVFP4A8 (W4A8-FP) | n=4 media | 25,43 | 0,8387 | 16,2–16,4 GiB |
| Ref2VA, NVFP4, escena Night Car | — | 30,06 | no disponible | no disponible |
| Imagen 16,82 MP, NVFP4 | — | no disponible | no disponible | 14,3 GiB |

Tiempos de referencia: 7,3–8,2 s de DiT para una imagen de 16,82 MP en Blackwell; exportación NVFP4 rápida con LoRA plegada en unos 19 s en RTX PRO 6000. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: 14,3 GiB para imagen 16,82 MP en NVFP4; 16,2–16,4 GiB de pico para Ref2VA en NVFP4 y NVFP4A8.
- GPU compatibles: exclusivamente Blackwell, sm_120 (RTX 5090, RTX PRO 6000) y sm_121 (DGX Spark GB10). En RTX 30/40 debe usarse `sfumato-ai/MiniMax-H3-INT4`.
- Cabe en GPU consumer Blackwell: RTX 5090 (32 GB) y RTX PRO 6000; DGX Spark GB10 por memoria unificada.
- Despliegue: runtime `tela` (repositorio sfumato-ai/tela); los checkpoints se descargan a `~/.tela/models/diffusion_models/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un LLM.
- Latencia: 7,3–8,2 s de DiT por imagen de 16,82 MP; no se publica throughput de vídeo.
- Almacenamiento: el repo completo ocupa 151,3 GB, aunque solo se descargan los checkpoints DiT necesarios (12,83 GB en NVFP4).

## Comparativa con modelos similares

| Modelo | Formato | Tamano DiT | Hardware | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| sfumato-ai/MiniMax-H3-NVFP4 | NVFP4 / NVFP4A8 | 12,83 GB | Blackwell sm_120/sm_121 | community (other) | Hugging Face |
| sfumato-ai/MiniMax-H3-INT4 | INT4 | no disponible | RTX 30/40 | community (other) | Hugging Face |
| MiniMaxAI/MiniMax-H3 (base) | BF16 | no disponible | GPU de datacenter | community (other) | Hugging Face |
| Oráculo INT8 de referencia | INT8 | 21 GB | RTX PRO 6000 | — | referencia interna de evaluación |

No se dispone de datos de otros modelos de generación de vídeo con audio comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en Blackwell (sm_120/sm_121); en RTX 30/40 hay que usar la variante INT4.
- Dependencia de runtime: los pesos están calibrados para `tela`; no se garantiza su uso en otros motores de inferencia.
- Pérdida de fidelidad frente al oráculo INT8: 24,67 dB de PSNR y 0,815 de SSIM en NVFP4 implican diferencias perceptibles en caras y estructuras finas; NVFP4A8 mejora a 25,43 dB y 0,839.
- Riesgo de artefactos y alucinación visual: como modelo generativo, puede producir identidades inconsistentes, deformaciones anatómicas o audio desincronizado, especialmente con referencias de baja resolución o prompts ambiguos.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al ser un modelo entrenado con datos audiovisuales, puede reproducir sesgos de representación de personas.
- Idiomas: no disponibles; no se especifica cobertura multilingüe en texto ni en audio.
- Licencia: `minimax-h3-and-h3-image-community-licenses`, con condiciones específicas para uso comercial; es necesario revisar el archivo LICENSE antes de producción.
- Tamaño del repo: 151,3 GB, lo que exige planificación de almacenamiento y ancho de banda en la descarga.
- Datos de arquitectura del modelo base (parámetros, contexto, dataset) no disponibles en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base MiniMax-H3-Image: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Variante INT4 para RTX 30/40: https://huggingface.co/sfumato-ai/MiniMax-H3-INT4
- Runtime tela: https://github.com/sfumato-ai/tela
- Prompts de calibración: https://github.com/sfumato-ai/tela/tree/main/docs/calibration
- Metodología de calibración: https://github.com/sfumato-ai/tela/blob/main/docs/calibration.md
- Métricas de evaluación: https://huggingface.co/datasets/sfumato-ai/tela-showcase/blob/main/metrics/metrics_r18_nvfp4_v2.json
- Resumen de evaluación de cuantización: https://huggingface.co/datasets/sfumato-ai/tela-showcase/blob/main/metrics/quant_eval_summary.json
- Paper SmoothQuant: https://arxiv.org/abs/2211.10438
- Paper AWQ: https://arxiv.org/abs/2306.00978
- Paper SVDQuant: https://arxiv.org/abs/2411.05007
- Paper HSVDQuant: https://arxiv.org/abs/2610.11315
- Paper GPTQ: https://arxiv.org/abs/2210.17323
- Paper Four Over Six: https://arxiv.org/abs/2512.02010
