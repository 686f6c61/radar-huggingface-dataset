# sand-ai/MAGI-2

## Resumen

MAGI-2 es un modelo generativo de audio y vídeo desarrollado por Sand AI que produce una secuencia de vídeo con su banda sonora en una sola pasada. Acepta tres modalidades de entrada: texto (T2V), texto más una imagen de primer fotograma (I2V) y texto más imágenes, vídeos y audio de referencia (R2V). Su relevancia actual radica en que unifica la generación audiovisual síncrona en un único transformer de difusión en lugar de encadenar dos modelos independientes.

Arquitectura y tamaño: transformer de difusión de 40 capas con dimensión oculta de 6144, configurado como mixture-of-experts en las capas 2 a 37 (256 expertos, 8 activos por token). Suma 482 259 460 480 parámetros totales, de los que unos 27 000 millones están activos por token. Los tokens de vídeo, audio y texto comparten una única secuencia sobre un eje temporal común.

El repositorio contiene únicamente los pesos del transformer de difusión (unos 965 GB en bf16); la inferencia requiere componentes externos: un codificador de texto Qwen3.5-27B, el VAE de vídeo de Wan2.2-TI2V-5B, el VAE de audio de earlab y un decodificador de vídeo propio (MAGI-2-TurboVAED). El despliegue exige 8 GPU de unos 240 GB de memoria cada una, por lo que queda fuera del alcance de hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con capas mixture-of-experts (capas 2-37: 256 expertos, 8 activos por token; primeras 2 y ultimas 2 capas densas) |
| Parametros totales | 482 259 460 480 (482,3 B) |
| Parametros activos | Aproximadamente 27 B por token |
| Longitud de contexto | No disponible (el modelo opera sobre secuencias audiovisuales en un eje temporal comun; no se especifica una ventana numerica de contexto) |
| Tipos de cuantizacion | bf16 en los pesos publicados; vLLM-Omni soporta FP8 y NVFP4 con offload por capas para GPU de 80 GB o mas |
| Idiomas soportados | No disponible (el texto se procesa mediante el codificador Qwen3.5-27B, cuyos idiomas no se detallan en la informacion) |
| Licencia | MAGI Model Community License Agreement v1.0 (licencia comunitaria con restricciones comerciales) |
| Formato de pesos | safetensors (41 fragmentos `model-000NN-of-00041.safetensors` + `model.safetensors.index.json`), mas `audio_latent_stats.safetensors` |

## Arquitectura y entrenamiento

MAGI-2 es un transformer de difusion de 40 capas y dimension oculta 6144. Las capas 2 a 37 son bloques mixture-of-experts con 256 expertos por cabeza y 8 expertos activos por token; las dos primeras y las dos ultimas capas son densas. Su particularidad de diseño es que los tokens de vídeo, audio y texto se concatenan en una unica secuencia situada sobre un eje temporal compartido, de modo que el modelo aprende la alineacion audiovisual dentro de la propia atencion en lugar de mediante un acoplamiento posterior.

La generacion se realiza a resolucion nativa, sin superresolucion intermedia: 540p o 720p a 25 o 12,5 fps, con audio estereo de 44,1 kHz. El muestreo emplea 16 pasos de denoising sin classifier-free guidance. Los pesos se publican en bf16. Se distribuyen componentes auxiliares de terceros: un codificador de texto Qwen3.5-27B (56 GB), el VAE de film Wan2.2-TI2V-5B (2,8 GB) para codificar el primer fotograma y las referencias, el VAE de audio EAR-VAE (0,6 GB) y un decodificador de video propio, MAGI-2-TurboVAED (0,4 GB).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens o clips de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF/DPO) ni las tecnicas de entrenamiento empleadas.

## Capacidades

- Generacion de video con audio sincronizado en una sola pasada.
- Text-to-video (T2V): generacion desde un prompt textual.
- Image-to-video (I2V): generacion tomando una imagen como primer fotograma junto con un prompt.
- Reference-to-video (R2V): condicionamiento con imagenes, videos y audio de referencia.
- Generacion de audio estereo a 44,1 kHz integrada en el mismo tensor de salida que el video.
- Control de resolucion (540p y 720p) y de cadencia (25 o 12,5 fps) con generacion directa al tamano de salida.
- Inferencia muestral en 16 pasos de denoising sin classifier-free guidance, lo que reduce el coste por muestra frente a pipelines con guiado.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento; se trata de un modelo generativo audiovisual, no de un modelo conversacional.

## Casos de uso

