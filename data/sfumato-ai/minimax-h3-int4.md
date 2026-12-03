# sfumato-ai/MiniMax-H3-INT4

## Resumen

MiniMax-H3-INT4 es una versión cuantizada a 4 bits de los pesos del modelo de difusión (DiT) MiniMax-H3, desarrollada por Sfumato para su runtime de inferencia `tela`. El modelo base, MiniMax-H3, es un sistema multimodal de generación de vídeo con audio, vídeo a partir de imagen (image-to-video) y texto a imagen, publicado por MiniMaxAI. Esta variante INT4 reduce los pesos del DiT de aproximadamente 21 GB en INT8 a 11,8 GB, manteniendo las activaciones en 8 bits (esquema W4A8), lo que permite ejecutar el modelo en GPUs de consumo de las series RTX 30 y 40.

La relevancia de esta ficha radica en que demuestra que la generación de vídeo con audio de alta fidelidad puede desplegarse en hardware asequible sin sacrificar demasiada calidad perceptiva. Según la model card, la cuantización W4A8 alcanza valores de PSNR de 21,13 dB frente al oráculo INT8 en tareas Ref2VA, con un pico de VRAM de 15,3 a 17,1 GiB en una RTX 4090. El repositorio ocupa 35,3 GB e incluye los pesos calibrados y utilidades de evaluación.

El modelo está pensado para flujos de trabajo de generación de vídeo a partir de una imagen de referencia o de un par imagen inicial/final, así como para generación de imágenes fijas de alta resolución (hasta 16,82 MP). Su licencia es `minimax-h3-license`, distinta de las licencias open source habituales, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) del modelo MiniMax-H3, cuantizado |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 con activaciones INT8 (W4A8), calibración SVDQuant/HSVDSQuant y GPTQ; también existe variante NVFP4 (W4A4-FP) y NVFP4A8 (W4A8-FP) en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | `minimax-h3-license` (licencia propia, no open source estándar) |
| Formato de pesos | safetensors (repositorio de 35,3 GB; checkpoint DiT de 11,8 GB en W4A8) |

## Arquitectura y entrenamiento

MiniMax-H3 es un modelo de difusión basado en transformer (DiT) que genera vídeo con audio sincronizado y también imágenes fijas. Esta variante INT4 no reentrena el modelo, sino que aplica cuantización post-entrenamiento sobre los pesos del DiT del modelo base MiniMaxAI/MiniMax-H3. La model card menciona técnicas de calibración SVDQuant y HSVDSQuant, junto con GPTQ, para preservar la calidad bajo cuantización de 4 bits. Las activaciones se mantienen en 8 bits (W4A8), lo que reduce el error respecto a un esquema W4A4 puro.

La innovación principal es la compresión del DiT a 11,8 GB, lo que permite ejecutarlo en GPUs con 16-24 GB de VRAM. La model card también documenta una variante NVFP4 para Blackwell que aprovecha el formato FP4 nativo y logra velocidades de 1,12× a 1,18× frente al INT8 en `sm_120`. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, ya que esta ficha se centra en la versión cuantizada.

## Capacidades

- Generación de vídeo a partir de imagen de referencia (Ref2VA), incluyendo sustitución de personajes y control de movimiento.
- Generación de vídeo a partir de par imagen inicial e imagen final (FL2VA).
- Generación de vídeo con audio sincronizado.
- Generación de imágenes fijas de alta resolución (hasta 16,82 MP) mediante MiniMax-H3-Image.
- Control de movimiento mediante guías de movimiento (motion guides) y seeds reproducibles.
- Ejecución en GPUs CUDA desde `sm_86` (RTX 30) hasta `sm_120`/`sm_121` (Blackwell).
- Compatibilidad con el runtime `tela` de Sfumato para inferencia cuantizada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe de texto, ya que es un modelo generativo visual.

## Casos de uso

