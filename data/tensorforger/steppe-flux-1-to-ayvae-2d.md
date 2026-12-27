# TensorForger/Steppe-Flux.1-to-AyVAE-2D

## Resumen

Steppe · FLUX.1 → AyVAE-2D es un traductor de latentes (latent translator) publicado por TensorForger que convierte representaciones latentes generadas con el VAE de la familia FLUX.1 (16 canales) en latentes compatibles con AyVAE-2D (48 canales), manteniendo la resolucion original. No es un generador de imagenes: es un modulo intermedio que se inserta en un flujo de difusion ya existente (FLUX.1, Z-Image, HiDream, Kandinsky, Chroma, Lumina, OmniGen2, LongCat-Image, Ovis-Image, Boogu-Image o NewBie) para poder decodificar o reescalar con AyVAE.

El modelo resuelve un problema de interoperabilidad: los generadores basados en el VAE de 16 canales de FLUX.1 no pueden pasar directamente sus latentes a un VAE distinto de 48 canales como AyVAE. Steppe hace de puente sin regenerar la imagen, lo que permite reutilizar los latentes y aplicar despues el upscaler Steppe-AyVAE-2D o el decodificador AyVAE-2D. El repositorio ocupa 0,6 GB e incluye variantes de 100M y 500M de parametros (una one-step y otra de 4 pasos), con arquitectura recursiva en la variante de 500M.

Su relevancia actual es practica: se integra en ComfyUI mediante el nodo Steppe Translate Latent y permite encadenar generacion, traduccion de latente, upscaling 2x/4x y decodificacion de alta fidelidad sin volver a ejecutar el generador. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes recursivo (latent translator), segun tags y model card |
| Parametros totales | 100M (variante 1-step) y 500M (variante recursiva 4-step) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica / no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin idiomas declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entrada / salida latente | Entrada `[B, 16, H/8, W/8]` → salida AyVAE `[B, 48, H/8, W/8]` |
| Tamano del repositorio | 0,6 GB |
| Interfaz / ecosistema | ComfyUI (ComfyUI-Steppe 2.1), nodo Steppe Translate Latent |

Se citan dos ficheros concretos: `steppe_flux_1_to_ayvae_2d_100M_1step.safetensors` (traductor de un paso) y el modelo recursivo de 500M usado para el upscaling. La model card no detalla cuantizaciones ni tamano de la arquitectura interna mas alla de esos conteos.

## Arquitectura y entrenamiento

La arquitectura es un traductor de latentes que mapea un tensor de 16 canales (VAE de FLUX.1) a un tensor de 48 canales (AyVAE-2D) preservando `H/8` y `W/8`, es decir, la resolucion espacial original. Los ultimos 16 canales de la salida se inicializan a cero, lo que representa una imagen opaca. Existen dos variantes: un traductor de 100M de parametros de un solo paso y un traductor recursivo de 500M de cuatro pasos (referido como "Recursive 500M"). La model card menciona tambien parametros de inferencia como `steps`, `hff` (High Frequency Fidelity, con valores de ejemplo 0,81-0,94) y `guidance` (1-1,35), utilizados al combinarse con el upscaler Steppe-AyVAE-2D.

No se proporcionan datos de entrenamiento: no se indica el numero de tokens ni de pares de imagenes, la composicion del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. El traductor ignora el guidance en su variante one-step, segun la propia documentacion del autor. No se documentan innovaciones como decodificacion especulativa o atencion lineal; la innovacion principal es el propio esquema de traduccion de latentes entre VAEs de distinto numero de canales.

## Capacidades

- Traduccion de latentes del VAE de FLUX.1 (16 canales) a AyVAE-2D (48 canales) a resolucion original.
- Compatible con latentes de FLUX.1 (dev, Schnell, Kontext, Krea, Fill, Depth, Canny), HiDream (I1 Full, I1 Dev, I1 Fast, E1.1), Kandinsky 5.0 T2I Lite e ImageSR 2.0, Z-Image y Z-Image Turbo, Chroma, Lumina Image 2.0, OmniGen2, LongCat-Image y LongCat-Image-Edit, Ovis-Image, Boogu-Image y NewBie.
- Requiere latentes desempaquetados de 16 canales: si se parte de una secuencia de tokens aplanada hay que desempacar primero.
- Integracion nativa con ComfyUI via los nodos Load Steppe Translator, Steppe Translate Latent, Steppe Upscale Latent, Load AyVAE y AyVAE Decode.
- Encadenamiento con Steppe-AyVAE-2D Recursive 500M para upscaling 2x y 4x (con `repeats=2` para 4x), ejecutando el generador una sola vez.
- Ejecucion en un unico paso o en cuatro pasos segun la variante seleccionada.
- No soporta texto, codigo, razonamiento, tool calling ni agentes; es un modelo exclusivamente de traduccion de latentes en pipelines de imagen.

