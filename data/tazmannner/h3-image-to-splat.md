# tazmannner/H3-Image-to-Splat

## Resumen

H3-Image-to-Splat (v2) es un pipeline de reconstruccion 3D a partir de una sola imagen que genera un Gaussian splat de esfera completa (de -45 grados por debajo hasta +83 grados cenital) ejecutandose localmente dentro de ComfyUI. Lo publica el usuario tazmannner como repositorio de workflows y nodos personalizados, no como un modelo de pesos entrenado de forma independiente: el repositorio (0,1 GB) contiene los grafos de ComfyUI, scripts y documentacion que orquestan modelos de terceros (MiniMax-H3, VGGT-1B, BiRefNet, RelayVSR) para producir el splat.

La version 2 sustituye el suelo de estudio por un vacio gris medio sin sombras, lo que elimina la restriccion de suelo del modelo de difusion subyacente y permite orbitar la camara por debajo del sujeto. Incorpora matting con BiRefNet integrado en ComfyUI, regularizacion MCMC 3DGS con SH=1 y antialiasing, y una etapa de pulido de consistencia con anillos de camara de 2 MP. En la demo del autor, esta segunda etapa eleva el PSNR en vistas no vistas de 19,98 dB a 23,40 dB (+3,42 dB) con 528,7k gaussianas (55,0 MB).

Es relevante porque demuestra un flujo image-to-3D reproducible y totalmente local sobre una GPU de consumo de gama alta (RTX 5090, 32 GB), con visor 3D WebGL2 Float32 embebido en el propio nodo de ComfyUI y un workflow "All-In-One" de un clic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion image-to-3D + reconstruccion Gaussian splatting (MCMC 3DGS); orquesta MiniMax-H3, VGGT-1B, BiRefNet y RelayVSR |
| Parametros totales | No disponible (el repo no contiene pesos; los modelos orquestados van de 0,35 GB de LoRA a 27,1 GB de text encoder) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (convrot) en los modelos MiniMax-H3, fp16 en VAEs, fp32 en VAE de RelayVSR, bf16 en LoRA; salida en PLY con Float32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica al repo (0,1 GB de workflows JSON y scripts); los pesos orquestados son safetensors y .pth; la salida es .ply |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio: define un pipeline de inferencia en dos etapas sobre ComfyUI. La etapa 1 toma una imagen, aplica matting con BiRefNet-general, genera vistas guiadas con el modelo de difusion MiniMax-H3 (variantes image, fl2va y ref2va, en int8 convrot) y reconstruye un splat base de esfera completa usando VGGT-1B (~5 GB, descargado automaticamente) para estimar camaras, con poses refinadas guardadas en `poses_refined.json`. La etapa 2 aplica un pulido de consistencia de 5 anillos a 2 MP con RelayVSR x2 (upscaling 2x de anillos guiados de 0,5 MP), incluyendo un anillo de primer plano de cabeza y torso de -15 a +25 grados y re-matting fresco con BiRefNet para eliminar floaters.

La innovacion tecnica principal es la eliminacion del suelo: un vacio gris medio sin sombras permite angulos de camara por debajo del sujeto (-45 grados) que el modelo base no soporta con suelo. Ademas, se usan guias de camara 3D en modo "ED" (depth-clay gris) generadas a partir de un splat grueso de 60 segundos, anclajes de fotograma 0 y -1 con `MiniMaxH3AddGuide`, padding gris neutro (150 en lugar de 255) para VGGT, MCMC 3DGS con SH=1, antialiasing y regularizacion de escala y opacidad. No hay datos de entrenamiento propios ni de RLHF/DPO.

## Capacidades

- Generacion de Gaussian splats 3D de esfera completa a partir de una sola imagen, con cobertura de -45 grados (bajo el sujeto) a +83 grados (cenital).
- Matting de alta calidad con BiRefNet-general integrado en ComfyUI, preservando encaje, redes, cabello y tejidos brillantes.
- Estimacion de camaras y poses con VGGT-1B y refinado de poses (`poses_refined.json`).
- Upscaling de vistas guiadas 2x con RelayVSR x2 para el pulido de consistencia.
- Visor 3D WebGL2 Float32 embebido en el nodo `H3PreviewGaussianSplat`, con orbitacion en tiempo real dentro de ComfyUI.
- Workflows encadenables: etapa 1 sola, etapa 2 sola sobre un `run_dir` existente, o All-In-One de un clic.
- Visor independiente de un solo nodo para cualquier archivo `.ply` guardado.
- No dispone de tool calling, agentes, capacidades multilingues ni modo de razonamiento: es un pipeline de vision 3D, no un LLM.

## Casos de uso

