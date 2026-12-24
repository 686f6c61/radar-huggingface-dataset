# Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit

## Resumen

Kandinsky-ImageSR-2.0-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo de superresolución de imagen kandinskylab/Kandinsky-ImageSR-2.0, publicada por Xylolabs el 7 de diciembre de 2026. El modelo original es un transformer de difusión (DiT) con condicionamiento de texto cero precomputado y modulación visual, empaquetado para Diffusers, que realiza mejora a resolución nativa (×1) y reescalado ×2 y ×4 sobre imágenes de entrada mediante un pipeline de image-to-image.

La relevancia de esta variante concreta es su orientación a Apple Silicon: usa cuantización afín nativa de MLX con `group_size=64`, incluye los 26 timesteps horneados que cubren los factores ×1, ×2 y ×4, y empaqueta un VAE NHWC de FLUX.1. El repositorio ocupa 4,4 GB en disco (4,244 GB según la tabla del autor), frente a los 7,39 GiB del transformer BF16 original, lo que permite ejecutar superresolución de alta fidelidad en equipos con memoria unificada de gama alta.

La ficha se centra en la build MLX-8bit; los datos de arquitectura, entrenamiento y capacidades del modelo base que no aparecen en la información proporcionada se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con modulacion visual horneada para 26 timesteps y VAE NHWC de FLUX.1; empaquetado para MLX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); resolucion de entrada no disponible |
| Tipos de cuantizacion | 8 bits afin MLX con `group_size=64` (existen builds MLX 6 bits y 4 bits del mismo autor) |
| Idiomas soportados | no disponible (modelo de imagen; el condicionamiento textual es cero precomputado) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`); tambien hay builds GGUF y NVFP4 del mismo autor |

Datos adicionales del repositorio: ID `Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit`, pipeline `image-to-image`, tamano del repo 4,4 GB, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-07 y actualizado el 2026-12-20.

## Arquitectura y entrenamiento

El modelo es un transformer de difusión para superresolución de imagen. El bundle original de Kandinsky ImageSR 2.0 incluye un transformer BF16 con condicionamiento de texto cero precomputado y modulación visual para 26 timesteps, lo que evita ejecutar un codificador de texto en inferencia: la mejora se controla mediante un parámetro de "creatividad" (de 0 a 8, con 4 por defecto) que se traduce en distintos valores del parámetro `t` según la escala (×1 con `t=0.05` por defecto en rango 0,005–0,118; ×2 con `t=0.15` en rango 0,07–0,30; ×4 con `t=0,244` en rango 0,17–0,38).

La build MLX-8bit conserva los 26 timesteps horneados y el VAE NHWC de FLUX.1, y sustituye los pesos del transformer por tensores cuantizados afines de 8 bits con `group_size=64` en MLX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; el modelo es de difusión y no de lenguaje, por lo que esos datos no aplican del mismo modo.

## Capacidades

- Superresolución de imagen con factores ×1 (mejora a resolución nativa), ×2 y ×4 sobre una imagen de entrada.
- Control de la intensidad de la mejora mediante el parámetro de creatividad (0–8) y valores de `t` específicos por escala.
- Procesado por tiles con solapamiento configurable (el autor reporta mediciones con 25 % de solapamiento y un tile por llamada).
- Inferencia nativa en Apple Silicon mediante MLX, con cuantización afín de 8 bits y `group_size=64`.
- No es un modelo de texto: no tiene generacion de lenguaje, codigo, tool calling, agentes ni capacidades multilingues.
- No se documentan capacidades de vision por comprension (captioning, VQA) ni de audio.

## Casos de uso

- Restauracion de fotografias antiguas o escaneadas: aplicar el factor ×2 o ×4 con un nivel de creatividad bajo o medio para recuperar detalle fino sin inventar textura en exceso, ejecutandolo en un Mac con memoria unificada.
- Preparacion de imagenes para impresion de gran formato: reescalado ×4 antes de enviar a imprenta, usando el control de `t` para ajustar el equilibrio entre fidelidad y detalle sintetizado.
- Mejora de miniaturas y assets de e-commerce: pipeline batch que toma imagenes de baja resolucion y las lleva a los tamanos de ficha de producto, con la build 8-bit como compromiso entre calidad y peso en disco (4,24 GB).
- Preprocesado para modelos de vision: aumentar la resolucion de imagenes de entrada antes de pasarlas por detectores o segmentadores que rinden mejor con mas pixeles.
- Restauracion de fotogramas en flujos de video: procesado fotograma a fotograma con tiles solapados; el autor remite a Kandinsky 6.0 Video Super-Resolution para el caso especifico de video.
- Prototipado local en Apple Silicon: desarrolladores que necesitan evaluar superresolucion sin GPU NVIDIA, cargando el bundle MLX desde `huggingface_hub.snapshot_download` y ejecutando la inferencia en el chip de Apple.
- Integracion en ComfyUI: el nodo oficial Kandinsky ImageSR 2.0 permite encadenar el reescalado dentro de grafos de generacion de imagen existentes.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al modelo original para las tres builds MLX (comparacion de reconstruccion, no benchmarks de tareas estandar):

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | MLX | 4,244 | si | 0,001108 | 0,999783 | 45,35 | 0,99780 | 0,00075 |
| Xylolabs MLX-6bit | MLX | 3,261 | si | 0,003217 | 0,999417 | 40,38 | 0,99340 | 0,00223 |
| Xylolabs MLX-4bit | MLX | 2,278 | si | 0,029251 | 0,994928 | 32,01 | 0,96225 | 0,01246 |

La build 8-bit reduce el MSE del transformer frente a 6-bit en un factor aproximado de 2,9 y frente a 4-bit en un factor aproximado de 26, a costa de 0,98 GB y 1,97 GB adicionales respectivamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) porque no aplican a este tipo de modelo. El tiempo de inferencia en H100 80 GB se menciona en la model card del upstream (mediana de tres ejecuciones calentadas con entrada de 1024 × 1024, 25 % de solapamiento y un tile por llamada, con `t = 0`), pero el valor numerico no aparece en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no disponible como cifra oficial; el peso del transformer en 8 bits es de 4,244 GB, por lo que se recomienda al menos entre 8 y 12 GB de memoria unificada en Apple Silicon para trabajar con tiles razonables, y mas si se procesan imagenes grandes o tiles solapados. El VAE NHWC y las activaciones de difusion suman consumo adicional no cuantificado.
- Plataforma objetivo: Apple Silicon con MLX. El modelo esta empaquetado en la libreria `mlx` y usa cuantizacion afina nativa, por lo que no es ejecutable directamente en CUDA con este bundle.
- GPU recomendadas en Apple: no especificadas por el autor; el repo no indica chips minimos (M1/M2/M3/M4 ni configuraciones de memoria).
- Si cabe en GPU consumer: en el ecosistema Apple, si, en equipos con memoria unificada suficiente; para NVIDIA o AMD habria que usar las builds GGUF, NVFP4 o las versiones INT8/W4A8 ConvRot del upstream.
- Opciones de despliegue: descarga con `huggingface_hub.snapshot_download` y ejecucion con MLX; el modelo base ofrece ComfyUI (nodo `kandinsky-imagesr`), Diffusers y el wheel `kandinsky_image_sr` para PyTorch/CUDA. Para esta build MLX no se documenta integracion con ComfyUI ni con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion).
- Latencia y throughput: no disponibles para la build MLX; la model card upstream menciona tiempos en H100 80 GB sin dar la cifra en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Factores | PSNR (dB) | SSIM | Licencia |
|---|---|---:|---|---:|---:|---|
| Xylolabs Kandinsky-ImageSR-2.0-MLX-8bit (esta ficha) | MLX 8-bit | 4,244 GB | ×1, ×2, ×4 | 45,35 | 0,99780 | MIT |
| Xylolabs Kandinsky-ImageSR-2.0-MLX-6bit | MLX 6-bit | 3,261 GB | ×1, ×2, ×4 | 40,38 | 0,99340 | MIT |
| Xylolabs Kandinsky-ImageSR-2.0-MLX-4bit | MLX 4-bit | 2,278 GB | ×1, ×2, ×4 | 32,01 | 0,96225 | MIT |
| kandinskylab/Kandinsky-ImageSR-2.0 (base) | safetensors BF16 | 7,39 GiB (transformer) | ×1, ×2, ×4 | no disponible en la informacion | no disponible | MIT (segun el repo derivado) |

Alternativas de otros autores (por ejemplo Real-ESRGAN, SwinIR o modelos de superresolucion basados en difusion como Stable Diffusion x4 Upscaler) no aparecen en la informacion proporcionada, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una perdida medible frente al BF16 original (MSE del DiT de 0,001108 frente a un valor de referencia no publicado en la informacion disponible); no se indica la diferencia exacta respecto al modelo base sin cuantizar.
- Las metricas publicadas (PSNR, SSIM, LPIPS, MSE) miden fidelidad de reconstruccion frente al modelo original, no calidad perceptual subjetiva ni ausencia de artefactos; no se han reportado evaluaciones con usuarios.
- Riesgo de alucinacion visual: al ser un modelo de difusion para superresolucion, con valores altos de creatividad o de `t` puede sintetizar texturas y detalles inexistentes en la imagen original; el autor expone rangos de `t` por escala para acotar ese efecto.
- La licencia MIT del repo derivado se declara en los metadatos; conviene verificar que la licencia del modelo base (kandinskylab/Kandinsky-ImageSR-2.0) sea igualmente permisiva para uso comercial, ya que la informacion proporcionada no muestra la licencia del upstream de forma explicita.
- El bundle esta atado a MLX y Apple Silicon; no hay instrucciones de ejecucion en CUDA, ROCm o CPU, y la compatibilidad con versiones concretas de MLX o macOS no se documenta.
- No hay datos sobre sesgos, idiomas, resolucion maxima de entrada, comportamiento con imagenes de dominio medico o forense, ni sobre el dataset de entrenamiento, por lo que no se pueden evaluar sesgos conocidos.
- El repo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que el soporte de la comunidad y la validacion independiente son todavia muy limitados.
- El tiempo de inferencia en H100 mencionado en el upstream no incluye cifra en la informacion disponible, y no hay mediciones de latencia para Apple Silicon.

## Enlaces

- Repositorio HF de esta build: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Build MLX 6 bits: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Build MLX 4 bits: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Build GGUF (Xylolabs): https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Build NVFP4 (Xylolabs): https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Build Tenstorrent-Tensix (Xylolabs): https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- GGUF oficial del upstream: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot oficial: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot oficial: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Guia de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Web de KandinskyLab: https://kandinskylab.ai/
- Kandinsky 6.0 Video Super-Resolution (demo): https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Kandinsky 6.0 Video Super-Resolution (modelo): https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Kandinsky 6.0 Video Super-Resolution (GitHub): https://github.com/kandinskylab/kandinsky-video-sr
- Wheel de runtime `kandinsky_image_sr`: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF/resolve/main/python/kandinsky_image_sr-1.1.1-py3-none-any.whl
