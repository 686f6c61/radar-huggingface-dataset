# Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix

## Resumen

Kandinsky-ImageSR-2.0-Tenstorrent-Tensix es una compilación cuantizada del modelo de superresolución de imágenes Kandinsky-ImageSR-2.0, desarrollado originalmente por KandinskyLab y adaptado por Xylolabs para su ejecución en aceleradores Tenstorrent mediante el stack TT-NN. El modelo resuelve tareas de mejora de resolución nativa (×1) y escalado ×2/×4 de imágenes, empaquetado como un bundle de Diffusers con un transformer DiT (Diffusion Transformer) que incorpora condicionamiento de texto cero y modulación visual precalculados para 26 pasos de difusión.

La contribución de Xylolabs consiste en dos builds cuantizados con formatos de bloque `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) orientados al hardware Blackhole y Wormhole de Tenstorrent, con idempotencia total en la rejilla de tiles (100% tile-grid idempotence). Se emplean técnicas de cuantización post-entrenamiento basadas en Full-Hessian Block-OBS y Schur-CD, lo que permite reducir el peso del transformer de los 7,39 GiB en BF16 originales a 4,260 GB (bfp8) o 2,293 GB (bfp4), manteniendo en el primer caso una calidad prácticamente indistinguible del modelo base (PSNR 45,19 dB, SSIM 0,99772).

El modelo resulta relevante para investigadores y desarrolladores que despliegan pipelines de superresolución en infraestructura Tenstorrent, ya que ofrece una alternativa cuantizada con métricas de fidelidad publicadas frente a otras compilaciones de la comunidad, y mantiene licencia MIT tanto en el modelo base como en la adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con condicionamiento visual precalculado; bundle Diffusers `KandinskyImageSRPipeline` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | bfp8 (`bfloat8_b`, TILE_LAYOUT) y bfp4 (`bfloat4_b`, TILE_LAYOUT); builds MLX-8bit, MLX-6bit y MLX-4bit en repos hermanos |
| Idiomas soportados | no disponible (modelo de imagen; el condicionamiento de texto es cero, sin entrada textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (TT-NN, layout TILE_LAYOUT); VAE `AutoencoderKL` de FLUX.1 incluido |
| Tamano del repo | 16,0 GB |
| Tamano del transformer | 4,260 GB (bfp8) / 2,293 GB (bfp4); 7,39 GiB en BF16 original |
| Hardware objetivo | Tenstorrent Blackhole y Wormhole (TT-NN) |
| Escalas soportadas | ×1 (resolución nativa), ×2 y ×4 |
| Pasos de difusión | 26 timesteps con modulación visual precalculada |

## Arquitectura y entrenamiento

El modelo base Kandinsky-ImageSR-2.0 es un Diffusion Transformer que opera como pipeline image-to-image de superresolución. El transformer incluye condicionamiento de texto cero precalculado y modulación visual para 26 timesteps, lo que elimina la necesidad de un codificador de texto en tiempo de inferencia y simplifica el grafo computacional. El bundle incorpora un VAE `AutoencoderKL` procedente de FLUX.1 para la codificación y decodificación latente.

Los builds de Xylolabs aplican cuantización post-entrenamiento con dos técnicas combinadas: Full-Hessian Block-OBS (Optimal Brain Surgeon por bloques con información de Hessiana completa) y Schur-CD (descomposición de Schur para corrección de errores de cuantización). El resultado son pesos en formato de bloque `bfloat8_b` y `bfloat4_b` compatibles con TT-NN, con idempotencia total en la rejilla de tiles, requisito para la ejecución correcta en la arquitectura de tiles de Tenstorrent. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Superresolución de imágenes con escalado ×1 (mejora de resolución nativa), ×2 y ×4.
- Control de "creatividad" en un rango de 0 a 8 por escala (nivel 4 por defecto), que ajusta el nivel de detalle sintetizado frente a la fidelidad al original.
- Procesamiento image-to-image mediante pipeline Diffusers (`KandinskyImageSRPipeline`).
- Ejecución en aceleradores Tenstorrent Blackhole y Wormhole mediante TT-NN con dtypes `bfloat8_b` y `bfloat4_b`.
- Integración con ComfyUI a través del nodo `kandinsky-imagesr` disponible en el registro de ComfyUI.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de entrada de texto (condicionamiento de texto cero).
- No dispone de modo thinking, visión general, audio ni otras modalidades distintas de la superresolución.

## Casos de uso

- Restauración de fotografías de archivo: el modelo aplica mejora ×1 sobre imágenes de resolución nativa con creatividad ajustable, permitiendo recuperar detalle en digitalizaciones históricas sin introducir artefactos excesivos cuando se usa un nivel bajo de creatividad.
- Escalado ×2 de material gráfico para impresión: con PSNR de 45,19 dB en el build bfp8, el resultado es adecuado para ampliar imágenes destinadas a formatos de impresión moderados manteniendo fidelidad cromática y estructural.
- Upscaling ×4 de miniaturas y assets web: el build bfp4 (2,293 GB) permite generar versiones de alta resolución en hardware Tenstorrent con menor huella de memoria, adecuado para pipelines por lotes donde el throughput prima sobre la fidelidad máxima.
- Preprocesado en pipelines de visión por computador: la superresolución previa mejora la detección y segmentación en imágenes de baja resolución (vigilancia, teledetección) antes de pasarlas a modelos downstream.
- Integración en flujos ComfyUI: mediante el nodo `kandinsky-imagesr`, el modelo se inserta en grafos de generación de imagen existentes para aplicar superresolución como etapa final del pipeline.
- Mejora de frames extraídos de vídeo: el modelo puede aplicarse frame a frame para tareas de superresolución de vídeo de baja cadencia, aunque para vídeo nativo el autor remite a Kandinsky 6.0 Video Super-Resolution.
- Despliegue en infraestructura Tenstorrent on-premise: organizaciones con aceleradores Blackhole o Wormhole pueden ejecutar el modelo sin GPU NVIDIA, usando los pesos bfp8/bfp4 con TT-NN.

## Benchmarks y rendimiento

Datos publicados por Xylolabs en la model card para el modelo base Kandinsky-ImageSR-2.0 y sus builds:

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---|---:|---:|---:|---:|---:|
| Xylolabs Tensix-bfp8 | Tenstorrent-Tensix | 4,260 | si | 0,001086 | 0,999790 | 45,19 | 0,99772 | 0,00077 |
| Xylolabs MLX-8bit | MLX | 4,244 | si | 0,001108 | 0,999783 | 45,35 | 0,99780 | 0,00075 |
| Xylolabs MLX-6bit | MLX | 3,261 | si | 0,003217 | 0,999417 | 40,38 | 0,99340 | 0,00223 |
| Xylolabs Tensix-bfp4 | Tenstorrent-Tensix | 2,293 | si | 0,040476 | 0,992907 | 30,94 | 0,95289 | 0,01575 |
| Xylolabs MLX-4bit | MLX | 2,278 | si | 0,029251 | 0,994928 | 32,01 | 0,96225 | 0,01246 |

Las comparaciones completas frente a checkpoints de la comunidad (`kandinskylab`, `Abiray`, `realrebelai`, `vanch007`, `typealias`), gráficas y condiciones de medición están en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio.

## Requisitos de hardware

- VRAM/memoria del acelerador: el transformer ocupa 4,260 GB (bfp8) o 2,293 GB (bfp4); el repo completo pesa 16,0 GB e incluye el VAE de FLUX.1 y ambos builds.
- Hardware objetivo: aceleradores Tenstorrent Blackhole y Wormhole. No se proporcionan requisitos para GPU NVIDIA en esta ficha; el modelo base dispone de builds separados para CUDA (BF16, GGUF Q8_0, INT8 ConvRot, W4A8 ConvRot) y Apple Silicon (MLX).
- No cabe en GPU de consumo en el sentido convencional porque los pesos están en formato TT-NN (`TILE_LAYOUT`) y requieren el stack de Tenstorrent; para GPU consumer debe usarse el modelo base o los builds GGUF/MLX.
- Opciones de despliegue: TT-NN con `ttnn.bfloat8_b` o `ttnn.bfloat4_b`; ComfyUI mediante el nodo `kandinsky-imagesr` (que descarga el BF16 en el primer uso); runtime `kandinsky-image-sr` 1.1.1 vía `pip`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparación con builds alternativos del mismo modelo base (misma tarea y categoría):

| Modelo | Formato | Tamano (GB) | PSNR (dB) | SSIM | LPIPS | Licencia |
|---|---|---:|---:|---:|---:|---|
| Xylolabs Tensix-bfp8 | Tenstorrent-Tensix | 4,260 | 45,19 | 0,99772 | 0,00077 | MIT |
| Xylolabs MLX-8bit | MLX | 4,244 | 45,35 | 0,99780 | 0,00075 | MIT |
| Xylolabs Tensix-bfp4 | Tenstorrent-Tensix | 2,293 | 30,94 | 0,95289 | 0,01575 | MIT |
| Xylolabs MLX-4bit | MLX | 2,278 | 32,01 | 0,96225 | 0,01246 | MIT |
| Kandinsky-ImageSR-2.0 (BF16) | Diffusers safetensors | 7,39 (transformer) | no disponible | no disponible | no disponible | MIT |

Frente a alternativas de la misma tarea de superresolución (Real-ESRGAN, SwinIR, StableSR) no se han publicado comparaciones en la información disponible. El autor referencia checkpoints de la comunidad (`Abiray`, `realrebelai`, `vanch007`, `typealias`) cuyos resultados detallados están en `BENCHMARKS.md`, pero no se incluyen en esta ficha.

## Limitaciones y advertencias

- El build bfp4 degrada notablemente la fidelidad: PSNR 30,94 dB frente a 45,19 dB del bfp8, con LPIPS 0,01575 frente a 0,00077. No es adecuado para aplicaciones que exijan máxima fidelidad.
- Los pesos están en formato TT-NN (`TILE_LAYOUT`) y solo se cargan en hardware Tenstorrent Blackhole o Wormhole; no son portables a GPU NVIDIA ni Apple Silicon sin usar los builds correspondientes.
- El condicionamiento de texto es cero, por lo que el modelo no acepta prompts ni instrucciones textuales; el control se limita al factor de escala y al nivel de creatividad (0-8).
- Riesgo de alucinación visual: el parámetro de creatividad por encima del nivel por defecto puede sintetizar detalle no presente en la imagen original, especialmente en el build bfp4.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre limitaciones idiomáticas o culturales del modelo base.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del VAE de FLUX.1 incluido, que pueden tener licencias independientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.
- No se han publicado requisitos de latencia ni throughput para hardware Tenstorrent en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Build MLX-8bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Build MLX-6bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Build MLX-4bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- GGUF Q8_0 del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Guía ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Sitio de KandinskyLab: https://kandinskylab.ai/
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Kandinsky 6.0 Video Super-Resolution (demo): https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Kandinsky 6.0 Video Super-Resolution (modelo): https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Kandinsky 6.0 Video Super-Resolution (GitHub): https://github.com/kandinskylab/kandinsky-video-sr
