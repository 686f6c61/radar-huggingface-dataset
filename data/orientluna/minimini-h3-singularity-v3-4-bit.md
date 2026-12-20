# OrientLuna/MiniMini-H3-Singularity-V3-4-bit

## Resumen

MiniMini-H3-Singularity-V3-4-bit es una cuantización no oficial de baja VRAM, publicada por el usuario OrientLuna, del checkpoint afinado DataifyResearch/Minimax-h3_Singularity_V3, que a su vez deriva del modelo base MiniMaxAI/MiniMax-H3. El modelo original es un modelo generativo multimodal de vídeo y audio con capacidad de referencia a vídeo y audio (Ref2VA), usado en flujos de trabajo de ComfyUI. Esta versión comprime el checkpoint INT8 podado (20,97 GB / 19,53 GiB) en un único archivo safetensors de 12,75 GiB.

El objetivo es ejecutar el modelo en GPU de consumo de las series RTX 30, 40 y 50, así como en DGX Spark, sin nodos personalizados: es cargable directamente en ComfyUI estándar mediante los formatos AsymW4A8Int8Layout y w6a8_int8. La cuantización es de tipo mixto ConvRot LDLQ, con bloques w6a8_int8 en los bordes y bloques asym_w4a8_int8 en el centro, calibrada sobre seis escenas Ref2VA diversas y cuatro sigmas de Euler con 376.916 tokens de rango completo por capa y sin submuestreo.

La relevancia actual radica en que permite inferencia de un modelo de generación de vídeo con audio en tarjetas de 16 GB de VRAM, con una pérdida de fidelidad medida y documentada frente al profesor INT8, y con aceleración opcional mediante atención dispersa Sol-Attn integrada en OrbitX2V.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniMax-H3; el repo indica DiT con bloques de atención, sin detalle de arquitectura completa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta ConvRot LDLQ: w6a8_int8 (48 bloques: 2 de borde + 10 de cola) y asym_w4a8_int8 (152 bloques medios, 38 por segmento) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (archivo único minimini-h3-singularity-v3-w4a8-ldlq-r2.safetensors, 12,75 GiB / 13.694.192.488 B) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base MiniMax-H3 en la documentación proporcionada. El repositorio describe el componente principal como un DiT (Diffusion Transformer) con bloques de atención, y el flujo Ref2VA emplea además un codificador de texto Qwen3-VL de 32B en formato NVFP4 AWQ, un VAE de vídeo en fp16 y un VAE de audio en fp32. El checkpoint cuantizado conserva la semántica y los pesos de ajuste fino del modelo original: la cuantización no altera el comportamiento funcional, solo la precisión numérica de los pesos.

El proceso de cuantización emplea ConvRot LDLQ de rango completo, calibrado sobre seis escenas Ref2VA diversas y cuatro sigmas de Euler, con 376.916 tokens de rango completo por capa y sin submuestreo. El SQNR medio obtenido es de 20,43 dB para W4 y 31,36 dB para W6. La receta asigna w6a8_int8 a los bloques de borde y de cola (48 bloques) y asym_w4a8_int8 a los bloques intermedios (152 bloques), buscando preservar la fidelidad en las capas más sensibles. La versión r2 corrige la deriva de encuadre detectada en r1. No se documentan datos de entrenamiento del modelo base, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo condicionada por referencia (Ref2VA): produce clips de vídeo con audio sincronizado a partir de referencias de vídeo y audio.
- Generación de audio integrada: el pipeline incluye VAE de audio y el modelo genera pistas de audio con envolvente y nivel RMS medibles.
- Resolución y duración configurables: los flujos de trabajo documentados cubren 832 × 480 y 1344 × 768, con clips de 124 fotogramas a 24 fps y audio estéreo AAC de 32 kHz.
- Codificación de texto multimodal mediante Qwen3-VL de 32B, lo que permite condicionamiento por texto e imagen.
- Integración con ComfyUI estándar sin nodos personalizados, mediante el formato AsymW4A8Int8Layout.
- Aceleración opcional con atención dispersa Sol-Attn (tau=1.0) en OrbitX2V v0.9.0+, con hasta 2,14× de velocidad frente a SDPA exacta.
- Caché de pasos AV-guarded (StepCache) y atención SageFP8 disponibles en OrbitX2V v0.8.0+.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Generación de vídeo con referencia en estaciones de trabajo de consumo: el modelo cabe en 12,75 GiB de pesos y alcanza un pico de VRAM de DiT de 11,92 GiB en RTX 5060 Ti de 16 GB, lo que permite generar clips de 832 × 480 y 124 fotogramas en tarjetas de gama media sin recurrir a servidores.
- Creación de contenido para redes sociales y previsualización rápida: el flujo 480p con Sol-Attn reduce el tiempo de denoising a 116,63 s en RTX 5060 Ti (5,70 s por paso), adecuado para iterar sobre variaciones de escena antes de lanzar una versión de alta resolución.
- Producción de vídeo de alta resolución en GPU de 24 GB: el flujo 768p HQ (1344 × 768, ref=max, SDPA exacta) se ejecuta en RTX 4090 D con un pico de VRAM de 13,97 GiB, pensado para piezas finales con mayor detalle facial y fidelidad de referencia.
- Prototipado de pipelines de vídeo y audio en ComfyUI: al cargarse en ComfyUI estándar sin nodos personalizados, el modelo se integra en grafos existentes de difusión y permite experimentar con condicionamiento por referencia sin modificar la instalación.
- Evaluación de técnicas de cuantización en modelos de difusión: el repositorio publica métricas de fidelidad frente al profesor INT8 (PSNR de vídeo de 25,77 dB, MAE de 0,0227, correlación de vídeo de 0,9775, correlación de envolvente de audio de 0,9739), lo que lo convierte en una referencia reproducible para comparar recetas LDLQ.
- Despliegue en DGX Spark y flotas heterogéneas: el archivo único es compatible con todas las GPU NVIDIA CUDA (RTX 30, 40, 50 y DGX Spark) sin cambiar de checkpoint, lo que simplifica la distribución de un mismo artefacto entre distintos equipos.
- Generación de audio sincronizado con vídeo en entornos con VRAM limitada: el pipeline descarga el codificador de texto de 32B tras la codificación (unload_after_encode="always"), liberando memoria antes de cargar el DiT, lo que permite operar en el rango de 10 a 16 GB.

