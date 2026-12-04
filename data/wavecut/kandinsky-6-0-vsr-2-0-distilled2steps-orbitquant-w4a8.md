# WaveCut/Kandinsky-6.0-VSR-2.0-distilled2steps-OrbitQuant-W4A8

## Resumen

Kandinsky 6.0 VSR 2.0 es un pipeline de superresolución de vídeo (VSR) desarrollado por KandinskyLab, distribuido a través de la librería Diffusers. El modelo base consta de un transformer de 1.4B parámetros destilado a 2 evaluaciones por tile, un VAE de vídeo (K-VAE) y un banco de upscalers latentes para factores ×2 y ×4. La versión aquí descrita es una cuantización W4A8 realizada por WaveCut mediante la herramienta OrbitQuant, que reduce el peso de descarga de 17.5 GB a 11.8 GB manteniendo los pesos del VAE intactos.

El problema que resuelve es el coste computacional y de memoria de la superresolución de vídeo de alta calidad. La cuantización W4A8 (pesos de 4 bits, activaciones de 8 bits) permite ejecutar el pipeline en GPUs de consumo con perfiles de memoria ajustables, desde un perfil `fast` que requiere 29.7 GiB de pico hasta un perfil `16gb` que lo reduce a 14.9 GiB. En una RTX 5090, el modelo cuantizado procesa 121 fotogramas con un upscale ×2.25 en 37.7 segundos, frente a los 120.7 segundos del original en BF16.

