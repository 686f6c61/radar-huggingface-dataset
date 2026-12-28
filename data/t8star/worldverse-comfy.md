# t8star/Worldverse-Comfy

## Resumen

Worldverse-Comfy es una conversión comunitaria del modelo WorldVerse-AR, un sistema de generación de vídeo a partir de imagen con control explícito de cámara (image-to-video con camera control). Lo publica el usuario t8star en Hugging Face y deriva de los pesos originales de Yuppie1204/WorldVerse-AR. El problema que resuelve es la síntesis de planos de cámara (dolly in, travellings, orbit), tomando una imagen inicial y una trayectoria de cámara como entradas.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un empaquetado listo para usar en ComfyUI y en Windows Studio, con pesos cuantizados en varias precisiones (GGUF Q4_K, FP4 y FP8) y con todos los componentes auxiliares incluidos en un único directorio: denoiser, encoders de texto e imagen, tokenizador, VAE, LightVAE y estimador de profundidad. El repositorio pesa 55,7 GB y los metadatos del Hub indican un total de 17.283.876.416 parámetros.

La arquitectura declarada es de tipo autoregresivo (por el sufijo AR del modelo base), orientada a generación de vídeo; no obstante, la model card no detalla capas, número de tokens de entrenamiento ni proceso de alineación, por lo que la mayoría de especificaciones finas figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de generacion de video autoregresivo (denominado AR en el modelo base); no se detallan capas ni mecanismo de atencion |
| Parametros totales | 17.283.876.416 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K (24,16 GiB), FP4 (formato E2M1, 24,16 GiB), FP8 (30,75 GiB); el resto de componentes en BF16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (libreria diffusers) |

## Arquitectura y entrenamiento

WorldVerse-AR es un modelo autoregresivo de generación de vídeo condicionada por imagen inicial y por una trayectoria de cámara. La conversión de t8star mantiene el denoiser del modelo base y añade ramas de control específicas de WorldVerse: una rama de cámara y otra de control, que los cargadores genéricos de Wan no pueden interpretar. Los componentes auxiliares incluidos son LightVAE (VAE ligero de lightx2v) y Depth Anything V2 Small (estimador de profundidad), además de los encoders de texto e imagen y el tokenizador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas internas (más allá del control de cámara y las variantes de cuantización). Tampoco hay detalles sobre el mecanismo de instrucción de la trayectoria ni sobre cómo se codifica la cámara dentro del grafo.

## Capacidades

- Generación de vídeo a partir de una imagen inicial (image-to-video).
- Control de cámara: la model card menciona específicamente movimientos de dolly in (推近), travelling lateral (横移) y orbit (环绕).
- Entrada conjunta de imagen y trayectoria de cámara para definir el plano.
- Selección y previsualización mediante los modos `motion8` (8 posiciones de cámara nativas con interpolación de movimiento) y `turbo` (inferencia fotograma a fotograma).
- Control de la resolución de trabajo: la documentación recomienda empezar en 416 x 240, 32 fotogramas, 8 fps.
- Integración con ComfyUI mediante nodos nativos y con Windows Studio.
- Soporte de dos idiomas (chino e inglés) para los prompts de texto.
- No se documentan capacidades de tool calling, agentes, visión analítica ni audio.

## Casos de uso

- Previsualización de planos en preproducción de cine y publicidad: el modelo permite generar tomas de prueba con movimientos de cámara concretos (dolly in, travelling, orbit) a partir de un frame y una trayectoria, usando `motion8` para obtener una vista rápida antes de rodar y `turbo` para el render final.
- Animaciones de producto y e-commerce: a partir de la foto de un objeto se generan planos con trayectorias de cámara controladas, lo que permite crear vídeos de escaparate sin captura 3D.
- Prototipado de videojuegos y entornos virtuales: el estimador de profundidad incluido (Depth Anything V2 Small) y la rama de cámara facilitan generar clips coherentes con una trayectoria dada como referencia para secuencias de cámara en un nivel.
- Creación de contenido para redes sociales: conversión de una imagen fija en un clip con movimiento de cámara regulable, trabajando en resoluciones bajas (416 x 240) y 32 fotogramas a 8 fps para iterar rápido.
- Integración en pipelines de ComfyUI: sindicación de la generación en un flujo de trabajo existente mediante los nodos nativos `WV · 模型与显存`, lo que permite encadenar el modelo con upscalers, interpoladores u otros nodos del ecosistema.
- Edición y postproducción de imagen fija a vídeo: los tres formatos de cuantización (Q4_K, FP4, FP8) permiten adaptar la memoria de trabajo a la GPU disponible dentro del mismo pipeline, por ejemplo eligiendo FP4 en equipos compatibles con NVFP4.
- Pruebas de investigación sobre control de cámara: los tamaños cuantizados (24 GiB en Q4_K y FP4, 30,75 GiB en FP8) y la licencia Apache 2.0 facilitan usar el modelo como base en experimentos académicos o de producto sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card aporta únicamente referencias prácticas: una lista de comprobación SHA-256 y un informe de pruebas en el repositorio de GitHub del nodo de ComfyUI, pero no incluye métricas numéricas (FVD, PSNR, SSIM u otras) ni comparativas cuantitativas con modelos similares.

## Requisitos de hardware

