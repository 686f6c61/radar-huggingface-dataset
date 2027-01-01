# ussoewwin/CCSR-TensorRT-Engine

## Resumen

CCSR-TensorRT-Engine es un motor de ejecución compilado con NVIDIA TensorRT RTX para CCSR (Creative Content Super-Resolution), un framework de superresolución de imágenes basado en difusión que combina un UNet controlado con ControlNet para sintetizar texturas fotorrealistas y detalles finos. Lo publica el usuario ussoewwin en Hugging Face como repositorio de artefactos de despliegue, no como pesos de modelo entrenados desde cero.

El repositorio empaqueta dos ficheros: un motor TensorRT fusionado (`ccsr_apply_f16io.rtxplan`, ~1,4 GB) que integra ControlNet y UNet en un único grafo compilado a resolución fija de tile de 512 px (latente 64×64), y un safetensors auxiliar (`ccsr_trt_aux.safetensors`, ~450 MB) con el autoencoder VAE en FP16 y el codificador de condición. El objetivo es acelerar la inferencia en ComfyUI: según el autor, pasa de ~113 ms/paso en PyTorch FP16 a ~24 ms/paso, una mejora de ~4,7×, con un consumo de VRAM de ~2,2 GiB frente a ~3,8 GiB.

Su relevancia práctica es de despliegue: permite ejecutar upscaling generativo en tiempo casi real sobre GPUs RTX consumer, evitando descargar el checkpoint completo (~3,2 GB). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet controlado + ControlNet (difusión), compilado como motor TensorRT RTX fusionado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); resolución de tile fija de 512 px (latente 64×64) |
| Tipos de cuantizacion | FP16 (motor y módulos auxiliares); no se documentan otras precisiones |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | TensorRT `.rtxplan` (motor serializado) + `.safetensors` (VAE y codificador de condición) |

## Arquitectura y entrenamiento

CCSR es un framework de superresolución basado en difusión que emplea un UNet controlado junto con ControlNet para generar texturas y detalles fotorrealistas a partir de una imagen de baja resolución. El motor TensorRT RTX fusiona el cómputo de denoising de ControlNet y UNet en un único engine compilado con forma estática (tile de 512 px), ejecutándose de forma sincronizada sobre los streams CUDA de PyTorch para evitar condiciones de carrera y bloqueos.

El motor se exportó desde el checkpoint CCSR FP16 (`real-world_ccsr-fp16.safetensors`) mediante la ruta PyTorch `apply_model` → ONNX (opset 17) → `trt.Builder.build_serialized_network`, con la runtime `tensorrt-rtx` 1.8.2.18. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo CCSR original (paper de Liang et al.), no a este repositorio de despliegue.

## Capacidades

- Superresolución de imágenes generativa (image-to-image) con síntesis de texturas y detalles finos.
- Upscaling por tiles con solapamiento configurable (`tile_size` fijo en 512, `tile_stride` recomendado de 256 para mezcla sin costuras).
- Corrección de color configurable: `adain`, `wavelet` o `none`.
- Control del número de pasos de difusión mediante un schedule densificado que garantiza la ejecución exacta de los pasos solicitados.
- Integración nativa en ComfyUI mediante nodos `Load CCSR Model (TensorRT)` y `CCSR Upscale (TRT)`.
- Ejecución acelerada con TensorRT RTX sobre GPUs NVIDIA RTX.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo.

## Casos de uso

- Upscaling de imágenes en producción dentro de ComfyUI: el motor fusionado ejecuta el denoising a ~24 ms/paso en tile de 512 px, lo que permite procesar lotes de imágenes con latencia baja en flujos de trabajo ya existentes en ComfyUI.
- Restauración y mejora de fotografías de baja resolución: CCSR sintetiza texturas fotorrealistas, útil para ampliar capturas antiguas o imágenes comprimidas antes de su publicación.
- Ampliación de material gráfico para impresión o web: el upscaling por tiles con `tile_stride` de 256 permite escalar imágenes grandes sin costuras visibles, con corrección de color `adain` para mantener coherencia tonal.
- Prototipado rápido de pipelines de superresolución: al requerir solo ~1,85 GB de ficheros (motor + auxiliares) frente a ~3,2 GB del checkpoint completo, reduce el tiempo de descarga y el espacio en disco en entornos de desarrollo.
- Despliegue en estaciones de trabajo con GPU RTX consumer: el consumo de ~2,2 GiB de VRAM durante el denoising hace viable la ejecución en GPUs de gama alta consumer (RTX 4090, RTX 5090 según las mediciones del autor).
- Integración en aplicaciones de edición de imagen con requisitos de interactividad: la reducción de ~113 ms a ~24 ms por paso acerca el upscaling generativo a una experiencia casi en tiempo real en previsualizaciones.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en entorno NVIDIA RTX 4090 / RTX 5090):