- Digitalizacion de productos y figuras para comercio electronico: una foto de producto genera un splat orbitable que se puede incrustar en una ficha web con el visor WebGL2, sin infraestructura de servidor 3D.
- Prototipado de assets para videojuegos y VR: el splat resultante (PLY de ~55 MB con ~528k gaussianas) sirve como referencia visual o base para retopologia en motores como Unity o Unreal.
- Captura de cosplay y personajes: el anillo de primer plano de cabeza y torso (-15 a +25 grados) con re-matting BiRefNet esta disenado para sujetos humanos con vestuario complejo, util en cosplay, moda o retrato 3D.
- Efectos visuales y previsualizacion en cine: el workflow All-In-One (~38-45 min en RTX 5090) permite obtener un previz orbitable de un decorado o atrezo antes de decidir si se escanea con fotogrametria completa.
- Catalogos de museo y patrimonio: digitalizacion rapida de piezas con una unica fotografia, con cobertura cenital (+83 grados) para documentar la parte superior de esculturas y objetos.
- Investigacion en reconstruccion 3D monocular: el pipeline es reproducible y los workflows JSON documentan hiperparametros (MCMC, SH=1, padding VGGT=150), lo que facilita experimentos comparativos de PSNR en vistas no vistas.
- Inspeccion de calidad de modelos 3D generados: el visor independiente de un nodo permite revisar cualquier `.ply` existente de forma instantanea sin relanzar la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El unico dato cuantitativo reportado por el autor es el PSNR en vistas no vistas de la demo de cosplay:

| Metrica | Etapa 1 | Etapa 2 (pulido) | Delta |
|---|---|---|---|
| PSNR en vistas no vistas | 19,98 dB | 23,40 dB | +3,42 dB |
| Gaussianas | No disponible | 528,7k | No disponible |
| Tamano del splat | No disponible | 55,0 MB | No disponible |

Tiempos de ejecucion reportados en RTX 5090 (32 GB VRAM):

| Workflow | Tiempo |
|---|---|
| All-In-One (etapas 1 + 2) | ~38-45 min |
| Etapa 1 sola | ~18-22 min |
| Etapa 2 sola | ~18-22 min |
| Visor de splat existente | Instantaneo |

## Requisitos de hardware

- VRAM: el autor prueba en RTX 5090 con 32 GB de VRAM y 92 GB de RAM del sistema. No se especifica el minimo; los modelos orquestados suman mas de 80 GB en disco (tres modelos de difusion de 21 GB, text encoder de 27,1 GB, VAEs de hasta 5,2 GB), aunque se cargan secuencialmente.
- GPU recomendadas: RTX 5090 (configuracion de referencia del autor). No hay datos publicados para A100, H100 u otras GPU.
- GPU de consumo: si cabe en una RTX 5090 de 32 GB segun el autor; no se confirma compatibilidad con GPUs de 24 GB o menos.
- Despliegue: exclusivamente dentro de ComfyUI con nodos personalizados (`ComfyUI-H3-Splat`, `ComfyUI-H3-RelayHires`, `ComfyUI-H3-FastDerope`, `ComfyUI-VideoHelperSuite`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Requisitos de software: ComfyUI core actualizado, Linux, PyTorch 2.13, CUDA 13.0, toolkit `nvcc` compatible con la version mayor de CUDA de PyTorch (compilacion de gsplat ~75 s en el primer arranque), `ffmpeg` y `ffprobe` en el PATH.
- Latencia y throughput: ver tabla de tiempos por workflow en la seccion de benchmarks.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Alternativas de la misma categoria (image-to-3D monocular) como TripoSR, InstantMesh, TRELLIS o Stable Fast 3D no aparecen mencionadas ni comparadas en la model card, por lo que no se pueden ofrecer cifras de parametros, contexto, rendimiento o licencia frente a ellas.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es un conjunto de workflows y nodos de ComfyUI; la calidad final depende de los modelos de terceros (MiniMax-H3, VGGT-1B, BiRefNet, RelayVSR) y de sus respectivas licencias, que deben verificarse por separado.
- Requiere hardware de gama muy alta: la unica configuracion validada es RTX 5090 de 32 GB con 92 GB de RAM; no hay datos de funcionamiento en GPUs de 24 GB o inferiores.
- Los workflows legacy de la v1 no son compatibles con `ComfyUI-H3-Splat` v0.2.0 y solo permanecen en el historial de git (commit `b165790`).
- La generacion tarda entre 38 y 45 minutos en el flujo completo, lo que limita su uso interactivo.
- El pipeline esta orientado a sujetos unicos y centrados; no hay informacion sobre escenas multiobjeto, exteriores o transparencias complejas mas alla del matting BiRefNet.
- No hay informacion sobre sesgos, idiomas ni evaluacion de robustez fuera de la demo del autor.
- La licencia MIT del repositorio cubre los workflows y scripts, pero no necesariamente los modelos orquestados ni los pesos descargados de terceros.
- El proyecto depende de nodos personalizados y de la version mas reciente de ComfyUI core; cambios en los nodos `MiniMaxH3*`, `RelayVSRConditioning` o `LoadBackgroundRemovalModel` pueden romper los workflows.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tazmannner/H3-Image-to-Splat
- Nodos ComfyUI-H3-Splat: https://github.com/tazmannner/ComfyUI-H3-Splat
- Nodos ComfyUI-H3-RelayHires: https://github.com/tazmannner/ComfyUI-H3-RelayHires
- Nodos ComfyUI-H3-FastDerope: https://github.com/tazmannner/ComfyUI-H3-FastDerope
- ComfyUI-VideoHelperSuite: https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite
- Modelos MiniMax-H3-Image: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Modelos MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- LoRA experimental MiniMax-H3: https://huggingface.co/Kijai/MiniMax-H3-experimental
- TAEHV (VAE aproximado): https://github.com/madebyollin/taehv
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- BiRefNet: https://huggingface.co/1038lab/BiRefNet (referencia parcial en la model card)