## Benchmarks y rendimiento

Los datos publicados corresponden a comparativas de aceleración y fidelidad del propio repositorio, no a benchmarks estándar de la literatura.

Comparativa de aceleración (misma escena, 832 × 480, 124 fotogramas, 20 pasos, semilla 4207, solo tiempo de denoising):

| Dispositivo | Modo | Atención | Tiempo de denoising | Velocidad por paso | Pico de VRAM del DiT | Aceleración |
|---|---|---|---|---|---|---|
| RTX 5060 Ti (16 GB) | Sin acelerar (base) | SDPA exacta nativa | 249,05 s | 12,27 s/it | 11,92 GiB (41/50 bloques) | — |
| RTX 5060 Ti (16 GB) | OrbitX2V acelerado (v0.9.0+) | Sol-Attn (tau=1.0) | 116,63 s | 5,70 s/it | 12,91 GiB | 2,14× |
| RTX 4090 D (24 GB) | Sin acelerar (base) | SDPA exacta nativa | 98,62 s | 4,04 s/it | 13,97 GiB | — |
| RTX 4090 D (24 GB) | OrbitX2V acelerado (v0.9.0+) | Sol-Attn (tau=1.0) | 56,34 s | 2,00 s/it | 15,05 GiB | 1,75× |

Fidelidad en holdout no visto (Scene D v4, Ref2VA, 832 × 480, 124 fotogramas, 20 pasos, semilla 4207, SDPA exacta nativa, RTX 4090 D de 24 GB, 0 NaN, strict_ok=true):

| Modelo | Tamaño | Tiempo de denoising | Pico de VRAM | PSNR de vídeo ↑ | MAE de vídeo ↓ | v_corr ↑ | RMS de audio | Correlación de envolvente de audio ↑ | MAE de WAV de audio ↓ |
|---|---|---|---|---|---|---|---|---|---|
| Profesor INT8 (base) | 19,53 GiB | 108,70 s | 20,29 GiB | — | — | — | 0,01463 | — | — |
| w4a8-ldlq-r2 (este repo) | 12,75 GiB | 98,62 s | 13,97 GiB | 25,77 dB | 0,0227 | 0,9775 | 0,01519 | 0,9739 | 0,00212 |

