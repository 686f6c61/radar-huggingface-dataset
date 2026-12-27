# Xylolabs/Kandinsky-ImageSR-2.0-NVFP4

## Resumen
Kandinsky-ImageSR-2.0-NVFP4 es una cuantizacion de la familia Kandinsky ImageSR 2.0 realizada por Xylolabs y distribuida en el Hub de Hugging Face. El modelo original esta desarrollado por KandinskyLab y resuelve tareas de mejora y superresolucion de imagen: permite reescalado nativo (x1), x2 y x4 sobre imagenes de entrada. El empaquetado cuantizado pesa 2,4 GB en el repositorio, con 2.238.631.576 parametros de pesos completos segun los metadatos del Hub.

Se trata de una arquitectura de difusion basada en un transformer (DiT) que incorpora condicionamiento de texto cero precalculado y modulacion visual para 26 pasos temporales, con un VAE de FLUX.1 incluido. Frente al transformer BF16 original, que ocupa 7,39 GiB en disco, esta version almacena los pesos en formato NVFP4 (compressed-tensors) y mantiene todos los valores temporales precalculados, lo que reduce el espacio a unos 2,278 GB.

Su relevancia actual radica en que permite ejecutar superresolucion x4 sobre imagenes de tamaño moderado en GPUs de gama profesional sin sacrificar demasiada calidad: la variante W4A16 publicada alcanza 32,41 dB de PSNR y 0,96370 de SSIM en las metricas del autor. La licencia MIT facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con condicionamiento cero y modulacion visual para 26 timesteps; VAE de FLUX.1 incluido |
| Parametros totales | 2.238.631.576 (pesos completos segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen) |
| Tipos de cuantizacion | NVFP4 en formato compressed-tensors; variantes evaluadas W4A16 y W4A4 |
| Idiomas soportados | No disponible (modelo de imagen-to-image, sin condicionamiento de texto) |
| Licencia | MIT |
| Formato de pesos | Safetensors (compressed-tensors NVFP4); tambien hay builds GGUF, MLX 8/6/4-bit y Tenstorrent-Tensix |

## Arquitectura y entrenamiento
Kandinsky ImageSR 2.0 emplea un transformer de difusion (DiT) con precondicionamiento de texto cero y modulacion visual fija para 26 pasos temporales, disenado para realizar superresolucion nativa (x1) y hasta x4 sin prompt textual. El paquete incluye el VAE de FLUX.1 como codificador/decodificador de imagenes. La variante NVFP4 cuantiza el transformer a 4 bits en el formato compressed-tensors de NVIDIA, manteniendo el computo por capa en BF16 (W4A16) o en 4 bits (W4A4); el autor publica metricas para ambas.

No se dispone de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni sobre el uso de RLHF/DPO, ya que la model card solo describe el empaquetado cuantizado y hace referencia a la model card upstream de kandinskylab/Kandinsky-ImageSR-2.0. Como innovaciones destacables en este empaquetado se incluye el cargador propio `kandinsky_nvfp4_loader`, que mantiene los pesos empaquetados en memoria GPU y realiza el computo por capa en BF16, dado que diffusers no lee directamente el formato compressed-tensors.

## Capacidades
- Superresolucion de imagen con factores x1 (mejora a resolucion nativa), x2 y x4.
- Mejora de detalle y calidad de imagenes sin necesidad de prompt textual.
- Condicionamiento visual mediante modulacion para 26 pasos temporales precalculados.
- Integracion en pipelines de diffusion (`diffusers:KandinskyImageSRPipeline`) mediante cargador propio.
- Soporte de ejecucion en ComfyUI a traves del nodo de la comunidad (`kandinsky-imagesr`).
- No dispone de capacidades de generacion de texto, razonamiento, tool calling ni agentes.
- Sin soporte multilingue relevante (no hay entrada de texto).

## Casos de uso
- Restauracion y mejora de fotografias digitales: el modelo permite aplicar x1 para corregir artefactos y recuperar detalle en imagenes de origen sin ampliarlas, usando los 26 timesteps precalculados.
- Ampliacion x2 o x4 de imagenes de producto para comercio electronico: el modelo genera versiones de mayor resolucion manteniendo consistencia visual, adecuado para catalogos que necesitan miniaturas y vistas detalladas.
- Preparacion de imagenes para impresion o displays de alta densidad: la superresolucion x4 permite obtener salidas de mayor resolucion sin reentrenar modelos especificos.
- Pipelines de postprocesado en lotes: puede integrarse en scripts con el cargador `load_nvfp4_pipeline` para procesar varias imagenes por pasada, como demuestra el autor con cuatro imagenes en una H200 con hasta 6,9 GB de memoria.
- Mejora previa a modelos de vision: como paso de preprocesado para alimentar modelos de deteccion, segmentacion o reconocimiento con imagenes de mayor calidad.
- Prototipado en entornos ComfyUI: mediante el nodo `kandinsky-imagesr` es posible construir flujos de trabajo visuales de superresolucion en produccion creativa.
- Generacion de activos visuales para videojuegos o interfaces: ampliacion de texturas o assets 2D con factor x4 antes de su integracion.

