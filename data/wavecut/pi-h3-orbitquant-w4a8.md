# WaveCut/pi-H3-OrbitQuant-W4A8

## Resumen

pi-H3 OrbitQuant W4A8 es una versión cuantizada del modelo de generación de vídeo con audio MiniMax-H3, adaptada mediante los adaptadores DWD (destilación de pasos) de pi-H3 1.5 y empaquetada por WaveCut con el esquema de cuantización propio OrbitQuant en formato W4A8. El modelo resuelve la generación conjunta de vídeo y audio (voz, efectos de sonido y música) a partir de texto o de una imagen, con la particularidad de que puede renderizar un clip completo en solo 2 o 4 pasos de muestreo, una reducción drástica frente a los pipelines de difusión tradicionales que requieren decenas de pasos.

La relevancia de esta ficha radica en su perfil de despliegue: consigue generar un clip de 124 fotogramas a 24 fps (5,2 segundos) con audio estéreo en aproximadamente 23 segundos sobre una RTX 4060 Ti de 16 GB, dentro de un presupuesto de memoria de dispositivo de 9 GiB. Esto sitúa la generación de vídeo con audio sincronizado al alcance de hardware de consumo, algo poco habitual en esta categoría.

El paquete se distribuye como bundle de 38,1 GB con pesos en safetensors, un motor de carga con streaming de bloques (`h3video_runtime.py`) y componentes separados para 2 y 4 pasos. La licencia es la MiniMax-H3 Community License Agreement, no una licencia open source estándar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) MiniMax-H3 con AdaLN podado, atención INT8 y bloques fusionados; adaptadores DWD de pi-H3 1.5 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (redondeo GPTQ) en transformer y text encoder; INT8 en atención; BF16 en encoder VAE de vídeo y encoder de visión |
| Idiomas soportados | no disponible (el prompt admite etiquetas de idioma para el habla, p. ej. `[English]`) |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un Diffusion Transformer (DiT) para generación conjunta de vídeo y audio. Sobre él, pi-H3 1.5 incorpora adaptadores DWD (una técnica de destilación de pasos de muestreo) que permiten generar en 2 o 4 pasos en lugar de las decenas habituales. La versión OrbitQuant aplica una poda de AdaLN, cuantización W4A8 con redondeo tipo GPTQ en el transformer y el text encoder, atención en INT8 y fusión de bloques para reducir el coste computacional y de memoria.

Un detalle arquitectónico relevante es que la cabeza DWD predice píxeles directamente en el último paso, de modo que no se ejecuta el decodificador del VAE de vídeo, ahorrando memoria y tiempo. El text encoder es un condicionador Qwen3-VL (capas de decodificador 0-49) con su encoder de visión en BF16, lo que habilita también la modalidad imagen-a-vídeo. El tokenizador, el procesador y el VAE de audio (BF16) se toman del repositorio original MiniMax-H3 en la revisión fijada en `manifest.json`. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset en la documentación proporcionada.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado: voz, efectos de sonido y música no diegética.
- Generación de vídeo a partir de imagen (image-to-video), aceptando primer fotograma, último fotograma o ambos.
- Generación de audio integrado con el vídeo: diálogo con etiquetas de idioma, soundscape ambiental y música de fondo.
- Control de la narración temporal mediante el campo `integrated_multimodal_description`, que describe plano, acción, cámara y habla a lo largo de la línea de tiempo.
- Muestreo en 2 o 4 pasos por llamada, con un único motor que sirve ambas configuraciones.
- Resoluciones de salida 480p (832x480) y 576p (1024x576), en orientación horizontal o vertical.
- Salida de 124 fotogramas a 24 fps (5,2 s) con audio estéreo, escrita a MP4.
- Control de semilla para reproducibilidad.
- Gestión de memoria con presupuesto estricto (`budget_bytes`) y streaming de bloques con precarga.

## Casos de uso

