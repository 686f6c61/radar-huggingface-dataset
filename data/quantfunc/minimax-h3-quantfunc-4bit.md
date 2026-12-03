# QuantFunc/Minimax-H3-Quantfunc-4bit

## Resumen

MiniMax-H3-QuantFunc-4bit es una versión cuantizada a 4 bits (INT4) del modelo de generación de vídeo con audio MiniMax-H3, desarrollado originalmente por MiniMaxAI y cuantizado por QuantFunc. El modelo base es un sistema de difusión capaz de generar vídeo a partir de texto (text-to-video), imagen (image-to-video) y referencias multimodales (Ref2VA), incluyendo audio sincronizado de forma nativa. Esta versión reduce la precisión de los pesos del núcleo de 16 bits a 4 bits mediante la técnica SVDQuant, logrando una compresión de 4x.

La relevancia de esta ficha radica en que permite ejecutar un modelo de generación de vídeo de gran tamaño en GPUs de consumo (RTX 20/30/40/50-series, T4, A10/A40, L4/L40, RTX 6000 Ada/Blackwell) al reducir drásticamente el coste de ancho de banda de pesos. Según la model card, en una RTX 4090 con resolución 768×768, 124 frames y 5 segundos, el modelo alcanza 3,2 s por paso, frente a 8,5 s de INT8 ConvRot (2,66x más rápido) y 10,2 s de FP8 (3,19x más rápido). La calidad se mantiene con un PSNR de ~23,7 dB frente al baseline BF16 en la evaluación interna FL2VA.

El repositorio ocupa 52,6 GB e incluye múltiples variantes de pesos (FL2VA y Ref2VA, en versiones destiladas r128 y base r64), con los componentes INT4 Token Refiner, INT4 Refiner e INT8 Conv Sidecar integrados. La licencia es la MiniMax-H3 Community License, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de vídeo con audio (custom_minimax_h3, pipeline MiniMaxH3Pipeline) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (SVDQuant, rank r128 y r64), con INT4 Token Refiner, INT4 Refiner e INT8 Conv Sidecar |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (license: other) |
| Formato de pesos | safetensors (archivos .safetensors) |

## Arquitectura y entrenamiento

El modelo es una versión cuantizada del MiniMax-H3 original, un sistema de difusión para generación de vídeo con audio nativo. La cuantización se realiza mediante SVDQuant, que reduce la precisión de los pesos del núcleo de 16 bits a 4 bits (INT4) manteniendo componentes auxiliares en INT8 (Conv Sidecar) y refinadores también en INT4. Se ofrecen dos rangos de SVDQuant: r128 (destilado, con LoRA de aceleración integrada) y r64 (base, sin LoRA integrada, para permitir la carga dinámica de LoRAs personalizadas o Flex de 6 pasos sin conflictos de doble LoRA).

El modelo base MiniMax-H3 soporta generación de vídeo a partir de texto, imagen y referencias multimodales (imagen, vídeo y audio), con generación de audio sincronizado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la cuantización INT4 con SVDQuant, que reduce el coste de ancho de banda de pesos y permite la inferencia en GPUs de consumo, junto con las LoRAs de aceleración integradas (4 pasos para FL2VA, 8 pasos para Ref2VA) que reducen el número de pasos de muestreo necesarios.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación de vídeo con audio nativo (audio-video-generation).
- Control de primer y último fotograma (FL2VA, first/last-frame to video+audio).
- Generación multimodal con referencias de imagen, vídeo y audio (Ref2VA).
- Muestreo acelerado mediante LoRAs integradas: 4 pasos para FL2VA y 8 pasos para Ref2VA.
- Soporte de LoRAs personalizadas o Flex de 6 pasos en las variantes base (r64).
- Integración con ComfyUI mediante el nodo QuantFunc y con Python mediante el SDK Quantfunc.
- Compatibilidad con GPUs NVIDIA SM75, SM86, SM89 y SM120 (RTX 20/30/40/50-series, T4, A10/A40, L4/L40, RTX 6000 Ada, PRO 6000 Blackwell).
- No se dispone de información sobre tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Generación de vídeo publicitario a partir de texto: el modelo puede producir clips de ~5 segundos a 896×1184 y 24 FPS con audio sincronizado, adecuado para prototipado rápido de anuncios y contenido para redes sociales sin necesidad de un pipeline de renderizado tradicional.
- Control de primer y último fotograma en producción audiovisual: la variante FL2VA permite especificar el fotograma inicial y final, útil para transiciones, animaciones de productos o secuencias con continuidad visual controlada.
- Creación de vídeo a partir de referencias multimodales: la variante Ref2VA acepta imágenes, vídeos y audio de referencia, lo que facilita la creación de contenido con estilo, personajes o banda sonora consistentes a partir de material existente.
- Integración en ComfyUI para artistas y estudios: al sustituir únicamente el nodo de carga del modelo por el loader de QuantFunc, se mantiene el resto del flujo de trabajo (prompts, imágenes de referencia, assets de audio), lo que reduce la fricción de adopción en pipelines existentes.
- Prototipado en GPUs de consumo: gracias a la cuantización INT4 y a la compresión 4x, el modelo puede ejecutarse en RTX 20/30/40/50-series, T4, A10/A40, L4/L40 y RTX 6000 Ada/Blackwell, lo que permite a desarrolladores individuales experimentar con generación de vídeo sin acceso a clústeres de datacenter.
- Generación de vídeo con audio para doblaje o localización: la capacidad nativa de audio-vídeo permite generar clips con pista de audio integrada, útil para demos, previsualizaciones y contenido multilingüe previo a la postproducción.
- Automatización de contenido para e-commerce: generación de clips de producto a partir de imágenes de referencia (Ref2VA) con audio, integrable en pipelines de marketing mediante el SDK de Python.