- Creacion de anuncios y piezas de marketing: I2V permite partir de un fotograma de producto y obtener un plano con sonido ambiente y locucion ohne separar la postproduccion de audio; util para prototipado rapido de conceptos.
- Previsualizacion de storyboards cinematograficos: T2V a 720p y 25 fps para convertir guiones en planos animados con ambiente sonoro antes del rodaje.
- Doblaje y reversion de material audiovisual: R2V admite video y audio de referencia, lo que permite generar variantes de un plano manteniendo el estilo visual y la firma sonora de la referencia.
- Generacion de contenido para videojuegos y fondos animados: clips cortos con audio integrado para cinemáticas y pantallas de carga, sin necesidad de un segundo motor de audio.
- Investigacion academica en generacion audiovisual multimodal: el modelo es de acceso libre para investigacion academica no comercial, y su diseño de secuencia unificada texto-video-audio lo convierte en una referencia para estudiar alineacion temporal entre modalidades.
- Material educativo y divulgativo sin animo de lucro: docentes e instituciones no lucrativas pueden generar explicaciones animadas con voz y ambiente, con la restriccion de no usar los resultados para entrenar otros modelos.
- Evaluacion comparativa de pipelines de servido: al estar soportado por vLLM-Omni y SGLang Diffusion, permite medir throughput y latencia de difusion multi-GPU en entornos de investigacion de sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio completo de pesos: 965,1 GB en safetensors bf16.
- VRAM estimada para inferencia en bf16: el modelo indica 8 GPU con aproximadamente 240 GB de memoria cada una; cada GPU aloja unos 146 GB del transformer y el pico de memoria ronda 195 GB.
- GPU de 80 GB o 141 GB no pueden cargar los pesos directamente en bf16. Con vLLM-Omni es posible usar cuantizacion FP8 o NVFP4 junto con offload por capas en GPU de 80 GB o mas.
- No cabe en GPU de consumo (RTX 4090, 24 GB, ni similares) en ninguna de las configuraciones publicadas.
- Aceleradores soportados segun las recetas oficiales: NVIDIA GPU, AMD ROCm, Ascend NPU, Intel GPU y Moore Threads.
- Opciones de despliegue: scripts propios del repositorio `SandAI-org/MAGI-2` con `torchrun` (8 procesos), imagen Docker `vllm/vllm-omni:magi-2` para vLLM-Omni (servido online y offline multi-GPU) e imagen `lmsysorg/sglang:dev-magi2` para SGLang Diffusion.
- Componentes adicionales a descargar: Qwen3.5-27B (56 GB), VAE de Wan2.2-TI2V-5B (2,8 GB), EAR-VAE (0,6 GB) y MAGI-2-TurboVAED (0,4 GB).
- Latencia y throughput: no disponibles en la informacion proporcionada; las recetas oficiales de vLLM y SGLang incluyen benchmarks, pero sus cifras no aparecen en la documentacion consultada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 (sand-ai) | 482 B totales, ~27 B activos | No disponible | Video 540p/720p a 25 o 12,5 fps + audio estereo 44,1 kHz | MAGI Model Community License v1.0 (uso comercial con licencia escrita) | Hugging Face, codigo en GitHub, vLLM-Omni y SGLang |
| Wan2.2-TI2V-5B (Wan-AI) | ~5 B | No disponible | Video texto/imagen a video | Licencia propia del autor (no detallada aqui) | Usado en MAGI-2 solo como VAE de video |
| Qwen3.5-27B (Qwen) | 27 B | No disponible | Texto | Licencia propia del autor (no detallada aqui) | Usado en MAGI-2 solo como codificador de texto |

No se dispone en la informacion proporcionada de benchmarks ni de especificaciones completas de modelos generativos audiovisuales directamente comparables a MAGI-2, por lo que no se puede establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- Restriccion de licencia comercial: cualquier uso por parte de una organizacion con animo de lucro, incluida la evaluacion interna, y cualquier oferta como servicio alojado requiere una licencia escrita separada (opensource@sand.ai).
- Prohibicion de entrenamiento derivado: los pesos y las salidas de MAGI-2 no pueden usarse para entrenar, ajustar o destilar otros modelos sin permiso escrito. Los fine-tunes, LoRA y cuantizaciones del propio MAGI-2 si se permiten con fines no comerciales.
- Redistribucion: obliga a conservar los archivos LICENSE y NOTICE, marcar los archivos modificados y nombrar cualquier derivado como basado en MAGI, con las mismas restricciones para los receptores.
- Uso aceptable: sujeto a la Politica de Uso Aceptable del Anexo 1 de la licencia.
- Componentes de terceros: el codificador de texto Qwen3.5-27B, el VAE de Wan2.2 y el EAR-VAE estan bajo las licencias de sus autores, no bajo la licencia comunitaria de MAGI.
- Riesgo de alucinacion visual y sonora: al ser un modelo de difusion generativa, no hay garantia de coherencia fisica, continuidad temporal ni fidelidad al prompt en planos complejos o con movimiento rapido; no se aportan tasas de fallo en la informacion disponible.
- Sesgos: no se documentan evaluaciones de sesgo ni de contenido demografico en la informacion proporcionada.
- Idioma: no se especifican los idiomas soportados para los prompts ni para el audio generado.
- Requisitos de hardware muy altos: 8 GPU de ~240 GB en bf16; el uso en GPU de 80 GB depende de cuantizacion FP8/NVFP4 y offload por capas, con la consiguiente degradacion de calidad y rendimiento.
- Prestaciones de rendimiento no verificadas: no hay cifras publicadas de latencia, throughput ni evaluaciones cuantitativas en la documentacion consultada.
- Repositorio de solo pesos: la inferencia no es autocontenida; requiere montar manualmente `ckpt/` con cinco descargas distintas y el codigo del repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/sand-ai/MAGI-2
- Codigo de inferencia: https://github.com/SandAI-org/MAGI-2
- Decodificador de video TurboVAED: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- Codificador de texto: https://huggingface.co/Qwen/Qwen3.5-27B
- VAE de video (Wan2.2-TI2V-5B): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE de audio (EAR_VAE): https://huggingface.co/earlab/EAR_VAE
- vLLM-Omni: https://github.com/vllm-project/vllm-omni
- Receta de MAGI-2 en vLLM: https://recipes.vllm.ai/sand-ai/MAGI-2
- SGLang Diffusion: https://github.com/sgl-project/sglang
- Cookbook de MAGI-2 en SGLang: https://docs.sglang.io/cookbook/diffusion/SandAI/MAGI-2
- Contacto de licencias: opensource@sand.ai
