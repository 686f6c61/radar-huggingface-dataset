# tencent/Joi-C1-Avatar

## Resumen

Joi C1-Avatar es un modelo de generacion de video a partir de imagen (image-to-video) de tipo avatar conversacional, desarrollado por Tencent y publicado bajo el identificador `tencent/Joi-C1-Avatar`. Toma un retrato y una pista de voz (opcionalmente un prompt de movimiento) y produce video con sincronizacion labial a tempo real: la variante Turbo llega a 29 fps en una unica GPU de consumo. Es un fine-tune del backbone MiniMax H3 y se distribuye junto con un decodificador de video ligero propio (TAEH3) y pesos opcionales de superresolucion 720p.

Su relevancia radica en que traslada la generacion de avatares en streaming, historicamente dependiente de infraestructura de centro de datos, a un entorno de escritorio: RTX 4090 de 24 GB o GPUs de la serie RTX 50 con al menos 16 GB de VRAM. El modelo emplea un anclaje causal de la KV-cache con refresco periodico de KV limpia para mantener la coherencia de identidad, mirada, iluminacion y vestuario en sesiones de varios minutos.

La ficha corresponde a la version **Joi C1-Avatar Turbo** (44 capas H3, cuantizacion W4A8 con conversion automatica a NVFP4 en GPUs de 16 GB). El repositorio ocupa 21,3 GB e incluye tambien los pesos opcionales ReCaVSR-5B de 720p para RTX 5090 / 5090 D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone MiniMax H3 de 44 capas (fine-tune) con decodificador de video ligero TAEH3; generacion condicionada a audio |
| Parametros totales | No disponible (el repositorio pesa 21,3 GB; se incluyen pesos opcionales de superresolucion ReCaVSR-5B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (sesiones de streaming de varios minutos mediante KV-cache causal) |
| Tipos de cuantizacion | W4A8 sobre el backbone (`avatar.pt`), con conversion automatica a NVFP4 en GPUs de 16 GB y en RTX 5090 / 5090 D; GGUF Q4_K_M para el modelo auxiliar Qwen3-VL-32B; decodificador en safetensors |
| Idiomas soportados | Ingles (en) y chino (zh); los tags del repositorio incluyen tambien arabe (ar), no listado en el campo `language` de la model card |
| Licencia | minimax-h3-community (etiquetada como `other` en Hugging Face); pesos ReCaVSR-720p bajo Apache 2.0; QuickSRNet_Small 1.5x bajo BSD 3-Clause |
| Formato de pesos | PyTorch (`.pt`) para el backbone, safetensors para el decodificador TAEH3; GGUF para el codificador auxiliar Qwen3-VL-32B |
| Resolucion de generacion | 360p a 540p en Turbo; 360p a 720p en la version Standard y en el perfil `recavsr720` |
| Velocidad | 29 fps en tiempo real (Turbo, RTX 4090 / serie RTX 50); 25 fps en la version Standard con H800/H100/H200 |
| Entrada | Retrato (imagen), audio de habla y prompt de movimiento opcional |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone de video MiniMax H3, afinado por Tencent en una variante de 44 capas para sincronizacion labial (`H3 LipSync`). A partir de ese backbone el repositorio aporta un decodificador de video ligero TAEH3, derivado de `madebyollin/taehv` y ajustado por Joi, que reduce el coste de decodificacion para hacer viable el streaming a 29 fps. El pipeline completo combina el modelo base MiniMax H3 (VAEs de video y audio, ficheros de procesador y un shard de texto para el vision tower), el codificador Qwen3-VL-32B cuantizado en Q4_K_M —convertido en cache local por capas en el primer uso— y pesos opcionales de superresolucion ReCaVSR-5B derivados de `kopper/ReCaVSR` y `Wan-AI/Wan2.2-TI2V-5B`.

La innovacion tecnica destacada es el anclaje causal de la KV-cache con refresco periodico de KV limpia, que evita la deriva de identidad, mirada, iluminacion y vestuario en sesiones largas. El modelo funciona con actualizaciones en vivo de voz y prompt, lo que permite intervenir sobre la conversacion sin reiniciar la generacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de una unica imagen (retrato) y una pista de audio, con sincronizacion labial precisa para habla y canto.
- Condicionamiento por audio en tiempo real: el modelo admite actualizaciones de voz en vivo sin cortar la sesion.
- Prompts de movimiento opcionales para controlar gestos y expresiones.
- Gestos naturales y microexpresiones; cobertura de retratos fotorrealistas, avatares 3D, estilo anime y mascotas estilizadas.
- Estabilidad de largo horizonte (sesiones de varios minutos) mediante anclaje de KV-cache, manteniendo identidad, mirada, iluminacion y vestuario.
- Superresolucion opcional a 720p mediante ReCaVSR-5B en RTX 5090 / 5090 D (perfil `recavsr720`).
- Salida en streaming y modo de generacion offline; interfaz local de estudio en `http://127.0.0.1:8834/` con reproductor en vivo en `/live`.
- Idiomas de la pista de voz compatibles: ingles y chino en la model card (los tags incluyen arabe).

## Casos de uso

- Atencion al cliente en video: un agente con retrato corporativo responde en tiempo real a la voz del usuario, con 29 fps en una unica GPU y sincronizacion labial ajustada al audio entrante.
- Presentadores y locutores virtuales: generacion de video a partir de guion y grabacion de voz, manteniendo la identidad del presentador en piezas de varios minutos sin deriva visible.
- Avatares en directo para plataformas de streaming: sesiones largas con actualizaciones en vivo del audio, pensadas para acompañar chat de voz o eventos en vivo desde una estacion de trabajo con RTX 4090.
- Personajes de videojuegos y experiencias interactivas: retratos 3D o estilo anime con gestos y microexpresiones condicionados por prompts de movimiento.
- Museos, guias y formacion: videos guia con un avatar que explica contenido a partir de audio pregrabado, escalando a 720p con el perfil `recavsr720` en RTX 5090.
- Doctores y servicios profesionales: versiones digitales de especialistas para explicar procedimientos en ingles o chino a partir de un retrato y un audio de estudio.
- Doblaje y localizacion de contenido: sincronizacion labial de una cara conocida sobre una pista de voz nueva, en los idiomas soportados.
- Mascotas y personajes de marca: consistencia visual a largo plazo en piezas repetidas de marketing gracias al refresco de KV.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento facilitados son de velocidad de generacion:

| Modelo | GPU | Resolucion | Velocidad | Disponibilidad |
|---|---|---|---|---|
| Joi C1-Avatar Turbo | 1 x RTX 4090 / serie RTX 50 (>= 16 GB) | 360p a 540p | 29 fps (tiempo real) | Open source (este repositorio) |
| Joi C1-Avatar Standard | 1 x H800 / H100 / H200 | 360p a 720p (requiere Joi-Refiner) | 25 fps (tiempo real) | Proximamente |
| Joi C1-Avatar Pro | Servicio cloud | Alta definicion | Tiempo real | Proximamente |

## Requisitos de hardware

- VRAM: la variante Turbo esta dimensionada para RTX 4090 de 24 GB y para GPUs de la serie RTX 50 con al menos 16 GB; en GPUs de 16 GB el backbone W4A8 se convierte automaticamente a NVFP4.
- GPUs objetivo: RTX 4090, RTX 50-series (>= 16 GB); el perfil `recavsr720` requiere RTX 5090 / 5090 D de 32 GB.
- Version Standard: 1 x H800, H100 o H200 para 720p a 25 fps con refiner.
- Despliegue: CLI de inferencia, estudio local y API de streaming del repositorio `Tencent/Joi-C1-Avatar`; entorno CPython 3.11 sobre Windows x64 o Linux x86_64 con drivers NVIDIA compatibles con CUDA 12.8.
- Instalacion: `python skills/setup-joi-avatar-turbo/scripts/bootstrap.py install --scope upload` y `python run.py assets prepare --scope upload`; los ficheros se descargan de los repositorios indicados y se verifican por SHA-256.
- Latencia: no disponible en cifras absolutas; la model card solo indica arranque de baja latencia y streaming en tiempo real a 29 fps.
- Throughput: 29 fps en Turbo (360p-540p) y 25 fps en Standard (360p-720p).
- Interfaz local: `http://127.0.0.1:8834/` (estudio) y `http://127.0.0.1:8834/live` (reproductor en vivo). En RTX 5090 D se selecciona automaticamente el planificador `5090d` y NVENC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Prestaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Joi C1-Avatar Turbo (este modelo) | No disponible (44 capas H3) | Sesiones de varios minutos con KV-cache causal | 29 fps, 360p-540p, 1 GPU de consumo | minimax-h3-community | Open source en HF |
| Joi C1-Avatar Standard | No disponible (44 capas H3) | Igual | 25 fps, 360p-720p con Joi-Refiner | minimax-h3-community | Proximamente |
| MiniMaxAI/MiniMax-H3 | No disponible | No disponible | Modelo base sin ajuste de lip-sync | No disponible | Publico en HF |
| ReCaVSR-5B (modulo auxiliar) | 5B | No disponible | Superresolucion 720p para RTX 5090 | Apache 2.0 | Publico en HF |

No se dispone en la informacion proporcionada de modelos comparables de terceros con el mismo objetivo (avatares conversacionales en streaming en GPU de consumo) y cifras verificables.

## Limitaciones y advertencias

- La licencia es `minimax-h3-community`, etiquetada como `other`: es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial o redistribucion.
- El modelo se entrega con dependencias de terceros de licencias distintas (TAEH3 derivado de taehv, Qwen3-VL-32B en GGUF, ReCaVSR-5B bajo Apache 2.0, QuickSRNet_Small 1.5x bajo BSD 3-Clause): cada una impone sus propios terminos.
- La version open source Turbo esta limitada a 360p-540p; 720p requiere `recavsr720` (solo RTX 5090 / 5090 D) o la version Standard, aun no disponible.
- La model card solo garantiza idiomas de voz en ingles y chino; el tag `ar` no aparece corroborado en el campo `language`.
- Riesgo de artefactos y deriva en sesiones muy largas o con cambios bruscos de voz o de iluminacion, pese al refresco periodico de KV.
- Riesgo de alucinacion visual en avatares estilizados, mascotas o retratos con accesorios complejos; no se facilitan evaluaciones cuantitativas.
- Requiere CUDA 12.8 y CPython 3.11 exactos, y descarga de un codificador Qwen3-VL-32B Q4_K_M mas shard de texto y VAEs de MiniMax H3, con consumo de disco y ancho de banda relevante.
- Los scripts de instalacion descargan ficheros de varios repositorios externos y verifican SHA-256; conviene auditar el manifiesto antes de ejecutarlos en entornos gestionados.
- Repositorio con 0 descargas y fecha de creacion reciente (22 de diciembre de 2026): madurez de ecosistema y soporte de la comunidad limitados.

## Enlaces

- [tencent/Joi-C1-Avatar en Hugging Face](https://huggingface.co/tencent/Joi-C1-Avatar)
- [Pagina de proyecto](https://joi.qq.com/)
- [Galeria de videos](https://joi.qq.com/#demos)
- [Codigo de inferencia](https://github.com/Tencent/Joi-C1-Avatar)
- [Paper arXiv:2612.35768](https://arxiv.org/abs/2612.35768)
- [Licencia](https://huggingface.co/tencent/Joi-C1-Avatar/blob/main/LICENSE)
- [Modelo base MiniMaxAI/MiniMax-H3](https://huggingface.co/MiniMaxAI/MiniMax-H3/tree/12253298adb81e36757eabebb81d2ba1c0cc70cc)
- [madebyollin/taehv](https://github.com/madebyollin/taehv)
- [kopper/ReCaVSR](https://huggingface.co/kopper/ReCaVSR)
- [Wan-AI/Wan2.2-TI2V-5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B)
- [unsloth/Qwen3-VL-32B-Instruct-GGUF](https://huggingface.co/unsloth/Qwen3-VL-32B-Instruct-GGUF/blob/b9262a359f54dead8e2609f614e2fc3398fd0d9/Qwen3-VL-32B-Instruct-Q4_K_M.gguf)
- [Qualcomm AIMET Model Zoo](https://github.com/quic/aimet-model-zoo)
