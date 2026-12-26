# Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit

## Resumen
Kandinsky-ImageSR-2.0-MLX-6bit es una distribución cuantizada a 6 bits del modelo de superresolución de imágenes Kandinsky-ImageSR-2.0, desarrollado por KandinskyLab y empaquetado por Xylolabs para ejecutarse de forma nativa en Apple Silicon mediante el framework MLX (compatible además con diffusers). El modelo resuelve el reescalado de imágenes en factores ×1, ×2 y ×4 conservando detalle fotográfico realista, y es relevante porque permite llevar un pipeline de superresolución de alta fidelidad a equipos de consumo con memoria unificada limitada sin salir del ecosistema Apple.

La arquitectura es un transformer de difusión (DiT, estilo FLUX) con modulación visual precalculada para 26 pasos temporales, acompañado de un VAE FLUX.1 en formato NHWC. El paquete en MLX ocupa 3,26 GB en disco y ofrece una calidad muy cercana al build de 8 bits (PSNR 40,38 dB frente a 45,35 dB) con la mitad de tamaño que el modelo BF16 original (7,39 GiB). Es un punto intermedio habitual para quien busca un equilibrio entre fidelidad y huella de memoria en inferencia local.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con VAE FLUX.1 NHWC y 26 pasos temporales precomputados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen) |
| Tipos de cuantizacion | MLX 6 bits, `group_size=64` (afín nativo MLX) |
| Idiomas soportados | no disponible (no aplica a un modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX, más VAE NHWC incluido |

## Arquitectura y entrenamiento
El modelo es un transformer de difusión condicionado únicamente por la propia imagen (zero-text conditioning) y por una modulación visual precalculada para 26 pasos de difusión, lo que evita la necesidad de texto de prompt durante la inferencia. El bundle incluye el VAE FLUX.1 en disposición NHWC. Xylolabs ha realizado la cuantización afin a 6 bits con `group_size=64` mediante MLX, manteniendo los 26 pasos temporales horneados y los tres factores de escala (×1, ×2, ×4) funcionales.

No se dispone de información sobre los datos de entrenamiento del modelo base kandinskylab/Kandinsky-ImageSR-2.0 (número de tokens de imagen, composición del dataset, uso de RLHF/DPO o técnicas de destilación) en la información proporcionada. El modelo base emplea el parámetro `creativity` (rango 0–8, valor por defecto 4) para controlar el compromiso entre fidelidad y generación durante el reescalado, además de un `t` (nivel de ruido inicial) dependiente de la escala.

## Capacidades
- Superresolución de imagen con factores ×1 (mejora a resolución nativa), ×2 y ×4.
- Comprensión de imagen sin texto de prompt: la modulación está integrada (zero-text conditioning), por lo que no hace falta describir la imagen.
- Control de creatividad (0–8) para ajustar el nivel de reconstrucción frente a generación.
- Compatible con la librería diffusers y con MLX para ejecución en Apple Silicon.
- Integración con pipelines de image-to-image estándar (`pipeline_tag: image-to-image`).
- No soporta tool calling, agentes, razonamiento multimodal ni generación de texto: es un modelo exclusivamente de imagen.

## Casos de uso
- Restauración de fotografía antigua en local: subir fotografías escaneadas ×2 o ×4 en un Mac sin depender de servicios en la nube, reduciendo el nivel de creatividad a 2–3 para preservar el grano original.
- Ampliación de capturas de pantalla y documentación: reescalar capturas para impresión reduciendo el nivel de creatividad a 2–3 para evitar artefactos en texto y bordes nítidos.
- Preparación de imágenes para material editorial: aumentar resolución de fotos fuente que no alcanzan los requisitos de impresión (1080p → 4K) en un flujo de trabajo previo a maquetación.
- Restauración de archivo histórico: procesar lotes de imágenes con un pipeline de script sobre MLX en un Mac Studio, aprovechando la memoria unificada para lotes grandes.
- Integración en flujos de ComfyUI en Apple Silicon: usar el nodo de Kandinsky ImageSR (obtenido del registro de ComfyUI) con esta compilación cuantizada para minimizar el consumo de memoria en cadenas complejas.
- Prototipado y evaluación offline en portátiles Apple: ejecutar experimentos de superresolución en un MacBook con GPU integrada sin traer un modelo BF16 de 7,4 GiB, agilizando ciclos de iteración.

## Benchmarks y rendimiento
La model card incluye una tabla comparativa entre los builds de Xylolabs en MLX (no con respecto a modelos externos). Los valores son los publicados por el autor para las tres compilaciones:

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | MLX | 4.244 | si | 0.001108 | 0.999783 | 45.35 | 0.99780 | 0.00075 |
| **Xylolabs MLX-6bit** | MLX | 3.261 | si | 0.003217 | 0.999417 | 40.38 | 0.99340 | 0.00223 |
| Xylolabs MLX-4bit | MLX | 2.278 | si | 0.029251 | 0.994928 | 32.01 | 0.96225 | 0.01246 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no tratarse de un modelo de lenguaje. El build MLX-6bit conserva un buen equilibrio: mejora 8,37 dB de PSNR respecto a 4 bits con ~0,98 GB adicionales de peso.

## Requisitos de hardware
- El paquete pesa 3,261 GB en disco; en memoria el uso real durante inferencia añade la activación del VAE y los tensores intermedios del transformer (típicamente entre 1 y 3 GB extra según la resolución de salida).
- Pensado para Apple Silicon con MLX: cualquier chip M1/M2/M3/M4 con memoria unificada de 16 GB o más puede ejecutarlo cómodamente; con 8 GB funciona en resoluciones moderadas si se cierra el resto de aplicaciones.
- No está diseñado para GPUs CUDA directamente (usa MLX, exclusivo de Apple). Para CUDA, Xylolabs ofrece alternativas: builds GGUF, NVFP4 y Tenstorrent-Tensix, además del BF16 original con la librería `kandinsky-image-sr`.
- Opciones de despliegue: ejecución nativa con MLX (Python), carga con `huggingface_hub.snapshot_download`, y en ComfyUI a través del nodo `kandinsky-imagesr` (para el modelo base o equivalentes compatibles).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No hay modelos comparables externos evaluados en la ficha. La comparación disponible es entre los propios builds cuantizados del mismo modelo:

| Modelo | Motor | Peso | x1/x2/x4 | PSNR (dB) | Licencia |
|---|---|---:|---:|---:|---|
| Xylolabs MLX-8bit | MLX (Apple) | 4,244 GB | si | 45,35 | MIT |
| **Xylolabs MLX-6bit** | MLX (Apple) | 3,261 GB | si | 40,38 | MIT |
| Xylolabs MLX-4bit | MLX (Apple) | 2,278 GB | si | 32,01 | MIT |
| Xylolabs GGUF | llama.cpp/ComfyUI | no disponible | si | no disponible | MIT |
| Xylolabs NVFP4 | CUDA/NVFP4 | no disponible | si | no disponible | MIT |
| Xylolabs Tenstorrent-Tensix | Tenstorrent | no disponible | si | no disponible | MIT |

## Limitaciones y advertencias
- Es un modelo de imagen: no genera texto ni acepta prompts de texto; la modulación es visual y fija (zero-text conditioning).
- El nivel de creatividad alto (cerca de 8) puede introducir detalle inventado; en contextos forenses o médicos conviene bajarlo y validar visualmente.
- Muy probable aparición de artefactos en texto pequeño y bordes finos, típicos de la superresolución con difusión.
- Al estar cuantizado a 6 bits, la fidelidad es inferior a la del build 8 bits (PSNR 40,38 frente a 45,35 dB): no apto si el requisito de precisión es muy estricto.
- Al ser un fork de Xylolabs y estar la licencia bajo MIT, el uso comercial está permitido, pero conviene revisar la licencia del modelo base kandinskylab/Kandinsky-ImageSR-2.0 por si impone condiciones adicionales.
- La inferencia requiere arquitectura Apple Silicon: no es portable a GPU NVIDIA/AMD sin cambiar a otro build.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre posibles sesgos demográficos en la reconstrucción de rostros.

## Enlaces
- [Hugging Face - Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit](https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit)
- [Modelo base - kandinskylab/Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)
- [Build MLX-8bit](https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit)
- [Build MLX-4bit](https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit)
- [Build GGUF](https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF)
- [Build NVFP4](https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4)
- [Build Tenstorrent-Tensix](https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix)
- [Informe de benchmarks - BENCHMARKS.md](https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit/blob/main/BENCHMARKS.md)
- [Repositorio de Xylolabs (referencia)](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [GitHub - kandinskylab/kandinsky-image-sr](https://github.com/kandinskylab/kandinsky-image-sr)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo)
- [Nodo ComfyUI](https://registry.comfy.org/nodes/kandinsky-imagesr)
- [KandinskyLab](https://kandinskylab.ai/)
