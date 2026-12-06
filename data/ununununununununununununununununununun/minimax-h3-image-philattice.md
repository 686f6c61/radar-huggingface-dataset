# ununununununununununununununununununun/MiniMax-H3-Image-Philattice

## Resumen

MiniMax-H3-Image Philattice es un conjunto de pesos cuantizados del modelo de generación de imágenes MiniMaxAI/MiniMax-H3-Image, empaquetados por el usuario ununununununununununununununununununun con la técnica propietaria Philattice para su ejecución en Apple silicon mediante MLX. El objetivo es hacer viable la inferencia de un modelo de difusión de gran tamano en equipos con 16 GB de memoria unificada, como un MacBook Air con chip M5, mediante streaming de bloques del DiT desde disco. No es un modelo nuevo: es una derivación cuantizada del modelo base de MiniMax, y solo funciona con el nodo de ComfyUI desarrollado por el mismo autor.

El repositorio ofrece tres variantes del DiT (Standard, Light y Compact) con distintos niveles de compresión, ademas del codificador de texto Qwen3-VL empaquetado y los tensores compartidos sin cuantizar. La relevancia actual reside en que permite ejecutar text-to-image de alta resolucion (hasta 2048²) en hardware de consumo Apple sin GPU dedicada, a costa de una licencia muy restrictiva y de un decoder de codigo cerrado.

La licencia MiniMax-H3-Image Community License prohibe explicitamente el uso en la Union Europea, el Reino Unido, Estados Unidos y Corea del Sur, lo que limita severamente su aplicabilidad para el publico objetivo de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con codificador de texto Qwen3-VL; cuantizacion Philattice con flujo base 4-bit mas residual |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Standard: 4-bit + 3-bit residual (7.5 bits/peso); Light: 4-bit + 2-bit residual (6.5 bits/peso); Compact: 4-bit + 1-bit residual (5.5 bits/peso); escalas int8 en `w8scales/` |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community (MiniMax-H3-Image Community License Agreement) |
| Formato de pesos | tensores empaquetados `.pt` propietarios de Philattice (no safetensors, no diffusers); manifiestos JSON con SHA-256 |
| Tamano del repo | 18.9 GB |
| Tamano DiT Standard | 17.56 GiB |
| Tamano DiT Light | 15.23 GiB |
| Tamano DiT Compact | 12.90 GiB |
| Codificador de texto | 22.74 GiB (Qwen3-VL empaquetado, obligatorio) |
| Tensores compartidos | 0.07 GiB (`model_statics.npz`) |
| Descarga total estimada (Standard) | ~42.6 GiB |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3-Image emplea una arquitectura de Diffusion Transformer (DiT) para generacion text-to-image, con un codificador de texto Qwen3-VL que procesa las instrucciones en lenguaje natural. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o preferencia; estos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta derivacion es el esquema de cuantizacion Philattice: cada peso se representa como una suma de un flujo base de 4 bits mas un flujo residual de 1, 2 o 3 bits segun la variante, alcanzando 5.5, 6.5 o 7.5 bits por peso. Los tensores pequenos (cabezas de entrada/salida, normalizaciones) se mantienen sin cuantizar en `model_statics.npz`. El nodo de ComfyUI realiza streaming del DiT bloque a bloque desde disco y descomprime en la GPU (memoria unificada), lo que permite ejecutar el modelo en 16 GB. Las multiplicaciones de matrices se ejecutan en int8, lo que explica que las tres variantes tengan tiempos similares a 1024² y 2048².

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en resoluciones de 512², 1024² y 2048².
- Inferencia en Apple silicon mediante MLX y el nodo ComfyUI Philattice.
- Ejecucion en equipos con 16 GB de memoria unificada mediante streaming de bloques del DiT.
- Tres niveles de fidelidad/compresion intercambiables (Standard, Light, Compact).
- Integracion en flujos de trabajo ComfyUI.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Prototipado de generacion de imagenes en un MacBook Air de 16 GB: el nodo descarga y ejecuta la variante Compact (12.9 GiB de DiT) con un pico de memoria de 5.2 GB a 1024², permitiendo experimentar con text-to-image sin GPU dedicada.
- Generacion de imagenes a 2048² para ilustracion o material grafico: la variante Standard alcanza 107.2 s de tiempo total a 2048² con 6.7 GB de pico, adecuado para lotes pequenos no interactivos.
- Iteracion rapida a baja resolucion: la variante Compact es aproximadamente un 19 % mas rapida a 512² (21.4 s frente a 26.4 s de Standard), util para explorar prompts antes de renderizar en alta resolucion.
- Integracion en pipelines de ComfyUI existentes: al ser un nodo nativo, se puede encadenar con otros nodos de postprocesado, upscaling o composicion dentro del mismo grafo.
- Evaluacion comparativa de esquemas de cuantizacion: las tres variantes con metricas PSNR/SSIM/LPIPS publicadas permiten estudiar el compromiso fidelidad-tamano-velocidad en un mismo hardware.
- Demostraciones y docencia sobre cuantizacion de modelos de difusion en hardware de consumo, siempre que se respete la restriccion territorial de la licencia.
- Experimentacion con el codificador Qwen3-VL empaquetado como componente independiente dentro del ecosistema Philattice.

## Benchmarks y rendimiento

Rendimiento medido en MacBook Air, Apple M5, 16 GB, mlx 0.32.5, prompt "A yellow enamel teapot and a white cup on a blue wooden table.", seed 42, 6 pasos, ruta int8, cache de embeddings de texto desactivada, media de dos ejecuciones en frio, tiempo total del proceso (codificador de texto + DiT + VAE):