La relevancia actual radica en que democratiza un pipeline de VSR de gama alta para hardware de consumo, con una licencia MIT permisiva y una integración nativa en Diffusers mediante `Kandinsky6SRPipeline`. El modelo está pensado exclusivamente para tareas de vídeo-a-vídeo (superresolución), no para generación de texto ni razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (1.4B) + K-VAE de vídeo + banco de upscalers latentes ×2/×4; atención NABLA block-sparse |
| Parametros totales | 1.4B (transformer) + componentes VAE y upscalers |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa vídeo por tiles y segmentos de 4-8 fotogramas) |
| Tipos de cuantizacion | W4A8 (pesos 4-bit GPTQ, activaciones 8-bit); VAE en BF16 con convoluciones INT8 en decoder |
| Idiomas soportados | No disponible (modelo de vídeo, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (Diffusers); repo de 11.8 GB |

## Arquitectura y entrenamiento

El pipeline combina un transformer de difusión de 1.4B parámetros, destilado para requerir solo 2 evaluaciones por tile (2 steps), con un VAE de vídeo denominado K-VAE y un conjunto de upscalers latentes que permiten factores de escala ×2, ×2.25 y ×4. La atención del transformer emplea un mecanismo NABLA block-sparse que, en esta versión cuantizada, se ejecuta como kernel INT8 sobre bloques de 64 tokens seleccionados. El VAE conserva sus pesos originales, pero OrbitQuant 0.19.0 ejecuta las convoluciones resnet y el upsampling de su decoder como kernels INT8.

Los códigos de 4 bits se seleccionaron mediante redondeo GPTQ sobre 6 clips de REDS que no forman parte del conjunto de evaluación, lo que evita fuga de datos en la validación. El modelo base fue destilado a 2 pasos de denoising, lo que reduce drásticamente el coste de inferencia frente a pipelines de difusión convencionales. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición completa del dataset más allá de la mención a REDS para la calibración de la cuantización.

La innovación principal de esta release es la implementación de un lienzo latente (latent canvas) que mezcla primero los latentes de los tiles denoizados con pesos de Hann a resolución latente y decodifica el lienzo una sola vez, evitando decodificar los solapamientos de tiles. Esto reduce el coste de decodificación del VAE a costa de un alejamiento del output BF16, aunque según la model card no se aleja más de la verdad fundamental.

## Capacidades

- Superresolución de vídeo con factores de escala ×2, ×2.25 y ×4.
- Upscaling de vídeo de baja resolución a alta resolución manteniendo coherencia temporal entre fotogramas.
- Procesamiento por tiles con solapamiento y mezcla en espacio latente o de píxeles.
- Decodificación de vídeo con soporte de entrada y salida mediante PyAV (H.264, CRF 18 en los ejemplos).
- Perfiles de memoria ajustables (`fast`, `tiles`, `24gb`, `16gb`) para adaptarse a distinta VRAM.
- Ejecución con kernels INT8 para atención block-sparse y convoluciones del decoder del VAE.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo exclusivamente de vídeo-a-vídeo.

## Casos de uso

- Restauración de metraje de archivo: el pipeline puede escalar vídeo de baja resolución (por ejemplo, 640×360 a ×2 o 320×180 a ×4) a resoluciones superiores, adecuado para digitalizar y mejorar material histórico o de archivo con coherencia temporal.
- Postproducción de vídeo en estaciones de trabajo con GPU de consumo: con el perfil `16gb` y 14.9 GiB de pico, un editor puede integrar el upscaling en un flujo de trabajo local sin depender de clústeres, procesando clips de 121 fotogramas en 47.1 segundos en una RTX 5090.
- Mejora de contenido generado por IA: vídeos sintetizados a baja resolución pueden escalarse ×2.25 o ×4 para su publicación, aprovechando la coherencia temporal del K-VAE y la destilación a 2 pasos.
- Pipeline de restauración por lotes: la API de Python (`load_pipeline`, `read_video`, `upscale`, `write_video`) permite integrar el modelo en scripts de procesamiento por lotes, con perfiles de memoria seleccionables según el hardware disponible en cada nodo.
- Investigación en cuantización de modelos de difusión: el repo sirve como referencia para estudiar el impacto de W4A8 con GPTQ y kernels INT8 en pipelines de vídeo, comparando calidad frente al BF16 original en el conjunto de evaluación REDS.
- Prototipado rápido en Diffusers: al usar `Kandinsky6SRPipeline` de Diffusers 0.43.0, desarrolladores familiarizados con la librería pueden integrar el modelo en aplicaciones existentes con cambios mínimos, usando el perfil `fast` por defecto.
- Despliegue en entornos con VRAM limitada: el perfil `16gb` con allocator capado a 13.5 GiB y `expandable_segments:True` permite ejecutar el pipeline en GPUs de 16 GB, ampliando el acceso a hardware de gama media-alta.

## Benchmarks y rendimiento

| Metrica | BF16 original | OrbitQuant W4A8 (`fast`) | OrbitQuant W4A8 (`16gb`) |
|---|---|---|---|
| Tiempo, 121 frames 854×480 → 1920×1088 ×2.25 (RTX 5090) | 120.7 s | 37.7 s | 47.1 s |
| Pico de memoria de dispositivo | 31.8 GiB | 29.7 GiB | 14.9 GiB |
| Tamano de descarga | 17.5 GB | 11.8 GB | 11.8 GB |

No se han publicado resultados de benchmarks de calidad objetiva (PSNR, SSIM, LPIPS) en la información disponible. La model card menciona un conjunto de evaluación con 6 clips de validación REDS (000, 005, 010, 015, 020, 025) de 33 fotogramas a escalas ×2 desde 640×360 y ×4 desde 320×180, pero el texto proporcionado se interrumpe antes de presentar las métricas numéricas de calidad.

## Requisitos de hardware

- VRAM estimada: 14.9 GiB (perfil `16gb`), 21.3 GiB (perfil `24gb`), 25.4 GiB (perfil `tiles`), 29.7 GiB (perfil `fast`), medidos en 121 fotogramas 854×480 → 1920×1088.
- GPU recomendadas: RTX 5090 (probada), GPUs con 16 GB o más de VRAM para el perfil `16gb`; GPUs con 24 GB o más para `24gb` y `tiles`.
- Cabe en GPU de consumo: sí, en RTX 5090 y en GPUs de 16 GB con el perfil `16gb` (requiere `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`).
- Opciones de despliegue: Diffusers 0.43.0 con `Kandinsky6SRPipeline`, script `run_kandinsky6_vsr.py`, API Python (`kandinsky6_vsr_orbitquant`), OrbitQuant 0.19.0, PyAV para vídeo. Requiere Linux, Python 3.12, Torch 2.12.1 y CUDA 13.0.
- Latencia y throughput: 37.7 s para 121 fotogramas ×2.25 en RTX 5090 con perfil `fast`; 47.1 s con perfil `16gb`. El primer vídeo de un nuevo tamano requiere autotuning de kernels INT8 (245 s en caché vacía, 41 s con caché de proceso anterior); `--warmup` permite ejecutar una pasada previa antes de la medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kandinsky 6.0 VSR 2.0 (BF16 original) | 1.4B transformer + VAE | No disponible | MIT | safetensors | 17.5 GB, 120.7 s en RTX 5090, 31.8 GiB pico |
| Kandinsky 6.0 VSR 2.0 OrbitQuant W4A8 (este) | 1.4B transformer + VAE | No disponible | MIT | safetensors (W4A8) | 11.8 GB, 37.7 s en RTX 5090, 29.7 GiB pico |
| Otros modelos de VSR | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de alternativas en la información proporcionada |

No se dispone de información sobre modelos comparables de superresolución de vídeo en la documentación proporcionada, por lo que la comparativa se limita al modelo base original y a esta versión cuantizada.

## Limitaciones y advertencias

- Es un modelo exclusivamente de vídeo-a-vídeo: no genera texto, no razona, no soporta tool calling ni agentes. No debe evaluarse como un LLM.
- El vídeo de entrada debe tener 4n + 1 fotogramas; el pipeline no admite arbitrariamente cualquier número de fotogramas.
- `write_video` no escribe audio: es necesario remuxear el audio de origen por separado si se necesita.
- El perfil `16gb` requiere `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` antes de que arranque CUDA; el script lo configura, pero la API Python manual debe hacerlo explícitamente.
- El primer vídeo de cada nuevo tamano activa autotuning de kernels INT8, lo que puede tardar hasta 245 s en caché vacía; en producción conviene usar `--warmup`.
- La salida del perfil `fast` (lienzo latente) se aleja más del output BF16 que el perfil `tiles`, aunque según la model card no se aleja más de la verdad fundamental; no se han publicado métricas numéricas de calidad en la información disponible.
- La cuantización GPTQ se calibró con 6 clips REDS no incluidos en el conjunto de evaluación, lo que mitiga pero no elimina el riesgo de sesgo hacia ese dominio.
- Requiere Linux, Python 3.12, Torch 2.12.1 y CUDA 13.0; no se ha verificado en Windows ni en versiones anteriores de CUDA.
- Licencia MIT: permite uso comercial, pero el modelo base es de KandinskyLab y se recomienda revisar los términos del modelo original.
- No se dispone de información sobre sesgos, alucinaciones o limitaciones idiomáticas porque el modelo no procesa lenguaje.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/WaveCut/Kandinsky-6.0-VSR-2.0-distilled2steps-OrbitQuant-W4A8)
- [Modelo base: Kandinsky 6.0 VSR 2.0 distilled2steps](https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers)
- [Repositorio de OrbitQuant](https://github.com/iamwavecut/OrbitQuant)
- [Diffusers 0.43.0](https://github.com/huggingface/diffusers)
- [PyAV](https://github.com/PyAV-Org/PyAV)
