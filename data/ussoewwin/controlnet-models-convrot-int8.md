# ussoewwin/ControlNet-models-ConvRot-INT8

## Resumen

ControlNet-models-ConvRot-INT8 es una coleccion de pesos de ControlNet cuantizados a INT8 mediante la tecnica ConvRot, publicada por el usuario ussoewwin. No se trata de un modelo generativo autonomo, sino de un paquete de adaptadores de condicionamiento para diversos modelos de difusion: SD1.5, SDXL, Illustrious-XL, FLUX.1-dev, Qwen-Image y Qwen-Image-2512. El repositorio agrupa 15 ficheros safetensors con un total de 53,5 GB, cada uno correspondiente a un ControlNet especifico de su modelo base.

El problema que resuelve es el coste de memoria de los ControlNet: estos adaptadores anaden un codificador de control paralelo al UNet o al transformer de difusion, y en precision FP16 pueden ocupar varios gigabytes. La cuantizacion ConvRot INT8 reduce el peso de cada fichero a entre 411 MB y 2,7 GB, lo que facilita su carga en GPUs de consumo y su uso conjunto con el modelo base en ComfyUI.

La relevancia actual radica en la diversidad de arquitecturas cubiertas, incluyendo modelos recientes como FLUX.1-dev y la familia Qwen-Image, y en que el autor publica el framework de cuantizacion (HSWQ) y un loader especifico para ComfyUI. Es un recurso practico para flujos de trabajo de imagen controlada, no un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores ControlNet (codificador de control paralelo) sobre UNet (SD1.5, SDXL, Illustrious-XL) o transformer de difusion (FLUX.1-dev, Qwen-Image) |
| Parametros totales | No disponible (depende de cada fichero; no se declaran recuentos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | INT8 con tecnica ConvRot (HSWQ); solo se publican pesos INT8 |
| Idiomas soportados | No disponible (los prompts dependen del modelo base; el text encoder no se incluye) |
| Licencia | other (mezcla: OpenRAIL++-M, Apache-2.0, CreativeML Open RAIL-M, Fair AI, no comercial para FLUX.1-dev) |
| Formato de pesos | safetensors (INT8 ConvRot) |

## Arquitectura y entrenamiento

Cada fichero es un ControlNet independiente que replica la estructura del bloque de control del modelo base correspondiente. En SD1.5 y SDXL se trata de un codificador convolucional paralelo al UNet que inyecta mapas de condicion (Canny, profundidad, pose, lineart, etc.) en las capas intermedias mediante conexiones de suma. En FLUX.1-dev y Qwen-Image el adaptador se acopla a un transformer de difusion con atencion por bloques, y las condiciones soportadas incluyen Canny, profundidad, pose, desenfoque, escala de grises, bordes suaves y baja calidad (en el caso de FLUX) o Canny, HED, profundidad, pose, MLSD, scribble, gris e inpainting (en Qwen-Image-2512).

No se documenta el proceso de entrenamiento de los ControlNet originales en esta model card; el autor solo publica la cuantizacion. La innovacion tecnica es ConvRot, un esquema de cuantizacion INT8 post-entrenamiento con rotacion de pesos y escalado ponderado por sensibilidad (HSWQ, Hybrid-Sensitivity-Weighted Quantization), que busca preservar la precision de las capas mas sensibles del adaptador. No se aportan datos sobre el dataset de calibracion, el numero de muestras ni la perdida de calidad medida respecto a los pesos originales en FP16.

## Capacidades

- Condicionamiento de imagen a imagen mediante mapas de control: Canny, lineart, profundidad, pose (OpenPose), estructura, scribble, soft edge, normal, segmentacion, tile e inpainting.
- Generacion texto-a-imagen guiada por estructura en los modelos base compatibles (SD1.5, SDXL, Illustrious-XL, FLUX.1-dev, Qwen-Image, Qwen-Image-2512).
- Inpainting y edicion de imagen: variantes especificas para SD1.5, SDXL (union pro max), Qwen-Image y Qwen-Image-2512.
- Superresolucion y mejora de detalle mediante el ControlNet tile de SD1.5.
- Condicionamiento de identidad facial con InstantID para SDXL (dos ficheros: el ControlNet y el modulo de difusion de InstantID).
- Recoloreado e iluminacion con la variante ioclab para SD1.5.
- Instruccion imagen-a-imagen (Instruct Pix2Pix) y content shuffle en SD1.5.
- Compatibilidad con ComfyUI mediante el loader HSWQ del autor.
- No incluye capacidades de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Postproduccion fotografica con control de profundidad: cargar `control_v11f1p_sd15_depth` junto a un modelo SD1.5 para regenerar una escena manteniendo la geometria 3D original; el fichero de 607 MB cabe en GPUs de 8 GB junto al UNet.
- Entrenamiento y prototipado de pipelines de imagen controlada: usar `controlnet-union-pro-max-sdxl-1.0` para cubrir once condiciones distintas con un solo adaptador de 1,4 GB, reduciendo el numero de ficheros a gestionar en produccion.
- Generacion de ilustracion con lineart sobre Illustrious-XL: los dos ficheros `CN-anytest4_illustrious2_A/B` permiten condicionar por lineart y estructura en flujos de anime, con 1,4 GB por variante.
- Edicion de imagen por instrucciones con SD1.5: `control_v11e_sd15_ip2p` permite modificar una imagen existente siguiendo una instruccion textual, util para retoque rapido en herramientas internas.
- Inpainting de alta resolucion con Qwen-Image: `Qwen-Image-ControlNet-Inpainting` (2,1 GB) y `Qwen-Image-2512-Fun-Controlnet-Union` (1,7 GB) cubren relleno de regiones y edicion con mascara en pipelines de restauracion.
- Control estructural en FLUX.1-dev: `FLUX.1-dev-ControlNet-Union-Pro-2.0` (2,7 GB) permite anadir Canny, profundidad o pose a generaciones con FLUX.1-dev, util para diseno de producto y arquitectura.
- Superresolucion y mejora de detalle en lotes: `control_v11f1e_sd15_tile` (607 MB) aplicado sobre imagenes de baja resolucion para aumentar detalle sin cambiar la composicion.
- Transferencia de identidad en retratos: `control_instant_id_sdxl` junto al modulo de difusion de InstantID para generar retratos consistentes de una misma persona en distintos estilos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de FID, SSIM, LPIPS ni comparaciones de calidad entre los pesos INT8 y los originales en FP16.

## Requisitos de hardware

- VRAM estimada para el adaptador: entre 0,4 GB (recolor SD1.5) y 2,7 GB (FLUX.1-dev Union Pro 2.0), a los que se suma el modelo base (SD1.5 ~2-4 GB en FP16, SDXL ~6-7 GB, FLUX.1-dev ~12-24 GB segun cuantizacion).
- GPU recomendadas: RTX 3060 12 GB o superior para SD1.5 y SDXL con ControlNet; RTX 4090 24 GB o A100/H100 para FLUX.1-dev y Qwen-Image con ControlNet.
- Cabe en GPU de consumo: si, los adaptadores SD1.5 (607 MB) y SDXL (1,4 GB) caben en GPUs de 8-12 GB junto al modelo base; FLUX.1-dev y Qwen-Image requieren 16-24 GB o cuantizacion adicional del modelo base.
- Opciones de despliegue: ComfyUI con el loader HSWQ del autor (ComfyUI-HSWQ-Loader-and-Tools); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Condiciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ControlNet-models-ConvRot-INT8 (este) | No disponible | No aplica | Multiples por fichero | Mixta (other) | Hugging Face, 15 ficheros |
| lllyasviel/ControlNet-v1-1 (original) | No disponible | No aplica | Una por fichero | CreativeML Open RAIL-M | Hugging Face, FP16 |
| xinsir/controlnet-union-sdxl-1.0 (original) | No disponible | No aplica | 11 condiciones | Apache-2.0 | Hugging Face, FP16 |
| Shakker-Labs/FLUX.1-dev-ControlNet-Union-Pro-2.0 (original) | No disponible | No aplica | 7 condiciones | No comercial | Hugging Face, FP16 |

La diferencia principal frente a los originales es el tamano (INT8 frente a FP16, aproximadamente la mitad) y la necesidad de un loader especifico para ComfyUI. No se dispone de datos de calidad comparativa.

## Limitaciones y advertencias

- La licencia es "other" y cada fichero hereda la licencia de su modelo base: FLUX.1-dev-ControlNet-Union-Pro-2.0 es no comercial; los ficheros SD1.5 y SDXL usan OpenRAIL/CreativeML; Qwen-Image usa Apache-2.0. Verificar la licencia por fichero antes de uso comercial.
- La cuantizacion INT8 puede introducir degradacion de calidad respecto a los pesos FP16 originales; no se publican metricas que la cuantifiquen.
- Requiere el loader HSWQ especifico para ComfyUI; no es compatible directamente con los nodos ControlNet estandar de ComfyUI ni con Automatic1111 sin conversion.
- No incluye text encoder ni UNet: es necesario descargar por separado el modelo base y el VAE correspondiente.
- El repositorio tiene 0 descargas y 3 likes, por lo que no hay validacion de la comunidad ni informes de errores.
- Riesgo de alucinacion visual: los ControlNet pueden generar estructuras incoherentes si el mapa de control es ruidoso o de baja resolucion.
- No se documentan sesgos del dataset de entrenamiento de los ControlNet originales.
- El autor no publica informacion sobre el dataset de calibracion de la cuantizacion ni sobre reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ussoewwin/ControlNet-models-ConvRot-INT8
- Framework de cuantizacion HSWQ: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Loader ComfyUI HSWQ: https://github.com/ussoewwin/ComfyUI-HSWQ-Loader-and-Tools
- Illustrious-XL Anytest v4 (2vXpSwA7/iroiro-lora): https://huggingface.co/2vXpSwA7/iroiro-lora
- xinsir/controlnet-union-sdxl-1.0: https://huggingface.co/xinsir/controlnet-union-sdxl-1.0
- Shakker-Labs/FLUX.1-dev-ControlNet-Union-Pro-2.0: https://huggingface.co/Shakker-Labs/FLUX.1-dev-ControlNet-Union-Pro-2.0
- alibaba-pai/Qwen-Image-2512-Fun-Controlnet-Union: https://huggingface.co/alibaba-pai/Qwen-Image-2512-Fun-Controlnet-Union
- InstantX/Qwen-Image-ControlNet-Inpainting: https://huggingface.co/InstantX/Qwen-Image-ControlNet-Inpainting
- lllyasviel/ControlNet-v1-1: https://huggingface.co/lllyasviel/ControlNet-v1-1
- ioclab/control_v1p_sd15_brightness: https://huggingface.co/ioclab/control_v1p_sd15_brightness
- InstantX/InstantID: https://huggingface.co/InstantX/InstantID
