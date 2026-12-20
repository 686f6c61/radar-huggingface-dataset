# QuantFunc/Minimax-H3-Quantfunc-4bit

## Resumen
MiniMax-H3-Quantfunc-4bit es una versión cuantizada a 4 bits del modelo de generación de vídeo MiniMax-H3, desarrollada por QuantFunc sobre los pesos base de MiniMaxAI/MiniMax-H3. El modelo original es un sistema de generación de vídeo con audio sincronizado nativo (text-to-video, image-to-video y audio-video-generation) de 33B de parámetros, y esta reedición aplica técnicas de cuantización INT4 v3, NVFP4 para GPUs Blackwell e INT8 ConvRot, además de un VAE de vídeo cuantizado a 4 bits.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de 33B en GPUs de consumo con apenas 13,8-14,6 GiB de VRAM, gracias a una compresión de pesos de aproximadamente 4× respecto a 16 bits y de casi 2× respecto al propio INT8 ConvRot. El repositorio incluye variantes optimizadas para distintas generaciones de NVIDIA (Turing SM75, Ampere SM86, Ada SM89 y Blackwell SM120), con aceleraciones de bloque DiT de 1,41× a 2,12× frente a INT8 ConvRot, y mantiene las capacidades nativas de audio-vídeo del modelo original.

Con 16.186 descargas y 39 likes en el momento de la consulta, el modelo está orientado a flujos de trabajo con ComfyUI y a despliegues en estaciones de trabajo y GPUs de consumo, con soporte multi-GPU verificado (1,85× de aceleración en 2× L40S).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con VAE de vídeo; el modelo base MiniMax-H3 es un modelo de generación de audio-vídeo de 33B |
| Parametros totales | 33B (modelo base MiniMax-H3) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusión, no de texto) |
| Tipos de cuantizacion | INT4 v3 (SM75/SM86/SM89), NVFP4 (SM120 Blackwell), INT8 ConvRot, VAE de vídeo a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license |
| Formato de pesos | safetensors (variantes `_int4.safetensors` y `_nvfp4.safetensors`) |

## Arquitectura y entrenamiento
Esta versión es una cuantización del modelo base MiniMax-H3, que emplea una arquitectura de difusión basada en DiT (Diffusion Transformer) para generar vídeo con audio sincronizado de forma nativa. El repositorio proporciona pesos cuantizados para las variantes FL2VA y Ref2VA del modelo original, aplicando esquemas INT4 v3, NVFP4 (Blackwell) e INT8 ConvRot, junto con un VAE de vídeo cuantizado a 4 bits que reduce el tamaño de 2,20 GiB (INT8) a 1,12 GiB (INT4 v3) o 1,21 GiB (NVFP4).

No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento ni procesos de RLHF/DPO del modelo base en la información proporcionada. La innovación técnica destacable de esta reedición es la fusión de la aceleración de inferencia en los propios pesos cuantizados, lo que permite generación nativa en 4 y 6 pasos destilados sin necesidad de apilar LoRAs de aceleración externas, además de la reducción del cuello de botella de ancho de banda de memoria en GPUs NVIDIA de consumo y estación de trabajo.

## Capacidades
- Generación de texto a vídeo (text-to-video) con audio sincronizado nativo.
- Generación de imagen a vídeo (image-to-video) con audio sincronizado.
- Generación conjunta de audio y vídeo (audio-video-generation).
- Variantes FL2VA y Ref2VA del modelo base.
- Generación acelerada en 4 y 6 pasos destilados integrada en los pesos.
- Ejecución local en GPUs NVIDIA de consumo y estación de trabajo (SM75/SM86/SM89/SM120).
- Escalado multi-GPU verificado (1,85× en 2× L40S).
- Integración con ComfyUI mediante el nodo ComfyUI-QuantFunc.
- Compatibilidad con la librería diffusers (MiniMaxH3Pipeline).
- No se dispone de información sobre tool calling, agentes, multi-step reasoning ni capacidades multilingües (es un modelo de generación de vídeo, no de lenguaje).

## Casos de uso
- Generación de clips publicitarios o de redes sociales: el modelo produce vídeo con audio sincronizado nativo a 896×1184, 124 frames y 24 FPS (~5 s) en GPUs de consumo, adecuado para prototipado rápido de contenido promocional sin infraestructura en la nube.
- Prototipado de escenas cinematográficas: con la variante text-to-video y la capacidad de audio-vídeo nativo, se pueden iterar planos con diálogo o ambiente sonoro sincronizado en local, reduciendo costes de renderizado frente a soluciones 16-bit.
- Flujos de trabajo en ComfyUI: mediante el nodo ComfyUI-QuantFunc, artistas técnicos pueden integrar el modelo en pipelines nodales existentes y aprovechar la aceleración de 4 y 6 pasos destilados sin LoRAs externas.
- Despliegue en estaciones de trabajo con GPUs Ada o Ampere: la variante `_int4` corre en RTX 30/40, L4, L40S y RTX 6000 Ada con 10,57 GiB de pesos, permitiendo inferencia local en equipos de gama media-alta.
- Inferencia en GPUs Blackwell (RTX 50 / RTX PRO 6000): la variante `_nvfp4` aprovecha los Tensor Cores 4-bit nativos de SM120 con 11,67 GiB de pesos y aceleraciones de 1,49× a 1,84× frente a INT8 ConvRot.
- Escalado multi-GPU para producción: con 2× L40S se ha verificado una aceleración de 1,85× (de 9,01 s a 4,87 s), útil para servir peticiones de generación en paralelo o reducir latencia en entornos de producción.
- Generación de vídeo a partir de imagen de referencia: la variante Ref2VA permite animar imágenes fijas con audio sincronizado, aplicable a marketing, educación o creación de contenido con personajes consistentes.