La repetición del mismo holdout en RTX 5060 Ti de 16 GB reprodujo el encuadre del profesor con 248,00 s, 11,92 GiB de pico de DiT, env0=0,9773, wav_mae=0,00191 y 0 NaN.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos de 12,75 GiB; pico de VRAM del DiT de 11,92 GiB en RTX 5060 Ti de 16 GB y 13,97 GiB en RTX 4090 D de 24 GB con SDPA exacta; 12,91 GiB y 15,05 GiB respectivamente con Sol-Attn.
- GPU recomendadas: todas las NVIDIA CUDA de las series RTX 30, 40 y 50, además de DGX Spark. El repositorio cita explícitamente RTX 5060 Ti de 16 GB y RTX 4090 D de 24 GB como plataformas verificadas.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más, siempre que el codificador de texto de 32B se descargue tras la codificación. En el rango de 10 a 16 GB se recomienda OrbitX2VLoadTextEncoder con mode="auto" y unload_after_encode="always".
- Opciones de despliegue: ComfyUI estándar (nodo Load Diffusion Model), ComfyUI-OrbitX2V (nodo OrbitX2VLoadDiT) y OrbitX2V en modo CLI o TUI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: 12,27 s por paso en RTX 5060 Ti sin acelerar y 5,70 s por paso con Sol-Attn; 4,04 s por paso en RTX 4090 D sin acelerar y 2,00 s por paso con Sol-Attn. El tiempo total de denoising para 20 pasos va de 56,34 s a 249,05 s según dispositivo y modo.
- Componentes adicionales necesarios: codificador de texto qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors, VAE de vídeo minimax_h3_video_vae_fp16.safetensors y VAE de audio minimax_h3_audio_vae_fp32.safetensors.

## Comparativa con modelos similares

| Modelo | Tamaño | Pico de VRAM (DiT) | Tiempo de denoising (20 pasos) | Fidelidad frente al profesor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Profesor INT8 (DataifyResearch/Minimax-h3_Singularity_V3, podado) | 19,53 GiB | 20,29 GiB | 108,70 s (RTX 4090 D) | Referencia | minimax-h3-community-license-agreement | Hugging Face |
| w4a8-ldlq-r2 (este repo) | 12,75 GiB | 13,97 GiB (RTX 4090 D) / 11,92 GiB (RTX 5060 Ti) | 98,62 s (RTX 4090 D) / 249,05 s (RTX 5060 Ti) | PSNR 25,77 dB, v_corr 0,9775, env corr 0,9739 | minimax-h3-community-license-agreement | Hugging Face |
| Modelo base MiniMaxAI/MiniMax-H3 | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos de generación de vídeo con audio comparables en la información proporcionada; la comparativa se limita a las variantes del mismo linaje.

## Limitaciones y advertencias

- La atención dispersa Sol-Attn puede introducir deriva de encuadre y de trayectoria respecto a la SDPA exacta; para fidelidad estricta de referencia se recomienda usar SDPA nativa o SageFP8.
- La resolución de 480p es adecuada para previsualizaciones rápidas y VRAM ajustada, pero para detalles faciales nítidos o mayor fidelidad de referencia conviene el flujo 768p HQ o un encuadre más cerrado.
- El flujo 768p HQ está derivado del grafo verificado de 480p y no se ha evaluado de extremo a extremo según el propio autor.
- La cuantización introduce pérdida numérica medible frente al profesor INT8: PSNR de vídeo de 25,77 dB, MAE de 0,0227 y MAE de WAV de audio de 0,00212 en el holdout documentado. No se garantiza la misma fidelidad en escenas fuera de la distribución de calibración.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la versión r2 se publicó el mismo día que r1; se trata de un artefacto reciente sin validación comunitaria extensa.
- La licencia minimax-h3-community-license-agreement es de tipo "other" y no se detallan en la información disponible las restricciones concretas para uso comercial; es necesario revisar el archivo LICENSE del repositorio.
- El repositorio no documenta sesgos conocidos, riesgos de alucinación específicos, idiomas soportados ni limitaciones de contexto.
- El pipeline requiere componentes adicionales de gran tamaño (codificador de texto de 32B, VAE de vídeo y VAE de audio); en equipos con poca VRAM es imprescindible gestionar la descarga y recarga del codificador de texto.
- No se documenta el pipeline de Hugging Face ni la longitud de contexto, por lo que no se puede garantizar compatibilidad con flujos distintos de ComfyUI y OrbitX2V.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Singularity-V3-4-bit
- Modelo base afinado: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Modelo base original: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Herramienta OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Extensión ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Demo de vídeo: demos/5060ti_w4a8_ref2va_r2.mp4 (dentro del repositorio)
- Flujo de trabajo 480p rápido: workflows/singularity_v3_480p_fast.json (dentro del repositorio)
- Flujo de trabajo 768p HQ: workflows/singularity_v3_768p_hq.json (dentro del repositorio)
- Licencia: archivo LICENSE del repositorio