| Modo de ejecucion | Ficheros requeridos | VRAM (denoising) | Latencia por paso (tile 512) | Aceleracion |
|---|---|---|---|---|
| CCSR stock (FP16 PyTorch) | Checkpoint completo (~3,2 GB) | ~3,8 GiB | ~113 ms/paso | 1,0× (base) |
| CCSR TensorRT RTX | Engine + auxiliares (~1,85 GB total) | ~2,2 GiB | ~24 ms/paso | ~4,7× |

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, LPIPS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,2 GiB durante el denoising con el motor TensorRT RTX (frente a ~3,8 GiB en PyTorch FP16).
- GPU recomendadas: NVIDIA RTX 4090 y RTX 5090 según las mediciones del autor; requiere GPU NVIDIA con soporte de TensorRT RTX.
- Cabe en GPU consumer: sí, en GPUs RTX compatibles con TensorRT RTX; no se especifican modelos inferiores.
- Opciones de despliegue: ComfyUI mediante el paquete de nodos `ComfyUI-NunchakuFluxLoraStacker` (nodos `LoadCCSRModelTensorRT` y `CCSR_Upscale_TRT`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un motor TensorRT de imagen).
- Latencia y throughput: ~24 ms por paso de denoising en tile de 512 px; el throughput total depende del número de pasos y del número de tiles de la imagen.
- Requisito de versión: runtime `tensorrt-rtx==1.8.2.18` fijada en `requirements.txt` del paquete de nodos; una versión distinta provoca error `Version tag does not match` al deserializar el engine.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion de tile | Aceleracion / latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CCSR-TensorRT-Engine (este repo) | Motor TensorRT RTX de CCSR | 512 px fija (latente 64×64) | ~24 ms/paso (~4,7× vs PyTorch FP16) | Apache-2.0 | Hugging Face + nodos ComfyUI |
| CCSR stock (FP16 PyTorch) | Checkpoint de difusion | configurable | ~113 ms/paso | Apache-2.0 | Checkpoint completo (~3,2 GB) |
| Kijai/ccsr-safetensors | Pesos CCSR para ComfyUI | configurable | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos frente a otros motores de superresolución (por ejemplo, Real-ESRGAN o SwinIR) en la información proporcionada.

## Limitaciones y advertencias

- El engine `.rtxplan` está ligado a la versión exacta de TensorRT-RTX con la que se serializó (1.8.2.18); cargarlo con otra versión falla en `deserializeCudaEngine` con `Version tag does not match`.
- La forma del motor es estática: el tile está fijado a 512 px (latente 64×64) y no admite otras resoluciones sin recompilar.
- Requiere GPU NVIDIA con soporte TensorRT RTX; no es ejecutable en CPU ni en GPUs de otros fabricantes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de calidad de imagen en la información disponible.
- El uso comercial está permitido por la licencia Apache-2.0, pero conviene verificar las licencias de los componentes originales (CCSR, kijai/ComfyUI-CCSR) y del paquete de nodos.
- Al ser un artefacto de despliegue y no un modelo entrenado, no se aplican consideraciones de idioma ni de contexto textual.

## Enlaces

- Hugging Face: https://huggingface.co/ussoewwin/CCSR-TensorRT-Engine
- Repositorio de nodos ComfyUI: https://github.com/ussoewwin/ComfyUI-NunchakuFluxLoraStacker
- Implementación original de CCSR: https://github.com/csslc/CCSR
- Nodos ComfyUI de CCSR (kijai): https://github.com/kijai/ComfyUI-CCSR
- Pesos CCSR para ComfyUI (kijai): https://huggingface.co/Kijai/ccsr-safetensors
- Imagen de ejemplo del flujo de trabajo: https://huggingface.co/ussoewwin/CCSR-TensorRT-Engine/resolve/main/png/ccsrtensor.png
