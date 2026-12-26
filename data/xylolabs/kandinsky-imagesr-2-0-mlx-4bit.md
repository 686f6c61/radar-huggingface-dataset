# Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit

## Resumen

Kandinsky-ImageSR-2.0-MLX-4bit es una cuantizacion en 4 bits del modelo de superresolucion Kandinsky-ImageSR-2.0 de KandinskyLab, empaquetada en formato MLX (group_size=64) por Xylolabs para su ejecucion en Apple Silicon. El modelo resuelve tareas de mejora de imagen a resolucion nativa (x1) y reescalado x2 y x4 mediante un transformer de difusion (DiT) con 26 pasos temporales precalculados y un VAE FLUX.1 en formato NHWC.

La relevancia de esta variante concreta radica en el ahorro de memoria: el transformer original en BF16 ocupa 7,39 GiB en disco, mientras que esta version MLX de 4 bits reduce el repositorio a 2,4 GB (2,278 GB segun la tabla de precisiones del autor), lo que permite ejecutar el pipeline en equipos Apple con memoria unificada modesta. El coste de esa compresion es una caida medible de calidad frente a las variantes de 6 y 8 bits del mismo autor.

El modelo es una adaptacion de inferencia, no un entrenamiento nuevo: hereda la arquitectura, los pesos y la licencia MIT del modelo base kandinskylab/Kandinsky-ImageSR-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con 26 pasos temporales precalculados, acondicionamiento de texto cero precomputado y modulacion visual; VAE FLUX.1 en NHWC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen a imagen, no de texto) |
| Tipos de cuantizacion | MLX affine de 4 bits con group_size=64 |
| Idiomas soportados | no disponible (modelo de imagen; el acondicionamiento de texto es cero precomputado) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx); existen variantes GGUF, NVFP4 y Tenstorrent-Tensix publicadas por el mismo autor |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion orientado a superresolucion de imagenes que opera en tres escalas: x1 (mejora a resolucion nativa), x2 y x4. Incluye 26 pasos temporales ya calculados, acondicionamiento de texto cero precomputado y modulacion visual, de modo que la inferencia no requiere un codificador de texto en tiempo de ejecucion. El VAE es el de FLUX.1, dispuesto en formato NHWC, y el transformer en BF16 del modelo original ocupa 7,39 GiB en disco.

La variante aqui descrita aplica cuantizacion affine de 4 bits con group_size=64 sobre el transformer en MLX, conservando los 26 pasos temporales y las tres escalas x1, x2 y x4, asi como el VAE incluido. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes empleados, ni sobre si hubo etapas de ajuste con preferencias (RLHF/DPO), ya que la model card no los detalla. Tampoco se documentan innovaciones de entrenamiento propias de esta adaptacion: es una conversion de precision, no un reentrenamiento.

## Capacidades

- Superresolucion de imagen con factores x1, x2 y x4.
- Mejora a resolucion nativa (x1) con control de "creatividad" mediante el parametro `upscale_factor` y `creativity` (rango 0-8, valor por defecto 4).
- Generacion de imagen a imagen (pipeline image-to-image).
- Ejecucion nativa en Apple Silicon mediante la libreria MLX.
- Distribucion como bundle de Diffusers con VAE FLUX.1 incluido en NHWC.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente: es exclusivamente un modelo de imagen.
- No se documenta soporte multilingue ni de audio.

## Casos de uso

- Restauracion de archivo fotografico en local: el modelo permite aplicar x1 o x2 a escaneos de baja resolucion directamente en un Mac, sin enviar imagenes a servicios externos, gracias a sus 2,4 GB de repositorio y a la ejecucion en MLX.
- Ampliacion de miniaturas para catalogos de comercio electronico: con x4 y un nivel de creatividad moderado se obtienen versiones ampliadas de imagenes de producto para fichas web, ajustando el parametro de creatividad para no alterar detalles del producto.
- Preparacion de material para impresion a pequena escala: el reescalado x2 y x4 sobre ilustraciones y graficos permite alcanzar resoluciones de salida superiores partiendo de originales pequenos.
- Integracion en flujos de edicion sobre macOS: al ser un bundle de Diffusers en MLX, puede invocarse desde scripts Python locales en un pipeline de procesado por lotes de imagenes.
- Prototipado de pipelines de mejora de imagen en investigacion: la disponibilidad de variantes de 4, 6 y 8 bits del mismo modelo permite medir la degradacion introducida por la cuantizacion frente al BF16 original con las mismas entradas.
- Evaluacion comparativa de formatos de cuantizacion: el autor publica ademas variantes GGUF, NVFP4 y Tenstorrent-Tensix, lo que facilita comparar precision y tamano entre backends con el mismo modelo base.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a metricas de reconstruccion del propio autor sobre las tres variantes MLX. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, por tratarse de un modelo de imagen.

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | MLX | 4,244 | si | 0,001108 | 0,999783 | 45,35 | 0,99780 | 0,00075 |
| Xylolabs MLX-6bit | MLX | 3,261 | si | 0,003217 | 0,999417 | 40,38 | 0,99340 | 0,00223 |
| Xylolabs MLX-4bit | MLX | 2,278 | si | 0,029251 | 0,994928 | 32,01 | 0,96225 | 0,01246 |