- **Sustitución de personajes en vídeo (Ref2VA):** el modelo permite reemplazar un personaje en un vídeo guía manteniendo coherencia temporal, gracias a la generación condicionada por imagen de referencia y guía de movimiento. Es adecuado para prototipado rápido en publicidad y cine.
- **Generación de vídeo con audio para redes sociales:** a partir de una imagen y una guía, el modelo produce clips cortos con audio sincronizado, lo que reduce el coste frente a pipelines que separan vídeo y audio.
- **Interpolación imagen inicial/final (FL2VA):** útil para crear transiciones animadas entre dos fotogramas clave, por ejemplo en presentaciones de producto o animaciones explicativas.
- **Generación de imágenes de alta resolución:** con MiniMax-H3-Image, el modelo puede producir imágenes de hasta 16,82 MP en una RTX 4090 con 13,3 GiB de VRAM, adecuado para impresión o fondos de alta densidad.
- **Prototipado en hardware de consumo:** al caber en 16-17 GiB de VRAM en una RTX 4090, permite a estudios pequeños iterar sin acceso a clústeres de GPUs de datacenter.
- **Evaluación de calidad de cuantización:** el repositorio incluye scripts de evaluación (`eval_quant_quality.py`) y métricas publicadas, útil para investigadores que comparan esquemas de cuantización en modelos de difusión.
- **Despliegue en Blackwell con NVFP4:** para usuarios con GPUs Blackwell, la variante NVFP4 ofrece un 7,9 GiB menos de VRAM y mayor velocidad, adecuada para servir múltiples instancias en un mismo nodo.

## Benchmarks y rendimiento

Los datos de la model card comparan la variante W4A8 con el oráculo INT8 (21 GB) en la misma GPU. No se proporcionan benchmarks estándar como MMLU o HumanEval porque el modelo es generativo visual.

| Tarea y formato | Hardware | PSNR ↑ | SSIM ↑ | LPIPS-Alex ↓ | LPIPS-VGG ↓ | DISTS ↓ | VRAM pico |
|---|---|---:|---:|---:|---:|---:|---:|
| Ref2VA Swaps · W4A8 (media n=4) | RTX 4090 (`sm_89`) | 21,13 dB | 0,7214 | 0,1759 | 0,2970 | 0,2652 | 15,3–17,1 GiB |
| Ref2VA `crush` · W4A8 | RTX PRO 6000 (`sm_120`) | 19,86 dB | 0,8253 | 0,1547 | 0,2743 | 0,2721 | 17,3 GiB |
| Ref2VA Swaps · NVFP4 (W4A4-FP) | RTX PRO 6000 (`sm_120`) | 19,08 dB | 0,6580 | 0,2349 | 0,3550 | 0,3148 | 16,1 GiB |
| Ref2VA Swaps · NVFP4A8 (W4A8-FP) | RTX PRO 6000 (`sm_120`) | 20,14 dB | 0,7013 | 0,2035 | 0,3276 | 0,2972 | 16,1 GiB |
| H3-Image 16,82 MP · W4A8 (media n=5) | RTX 4090 (`sm_89`) | 16,62 dB | 0,8116 | 0,2752 | 0,2688 | 0,2959 | 13,3 GiB |
| H3-Image 16,82 MP · NVFP4 (W4A4-FP) | RTX PRO 6000 (`sm_120`) | 15,00 dB | 0,7621 | 0,3297 | 0,3345 | 0,3564 | 14,0 GiB |
| H3-Image 16,82 MP · NVFP4A8 (W4A8-FP) | RTX PRO 6000 (`sm_120`) | 15,39 dB | 0,7709 | 0,3390 | 0,3314 | 0,3469 | 14,0 GiB |

En velocidad, la model card indica que en Blackwell `sm_120` el formato NVFP4 es 1,12×–1,18× más rápido que INT8: 16,8–17,6 s frente a 19,3–20,0 s de DiT en Ref2VA de 3 s, y 7,0–7,8 s frente a 8,2–9,2 s en imágenes de 16,82 MP, con 1.265,5 TOPS. En RTX 4090, el DiT tarda 73,8 s en W4A8 frente a 55,9 s en INT8 para un clip de 5,17 s.

## Requisitos de hardware

