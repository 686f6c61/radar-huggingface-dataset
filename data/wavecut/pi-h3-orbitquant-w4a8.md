# WaveCut/pi-H3-OrbitQuant-W4A8

## Resumen

pi-H3 OrbitQuant W4A8 es un paquete de inferencia cuantizado del modelo de generación de vídeo con audio MiniMax-H3, publicado por WaveCut. Integra los adaptadores DWD (Denoising With Distillation) de pi-H3 1.5 sobre el transformer DiT de MiniMax-H3 y lo comprime a precisión W4A8 con redondeo GPTQ, atención en INT8 y bloques fusionados. El resultado es un pipeline completo de texto-a-vídeo, imagen-a-vídeo y referencia-a-vídeo con sonido (voz, efectos y música) que funciona en 2 o 4 pasos de muestreo.

La relevancia del paquete está en la eficiencia de memoria: el repositorio ocupa 60,7 GB en disco, pero cada petición carga solo el codificador de texto y un transformer (26,3 GB en total) mediante streaming de bloques con pesos mapeados en memoria. El autor reporta un presupuesto de 9 GiB de memoria de dispositivo y un render de aproximadamente 23 segundos por clip en una RTX 4060 Ti de 16 GB, lo que sitúa la generación de vídeo con audio en el rango de GPU de consumo.

La licencia es la MiniMax-H3 Community License Agreement, por lo que conviene revisar sus términos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) AdaLN-pruned de MiniMax-H3 con adaptadores DWD de pi-H3 1.5; codificador de texto Qwen3-VL (capas 0-49) con vision encoder; VAE de vídeo y VAE de audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 con redondeo GPTQ, atención INT8, bloques fusionados; vision encoder y VAE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 60,7 GB |
| Pasos de muestreo | 2 o 4 |
| Resoluciones | 480p (832x480) y 576p (1024x576); orientación landscape o portrait |
| Duración de clip | 124 frames (5,2 s, por defecto) a 243 frames (10,1 s), en formato 17n + 5 |
| Audio | estéreo a 24 fps |
| Presupuesto de memoria | 9 GiB de memoria de dispositivo (cap duro sobre memoria PyTorch) |

## Arquitectura y entrenamiento

El componente central es el transformer DiT de MiniMax-H3 con poda de AdaLN, al que se han fusionado los adaptadores DWD de pi-H3 1.5 para muestreo en 2 y 4 pasos. Existen cuatro variantes del transformer: `transformer_2step`, `transformer_4step`, `transformer_ref_2step` y `transformer_ref_4step`; las dos últimas corresponden al transformer de referencia (`transformer_ref`, Ref2VA) usado en los modos de referencia. Cada uno ocupa 11,4 GB en W4A8. El codificador de texto es el Qwen3-VL de MiniMax-H3 (capas 0-49) con su vision encoder en BF16, comprimido a W4A8 con bloques fusionados (15,0 GB). El VAE de vídeo se usa solo en codificación (0,36 GB en BF16) porque la cabeza DWD predice píxeles en el último paso, evitando el decodificador de vídeo.

La innovación principal es el motor de streaming de bloques de `h3video_runtime.py`: los pesos se mapean en memoria y se cargan por bloques según el orden registrado en la primera ejecución a un tamaño y número de pasos dados, con prefetch y readahead configurables. El presupuesto de memoria (`budget_bytes`) actúa como tope duro sobre la memoria de dispositivo de PyTorch, de modo que el contexto CUDA queda fuera. La cuantización W4A8 se apoya en el paquete `orbitquant` y en kernels `orbitquant-packed-matmul` compilados para CUDA 13.0 y PyTorch 2.12. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado.
- Generación de vídeo a partir de imagen (image-to-video), incluyendo primer y último fotograma mediante el VAE encoder.
- Generación de vídeo a partir de imágenes de referencia (reference-to-video).
- Generación de audio integrada: voz con diálogo etiquetado por hablante, efectos de sonido y música no diegética.
- Prompts multimodales estructurados con tres campos: `integrated_multimodal_description`, `overall_soundscape` y `non_diegetic_music`.
- Control de plano y cámara dentro del prompt (por ejemplo, cortes de plano con marcas temporales).
- Muestreo en 2 o 4 pasos con un único motor que sirve ambos regímenes.
- Salida en MP4 con audio estéreo a 24 fps.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo es un generador de vídeo, no un LLM conversacional.

## Casos de uso

