# Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix

## Resumen

Kandinsky-ImageSR-2.0-Tenstorrent-Tensix es una build cuantizada del modelo de superresolucion de imagenes Kandinsky-ImageSR-2.0, distribuida por el colectivo Xylolabs (proyecto comunitario, no afiliado a Tenstorrent Inc.) y lista para ejecutarse sobre aceleradores Tenstorrent TT-NN (Blackhole y Wormhole). El modelo resuelve tareas de mejora de resolucion nativa (x1) y escalado x2 y x4 mediante un transformer de difusion (DiT) con condicionamiento visual y de texto precalculado para 26 pasos de tiempo, que en su version BF16 ocupa 7,39 GiB en disco.

El repositorio incluye dos conjuntos de pesos ya convertidos a tipos de dato de bajo bit-depth de Tenstorrent: `bfloat8_b` (carpeta `bfp8/`, 4,260 GB) y `bfloat4_b` (carpeta `bfp4/`, 2,293 GB), ambos acompanados de un VAE `AutoencoderKL` de FLUX.1. Su relevancia actual es que permite inferencia de superresolucion de alta calidad fuera del ecosistema GPU convencional: en un solo chip Blackhole p300c el paso forward de DiT tarda 0,103 s a 512x512 y 0,590 s a 1024x1024 con bfp8.

Se publica bajo licencia MIT y se integra en Diffusers con la pipeline `KandinskyImageSRPipeline`, lo que facilita su evaluacion y despliegue en arquitecturas de inferencia acelerada de Tenstorrent y no solo en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con condicionamiento visual y de texto; pipeline de imagen a imagen |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) para TT-NN; el modelo base ofrece ademas GGUF, INT8 ConvRot, W4A8 ConvRot, NVFP4 y MLX 8/6/4 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`bfp8/diffusion_pytorch_model.safetensors`, `bfp4/diffusion_pytorch_model.safetensors`), layout `TILE_LAYOUT` |

## Arquitectura y entrenamiento

El modelo base Kandinsky-ImageSR-2.0 es un transformer de difusion orientado a superresolucion que combina condicionamiento visual y de texto precalculado con 26 pasos de tiempo, lo que simplifica el bucle de muestreo. Esta build de Xylolabs toma los pesos BF16 del transformer y los cuantiza a los formatos nativos de Tenstorrent (`bfloat8_b` y `bfloat4_b`) para su ejecucion en TT-NN sobre Blackhole y Wormhole, y empareja el modelo con un VAE `AutoencoderKL` de FLUX.1 ya incluido en el repositorio.

No se han detallado en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni la etapa de alineacion (RLHF o DPO). Tampoco se describe una innovacion de atencion lineal; el avance principal del repositorio es la cuantizacion funcional a block floating point para silicio no-GPU, con tablas de exactitud por tamano (`BENCHMARKS.md`, `accuracy-by-size.csv`) que permiten elegir entre calidad (bfp8) y huella reducida (bfp4).

## Capacidades

- Superresolucion de imagenes x1 (mejora a resolucion nativa), x2 y x4.
- Mejora de detalle y reduccion de artefactos en imágenes de entrada mediante difusion condicionada.
- Soporte de los modos x1, x2 y x4 en ambos formatos de cuantizacion (bfp8 y bfp4).
- Integracion con Diffusers mediante `KandinskyImageSRPipeline`.
- Ejecucion en hardware Tenstorrent TT-NN (Blackhole y Wormhole) usando `ttnn.bfloat8_b` y `ttnn.bfloat4_b`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, por tratarse de un modelo generativo de imagen.

## Casos de uso

- Restauracion y ampliacion de fotografias de archivo: usar la escala x2 o x4 sobre escaneos de baja resolucion para recuperar detalle perdido sin pasos de posprocesado manual, aprovechando el condicionamiento visual del DiT.
- Postproduccion fotografica en flujos con ComfyUI: el modelo esta disponible como nodo (`kandinsky-imagesr`) en el registro de ComfyUI, de modo que puede insertarse en grafos de upscaling antes o despues de otros pasos de difusion.
- Generacion de assets para comercio electronico y publicaciones impresas: escalado x4 de imagenes de producto de 512x512 a 2048x2048 con un coste de 5,5-7,3 J por imagen a 512x512 en un chip Blackhole p300c.
- Inferencia en entornos sin GPU CUDA: despliegue sobre Tenstorrent Blackhole o Wormhole con `tensix-runner` (v0.2.0 o superior) y el formato bfp4 (2,293 GB) para reducir la huella de memoria del chip.
- Prototipado rapido de pipelines de imagen: la version bfp8 (4,260 GB) carga en 13,5 s en Blackhole p300c y ofrece PSNR de 45,19 dB y SSIM de 0,99772, suficiente para evaluar si un flujo de SR encaja en un producto antes de comprar hardware o migrar a bfp4.
- Integracion en plataformas de medios que sirven imagenes a varias resoluciones: aplicar x1 o x2 de forma selectiva en el pipeline de entrega sin reentrenar un modelo nuevo, dado que el mismo transformer cubre las tres escalas.

## Benchmarks y rendimiento

Calidad de reconstruccion por formato (escalas x1, x2 y x4):

