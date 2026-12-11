# SUSSYEATING/SDXL-ConvRot

## Resumen

SDXL-ConvRot es una colección de checkpoints de un solo archivo para ComfyUI derivados de stabilityai/stable-diffusion-xl-base-1.0, publicados por el usuario SUSSYEATING. El autor aplica una cuantización propietaria denominada ConvRot sobre las capas lineales del UNet del modelo base, manteniendo en FP16 las capas Conv2d, los codificadores de texto (CLIP-L y OpenCLIP-G) y el VAE. El resultado son tres variantes en anchos de bits limpios: INT8, INT6 (W6A8) e INT4 (W4A8 asimétrico).

El problema que resuelve es el consumo de VRAM y de almacenamiento al desplegar SDXL Base 1.0 en ComfyUI. Frente a los 6,94 GB del checkpoint FP16, las variantes ConvRot ocupan entre 4,72 GB (INT8, -32,0%), 4,31 GB (INT6, -37,8%) y 3,77 GB (INT4, -45,6%). La ganancia se obtiene sin necesidad de nodos adicionales: los archivos se cargan con el nodo nativo `Load Checkpoint` de ComfyUI a partir de la versión v0.45.0, usando los kernels CUDA de `comfy-kitchen`.

La relevancia actual radica en que permite ejecutar SDXL Base en GPUs consumer con margen de VRAM para otros componentes del pipeline, a costa de una degradación medible y documentada por el autor. La ficha cubre exclusivamente lo reportado en la model card y en los metadatos de Hugging Face; cualquier dato no publicado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (SDXL Base 1.0) con cuantizacion ConvRot en capas lineales; Conv2d, CLIP-L, OpenCLIP-G y VAE en FP16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; sin ventana de contexto de tokens) |
| Tipos de cuantizacion | INT8 (739/739 lineales), INT6 W6A8 (658 INT6 + 81 INT8), INT4 W4A8 asimetrico (658 INT4 + 81 INT8) |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una derivacion cuantizada de SDXL Base 1.0. La arquitectura subyacente es el UNet de difusion de SDXL con doble codificador de texto (CLIP-L y OpenCLIP-G) y VAE. La innovacion del autor es ConvRot, un esquema de cuantizacion post-entrenamiento aplicado a las 739 capas lineales del UNet. Las capas Conv2d, los text encoders y el VAE permanecen en FP16 para preservar la calidad de condicionamiento y decodificacion.

En las variantes INT6 e INT4, 81 capas lineales pequenas (K=640) y la clave de deteccion de arquitectura `to_k` se mantienen en INT8, porque los kernels `w6a8`/`w4a8` de `comfy-kitchen` exigen que K sea multiplo de 256. No se documentan datos de entrenamiento, tokens, dataset ni etapas de RLHF/DPO, ya que no hay reentrenamiento: solo calibracion y cuantizacion. El autor no detalla el conjunto de calibracion ni el metodo exacto de rotacion aplicado en ConvRot.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 con el pipeline estandar de SDXL Base.
- Compatibilidad directa con ComfyUI mediante el nodo nativo `Load Checkpoint` (requiere ComfyUI >= v0.45.0).
- Carga sin nodos personalizados ni desempaquetado manual, gracias a los kernels CUDA de `comfy-kitchen`.
- Tres niveles de precision intercambiables (INT8, INT6, INT4) para ajustar el equilibrio calidad/VRAM.
- Soporte de los flujos habituales de SDXL: prompts positivos/negativos, CFG, schedulers y resoluciones de 1024 px.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking; no aplican a un modelo de difusion.

## Casos de uso

- Despliegue de SDXL Base en GPUs consumer de 8 GB de VRAM: la variante INT4 (3,77 GB) deja margen para el VAE, los text encoders y el resto del grafo de ComfyUI, permitiendo generar a 1024x1024 sin offloading agresivo.
- Prototipado rapido en portatiles con GPU dedicada: la variante INT8 (4,72 GB) ofrece la mayor fidelidad de las tres y cabe en tarjetas de 8 GB, adecuada para iterar prompts y composiciones.
- Generacion de imagenes por lotes en servidores compartidos: la reduccion de peso (hasta -45,6%) permite almacenar y cargar varios checkpoints en el mismo nodo de ComfyUI, agilizando el cambio entre modelos.
- Pipelines de CI/CD para validacion visual: los checkpoints single-file se versionan y despliegan como artefactos unicos, y su carga nativa simplifica la automatizacion de pruebas de regresion de imagen.
- Educacion y demostraciones: la variante INT6 (4,31 GB) equilibra calidad y tamano para talleres donde se necesita ejecutar SDXL en hardware modesto.
- Investigacion sobre cuantizacion de modelos de difusion: los informes de metricas incluidos (cosine, SSIM, PSNR) permiten comparar el impacto de distintos anchos de bits sobre la salida del UNet.

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre 8 prompts a 1024x1024 en ComfyUI v0.45.3, comparadas contra el checkpoint FP16 sin cuantizar:

| Variante | Cosine media / min | SSIM media / min | PSNR media / min | Velocidad en caliente (s/img) |
|---|---|---|---|---|
| Referencia BF16 (vs FP16) | 0,99186 / 0,96847 | 0,94269 / 0,85051 | 32,20 / 26,31 dB | no disponible |
| INT8 ConvRot | 0,99459 / 0,98156 | 0,95612 / 0,89355 | 33,28 / 27,24 dB | 4,76 |
| INT6 ConvRot | 0,99381 / 0,98645 | 0,95011 / 0,91579 | 32,19 / 28,54 dB | 5,32 |
| INT4 ConvRot | 0,97411 / 0,96053 | 0,87257 / 0,82174 | 26,18 / 22,86 dB | 5,40 |

No se han publicado resultados de benchmarks estandar de generacion (FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso del checkpoint es de 4,72 GB (INT8), 4,31 GB (INT6) y 3,77 GB (INT4), a lo que hay que sumar VAE, text encoders y activaciones en FP16.
- GPU recomendadas: no especificadas por el autor; por tamano, las variantes caben en tarjetas consumer de 8 GB o mas (RTX 3060 Ti, 3070, 4060 Ti, 4070) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, previsiblemente en modelos con 8 GB o mas de VRAM, especialmente la variante INT4.
- Opciones de despliegue: ComfyUI >= v0.45.0 con kernels `comfy-kitchen`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 4,76 s/img (INT8), 5,32 s/img (INT6) y 5,40 s/img (INT4) en caliente a 1024x1024 con 50 pasos; el hardware de medida no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL-ConvRot (este) | no disponible | no aplica | Cosine 0,974-0,995; PSNR 26,18-33,28 dB segun variante | Open RAIL++-M | Hugging Face, single-file ComfyUI |
| SDXL Base 1.0 FP16 | no disponible | no aplica | Referencia sin cuantizar | Open RAIL++-M | Hugging Face |
| SDXL-Refiner-1.0-ConvRot | no disponible | no aplica | no disponible | Open RAIL++-M | Hugging Face |
| SDXL-Lightning-ConvRot / SDXL-Turbo-ConvRot | no disponible | no aplica | no disponible | Open RAIL++-M / Stability AI Community License | Hugging Face |

## Limitaciones y advertencias

- La variante INT4 muestra una degradacion notable: SSIM media 0,87257 y PSNR media 26,18 dB, con minimos de 0,82174 y 22,86 dB, frente a la referencia BF16.
- La cuantizacion solo cubre capas lineales del UNet; Conv2d, text encoders y VAE permanecen en FP16, por lo que el ahorro de VRAM total es menor que el ahorro de peso del checkpoint.
- Requiere ComfyUI >= v0.45.0 y los kernels `comfy-kitchen`; no es utilizable en otros entornos sin soporte documentado.
- Las 81 capas con K=640 y la clave `to_k` se mantienen en INT8 en las variantes INT6 e INT4, limitando el ahorro adicional en esas capas.
- Licencia CreativeML Open RAIL++-M: incluye restricciones de uso basadas en uso (Attachment A) y obliga a propagar `LICENSE.md` y `NOTICE` en cualquier redistribucion.
- No se documentan sesgos especificos, riesgos de alucinacion visual ni limitaciones de idioma; se heredan los del modelo base SDXL.
- El autor no publica el conjunto de calibracion, el metodo exacto de ConvRot ni el hardware usado en las mediciones, lo que dificulta la reproducibilidad.
- Modelo con 0 likes y 282 descargas en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/SDXL-ConvRot
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- SDXL-Refiner-1.0-ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot
- SDXL-Lightning-ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot
- SDXL-Turbo-ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Turbo-ConvRot
- Licencia CreativeML Open RAIL++-M: incluida en el repositorio como `LICENSE.md`
- Atribuciones: incluidas en el repositorio como `NOTICE`