| Metrica | Standard | Light | Compact |
|---|---|---|---|
| Bits / peso | 7.5 | 6.5 | 5.5 |
| Tamano DiT | 17.55 GiB | 15.22 GiB (−13 %) | 12.89 GiB (−27 %) |
| PSNR vs bf16 original (teacher-forced) | 46.5 dB | 42.5 dB | 38.7 dB |
| SSIM | 0.9984 | 0.9959 | 0.9900 |
| LPIPS | 0.0018 | 0.0042 | 0.0096 |
| Tiempo 512² | 26.4 s | 23.9 s | 21.4 s (≈19 % mas rapido) |
| Tiempo 1024² | 33.8 s | 33.4 s | 33.3 s |
| Tiempo 2048² | 107.2 s | 106.4 s | 105.5 s |
| Pico de memoria 1024² / 2048² | 5.7 / 6.7 GB | 5.2 / 6.6 GB | 5.2 / 6.3 GB |

Comparacion con Anionex/h3-image-mlx (INT8-ConvRot) en la misma maquina, mismo prompt, seed y ruido inicial:

| Metrica | Philattice Standard | Anionex INT8-ConvRot |
|---|---|---|
| Pesos DiT en disco | 17.55 GiB | 19.54 GiB |
| 1024² extremo a extremo | 33.8 s | 34.0–34.7 s |
| 2048² extremo a extremo | 107.2 s | 117.0 s |
| Fidelidad vs bf16 (PSNR / LPIPS) | 46.5 dB / 0.0018 | 49.1 dB / 0.0009 |
| Pico de memoria a 1024² | 5.7 GB (un proceso) | 2.6 GB (mayor de tres procesos) |

Advertencias del autor: las ejecuciones no fueron intercaladas, la memoria se midio de forma distinta (un proceso frente al mayor de tres) y el decoder de Philattice es de codigo cerrado.

## Requisitos de hardware

- Memoria unificada: 16 GB de Apple silicon como minimo documentado; pico de 5.2–6.7 GB segun variante y resolucion.
- GPU: Apple M5 (medido); no se documentan otros chips Apple ni GPUs NVIDIA/AMD.
- No cabe en GPUs de consumo tipo RTX 4090 mediante este nodo, ya que depende de MLX y de streaming desde disco.
- Almacenamiento: ~42.6 GiB para la variante Standard mas codificador de texto y tensores compartidos; Light y Compact reducen el DiT pero el codificador de texto (22.74 GiB) es comun.
- Despliegue: exclusivamente mediante el nodo ComfyUI Philattice (github.com/unununununununun/comfyui-minimax-h3-philattice) sobre mlx 0.32.5 o compatible; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 21.4–26.4 s a 512², ~33 s a 1024² y ~105–107 s a 2048² (6 pasos, M5, 16 GB).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos DiT | 1024² | 2048² | PSNR vs bf16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Philattice Standard (este) | Cuantizacion 7.5 bits/peso, MLX | 17.55 GiB | 33.8 s | 107.2 s | 46.5 dB | minimax-h3-image-community (restringida por territorio) | Hugging Face, decoder cerrado |
| Philattice Compact (este) | Cuantizacion 5.5 bits/peso, MLX | 12.89 GiB | 33.3 s | 105.5 s | 38.7 dB | minimax-h3-image-community | Hugging Face |
| Anionex/h3-image-mlx | INT8-ConvRot, MLX | 19.54 GiB | 34.0–34.7 s | 117.0 s | 49.1 dB | no disponible en la informacion | GitHub, codigo abierto |
| MiniMaxAI/MiniMax-H3-Image (bf16 original) | DiT sin cuantizar | no disponible | no cabe en 16 GB | no cabe en 16 GB | referencia | minimax-h3-image-community | Hugging Face |

## Limitaciones y advertencias

- Restriccion territorial grave: la licencia prohibe el uso, descarga y redistribucion en la Union Europea, el Reino Unido, Estados Unidos y Corea del Sur.
- Uso comercial limitado: un servicio alojado o ingresos anualizados superiores a 1 millon de USD requieren autorizacion escrita de MiniMax.
- Prohibido usar los pesos o sus salidas para mejorar otros modelos de IA (Acceptable Use Policy, Exhibit A).
- Los archivos son derivados modificados (cuantizados), no los pesos originales de MiniMax.
- El decoder del nodo Philattice es de codigo cerrado, lo que impide auditar el proceso de descompresion.
- Formato propietario `.pt` no compatible con diffusers, safetensors, vLLM, llama.cpp ni otras herramientas estandar.
- Perdida de fidelidad respecto a bf16: PSNR de 38.7 dB en Compact (unos 8 dB por debajo de Standard); posible degradacion en detalles finos y texturas.
- Dependencia exclusiva de Apple silicon con MLX; sin soporte documentado para otras plataformas.
- Riesgo de alucinacion visual y sesgos del modelo base no documentados en la informacion disponible.
- Idiomas soportados no declarados; no se garantiza calidad multilingue en los prompts.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa muy limitados.
- El nodo descarga automaticamente ~42.6 GiB en el primer uso, lo que puede ser problemático en entornos con cuotas de red.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ununununununununununununununununununun/MiniMax-H3-Image-Philattice
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia original: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Nodo ComfyUI Philattice: https://github.com/unununununununun/comfyui-minimax-h3-philattice
- Alternativa Anionex: https://github.com/Anionex/h3-image-mlx