## Casos de uso

- **Reutilizacion de latentes ya generados**: un flujo con FLUX.1 Schnell, Z-Image Turbo u otro generador basado en FLUX.1 VAE puede culminar en el generador y pasar sus latentes por Steppe para decodificar con AyVAE, evitar re-ejecutar el modelo generativo y conservar la misma semilla.
- **Upscaling 2x y 4x de alta fidelidad**: encadenar Steppe Translate Latent con Steppe Upscale Latent (Recursive 500M) y AyVAE Decode permite obtener ampliaciones superiores a la interpolacion bicubica, segun los ejemplos de la galeria (hojas de ginkgo, un modelo de fieltro, pulpo, ciclista, cruasanes), manteniendo un unico paso del generador.
- **Flujos de ComfyUI en produccion creativa**: los workflows JSON publicados en el repositorio y la instalacion via ComfyUI-Manager (`comfy node install steppe`) permiten incorporar el traductor a pipelines ya existentes sin reescribir el grafo de generacion.
- **Migracion de pipelines legados**: un proyecto que genera con FLUX.1 Krea dev, Chroma o Lumina puede mantener el generador actual y migrar solo la etapa de decodificacion a AyVAE-2D, reduciendo el coste de cambio frente a reentrenar o cambiar de modelo generativo.
- **Edicion de imagen y reescalado condicionado**: detectores y editores como FLUX.1 Fill, Depth, Canny, Kontext o LongCat-Image-Edit producen latentes de 16 canales; Steppe permite llevarlos a AyVAE antes de editar o ampliar la zona de interes en un flujo tipo image-to-image.
- **Experimentacion e investigacion en VAEs latentes**: investigadores que comparan decodificadores pueden reutilizar el mismo latente generado y comparar la resolucion de decodificacion directa frente a la obtenida tras la traduccion a AyVAE, sin reentrenar el generador.
- **Despliegues ligeros en entornos con presupuesto de computo ajustado**: al ser un modulo de 0,6 GB con variantes de 100M (un paso) y 500M (cuatro pasos), la etapa de traduccion anade un coste marginal en tiempo y memoria frente a regenerar una imagen de difusion completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta valores cualitativos y parametros de ejemplo por imagen (HFF entre 0,81 y 0,94, guidance entre 1 y 1,35, 1 o 4 pasos del traductor, 1 o 2 pasadas del upscaler en los ejemplos) acompanados de comparaciones visuales bicubico frente a Steppe en la galeria, sin metricas numericas de PSNR, SSIM, LPIPS ni FID.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la informacion proporcionada. Un traductor de 100M de parametros en safetensors y precisiones habituales (fp16/bf16) ocupa del orden de cientos de megabytes solo en pesos, pero no se especifican requisitos de memoria pico ni resolucion maxima.
- **GPU recomendadas**: no disponible en la documentacion. La libreria ComfyUI-Steppe no indica modelos de GPU concretos.
- **Compatibilidad con consumer GPU**: no disponible de forma explicita; por tamano de pesos es plausible en GPU de consumo, pero no esta verificado en la informacion recibida.
- **Opciones de despliegue**: ComfyUI (extension ComfyUI-Steppe 2.1 via ComfyUI-Manager o `comfy node install steppe`), con los nodos Steppe Translate Latent y Steppe Upscale Latent. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican de forma directa a este tipo de modulo).
- **Instalacion manual**: el traductor se copia en `models/latent_translate_models/` y `ayvae_2d.safetensors` en `models/vae/`.
- **Latencia y throughput**: no disponible. Solo se indica un 1 paso o 4 pasos segun la variante, sin mediciones en milisegundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe · FLUX.1 → AyVAE-2D | Traductor de latentes | 100M (1-step) y 500M (recursivo 4-step) | 16 canales → 48 canales AyVAE | Apache 2.0 | Hugging Face + ComfyUI-Steppe |
| Steppe-Wan2.1-to-AyVAE-2D | Traductor de latentes (Wan 2.1 VAE) | no disponible | 16 canales Wan → AyVAE | no disponible | Hugging Face (TensorForger) |
| Steppe-AyVAE-2D | Upscaler latente | 500M (Recursive 500M) | Latentes AyVAE → AyVAE ampliado | no disponible | Hugging Face (TensorForger) |
| AyVAE-2D | VAE decodificador | no disponible | 48 canales → imagen | no disponible | Hugging Face (TensorForger) |

