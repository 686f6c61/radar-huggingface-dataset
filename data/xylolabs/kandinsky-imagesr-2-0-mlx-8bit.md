# Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit

## Resumen

Kandinsky-ImageSR-2.0-MLX-8bit es una compilación cuantizada en 8 bits (MLX, `group_size=64`) del modelo de superresolución de imagen Kandinsky-ImageSR-2.0, desarrollado por KandinskyLab y empaquetado por Xylolabs. Su propósito es la mejora de imágenes a resolución nativa (×1) y el reescalado ×2 y ×4 mediante un transformer de difusión (DiT) con modulación visual horneada para 26 pasos de tiempo precalculados y un VAE FLUX.1 en formato NHWC.

La relevancia de esta variante concreta reside en su formato: MLX nativo para Apple Silicon, con un tamaño de repositorio de 4,4 GB frente a los 7,39 GiB del transformer BF16 original. Según la model card, mantiene un PSNR de 45,35 dB y un SSIM de 0,99780, lo que la sitúa como la variante de mayor fidelidad de la familia MLX del autor. La licencia MIT permite uso comercial sin restricciones adicionales.

La información disponible no detalla el número de parámetros ni la longitud de contexto (no aplicable en un modelo de imagen), por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con 26 pasos de tiempo horneados y VAE FLUX.1 en NHWC |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | MLX affine 8 bits con `group_size=64` |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión (DiT) que opera sobre imágenes con un VAE FLUX.1 incluido en el bundle, en disposición NHWC. Incorpora 26 pasos de tiempo precalculados con condicionamiento de texto cero y modulación visual horneada, lo que elimina la necesidad de un codificador de texto en tiempo de inferencia y reduce la latencia. La compilación MLX aplica cuantización affine de 8 bits con tamaño de grupo 64 sobre los bloques del transformer.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La model card del modelo base menciona un pipeline de Diffusers con soporte para factores de escala ×1, ×2 y ×4, y un parámetro de "creativity" (rango 0-8) que controla el nivel de detalle añadido en cada escala.

## Capacidades

- Superresolución de imágenes con factores ×1 (mejora a resolución nativa), ×2 y ×4.
- Control de "creativity" (0-8) para ajustar el nivel de detalle generado en cada escala.
- Procesamiento por mosaicos (tiling) con solapamiento configurable (25 % en las mediciones publicadas).
- Inferencia en Apple Silicon mediante MLX.
- Compatibilidad con el ecosistema Diffusers y con el nodo de ComfyUI de Kandinsky ImageSR.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de visión por comprensión; es exclusivamente un modelo de imagen a imagen.

## Casos de uso

- Restauración y mejora de fotografías antiguas o de baja resolución: el modelo puede procesar imágenes con factor ×2 o ×4 y un nivel de creativity ajustable para recuperar detalle sin introducir artefactos excesivos, gracias a su PSNR de 45,35 dB en la variante 8 bits.
- Escalado de ilustraciones y arte digital para impresión: con factor ×4 y creativity moderado se obtienen ampliaciones coherentes con el estilo original, adecuadas para preparar archivos de mayor tamaño.
- Mejora de miniaturas y assets en pipelines de comercio electrónico: el procesamiento por mosaicos permite tratar imágenes de catálogo de forma automatizada en un Mac con Apple Silicon.
- Integración en flujos de trabajo de ComfyUI: el nodo oficial de Kandinsky ImageSR permite insertar el modelo en grafos de generación de imagen existentes para tareas de post-procesado.
- Prototipado local en equipos Apple: al estar en formato MLX y ocupar 4,4 GB, permite ejecutar superresolución en un Mac sin GPU dedicada, útil para desarrolladores que iteran sobre pipelines de imagen.
- Preparación de datasets de visión por computador: el reescalado ×2 y ×4 con control de fidelidad permite aumentar la resolución de imágenes de entrenamiento manteniendo coherencia estructural (SSIM 0,99780).

## Benchmarks y rendimiento

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | MLX | 4,244 | si | 0,001108 | 0,999783 | 45,35 | 0,99780 | 0,00075 |
| Xylolabs MLX-6bit | MLX | 3,261 | si | 0,003217 | 0,999417 | 40,38 | 0,99340 | 0,00223 |
| Xylolabs MLX-4bit | MLX | 2,278 | si | 0,029251 | 0,994928 | 32,01 | 0,96225 | 0,01246 |

Tiempos de inferencia publicados en la model card del modelo base (H100 80 GB, entrada de 1024 × 1024, solapamiento del 25 %, un mosaico por llamada, mediana de tres ejecuciones en caliente):

| Escala | Eager | Compiled |
|---|---:|---:|
| ×1 | 0,327 s | 0,17 s (dato parcial en la informacion disponible) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con modelos de superresolución de terceros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,4 GB de pesos en disco en formato MLX 8 bits; el consumo en memoria unificada de Apple Silicon será del orden de esa cifra más las activaciones y el VAE.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. En el modelo base, las mediciones de referencia se hicieron en H100 80 GB con PyTorch BF16, pero esta variante MLX está orientada a Apple Silicon.
- Cabe en GPU de consumo: sí, en cualquier Mac con memoria unificada suficiente (16 GB o más recomendable); no está pensada para GPUs NVIDIA en formato MLX.
- Opciones de despliegue: MLX (librería `mlx`), Diffusers para el modelo base, nodo de ComfyUI (`kandinsky-imagesr`). Existen otras variantes del autor en GGUF, NVFP4 y Tenstorrent-Tensix para plataformas distintas.
- Latencia y throughput: no disponibles específicamente para la variante MLX 8 bits. En el modelo base BF16 sobre H100, la escala ×1 tarda 0,327 s en modo eager.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX-8bit (este) | no disponible | no aplica | PSNR 45,35 dB, SSIM 0,99780 | MIT | Hugging Face, MLX |
| Xylolabs MLX-6bit | no disponible | no aplica | PSNR 40,38 dB, SSIM 0,99340 | MIT | Hugging Face, MLX |
| Xylolabs MLX-4bit | no disponible | no aplica | PSNR 32,01 dB, SSIM 0,96225 | MIT | Hugging Face, MLX |
| kandinskylab/Kandinsky-ImageSR-2.0 (BF16) | no disponible | no aplica | no disponible en la informacion | MIT | Hugging Face, Diffusers, ComfyUI |

No se dispone de datos de modelos de superresolución de terceros en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de imagen, puede heredar sesgos del dataset de entrenamiento del modelo base, no documentados aquí.
- Riesgo de alucinación: el parámetro "creativity" puede introducir detalle inventado en las escalas ×2 y ×4; conviene usar valores bajos cuando se requiera fidelidad estricta.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen sin componente de texto).
- Restricciones de licencia: licencia MIT, permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el formato MLX solo es ejecutable en Apple Silicon; para GPUs NVIDIA o entornos CUDA debe usarse el modelo base BF16 o las variantes GGUF, NVFP4 o Tenstorrent-Tensix. La cuantización de 8 bits reduce el tamaño pero puede degradar el detalle fino en comparación con BF16, aunque la model card reporta métricas muy altas. El procesamiento por mosaicos implica que imágenes muy grandes requieren gestionar solapamientos y memoria.
- La model card no documenta el número de parámetros ni el dataset de entrenamiento, lo que limita la evaluación de riesgos de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- GGUF Q8_0 del autor original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Sitio de KandinskyLab: https://kandinskylab.ai/
- Modelo de superresolución de vídeo relacionado: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de vídeo: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- GitHub de vídeo: https://github.com/kandinskylab/kandinsky-video-sr