- Prototipado de anuncios y piezas cortas: con clips de 5,2 a 10,1 segundos a 480p o 576p, el modelo permite iterar guiones publicitarios con voz y efectos en una GPU de 16 GB, sin depender de un cluster.
- Generación de vídeo con diálogo para redes sociales: el formato de prompt admite etiquetas de hablante y diálogo por idioma, de modo que se pueden producir escenas con dos personajes conversando y sonido ambiental en una sola pasada.
- Animación de imágenes fijas: el modo image-to-video con VAE encoder permite dar movimiento a fotografías o ilustraciones, útil para materiales de formación o presentaciones.
- Consistencia de personajes con reference-to-video: los transformers `transformer_ref_*` aceptan imágenes de referencia, lo que sirve para mantener la apariencia de un personaje entre planos de una misma pieza.
- Generación de material de storyboard para preproducción: a 2 pasos y 480p, el coste por clip es bajo, lo que permite explorar decenas de variantes de plano antes de rodar.
- Demos interactivas en local: el presupuesto de 9 GiB y el streaming de bloques hacen viable un servidor de demostración en una estación de trabajo con RTX 4060 Ti o superior, con pesos en page cache entre peticiones.
- Creación de fondos y B-roll con sonido: el campo `overall_soundscape` permite generar ambientes (lluvia, cafetería, tráfico) junto al vídeo, evitando la mezcla posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados por el autor son operativos: un clip se renderiza en aproximadamente 23 segundos en una RTX 4060 Ti de 16 GB con un presupuesto de 9 GiB de memoria de dispositivo, y el paquete se ha probado también en una RTX PRO 6000 (Blackwell). La primera llamada a un tamaño y número de pasos dados tarda unos segundos más porque registra el orden de bloques y el pico de activaciones.

## Requisitos de hardware

- VRAM estimada: 9 GiB de memoria de dispositivo como tope configurable (`budget_bytes`), más el contexto CUDA; el autor lo ha validado en una GPU de 16 GB.
- GPU recomendadas: RTX 4060 Ti 16 GB (probada, arquitectura Ada) y RTX PRO 6000 (probada, arquitectura Blackwell). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti 16 GB según el autor; no se especifica comportamiento en GPUs de 8 o 12 GB.
- Almacenamiento: 60,7 GB para el bundle completo, más los ficheros de tokenizer, processor y audio VAE descargados de MiniMaxAI/MiniMax-H3. Se recomienda RAM de host suficiente para mantener los pesos en page cache entre peticiones.
- Sistema: Linux x86-64 con driver NVIDIA para CUDA 13.0.
- Despliegue: runtime propio `h3video_runtime.py` (loader, motor de streaming de bloques y escritor MP4); dependencias de diffusers 0.40.0, transformers 5.22.2, accelerate 1.15.0, safetensors 0.8.0, peft 0.20.0, orbitquant 0.19.1, kernels orbitquant-packed-matmul, offload-extra, mmcv 1.6.1 y LakonLab. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 23 segundos por clip en RTX 4060 Ti 16 GB; sin datos de throughput para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|
| pi-H3 OrbitQuant W4A8 (este) | no disponible | clips de 5,2 a 10,1 s; 480p/576p | minimax-h3-community-license-agreement | Hugging Face, 0 descargas, 0 likes |
| MiniMax-H3 (base) | no disponible | no disponible | no disponible | Hugging Face (MiniMaxAI/MiniMax-H3) |
| pi-H3 1.5 (Lakonik) | no disponible | no disponible | no disponible | Hugging Face (Lakonik/pi-H3) |
| MiniMax-H3-Image-OrbitQuant-W4A8 (WaveCut) | no disponible | no disponible | no disponible | Hugging Face (WaveCut) |

La comparación cuantitativa con alternativas de la misma categoría (generadores de vídeo con audio) no está disponible en la información proporcionada. Los tres modelos de la tabla son el modelo base, el origen de los adaptadores DWD y el paquete hermano de cuantización para imagen, no competidores directos.

## Limitaciones y advertencias

- Licencia comunitaria: minimax-h3-community-license-agreement; hay que revisar `LICENSE.md` antes de cualquier uso comercial o redistribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del paquete.
- Dependencias muy específicas y frágiles: CUDA 13.0, PyTorch 2.12.1, transformers 5.22.2, diffusers 0.40.0, kernels compilados para una combinación concreta de CUDA y PyTorch, y LakonLab fijado a un commit. Cualquier cambio de versión puede romper la instalación.
- Solo se ha probado en Linux x86-64; no hay soporte documentado para Windows, macOS ni ARM.
- El modelo base y los adaptadores no publican datos de entrenamiento, sesgos ni tasas de alucinación; no hay información sobre idiomas soportados en la ficha.
- La duración máxima verificada es de 243 frames (10,1 s) a 480p bajo el presupuesto de 9 GiB; no se documenta comportamiento por encima de ese límite.
- El modo de referencia requiere descargar un transformer adicional (`transformer_ref_*`, 11,4 GB), lo que aumenta el espacio en disco y las dependencias de descarga.
- El audio se genera a 24 fps y estéreo; no se especifica la frecuencia de muestreo del audio en la información disponible.
- La primera ejecución a un tamaño y número de pasos nuevos añade unos segundos de latencia por el registro del orden de bloques y el pico de activaciones.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/pi-H3-OrbitQuant-W4A8
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Adaptadores pi-H3: https://huggingface.co/Lakonik/pi-H3
- Paquete hermano de imagen: https://huggingface.co/WaveCut/MiniMax-H3-Image-OrbitQuant-W4A8
- Repositorio OrbitQuant: https://github.com/iamwavecut/OrbitQuant
- Repositorio LakonLab: https://github.com/Lakonik/LakonLab
- Repositorio offload-extra: https://github.com/iamwavecut/offload-extra