La comparativa relevante es con los otros modulos del mismo ecosistema Steppe. La model card tambien advierte de que Wan y SD 3.5 usan VAE de 16 canales y requieren sus propios traductores; no se publican equivalentes comparables de terceros en la informacion disponible.

## Limitaciones y advertencias

- Solo traduce entre el VAE de 16 canales de FLUX.1 y AyVAE-2D; no sirve para latentes de Wan 2.1 (que tiene su propio traductor, Steppe-Wan2.1-to-AyVAE-2D) ni de SD 3.5.
- Los latentes de entrada deben estar desempaquetados: si el pipeline entrega una secuencia aplanada de tokens, hay que desempaquetar antes de pasarlos al traductor.
- La salida depende de que el traductor y el VAE correspondan a la misma familia: introducir latentes de otro generador con 16 canales en un traductor para FLUX.1 produce resultados incorrectos.
- En la variante one-step el guidance se ignora; la model card recomienda dejar `steps=0`, `hff=-1`, `guidance=1` y el ruido por defecto cuando no se realizan ajustes.
- Los propios ejemplos del autor indican que los detalles finos pueden variar entre ejecuciones aunque las semillas sean fijas.
- No se documentan sesgos, tasas de alucinacion, metricas de fidelidad numericas ni pruebas de robustez; la evaluacion publicada es visual (galeria con recortes ampliados).
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion y aviso de licencia; no se han documentado restricciones adicionales.
- Para produccion no hay informacion sobre estabilidad numerica, comportamiento en img2img con latentes parcialmente enmascarados ni costes de memoria en resoluciones muy altas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-Flux.1-to-AyVAE-2D
- Galeria interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de upscaling: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- Steppe-Wan2.1-to-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-Wan2.1-to-AyVAE-2D
- AyVAE-2D y fichero `ayvae_2d.safetensors`: https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
- FLUX.1 dev: https://huggingface.co/black-forest-labs/FLUX.1-dev
- FLUX.1 Schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- FLUX.1 Kontext dev: https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev
- FLUX.1 Krea dev: https://huggingface.co/black-forest-labs/FLUX.1-Krea-dev
- FLUX.1 Fill dev: https://huggingface.co/black-forest-labs/FLUX.1-Fill-dev
- FLUX.1 Depth dev: https://huggingface.co/black-forest-labs/FLUX.1-Depth-dev
- FLUX.1 Canny dev: https://huggingface.co/black-forest-labs/FLUX.1-Canny-dev
- HiDream I1 Full: https://huggingface.co/HiDream-ai/HiDream-I1-Full
- HiDream E1.1: https://huggingface.co/HiDream-ai/HiDream-E1-1
- Kandinsky 5.0 T2I Lite: https://huggingface.co/kandinskylab/Kandinsky-5.0-T2I-Lite
- Kandinsky ImageSR 2.0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Z-Image Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Chroma: https://huggingface.co/lodestones/Chroma
- Lumina Image 2.0: https://huggingface.co/Alpha-VLLM/Lumina-Image-2.0
- OmniGen2 (repackaged): https://huggingface.co/Comfy-Org/Omnigen2_ComfyUI_repackaged
- LongCat-Image: https://huggingface.co/Meituan-LongCat/LongCat-Image
- LongCat-Image-Edit: https://huggingface.co/Meituan-LongCat/LongCat-Image-Edit
- Ovis-Image (repackaged): https://huggingface.co/Comfy-Org/Ovis-Image
- Boogu-Image (repackaged): https://huggingface.co/Comfy-Org/Boogu-Image
- NewBie (repackaged): https://huggingface.co/Comfy-Org/NewBie-image-Exp0.1_repackaged