- **VRAM estimada:** 15,3–17,1 GiB en RTX 4090 para Ref2VA; 17,3 GiB en RTX PRO 6000; 13,3 GiB para imágenes de 16,82 MP en RTX 4090. La variante NVFP4 reduce 7,9 GiB en Blackwell.
- **GPUs recomendadas:** RTX 4090 (24 GB) para W4A8; RTX PRO 6000 para NVFP4 y NVFP4A8; GPUs Blackwell `sm_120`/`sm_121` para FP4 nativo.
- **Cabe en GPU de consumo:** sí, en RTX 30-series (`sm_86`) y RTX 40-series (`sm_89`) con al menos 16 GB de VRAM; en RTX 4090 con margen.
- **Opciones de despliegue:** runtime `tela` de Sfumato; no se documentan vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de difusión y no un LLM.
- **Latencia y throughput:** en RTX 4090, DiT de 73,8 s para un clip de 5,17 s en W4A8; en RTX PRO 6000, 16,8–17,6 s para Ref2VA de 3 s en NVFP4 y 7,0–7,8 s para imágenes de 16,82 MP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-INT4 (esta ficha) | no disponible (DiT 11,8 GB W4A8) | no disponible | PSNR 21,13 dB vs INT8 en Ref2VA; 16,62 dB en imagen 16,82 MP | `minimax-h3-license` | Hugging Face, runtime `tela` |
| MiniMax-H3 (base) | no disponible | no disponible | Oráculo INT8 de 21 GB; referencia de calidad | `minimax-h3-license` | Hugging Face (MiniMaxAI) |
| MiniMax-H3-NVFP4 | no disponible (12,5 GB) | no disponible | PSNR 19,08–20,14 dB; 1,12×–1,18× más rápido en Blackwell | `minimax-h3-license` | Hugging Face (sfumato-ai) |
| MiniMax-H3-Image | no disponible | no disponible | Hasta 16,82 MP; PSNR 16,62 dB en W4A8 | `minimax-h3-license` | Hugging Face (Comfy-Org) |

No se dispone de datos de otros modelos de vídeo comparables en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- **Licencia restrictiva:** la licencia `minimax-h3-license` no es open source estándar; es imprescindible revisar sus términos antes de cualquier uso comercial.
- **Pérdida de calidad por cuantización:** el PSNR frente al oráculo INT8 es de 21,13 dB en Ref2VA y 16,62 dB en imágenes de 16,82 MP, lo que implica diferencias perceptibles en texturas finas y detalles faciales.
- **Riesgo de alucinación visual:** como modelo generativo, puede producir artefactos, movimiento incoherente o desincronización de audio, especialmente en clips largos o con guías de movimiento complejas.
- **Sesgos:** no se documentan sesgos específicos, pero al ser un modelo entrenado con datos visuales, puede reflejar sesgos de representación de personas y escenas.
- **Idiomas:** no se dispone de información sobre soporte multilingüe; el modelo no procesa texto de forma conversacional.
- **Hardware limitado:** no funciona en GPUs sin soporte CUDA `sm_86` o superior; las GPUs con menos de 16 GB de VRAM pueden requerir la variante de 6 GB (stream) o NVFP4.
- **Dependencia del runtime `tela`:** el despliegue está ligado a este runtime de Sfumato; no hay soporte documentado para otros motores de inferencia.
- **Fecha de creación:** el repositorio se creó el 2026-11-29, por lo que la información sobre mantenimiento y actualizaciones es limitada.

## Enlaces

- [Hugging Face: sfumato-ai/MiniMax-H3-INT4](https://huggingface.co/sfumato-ai/MiniMax-H3-INT4)
- [Modelo base: MiniMaxAI/MiniMax-H3](https://huggingface.co/MiniMaxAI/MiniMax-H3)
- [Variante NVFP4: sfumato-ai/MiniMax-H3-NVFP4](https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4)
- [MiniMax-H3-Image (Comfy-Org)](https://huggingface.co/Comfy-Org/MiniMax-H3-Image)
- [Runtime tela (GitHub)](https://github.com/sfumato-ai/tela)
- [Dataset de showcase y métricas](https://huggingface.co/datasets/sfumato-ai/tela-showcase)
- [Script de evaluación](https://huggingface.co/datasets/sfumato-ai/tela-showcase/blob/main/eval/eval_quant_quality.py)
- [Métricas de cuantización](https://huggingface.co/datasets/sfumato-ai/tela-showcase/blob/main/metrics/quant_eval_summary.json)
- [Métricas en RTX PRO 6000](https://huggingface.co/datasets/sfumato-ai/tela-showcase/blob/main/metrics/metrics_rtx_pro_6000.json)
- [LPIPS (arXiv:1801.03924)](https://arxiv.org/abs/1801.03924)
- [DISTS (arXiv:2004.07728)](https://arxiv.org/abs/2004.07728)
- [SVDQuant (arXiv:2411.05007)](https://arxiv.org/abs/2411.05007)
- [GPTQ (arXiv:2210.17323)](https://arxiv.org/abs/2210.17323)
- [SmoothQuant (arXiv:2211.10438)](https://arxiv.org/abs/2211.10438)
- [AWQ (arXiv:2306.00978)](https://arxiv.org/abs/2306.00978)