- Prototipado rápido de vídeo publicitario: un estudio puede generar variantes de un anuncio de 5 segundos con voz y música en 23 segundos por clip sobre una RTX 4060 Ti, iterando sobre el prompt sin esperar minutos por render.
- Creación de contenido para redes sociales: la orientación vertical y la resolución 576p permiten generar clips para formato móvil directamente, con diálogo sincronizado listo para publicar.
- Animación de imágenes fijas: partiendo de un primer fotograma (por ejemplo, una ilustración o un producto), el modelo genera el movimiento y el audio asociado, útil para demos de producto o storyboards animados.
- Doblaje y localización de escenas: el formato de prompt admite etiquetas de idioma en el habla, de modo que se puede generar una escena con diálogo en un idioma concreto y soundscape coherente.
- Generación de material para previsualización cinematográfica: el control temporal por planos (`[Shot 1]`, `[Shot 2]`) y el corte de cámara permiten construir animáticas con audio integrado antes de rodar.
- Investigación en generación multimodal: el bundle separa componentes (text encoder, transformer de 2 y 4 pasos, VAE) y expone un motor con streaming de bloques, lo que facilita experimentar con destilación de pasos y cuantización en hardware limitado.
- Educación y demostraciones técnicas: al caber en 9 GiB de memoria de dispositivo, permite montar demos interactivas de text-to-video en estaciones con GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de eficiencia: aproximadamente 23 segundos por clip de 124 fotogramas a 24 fps en una RTX 4060 Ti de 16 GB, con un presupuesto de memoria de dispositivo de 9 GiB, y pruebas realizadas también en una RTX PRO 6000 (Blackwell).

## Requisitos de hardware

- VRAM estimada: el motor impone un tope configurable (`budget_bytes`); el ejemplo oficial usa 9 GiB de memoria de dispositivo, más el contexto CUDA por encima.
- Una petición lee el text encoder y uno de los transformers (26,3 GB en total), más el encoder VAE de vídeo si se parte de un fotograma; los pesos se mapean en memoria y residen en la caché de página del host entre peticiones.
- GPU probadas: RTX 4060 Ti 16 GB (Ada) y RTX PRO 6000 (Blackwell).
- Cabe en GPU de consumo: sí, en una RTX 4060 Ti de 16 GB según la documentación. Para GPUs con menos VRAM no hay datos publicados.
- Entorno: Linux x86-64 con driver NVIDIA para CUDA 13.0; PyTorch 2.12.1, diffusers 0.40.0, transformers 5.22.2, accelerate 1.15.0, safetensors 0.8.0, peft 0.20.0, orbitquant 0.19.1 y un kernel `orbitquant-packed-matmul` específico.
- Dependencias adicionales: LakonLab (pipeline de pi-H3) fijado a un commit concreto y mmcv 1.6.1 instalado sin operaciones (`MMCV_WITH_OPS=0`).
- Opciones de despliegue: el bundle incluye su propio runtime (`h3video_runtime.py`) con streaming de bloques; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 23 s por clip en RTX 4060 Ti 16 GB; la primera llamada a una resolución y número de pasos dados tarda unos segundos más porque registra el orden de bloques y el pico de activaciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia MiniMax-H3 Community License Agreement: no es una licencia open source estándar; es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial.
- El modelo es una cuantización W4A8 de un modelo base; la cuantización puede introducir degradación de calidad frente a los pesos originales en BF16, aunque no se documenta el grado de pérdida.
- Solo se han publicado pruebas en dos GPUs concretas (RTX 4060 Ti 16 GB y RTX PRO 6000); el comportamiento en otras arquitecturas no está verificado.
- Requiere un stack de software muy específico y versiones fijadas (CUDA 13.0, PyTorch 2.12.1, orbitquant 0.19.1, kernel precompilado para cp39-abi3-linux_x86_64), lo que limita la portabilidad y complica el mantenimiento en producción.
- Dependencia de un commit concreto de LakonLab y de mmcv 1.6.1 instalado sin operaciones; cambios en esas dependencias pueden romper el pipeline.
- El modelo no ejecuta el decodificador del VAE de vídeo (la cabeza DWD predice píxeles), lo que implica que la salida no pasa por el proceso de decodificación estándar y puede diferir del modelo original.
- Riesgo de alucinación visual y de audio inherente a los modelos generativos: puede producir incoherencias en el habla, el soundscape o la continuidad entre planos.
- Idiomas soportados no documentados; el prompt admite etiquetas de idioma para el habla, pero no se especifica qué idiomas están cubiertos ni su calidad.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización.
- El tamaño del bundle (38,1 GB) y del repositorio (60,7 GB) exige espacio en disco y una caché de página de host suficiente para mantener los pesos mapeados entre peticiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/pi-H3-OrbitQuant-W4A8
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Adaptadores pi-H3 1.5: https://huggingface.co/Lakonik/pi-H3
- Versión de imagen relacionada (text encoder de origen): https://huggingface.co/WaveCut/MiniMax-H3-Image-OrbitQuant-W4A8
- Repositorio OrbitQuant (kernel): https://github.com/iamwavecut/OrbitQuant
- Repositorio LakonLab (pipeline pi-H3): https://github.com/Lakonik/LakonLab
- Repositorio offload-extra: https://github.com/iamwavecut/offload-extra