- GPU NVIDIA con soporte CUDA y capacidad BF16 requerida para la generación; la model card indica explícitamente que se necesita una GPU CUDA NVIDIA compatible con BF16.
- Tamaño de los pesos por variante: Q4_K 24,16 GiB, FP4 24,16 GiB, FP8 30,75 GiB. El repositorio completo ocupa 55,7 GB.
- VRAM estimada: no se publica una cifra oficial; por los tamaños de los directorios, la variante Q4_K y la FP4 requieren en torno a los 24 GiB de pesos y la FP8 en torno a los 31 GiB, a lo que hay que sumar el resto de componentes (encoders de texto e imagen, VAE, LightVAE, Depth Anything V2 Small) y los overhead de inferencia. En la práctica esto apunta a GPU de 24 GB o superiores para Q4_K/FP4 y de 32 GB o superiores para FP8; no hay datos publicados por el autor.
- Posibilidad de ejecutarse en GPU de consumo: sí, en tarjetas con suficiente VRAM (por ejemplo series RTX 3090/4090 de 24 GB), siempre que estén preparadas para BF16. No se confirma en la documentación qué tarjetas concretas admiten el modo FP4 y NVFP4 (solo se indica que "dispositivos compatibles" pueden usar NVFP4).
- Opciones de despliegue: ComfyUI (nodos nativos del paquete T8) y Windows Studio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no publicados. La model card advierte de que la velocidad y el uso de memoria varían según la GPU y el plano; `turbo` ejecuta la inferencia fotograma a fotograma y, en dispositivos compatibles, recuantiza en memoria (puede variar el detalle); `saver8` está pensado para situaciones de VRAM escasa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Worldverse-Comfy (`t8star/Worldverse-Comfy`) | 17,28 mil millones | No disponible | Benchmarks no disponibles | Apache 2.0 | ComfyUI y Windows Studio; Hugging Face |
| WorldVerse-AR (`Yuppie1204/WorldVerse-AR`) | No detallado en esta ficha | No disponible | No disponible | No detallado | Modelo base del que deriva esta conversion |
| Modelos de image-to-video con control de camara de la familia Wan | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la información proporcionada comparativas cuantitativas con alternativas del mismo tamaño o tarea. La propia model card advierte de que los cargadores genéricos de Wan no pueden leer las ramas de cámara y control de WorldVerse, lo que limita la intercambiabilidad.

## Limitaciones y advertencias

- Es una conversión comunitaria, no el lanzamiento oficial del autor original; el comportamiento puede diferir del modelo base.
- La rama de cámara y la rama de control requieren nodos específicos (T8 ComfyUI o Windows Studio). Un cargador genérico de Wan no puede cargarlas, por lo que no es un modelo plug-and-play.
- La inferencia requiere GPU CUDA NVIDIA con BF16; no se documenta soporte para CPU, Apple Silicon ni otros aceleradores.
- El modo `turbo` recuantiza en memoria en dispositivos compatibles, lo que según la model card puede modificar el detalle del vídeo.
- Solo se declaran dos idiomas (chino e inglés) para los prompts; no hay datos sobre otros idiomas.
- El tamaño de la variante FP8 (30,75 GiB) exige GPU de más de 32 GB de VRAM sumando componentes auxiliares; no se han publicado cifras de VRAM mínimas.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha; no existe evidencia pública de uso ni validación independiente.
- La licencia Apache 2.0 permite uso comercial, pero la documentación indica que la conversión se apoya en componentes adicionales (LightVAE y Depth Anything V2 Small) cuyas licencias no se especifican en la model card.
- No hay datos sobre sesgos, alucinación, coherencia temporal ni estabilidad de la trayectoria de cámara.
- El tren de inferencia no está soportado por librerías habituales como vLLM o TGI; no se ha validado ese uso.

## Enlaces

- Hugging Face (repo principal): https://huggingface.co/t8star/Worldverse-Comfy
- Modelo base: https://huggingface.co/Yuppie1204/WorldVerse-AR
- Repositorio de pesos base (commit referenciado): https://huggingface.co/Yuppie1204/WorldVerse-AR/tree/706672f6e8392e015944ab6d7c3cac0cd4b240dc
- Nodos ComfyUI / Windows Studio: https://github.com/T8mars/Comfyui-WorldVerse-T8
- Releases de Windows Studio: https://github.com/T8mars/Comfyui-WorldVerse-T8/releases/latest
- README en inglés: https://github.com/T8mars/Comfyui-WorldVerse-T8/blob/main/README.en.md
- Configuración de rutas extra para ComfyUI: https://github.com/T8mars/Comfyui-WorldVerse-T8/blob/main/extra_model_paths.yaml.example
- Informe de pruebas: https://github.com/T8mars/Comfyui-WorldVerse-T8/blob/main/实测报告.md
- Lista de comprobación SHA-256: https://huggingface.co/t8star/Worldverse-Comfy/resolve/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/t8star/Worldverse-Comfy/blob/main/LICENSE
- Carpeta GGUF Q4_K: https://huggingface.co/t8star/Worldverse-Comfy/tree/main/WorldVerse-AR-GGUF-Q4_K
- Carpeta FP4: https://huggingface.co/t8star/Worldverse-Comfy/tree/main/WorldVerse-AR-FP4
- Carpeta FP8: https://huggingface.co/t8star/Worldverse-Comfy/tree/main/WorldVerse-AR-FP8
- LightVAE: https://huggingface.co/lightx2v/LightVAE
- Depth Anything V2 Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- Perfil del autor: https://huggingface.co/t8star
- Bilibili de T8star: https://space.bilibili.com/385085361
- YouTube de T8star: https://www.youtube.com/@T8star-Aix/
- API: https://api.seedance.nz/sign-up?aff=5f4w
- Galería gratuita: https://www.openzhenzhen.com
- Aplicaciones online: https://www.runninghub.ai/zh-cn/user-center/1907375370302308353/userPost?inviteCode=rh-v1121
- Paquete de ComfyUI: https://pan.quark.cn/s/264edb7e36bd
