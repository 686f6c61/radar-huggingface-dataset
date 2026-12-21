# T8RIN/imagetoolbox-diffusion-models

## Resumen

Repositorio de modelos de difusion empaquetados en formato ONNX e INT8 para la aplicacion Android Image Toolbox (desarrollada por T8RIN). No es un modelo propio, sino una coleccion curada de checkpoints de terceros (principalmente derivados de Stable Diffusion 1.5 y SDXL) convertidos a ONNX y cuantizados a INT8 para su ejecucion en dispositivos moviles mediante ONNX Runtime.

El repositorio cubre tres tareas: generacion texto-a-imagen, imagen-a-imagen y outpainting/inpainting. Incluye modelos SD 1.5 populares (Realistic Vision 5.1, epiCRealism, DreamShaper 8, AbsoluteReality 1.8.1, Anything V5, ChilloutMix Ni, QteaMix Omega, CuteYukiMix), dos modelos SDXL (SDXL-Lightning 4-step y SDXL Inpainting 0.1) y los complementos PowerPaint v1 y v2.1 (BrushNet). El repositorio ocupa 17,4 GB en total, con archivos ZIP individuales que van de 743 MB a 3,67 GB.

Su relevancia es practica: permite ejecutar difusion de forma local en Android sin depender de servicios en la nube, con un formato de importacion sencillo (ZIP sin descomprimir) y cuantizacion INT8 que reduce el peso a la mitad aproximadamente respecto a FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (SD 1.5 y SDXL) con VAE y text encoder CLIP; PowerPaint v2.1 usa BrushNet como add-on |
| Parametros totales | No disponible (depende de cada checkpoint; SD 1.5 ~860M en UNet, SDXL ~2,6B en UNet) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion; ventana de prompt limitada por el text encoder CLIP, 77 tokens en SD 1.5) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | No disponible (prompts en ingles por el text encoder CLIP) |
| Licencia | No disponible en el repo; cada modelo mantiene su licencia original (ver model-sources.md) |
| Formato de pesos | ONNX (INT8), empaquetado en ZIP para importacion en la app |

## Arquitectura y entrenamiento

Cada modelo del repositorio es un checkpoint de difusion de terceros convertido a ONNX y cuantizado a INT8. Los SD 1.5 usan la arquitectura UNet clasica con text encoder CLIP ViT-L/14 y VAE; los SDXL emplean una UNet de mayor resolucion con dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG). PowerPaint v1 es un modelo SD 1.5 afinado para outpainting; PowerPaint v2.1 es un add-on BrushNet que se acopla a los siete modelos SD 1.5 del repositorio para inpainting/outpainting guiado por mascara.

No se proporcionan datos de entrenamiento propios: el repositorio no entrena modelos, solo los convierte y cuantiza. Los detalles de entrenamiento (tokens, dataset, RLHF/DPO) corresponden a cada modelo original y no estan documentados en este repo. La innovacion tecnica destacable es la cuantizacion INT8 para ONNX Runtime en Android, que permite cargar checkpoints de ~850 MB (SD 1.5) o ~3,67 GB (SDXL) en dispositivos moviles.

## Capacidades

- Generacion texto-a-imagen (pipeline `text-to-image`).
- Imagen-a-imagen con foto de referencia.
- Inpainting y outpainting mediante mascara (PowerPaint v1, PowerPaint v2.1 con BrushNet, SDXL Inpainting 0.1, Realistic Vision 5.1 Inpainting).
- SDXL-Lightning 4-step: generacion en 4 pasos de difusion, pensada para latencia baja en movil.
- Filtro NSFW opcional (NSFW ViT tiny 384 INT8) como descarga separada para la build Market.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues mas alla del prompt en ingles del text encoder.

## Casos de uso

