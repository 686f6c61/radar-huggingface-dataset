# ussoewwin/CCSR-ConvRot-INT8-and-TensorRT-Engine

## Resumen

CCSR TensorRT RTX Acceleration Engine es un paquete de motores compilados y módulos auxiliares para CCSR (Creative Content Super-Resolution), un framework de superresolución de imágenes basado en difusión que combina una UNet controlada con ControlNet para sintetizar texturas fotorrealistas y detalles finos. Lo publica el usuario ussoewwin dentro del ecosistema ComfyUI, y no es un modelo entrenado desde cero: es una reempaquetado optimizado del checkpoint original en FP16 de CCSR.

El repositorio incluye un motor TensorRT-RTX fusionado (`ccsr_apply_f16io.rtxplan`, ~1,4 GB) que combina en un único plan compilado el ControlNet y la UNet denoising, más un archivo de pesos auxiliares (`ccsr_trt_aux.safetensors`, ~450 MB) con el AutoencoderKL FP16 y el codificador de condición. Con esta configuración se alcanzan unos 24 ms por paso frente a los ~113 ms del baseline PyTorch FP16, un aceleramiento de aproximadamente 4,7× en GPU RTX modernas, reduciendo también el VRAM ocupado (~2,2 GiB frente a ~3,8 GiB) y el tamaño de descarga (~1,85 GB frente a ~3,2 GB del checkpoint completo).