## Benchmarks y rendimiento

La model card proporciona datos de velocidad de inferencia en una RTX 4090 con resolución 768×768, 5 segundos y 124 frames (tiempo por paso del modelo núcleo, excluyendo text encoder, VAE, procesamiento de audio y guardado de vídeo):

| Backend | Tiempo por paso | Velocidad relativa |
|---|---:|---:|
| QuantFunc INT4 | 3,2 s | — |
| INT8 ConvRot | 8,5 s | 2,66x más rápido |
| FP8 | 10,2 s | 3,19x más rápido |

En la evaluación interna FL2VA, QuantFunc INT4 frente al baseline BF16 (mismo prompt, misma semilla) mide ~23,7 dB de PSNR. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es de generación de vídeo y no de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende de la resolución, el número de frames, el número de assets de referencia y el resto del flujo de trabajo. Los pesos cuantizados ocupan entre 11,95 GB (r64 base) y 12,37 GB (r128 destilado) por variante.
- GPUs recomendadas: NVIDIA SM75, SM86, SM89 y SM120, incluyendo RTX 20/30/40/50-series, T4, A10/A40, L4/L40, RTX 6000 Ada y PRO 6000 Blackwell.
- Cabe en GPU de consumo: sí, en RTX 20/30/40/50-series, según la model card.
- Opciones de despliegue: ComfyUI mediante ComfyUI-QuantFunc, Python mediante Quantfunc-Python-SDK, y diffusers (pipeline MiniMaxH3Pipeline).
- Latencia y throughput: en RTX 4090 a 768×768, 5 s y 124 frames, 3,2 s por paso del modelo núcleo. No se dispone de latencia total ni throughput completo (incluyendo text encoder, VAE, audio y guardado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-QuantFunc-4bit | no disponible | no disponible | ~23,7 dB PSNR vs BF16; 3,2 s/paso en RTX 4090 | minimax-h3-community-license | Hugging Face, ComfyUI, SDK Python |
| MiniMax-H3 (BF16 base) | no disponible | no disponible | Baseline de referencia | minimax-h3-community-license | Hugging Face (MiniMaxAI) |
| INT8 ConvRot (variante) | no disponible | no disponible | 8,5 s/paso en RTX 4090 | no disponible | no disponible |
| FP8 (variante) | no disponible | no disponible | 10,2 s/paso en RTX 4090 | no disponible | no disponible |

No se dispone de información sobre otros modelos de generación de vídeo comparables (parámetros, contexto, rendimiento) en la información proporcionada.

## Limitaciones y advertencias

- La licencia minimax-h3-community-license es de tipo "other" y condiciona el uso comercial; es necesario revisar sus términos antes de desplegar el modelo en producción.
- La cuantización INT4 introduce una pérdida de calidad medible (~23,7 dB PSNR frente a BF16 en la evaluación interna), que puede ser perceptible en detalles finos, texturas o movimiento rápido.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación visual o limitaciones idiomáticas.
- El rendimiento depende de la resolución, el número de frames, el número de assets de referencia, el driver y la versión de software; los tiempos indicados son solo del modelo núcleo y excluyen text encoder, VAE, audio y guardado.
- Las variantes destiladas (r128) llevan LoRA de aceleración integrada; intentar añadir otra LoRA de aceleración puede provocar conflictos de doble LoRA, por lo que para LoRAs personalizadas se recomienda usar las variantes base (r64).
- No se dispone de información sobre el número de parámetros totales, la longitud de contexto ni los idiomas soportados, lo que limita la evaluación completa del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/QuantFunc/Minimax-H3-Quantfunc-4bit
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Web de QuantFunc: https://www.quantfunc.com/
- ComfyUI-QuantFunc: https://github.com/QuantFunc/ComfyUI-QuantFunc
- Quantfunc-Python-SDK: https://github.com/QuantFunc/Quantfunc-Python-SDK
- Hugging Face QuantFunc: https://huggingface.co/QuantFunc
- ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Civitai: https://civitai.com/user/quantfunc
- Discord: https://discord.gg/jCp9TpFWcn