La variante de 4 bits reduce el tamano un 30 % respecto a la de 6 bits y un 46 % respecto a la de 8 bits, pero pierde 13,34 dB de PSNR frente a la de 8 bits y 8,37 dB frente a la de 6 bits, con un LPIPS 16,6 veces mayor que la de 8 bits.

## Requisitos de hardware

- El repositorio ocupa 2,4 GB en disco; la tabla del autor indica 2,278 GB para la variante de 4 bits.
- Requiere Apple Silicon: la libreria MLX solo se ejecuta en chips de Apple (memoria unificada), no en GPU NVIDIA o AMD.
- La memoria necesaria en inferencia no esta publicada; como referencia, el transformer BF16 original ocupa 7,39 GiB y esta variante reduce los pesos del transformer aproximadamente a un cuarto, por lo que deberia caber en equipos con 8-16 GB de memoria unificada, aunque el dato no esta confirmado por el autor.
- No cabe en GPU consumer NVIDIA mediante este formato; para esas GPU existen las variantes GGUF y NVFP4 del mismo autor.
- Opciones de despliegue: MLX (libreria nativa del repositorio) mediante `snapshot_download` de huggingface_hub; el modelo base dispone de nodo de ComfyUI y runtime PyTorch `kandinsky-image-sr`, pero no se documenta que esas rutas soporten esta conversion MLX concreta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Tamano (GB) | Escalas | PSNR (dB) | SSIM | LPIPS | Licencia |
|---|---|---:|---|---:|---:|---:|---|
| Xylolabs MLX-4bit (este) | MLX | 2,278 | x1/x2/x4 | 32,01 | 0,96225 | 0,01246 | MIT |
| Xylolabs MLX-6bit | MLX | 3,261 | x1/x2/x4 | 40,38 | 0,99340 | 0,00223 | MIT |
| Xylolabs MLX-8bit | MLX | 4,244 | x1/x2/x4 | 45,35 | 0,99780 | 0,00075 | MIT |
| Kandinsky-ImageSR-2.0 BF16 (base) | Diffusers/safetensors | 7,39 (transformer) | x1/x2/x4 | no disponible | no disponible | no disponible | MIT |
| Xylolabs GGUF / NVFP4 | GGUF / NVFP4 | no disponible | x1/x2/x4 | no disponible | no disponible | no disponible | MIT |

Todas las variantes comparten el mismo modelo base y licencia; la eleccion entre ellas depende de la memoria disponible y de la tolerancia a la perdida de fidelidad.

## Limitaciones y advertencias

- Perdida de calidad notable: el PSNR de 32,01 dB y el LPIPS de 0,01246 son sensiblemente peores que los de las variantes de 6 y 8 bits, por lo que no es recomendable para trabajos donde la fidelidad al original sea critica.
- Exclusivo de Apple Silicon: no puede ejecutarse en GPU NVIDIA, AMD o en CPU convencional con esta libreria.
- Riesgo de artefactos y alucinacion visual: al ser un modelo de difusion con parametro de creatividad ajustable (0-8), valores altos pueden inventar detalle inexistente en la imagen de entrada.
- Sesgos: no se documentan analisis de sesgos en la model card; al derivar de un modelo de difusion entrenado con datos no descritos, pueden heredarse sesgos de ese corpus.
- Sin idiomas ni contexto de texto aplicables: es un modelo puramente de imagen con acondicionamiento de texto cero precomputado.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero conviene verificar las condiciones de las dependencias (FLUX.1 VAE y libreria MLX) en produccion.
- No hay datos publicados de latencia, throughput ni consumo de memoria en inferencia.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion comunitaria amplia de su funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Variante GGUF: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Benchmark detallado: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit/blob/main/BENCHMARKS.md
- Tabla de precision por tamano: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit/blob/main/accuracy-by-size.csv
- Web de KandinskyLab: https://kandinskylab.ai/
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GGUF oficial del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Nodo de ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Repositorio de Xylolabs (libreria de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