Su relevancia está en la inferencia en tiempo real de upscaling generativo dentro de ComfyUI: permite ejecutar un pipeline de difusión de superresolución en tiles de 512 px con un motor estático compilado para TensorRT-RTX 1.8.2.18, sin necesidad de cargar checkpoints completos. La licencia es Apache-2.0, heredada del proyecto original CCSR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor TensorRT-RTX fusionado: ControlNet + UNet de difusión controlada (CCSR) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | FP16 (entradas/salidas y pesos auxiliares); el plan TensorRT está compilado para el runtime RTX |
| Idiomas soportados | No aplica (procesamiento de imagen); no disponible en la ficha de HF |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rtxplan` (TensorRT-RTX serializado) + `ccsr_trt_aux.safetensors` (FP16) |
| Resolucion de tile | 512 px fija (tile latente 64×64) |
| Version de runtime | TensorRT-RTX 1.8.2.18 (obligatoria para el plan compilado) |
| Tamano del repo | 7,4 GB |
| Pipeline | image-to-image |
| Fallback de color | `adain`, `wavelet` o `none` |

## Arquitectura y entrenamiento

CCSR (Creative Content Super-Resolution) es un framework de difusión para superresolución que emplea una UNet controlada con un ControlNet como rama condicional. La inferencia denoising conduce un proceso de muestreo iterativo guiado por una imagen de baja resolución y una condición de escala, generando detalle fotorrealista. En este repositorio, tanto la ControlNet como la UNet se han exportado desde el checkpoint `real-world_ccsr-fp16.safetensors` a ONNX (opset 17) y luego compiladas con `trt.Builder.build_serialized_network` a un plan `.rtxplan` estático de forma fija (512 px de tile, latente 64×64).

El motor fusiona la parte de denoising en un solo plan, sincroniza la ejecución en el stream CUDA actual de PyTorch para evitar condiciones de carrera y deadlocks, y ejecuta cada paso con el plan densificado que garantiza el número exacto de pasos de difusión solicitado. No se documenta en la ficha el detalle del dataset de entrenamiento, número de tokens o proceso de RLHF/DPO del CCSR original; la información disponible corresponde a la inferencia optimizada, no al entrenamiento.

## Capacidades

- Superresolución generativa de imágenes (upscaling) mediante difusión con ControlNet.
- Tileado configurable (`tile_size` fijo a 512 px por el plan estático, `tile_stride` recomendado a 256 px para mezcla sin costuras).
- Correcciones de color post-upscale: `adain`, `wavelet` o `none`.
- Control exacto del número de pasos de difusión mediante schedule densificado.
- Integración con ComfyUI mediante nodos `Load CCSR Model (TensorRT)` y `CCSR Upscale (TRT)`.
- Carga automática de archivos auxiliares (`ccsr_trt_aux.safetensors`) junto al motor.
- No dispone de capacidades de texto, visión por comprensión ni tool calling: es exclusivamente un modelo de imagen a imagen.

## Casos de uso

- Restauración y ampliación de fotografías reales en producción: el modelo transforma imágenes largas con detalle sintetizado por difusión en tiles de 512 px con stride 256, consiguiendo transiciones suaves y tiempos por paso en el orden de 24 ms en RTX modernos.
- Generación de contenido en ComfyUI para artistas y creadores: al estar embebido en el nodo `CCSR Upscale (TRT)`, permite añadir un paso de superresolución a cualquier workflow existente sin salir del entorno.
- Upscaling de fotogramas de vídeo / keyframes: al alcanzar ~24 ms por paso en una RTX 4090/5090, es viable procesar secuencias de keyframes o frames muestreados con un presupuesto de latencia ajustado.
- Fabricación de texturas y mapas de detalle: utilizable en pipelines de creación de assets 2D donde se requiere añadir micro-detalle fotorrealista a imágenes base o mapas generados.
- Ampliación de imágenes para impresión o reconstrucción de portfolios: se puede integrar en un端起 de cesión por lotes con scripts de ComfyUI que invoquen el motor desde la API para ampliar colecciones de imágenes reales.
- Investigación sobre aceleración de difusión: el repositorio sirve como referencia reproducible para exportar CCSR a ONNX y compilar un plan TensorRT-RTX, útil para medir speedups en distintos runtimes o GPUs.
- Evaluación comparativa de engines TensorRT: gracias a la separación entre `.rtxplan` y pesos auxiliares, se pueden compilar variantes (por ejemplo, otro runtime o resolución) y comparar su latencia limpiamente.

## Benchmarks y rendimiento

| Modo de ejecucion | Archivos | VRAM (denoising) | Latencia (tile 512) | Aceleracion |
|---|---|---|---|---|
| CCSR stock FP16 PyTorch | Checkpoint completo (~3,2 GB) | ~3,8 GiB | ~113 ms/paso | 1,0× (base) |
| CCSR TensorRT RTX | Motor + auxiliares (~1,85 GB) | ~2,2 GiB | ~24 ms/paso | ~4,7× |

Mediciones declaradas por el autor sobre RTX 4090 / RTX 5090. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) ni métricas de calidad perceptual (PSNR, LPIPS) en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: ~2,2 GiB para la parte de denoising según el autor (más lo que consuma ComfyUI y el resto del pipeline).
- GPU recomendadas: NVIDIA RTX 4090 y RTX 5090 (mediciones publicadas); por debajo de esa gama solo cabe esperar cuando el usuario compile el plan para su arquitectura.
- Cabe en GPU de consumo: sí en RTX 4090/5090; para GPUs de consumo inferiores (4090 es "consumer" de gama alta) no hay datos publicados.
- Requisito de runtime: `tensorrt-rtx==1.8.2.18`; versiones distintas provocan error `Version tag does not match` al deserializar el engine.
- Opciones de despliegue: ComfyUI con el pack `ComfyUI-NunchakuFluxLoraStacker` (nodos `LoadCCSRModelTensorRT` y `CCSR_Upscale_TRT`); requie TensorRT-RTX runtime. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: ~24 ms/paso a tile 512; el número de pasos lo fija el usuario y un schedule densificado garantiza exactitud en el año de pasos solicitado.

## Comparativa con modelos similares

| Aspecto | CCSR TensorRT RTX Engine | CCSR PyTorch FP16 stock | Otros engines TensorRT-RTX para difusion |
|---|---|---|---|
| Formato | `.rtxplan` + safetensors FP16 | safetensors FP16 | planes compilados |
| Tamano de ficheros | ~1,85 GB | ~3,2 GB | variable, no disponible |
| VRAM (denoising) | ~2,2 GiB | ~3,8 GiB | variable, no disponible |
| Latencia/paso | ~24 ms | ~113 ms | variable, no disponible |
| Aceleracion | ~4,7× | 1× | variable, no disponible |
| Flexibilidad de tiles | fija a 512 px | configurable | variable |
| Licencia | Apache-2.0 | Apache-2.0 | variable |

No se dispone en la información proporcionada de otros engines TensorRT-RTX comparables con métricas publicadas. Para una comparación estricta con implementaciones alternativas de superresolución (Real-ESRGAN, Stable Diffusion Upscale, SUPIR, etc.) sería necesario buscar en fuentes externas.

## Limitaciones y advertencias

- El plan `.rtxplan` está compilado para TensorRT-RTX 1.8.2.18 y una forma estática (tile 512 px / latente 64×64). Cambiar la versión del runtime o la forma obliga a recompilar, si no, aparecen errores de deserialización.
- Un plan TensorRT-RTX suele estar ligado a la arquitectura GPU de destino (RTX); no se garantiza portabilidad a otras GPU o a datacenter (A100/H100) sin recompilar.
- No hay información sobre sesgos, dataset de entrenamiento, idioma ni proceso de condicionamiento; la evaluación sobre imágenes con contenido sensible no está documentada.
- Riesgo de alucinación perceptual: como cualquier modelo de difusión de superresolución, puede inventar detalles plausibles no presentes en la imagen original, lo que no es aceptable en contextos forenses o médicos.
- Restricción de uso comercial: licencia Apache-2.0, sin restricciones comerciales añadidas, pero atribuyendo a los autores originales de CCSR, Kijai y el pack ussoewwin.
- No tiene PSNR/LPIPS publicados; la mejor calidad depende de la elección de `steps`, `tile_stride` y `color_fix_type`.
- El pack ComfyUI y los nodos requeridos no forman parte del repo: la disponibilidad depende de ese proyecto externo.
- El repo pesa 7,4 GB; el usuario solo necesita descargar dos ficheros (~1,85 GB) para funcionar sin checkpoint completo.

## Enlaces

- Hugging Face: https://huggingface.co/ussoewwin/CCSR-ConvRot-INT8-and-TensorRT-Engine
- Repo de nodos ComfyUI: https://github.com/ussoewwin/ComfyUI-NunchakuFluxLoraStacker
- Implementación original CCSR: https://github.com/csslc/CCSR
- ComfyUI CCSR de Kijai: https://github.com/kijai/ComfyUI-CCSR
- Safetensors CCSR de Kijai: https://huggingface.co/Kijai/ccsr-safetensors
- Workflow de ejemplo (imagen): https://huggingface.co/ussoewwin/CCSR-TensorRT-Engine/resolve/main/png/ccsrtensor.png