| Carpeta | Tamano (GB) | Escalas | DiT MSE | Coseno | PSNR (dB) | SSIM | LPIPS |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8/` | 4,260 | x1/x2/x4 | 0,001086 | 0,999790 | 45,19 | 0,99772 | 0,00077 |
| `bfp4/` | 2,293 | x1/x2/x4 | 0,040476 | 0,992907 | 30,94 | 0,95289 | 0,01575 |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, single-step DiT forward, `tensix-runner` de 2026-12-19, `ttnn 0.83.0`):

| Carpeta | Carga (s) | Resolucion | Mediana en caliente (s) | Potencia (W) | Energia (J/imagen) | Comprobacion de salida |
|---|---:|---|---:|---:|---:|---|
| `bfp8/` | 13,5 | 512 x 512 | 0,103 | 53,5 | 5,5 | finito |
| `bfp8/` | 13,5 | 1024 x 1024 | 0,590 | 121,9 | 71,9 | finito |
| `bfp4/` | 15,3 | 512 x 512 | 0,103 | 70,5 | 7,3 | finito |
| `bfp4/` | 15,3 | 1024 x 1024 | 0,573 | 105,0 | 60,2 | finito |

No se han publicado resultados de benchmarks comparativos con MMLU, HumanEval o GSM8K porque el modelo no es de texto; las metricas anteriores son las unicas disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM no aplicable: el destino principal es un chip Tenstorrent con memoria propia; el repositorio no detalla requisitos de VRAM para ejecucion en GPU.
- Aceleradores recomendados: Tenstorrent Blackhole (los benchmark usan un p300c en TT-QuietBox 2) y Wormhole, segun la model card ("`Blackhole` and `Wormhole`").
- Tamano de pesos empaquetados: 4,260 GB en `bfp8/` y 2,293 GB en `bfp4/`, ademas del VAE incluido y del resto de artefactos del bundle.
- Herramienta de ejecucion: `tensix-runner` v0.2.0 o superior, con `ttnn 0.83.0` en los benchmarks publicados.
- Latencia medida: 0,103 s (512x512) y 0,573-0,590 s (1024x1024) en caliente por forward de DiT; la carga inicial es de 13,5 s (bfp8) y 15,3 s (bfp4).
- Opciones de despliegue: paquete Tenstorrent TT-NN (`bfp8/`, `bfp4/`); para GPU o Apple Silicon existen builds alternativas GGUF, NVFP4 y MLX 8/6/4 bits, y nodo propio para ComfyUI.
- Consumo: 53,5-70,5 W a 512x512 y 105,0-121,9 W a 1024x1024, con 5,5-7,3 J por imagen a 512x512 y 60,2-71,9 J por imagen a 1024x1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad/rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-Tenstorrent-Tensix (bfp8) | no disponible | no disponible | PSNR 45,19 dB, SSIM 0,99772, LPIPS 0,00077; 0,103 s a 512x512 en Blackhole p300c | MIT | Tenstorrent TT-NN (Blackhole y Wormhole) |
| Kandinsky ImageSR 2.0 (BF16, base) | no disponible (transformer de 7,39 GiB en disco) | no disponible | no disponible (referencia en BF16 del modelo cuantizado) | MIT | Diffusers, ComfyUI, Hugging Face |
| Kandinsky-ImageSR-2.0-GGUF | no disponible | no disponible | no disponible | MIT | GGUF (ejecucion en CPU/GPU por llama.cpp y derivados) |
| Kandinsky 6.0 Video Super-Resolution (VSR) | no disponible | no disponible | no disponible | no disponible | Diffusers, demo y GitHub |

No hay disponibles resultados de modelos competidores fuera del ecosistema Kandinsky en la informacion proporcionada, por lo que la comparativa se limita a las variantes de este mismo modelo.

## Limitaciones y advertencias

- El aviso del autor indica que es un proyecto comunitario independiente, no afiliado, avalado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La cuantizacion a bfp4 degrada notablemente la calidad frente a bfp8: PSNR de 30,94 dB frente a 45,19 dB y LPIPS de 0,01575 frente a 0,00077; para uso final de imagen conviene reservar bfp4 a contextos de bajo consumo o previsualizacion.
- Los benchmarks son de un solo paso forward del DiT (single-step), lo que no refleja el coste total de una generacion completa con el bucle de muestreo y el VAE; no estan publicados esos tiempos extremo a extremo.
- No hay datos sobre sesgos, riesgo de alucinacion visual, comportamiento con rostros o texto en imagenes, ni sobre dominios fuera de la distribucion de entrenamiento.
- El numero de parametros, la ventana de contexto y los datos de entrenamiento no estan disponibles, lo que impide hacer estimaciones fiables de coste energetico por muestra en configuraciones distintas de las publicadas.
- La licencia MIT es permisiva para uso comercial, pero al tratarse de una cuantizacion derivada conviene verificar la licencia del modelo base `kandinskylab/Kandinsky-ImageSR-2.0` y del VAE de FLUX.1 incluido, cuyas condiciones pueden diferir.
- La compatibilidad se declara para Blackhole y Wormhole; no se indica soporte en otros aceleradores de Tenstorrent ni se garantiza funcionamiento fuera de las versiones de `tensix-runner` y `ttnn` validadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/kandinsky-imagesr-2.0-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Variante GGUF: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Variante MLX 6 bits: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Demo del modelo base: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub del modelo base: https://github.com/kandinskylab/kandinsky-image-sr
- Sitio de KandinskyLab: https://kandinskylab.ai/
- Kandinsky-ImageSR-2.0 GGUF (KandinskyLab): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Kandinsky-ImageSR-2.0 INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Kandinsky-ImageSR-2.0 W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Nodo de ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Demo de Kandinsky 6.0 Video Super-Resolution: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Modelo de Kandinsky 6.0 Video Super-Resolution: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- GitHub de Kandinsky 6.0 Video Super-Resolution: https://github.com/kandinskylab/kandinsky-video-sr