- Generacion de imagenes en Android sin conexion: el usuario importa un ZIP INT8 y genera imagenes desde la app con ONNX Runtime, sin enviar prompts a la nube.
- Edicion fotografica local con inpainting: Realistic Vision 5.1 Inpainting o SDXL Inpainting 0.1 permiten borrar o reemplazar objetos en una foto usando una mascara.
- Outpainting para ampliar encuadres: PowerPaint v1 extiende una foto por los bordes, util para corregir recortes o crear fondos.
- Prototipado rapido en movil con SDXL-Lightning 4-step: al requerir solo 4 pasos, reduce el tiempo de generacion en GPUs moviles integradas.
- Estilizado de fotos personales: epiCRealism, DreamShaper 8 o AbsoluteReality 1.8.1 para imagen-a-imagen con prompts en ingles.
- Generacion de avatares o ilustracion anime: Anything V5, CuteYukiMix o QteaMix Omega estan afinados para ese estilo.
- Integracion en pipelines de edicion por lotes: los ZIP se pueden importar en la app y automatizar el procesado de imagenes con el flujo "Process images".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los SD 1.5 INT8 (~850 MB) requieren aproximadamente 1,5-2 GB de RAM en inferencia; los SDXL INT8 (~3,67 GB) requieren aproximadamente 5-6 GB. Los valores exactos no estan documentados en el repo.
- GPU recomendadas: disenado para GPUs integradas de Android (Adreno, Mali) via ONNX Runtime; en escritorio se puede ejecutar con ONNX Runtime en CPU o GPU, aunque no es el objetivo.
- Cabe en GPU consumer: si, los SD 1.5 INT8 caben en cualquier GPU con 4 GB o mas; los SDXL INT8 necesitan 8 GB o mas (RTX 3060, RTX 4060, RTX 4070).
- Opciones de despliegue: ONNX Runtime (Android y escritorio), importacion directa en la app Image Toolbox; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: no disponibles; SDXL-Lightning 4-step esta pensado para reducir pasos de difusion y por tanto latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T8RIN/imagetoolbox-diffusion-models (este repo) | SD 1.5 (~860M UNet) y SDXL (~2,6B UNet), INT8 | No aplica (CLIP 77 tokens en SD 1.5) | Sin benchmarks publicados | No disponible en el repo; hereda licencias originales | ONNX INT8 en ZIP, Android |
| Stable Diffusion 1.5 original | ~860M UNet | CLIP 77 tokens | Benchmarks publicos en FID/CLIP score | CreativeML OpenRAIL-M | PyTorch safetensors/ckpt |
| SDXL 1.0 original | ~2,6B UNet | CLIP 77 tokens x2 | Benchmarks publicos | CreativeML OpenRAIL++-M | PyTorch safetensors |
| SDXL-Lightning 4-step | ~2,6B UNet | CLIP 77 tokens x2 | 4 pasos de difusion | Apache 2.0 (segun el modelo original) | PyTorch y ONNX |

## Limitaciones y advertencias

- La licencia del repositorio no esta declarada; cada checkpoint conserva su licencia original (CreativeML OpenRAIL, Apache 2.0, etc.), lo que condiciona el uso comercial. Revisar model-sources.md antes de usar en produccion.
- Los prompts deben ir en ingles porque el text encoder es CLIP; no hay soporte multilingue documentado.
- La cuantizacion INT8 introduce perdida de calidad respecto a FP16; no se documenta el impacto cuantitativo.
- El repositorio no incluye benchmarks ni evaluaciones de calidad; no hay garantia de rendimiento frente a los modelos originales.
- Los modelos SD 1.5 y SDXL pueden generar contenido sesgado o inapropiado; el filtro NSFW es opcional y solo para la build Market.
- No hay garantia de que la app Android ejecute todos los modelos en todos los dispositivos; los requisitos de RAM para SDXL (~5-6 GB) excluyen muchos moviles de gama media.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/T8RIN/imagetoolbox-diffusion-models
- Repositorio de modelos auxiliares (upscaling, background removal, OCR): https://huggingface.co/T8RIN/imagetoolbox-models
- Fuentes y creditos de los modelos: https://huggingface.co/T8RIN/imagetoolbox-diffusion-models/blob/main/model-sources.md
- Filtro NSFW: https://huggingface.co/T8RIN/imagetoolbox-diffusion-models/resolve/main/diffusion/nsfw_vit_tiny_384_int8.onnx