## Benchmarks y rendimiento
Metricas publicadas por el autor para las dos variantes NVFP4 (W4A16 y W4A4) frente a la cuantizacion W4A16 de referencia:

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | NVFP4 | 2,278 | si | 0,027288 | 0,995242 | 32,41 | 0,96370 | 0,01202 |
| Xylolabs NVFP4-W4A4 | NVFP4 | 2,278 | si | 0,089959 | 0,983936 | 28,18 | 0,91985 | 0,02588 |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a este modelo) en la informacion disponible. El autor remite a `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio para comparaciones completas con otros formatos.

## Requisitos de hardware
- VRAM estimada: el autor reporta hasta 6,9 GB en una H200 al procesar cuatro imagenes (una de 320 x 208 ampliada x2 y otras tres de tamano similar). El transformer empaquetado ocupa 2,278 GB en disco.
- GPU recomendadas: H200 es la referencia reportada por el autor; comparte requisitos de cuantizacion NVFP4 con GPUs NVIDIA de arquitectura reciente. No se especifican oficialmente otras GPUs.
- Compatibilidad con GPU de consumo: no confirmada oficialmente; el formato NVFP4 y el cargador propio limitan la ejecucion a GPUs con soporte adecuado. Como alternativa, existen builds GGUF y MLX 8/6/4-bit para otros entornos.
- Opciones de despliegue: cargador `kandinsky_nvfp4_loader` con `diffusers` (el formato compressed-tensors no se lee directamente con diffusers), ComfyUI mediante el nodo `kandinsky-imagesr`, y en el ecosistema upstream existen variantes GGUF, INT8 ConvRot y W4A8 ConvRot.
- Latencia y throughput: no disponibles para esta variante NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tipo | Rendimiento o calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Kandinsky-ImageSR-2.0-NVFP4 | 2.238.631.576 | Modelo de imagen-to-image | PSNR 32,41 / SSIM 0,96370 (W4A16) | MIT | Hugging Face (NVFP4, 2,4 GB) |
| Xylolabs Kandinsky-ImageSR-2.0-GGUF | No disponible | Modelo de imagen-to-image | No disponible en esta ficha | MIT (heredada) | Hugging Face (GGUF) |
| Xylolabs Kandinsky-ImageSR-2.0-MLX-8bit | No disponible | Modelo de imagen-to-image | No disponible en esta ficha | MIT (heredada) | Hugging Face (MLX) |
| Xylolabs Kandinsky-ImageSR-2.0-Tenstorrent-Tensix | No disponible | Modelo de imagen-to-image | No disponible en esta ficha | MIT (heredada) | Hugging Face (Tenstorrent) |

No se dispone en la informacion proporcionada de modelos de superresolucion alternativos de terceros con los que comparar metricas oficiales.

## Limitaciones y advertencias
- La cuantizacion introduce degradacion de calidad: en W4A4 el PSNR baja a 28,18 dB frente a 32,41 dB en W4A16, y el LPIPS se duplica aproximadamente.
- diffusers no lee directamente el formato compressed-tensors del transformer, por lo que es obligatorio usar el cargador propio incluido en el repositorio o el nodo de ComfyUI.
- El proyecto esta marcado como no afiliado a Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole se citan en el aviso del autor.
- No se han publicado datos sobre sesgos del modelo, idiomas de condicionamiento ni riesgos de alucinacion en imagenes (posibles artefactos generados al ampliar).
- La cuantizacion NVFP4 esta orientada a GPUs NVIDIA recientes; la ejecucion en hardware de consumo no esta verificada oficialmente.
- Dado que el modelo no acepta prompts textuales, no se dispone de control semantico sobre la salida (por ejemplo, para restringir categorias de contenido).
- Las licencias MIT permiten uso comercial, pero debe verificarse la licencia del modelo base kandinskylab/Kandinsky-ImageSR-2.0 en su model card original.
- El repositorio apenas cuenta con 139 descargas y 0 likes en el momento de la consulta, lo que indica bajo nivel de auditoria comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Repositorio del cargador y runtime: https://github.com/kandinskylab/kandinsky-image-sr
- README de Xylolabs (imagenes de comparativa): https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4/blob/main/BENCHMARKS.md y `accuracy-by-size.csv`
- Variante GGUF de Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Demo upstream: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GGUF upstream: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot upstream: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot upstream: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Guia ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Web de KandinskyLab: https://kandinskylab.ai/
- Superresolucion de video relacionada: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Modelo de video: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Repositorio de video: https://github.com/kandinskylab/kandinsky-video-sr
