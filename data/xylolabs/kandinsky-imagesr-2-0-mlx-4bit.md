# Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit

## Resumen

Kandinsky-ImageSR-2.0-MLX-4bit es una cuantizacion de 4 bits del modelo de superresolucion Kandinsky-ImageSR-2.0, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo original, desarrollado por KandinskyLab, es un transformer de difusion (DiT) que realiza mejora a resolucion nativa (x1) y escalado x2 y x4 sobre imagenes, con un VAE FLUX.1 en disposicion NHWC y 26 pasos de tiempo precalculados con condicionamiento de texto cero.

Esta build concreta aplica una cuantizacion afina de 4 bits con `group_size=64` mediante el metodo Full-Hessian Block-OBS, reduciendo el peso del repositorio a 2,4 GB (frente a los 4,244 GB de la variante MLX-8bit). Conserva los 26 pasos de tiempo horneados y soporta los tres factores de escala (x1, x2, x4), lo que la hace atractiva para ejecutar superresolucion de imagenes localmente en Macs sin GPU dedicada.

La relevancia actual reside en que permite desplegar un modelo de superresolucion de alta fidelidad en hardware de consumo Apple Silicon mediante MLX, con una degradacion de calidad medible pero contenida (PSNR de 32,01 dB frente a 45,35 dB del 8 bits). La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con VAE FLUX.1 (NHWC), 26 pasos de tiempo horneados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | 4 bits afina, `group_size=64`, Full-Hessian Block-OBS |
| Idiomas soportados | no disponible (condicionamiento de texto cero, sin entrada textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 2,4 GB |
| Factores de escala | x1, x2, x4 |
| Modelo base | kandinskylab/Kandinsky-ImageSR-2.0 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de difusion que opera como pipeline de imagen a imagen. El transformer BF16 original ocupa 7,39 GiB en disco e incluye condicionamiento de texto cero precalculado y modulacion visual para los 26 pasos de tiempo. El VAE asociado es el de FLUX.1 en formato NHWC, empaquetado junto al transformer.

La cuantizacion aplicada por Xylolabs emplea el metodo Full-Hessian Block-OBS con granularidad de grupo de 64, orientado a MLX affine. Se preservan los 26 pasos de tiempo horneados que cubren los tres factores de escala. El control de "creatividad" del pipeline original va de 0 a 8 por escala, con valores por defecto de t = 0,05 en x1, 0,15 en x2 y 0,244 en x4. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO, dado que es un modelo generativo de imagen y no de lenguaje.

## Capacidades

- Superresolucion de imagenes con factores x1 (mejora a resolucion nativa), x2 y x4.
- Mejora de detalle y reduccion de artefactos en imagenes de baja calidad.
- Control de creatividad ajustable por escala (rango 0-8, por defecto 4).
- Procesamiento por tiles con solapamiento (25% de overlap en las mediciones).
- Ejecucion nativa en Apple Silicon mediante MLX.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de entrada de texto (condicionamiento cero).
- No soporta vision como entrada semantica ni audio.

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion: el modelo aplica mejora a resolucion nativa (x1) con control de creatividad bajo para preservar fidelidad, adecuado para archivos historicos digitalizados.
- Escalado x2 de imagenes para impresion: partiendo de capturas o fotos de resolucion media, se obtiene el doble de resolucion con un PSNR de 32 dB en la build de 4 bits, suficiente para visualizacion en pantalla y documentos.
- Escalado x4 de miniaturas o assets web: util para recuperar detalle en imagenes pequenas antes de reutilizarlas en interfaces, con la ventaja de ejecutarse localmente en un Mac.
- Pipeline de preprocesado en flujos de vision por computador: mejora de resolucion previa a tareas de deteccion o segmentacion cuando las imagenes de entrada son de baja calidad.
- Prototipado e investigacion en Mac: desarrolladores que trabajan en Apple Silicon pueden iterar sobre pipelines de superresolucion sin depender de GPU CUDA, gracias al formato MLX y al peso reducido de 2,4 GB.
- Integracion en aplicaciones de escritorio para macOS: al ocupar 2,4 GB y ejecutarse con MLX, puede embeberse en herramientas locales de edicion fotografica sin conexion a la nube.
- Generacion de variantes creativas controladas: el parametro de creatividad permite explorar reconstrucciones mas o menos fieles segun el caso, util en diseno grafico.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de la familia Xylolabs con metricas de reconstruccion. Los valores corresponden a las mediciones publicadas por el autor:

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Tensix-bfp8 | Tenstorrent-Tensix | 4,260 | si | 0,001086 | 0,999790 | 45,19 | 0,99772 | 0,00077 |
| MLX-8bit | MLX | 4,244 | si | 0,001108 | 0,999783 | 45,35 | 0,99780 | 0,00075 |
| MLX-6bit | MLX | 3,261 | si | 0,003217 | 0,999417 | 40,38 | 0,99340 | 0,00223 |
| Tensix-bfp4 | Tenstorrent-Tensix | 2,293 | si | 0,040476 | 0,992907 | 30,94 | 0,95289 | 0,01575 |
| **MLX-4bit** | **MLX** | **2,278** | **si** | **0,029251** | **0,994928** | **32,01** | **0,96225** | **0,01246** |

La build MLX-4bit supera a la Tensix-bfp4 en todas las metricas de calidad con un tamano practicamente identico. Frente a la MLX-8bit, la perdida es de aproximadamente 13,3 dB de PSNR y 0,0355 de SSIM.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 2,4 GB; se recomienda al menos 4-6 GB de memoria unificada libre para la inferencia con margen para tiles y VAE.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores) mediante MLX. No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en Macs de consumo con 8 GB de memoria unificada o superior, aunque 16 GB ofrece mayor holgura para imagenes grandes.
- Despliegue: MLX como framework principal; el pipeline upstream soporta PyTorch/CUDA con `kandinsky_image_sr`, y existe nodo de ComfyUI para el modelo base BF16 (no para esta build MLX).
- Latencia y throughput: la model card del modelo base reporta mediciones en H100 80 GB con entrada de 1024x1024, 25% de solapamiento y un tile por llamada, pero no se ofrecen cifras concretas de tiempo en la informacion disponible. Para esta build MLX no se publican latencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PSNR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-MLX-4bit | no disponible | no aplica | 32,01 dB | MIT | Hugging Face (MLX) |
| Kandinsky-ImageSR-2.0-MLX-8bit | no disponible | no aplica | 45,35 dB | MIT | Hugging Face (MLX) |
| Kandinsky-ImageSR-2.0 (BF16) | no disponible | no aplica | no disponible | MIT | Hugging Face, ComfyUI |
| Kandinsky-ImageSR-2.0-GGUF (Q8_0) | no disponible | no aplica | no disponible | MIT | Hugging Face |

Las alternativas de la misma familia permiten elegir entre maxima fidelidad (8 bits o BF16) y minimo consumo de memoria (4 bits). No se dispone de datos de modelos de superresolucion de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la calidad de reconstruccion de forma notable frente a 8 bits (PSNR de 32,01 frente a 45,35 dB), lo que puede producir artefactos en texturas finas y detalles de alta frecuencia.
- El modelo no acepta entrada de texto; el condicionamiento es cero, por lo que no admite instrucciones semanticas.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre su composicion.
- Riesgo de alucinacion visual: al ser un modelo generativo de difusion, puede inventar detalle inexistente en la imagen de entrada, especialmente con valores altos de creatividad.
- El procesamiento por tiles con solapamiento puede generar inconsistencias en las costuras si no se ajusta correctamente.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base y del VAE FLUX.1 subyacente antes de un uso comercial a gran escala.
- Esta build esta limitada a Apple Silicon con MLX; no es portable directamente a CUDA sin reconvertir los pesos.
- No se han publicado latencias ni throughput para esta variante cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Variante Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Web de KandinskyLab: https://kandinskylab.ai/
- Video superresolucion relacionada: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de video SR: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Repositorio de video SR: https://github.com/kandinskylab/kandinsky-video-sr