## Benchmarks y rendimiento
Los únicos datos de rendimiento publicados en la información disponible son las aceleraciones de bloque DiT frente a INT8 ConvRot, medidas en silicio real:

| GPU (silicio de referencia) | Formato 4-bit | Aceleración DiT vs INT8 ConvRot | Tamano de pesos (INT8 ConvRot → 4-bit) |
|---|---|---:|---:|
| Turing (SM75, RTX 20 / T4) | INT4 v3 (`_int4`) | 1,53× – 2,12× | 19,53 GiB → 10,57 GiB (−45,9%) |
| Ampere (SM86, RTX 30 / A10) | INT4 v3 (`_int4`) | 1,41× – 1,93× | 19,53 GiB → 10,57 GiB (−45,9%) |
| Ada (SM89, RTX 40 / L4 / L40S) | INT4 v3 (`_int4`) | 1,47× – 1,80× | 19,53 GiB → 10,57 GiB (−45,9%) |
| Blackwell (SM120, RTX 50 / PRO 6000) | NVFP4 (`_nvfp4`) | 1,49× – 1,84× | 19,53 GiB → 11,67 GiB (−40,2%) |

No se han publicado resultados de benchmarks estándar (FVD, CLIP score, MMLU u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 13,8–14,6 GiB para el modelo completo de 33B en 4 bits, con un VAE de vídeo de 1,12–1,63 GiB adicional.
- GPUs recomendadas: Turing SM75 (RTX 20 / T4), Ampere SM86 (RTX 30 / A10), Ada SM89 (RTX 40 / L4 / L40S / RTX 6000 Ada), Blackwell SM120 (RTX 50 / RTX PRO 6000).
- Cabe en GPU de consumo: sí, en RTX 20/30/40/50 series con al menos ~15 GiB de VRAM efectiva.
- Opciones de despliegue: diffusers (MiniMaxH3Pipeline), ComfyUI mediante ComfyUI-QuantFunc, Python SDK de QuantFunc; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: 9,01 s en 1× L40S y 4,87 s en 2× L40S (aceleración de 1,85×); no se proporcionan más cifras de latencia o throughput.
- Escalado multi-GPU: verificado en 2× L40S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Quantfunc-4bit (este) | 33B (base) | no disponible | 1,41×–2,12× vs INT8 ConvRot en bloque DiT | minimax-h3-community-license | Hugging Face (16.186 descargas) |
| MiniMax-H3 (base, 16-bit) | 33B | no disponible | referencia 1× | minimax-h3-community-license | Hugging Face (MiniMaxAI/MiniMax-H3) |
| MiniMax-H3 INT8 ConvRot (QuantFunc) | 33B | no disponible | línea base (19,53 GiB de pesos) | minimax-h3-community-license | Hugging Face (QuantFunc) |

No se dispone de información sobre otros modelos de generación de vídeo con audio sincronizado comparables en la documentación proporcionada.

## Limitaciones y advertencias
- La cuantización a 4 bits introduce una pérdida de fidelidad visual y de audio descrita por el autor como "casi sin pérdida" respecto a INT8 ConvRot, pero no se cuantifica con métricas objetivas publicadas.
- No se dispone de información sobre sesgos del modelo base ni sobre la composición del dataset de entrenamiento.
- Riesgo de alucinación visual o artefactos propios de modelos de difusión de vídeo, no evaluado en la información disponible.
- La licencia minimax-h3-community-license no es una licencia open source estándar; deben revisarse las restricciones de uso comercial antes de desplegar en producción.
- El modelo está optimizado para GPUs NVIDIA (SM75/SM86/SM89/SM120); no se menciona soporte para AMD, Apple Silicon ni CPU.
- El tamaño del repositorio es de 195,3 GB, lo que implica requisitos de almacenamiento considerables para descargar todas las variantes.
- No se dispone de información sobre idiomas soportados ni sobre límites de longitud de vídeo o resolución más allá del ejemplo de showcase (896×1184, 124 frames, 24 FPS, ~5 s).
- No se han publicado benchmarks estándar de calidad (FVD, CLIP score, etc.) que permitan comparar objetivamente con alternativas.

## Enlaces
- Hugging Face: https://huggingface.co/QuantFunc/Minimax-H3-Quantfunc-4bit
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Web oficial: https://www.quantfunc.com/
- ComfyUI-QuantFunc: https://github.com/QuantFunc/ComfyUI-QuantFunc
- Python SDK: https://github.com/QuantFunc/Quantfunc-Python-SDK
- Perfil Hugging Face: https://huggingface.co/QuantFunc
- ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Civitai: https://civitai.com/user/quantfunc
- Discord: https://discord.gg/jCp9TpFWcn
