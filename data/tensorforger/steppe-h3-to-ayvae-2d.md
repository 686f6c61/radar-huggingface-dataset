# TensorForger/Steppe-H3-to-AyVAE-2D

## Resumen
Steppe-H3-to-AyVAE-2D es un traductor de latentes (latent translator) de un solo paso desarrollado por TensorForger, disenado para convertir directamente el latente normalizado generado por el sampler de MiniMax-H3-Image al espacio latente del VAE AyVAE-2D. El modelo resuelve el problema de recomprimir o decodificar una imagen generada por un VAE y volver a codificarla en otro, permitiendo comparar ambos decodificadores o encadenar un upscaler latente antes de la decodificacion final. Es relevante porque, en pipelines de difusion como ComfyUI, la traduccion directa entre espacios latentes evita pasos intermedios costosos en pixeles y preserva el detalle del latent original. La arquitectura exacta no se detalla en la model card; el autor indica que el traductor opera sobre tensores de forma `[B, 24, H/16, W/16]` y devuelve `[B, 48, H/8, W/8]`, con los ultimos 16 canales a cero para representar una imagen opaca.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (traductor de latentes sobre tensores; se referencia un modelo de 100M parametros en los ejemplos) |
| Parametros totales | no disponible (el archivo de ejemplo citado es `steppe_h3_to_ayvae_2d_100M_1step.safetensors`, 100M) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | minimax-h3-image-community-license-agreement (con restricciones territoriales y de uso comercial) |
| Formato de pesos | safetensors |
| Tarea de pipeline | image-to-image |
| Forma de entrada | `[B, 24, H/16, W/16]` |
| Forma de salida | `[B, 48, H/8, W/8]` |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del traductor, pero por los ejemplos y el nombre del archivo de referencia se trata de un modelo ligeramente orientado de 100M parametros que mapea el latente normalizado de MiniMax-H3-Image (24 canales, factor de compresion 16) al latente de AyVAE-2D (48 canales, factor de compresion 8), configurado para operar en modo de un solo paso (`1step`). El modelo funciona en combinacion con la libreria ComfyUI-Steppe 2.1 y los nodos de carga de traductores latentes, y se usa antes de nodos como `AyVAE Decode` y `Steppe Upscale Latent`.

No se proporcionan datos sobre el regimen de entrenamiento: no se indica el tamano del dataset, la composicion, el numero de tokens o imagenes procesadas, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la traduccion directa entre espacios latentes y el uso de parametros de control como `steps=0`, `hff=-1`, `guidance=1` y ruido por defecto en el traductor de un paso, que ignora la guia (`guidance`). Los parametros HFF y `guidance` mencionados en los ejemplos de galeria corresponden al upscaler (`Recursive 500M`), no al traductor.

## Capacidades
- Traduccion directa del latente de MiniMax-H3-Image al latente nativo de AyVAE-2D sin pasar por pixeles.
- Decodificacion a la resolucion original para comparar visualmente dos VAE (MiniMax-H3-Image frente a AyVAE-2D).
- Integracion con upscaling latente: combinacion con `Steppe Upscale Latent` y el modelo `Recursive 500M` de `Steppe-AyVAE-2D` para 2x y 4x con un maximo de dos pasadas.
- Funcionamiento en un solo paso con `steps=0`; no requiere ajuste de `guidance` (`guidance=1`) y usa ruido por defecto.
- Compatible con ComfyUI mediante el nodo `Steppe Translate Latent` y con entradas RGB codificadas mediante `minimax_h3_image_vae_fp16.safetensors`.
- Control del detalle del decodificador: opciones `High` (mas detalle) y `Medium` (mas velocidad) en `AyVAE Decode`.
- Entrada con latentes normalizados de MiniMax-H3-Image; los latentes de video de MiniMax-H3 usan canales distintos y requieren el upscaler de video `Steppe-H3-Video`.
- No incluye capacidades de texto, razonamiento, codigo, tool calling, agentes, ni vision multimodal. No es un modelo de lenguaje ni un generador de imagenes por si mismo, sino un componente de traduccion de latentes.

## Casos de uso
- Upscaling de imagenes generadas con MiniMax-H3-Image: el traductor permite pasar el latent nativo a AyVAE-2D y aplicar `Steppe Upscale Latent` con `Recursive 500M` (`repeats=2` para 4x), obteniendo un resultado de mayor resolucion sin regenerar la imagen y con solo una ejecucion del generador. Resulta adecuado porque mantiene la forma espacial del latent y evita recomprimir pixeles.
- Comparativa de decodificadores en investigacion: al decodificar el mismo latent traducido con `AyVAE-2D` y decodificar el original con MiniMax-H3-Image, se puede evaluar de forma controlada la fidelidad de texturas finas (pelaje, pestanas, grano de madera) entre dos VAE. Es util porque parte de la misma fuente de latente y a la misma resolucion.
- Flujos de imagen a imagen en ComfyUI: usuarios que ya generan con MiniMax-H3-Image pueden insertar el traductor y un decodificador AyVAE sin cambiar el sampler ni el pipeline completo, gracias a los nodos `Steppe Loader` y `AyVAE Decode` de ComfyUI-Steppe 2.1.
- Restauracion y mejora de fotografias: la model card muestra el caso de una fotografia de un gato moteado redimensionada con Lanczos a 576x752, pasar por `Load Image` y `VAE Encode` con `minimax_h3_image_vae_fp16.safetensors`, traducir y ampliar a 4x con dos pasadas. Es adecuado para estudiar hasta donde llega el detalle sintetizado frente al original.
- Demostraciones interactivas y galerias: el modelo tiene una galeria en Spaces (`Steppe-2-Gallery`), donde se puede cargar una imagen y comparar bicubico frente a Steppe con recortes coincidentes, util para validar visualmente antes de desplegar.
- Prototipado de pipelines de difusion con latentes de 48 canales: desarrolladores que quieran usar AyVAE-2D como decodificador final pueden probar la traduccion sobre latentes de MiniMax-H3 sin reentrenar el modelo generador, reduciendo el coste de adaptacion.
- Analisis de sensibilidad a guia y HFF en el upscaler: las tablas de la galeria muestran HFF entre 0,8 y 0,89 y `guidance` en 1 o 1,3, lo que sirve como referencia para ajustar parametros segun detalle frente a estabilidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye valores cualitativos de HFF y `guidance` en ejemplos concretos (por ejemplo, HFF 0,89 con `guidance 1,3` y 2 pasadas para el panda rojo; HFF 0,81 con `guidance 1` y 2 pasadas para el explorador lunar), pero no tablas comparativas con metricas estandar como PSNR, SSIM, LPIPS o FID.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El tamano del repositorio es de 0,7 GB y el checkpoint de ejemplo (`steppe_h3_to_ayvae_2d_100M_1step.safetensors`) corresponde a unos 100M parametros, lo que sugiere un consumo reducido del traductor en si; la VRAM total dependera del VAE, del sampler de MiniMax-H3-Image y del upscaler `Recursive 500M`.
- GPU recomendadas: no disponible. La model card no especifica modelos de GPU.
- Compatibilidad con GPU de consumo: no disponible. El trazado no indica requisitos minimos ni maximos.
- Opciones de despliegue: ComfyUI (mediante ComfyUI-Steppe 2.1, instalable con `comfy node install steppe` o ComfyUI-Manager). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagenes.
- Latencia y throughput: no disponibles. La card menciona que `Medium` es mas rapido que `High` en `AyVAE Decode`, pero no da tiempos ni cuadros por segundo.
- Instalacion manual: colocar el traductor en `models/latent_translate_models/` y `ayvae_2d.safetensors` en `models/vae/`. Los loaders de Steppe descargan sus propios archivos en el primer uso.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / latente | Licencia | Funcion | Disponibilidad |
|---|---|---|---|---|---|
| Steppe-H3-to-AyVAE-2D | 100M en el ejemplo citado (no confirmado como total) | Entrada 24 canales (H/16), salida 48 canales (H/8) | minimax-h3-image-community-license-agreement | Traductor de latte de MiniMax-H3-Image a AyVAE-2D | 229 descargas, 1 like en Hugging Face |
| Steppe-H3-to-Flux.2 (TensorForger) | no disponible | Latente de MiniMax-H3-Image a FLUX.2 (traductor de 200M segun la card) | no disponible | Traductor a decodificador FLUX.2 | Hugging Face |
| Steppe-H3-Video (TensorForger) | no disponible | Latente de video MiniMax-H3 (24 canales) a upscaler de video | no disponible | Upscaler/traductor de video | Hugging Face |
| Steppe-AyVAE-2D (TensorForger) | Recursive 500M | Latente AyVAE-2D | no disponible | Upscaler latente recursivo para AyVAE-2D | Hugging Face |
| AyVAE-2D (TensorForger) | no disponible | Latente 48 canales | no disponible | VAE / decodificador | Hugging Face |

## Limitaciones y advertencias
- Licencia restrictiva: se rige por `minimax-h3-image-community-license-agreement`, con restricciones territoriales y requiere autorizacion escrita previa para servicios alojados y ciertos usos comerciales. No es una licencia permisiva de tipo Apache o MIT.
- Dependencia de MiniMax-H3-Image: el modelo no funciona de forma autonoma; requiere latentes normalizados del sampler de imagen de MiniMax-H3-Image. Los latentes de video MiniMax-H3 no son compatibles y usan un upscaler distinto (`Steppe-H3-Video`).
- El traductor de un paso ignora `guidance`; dejarlo a `steps=0`, `hff=-1`, `guidance=1` y ruido por defecto es obligatorio segun la card. Cambiar esos valores puede degradar la traduccion.
- Los detalles finos pueden variar entre ejecuciones aunque las semillas sean fijas. Con dos pasadas de upscaling, los pelos individuales pueden moverse y la forma o numero de luces pequenas puede cambiar manteniendo el color (caso de la galeria).
- La salida de 48 canales deja los ultimos 16 canales a cero para representar una imagen opaca; no se documenta soporte para latentes con transparencia real.
- Riesgo de alucinacion de detalle: al reconstruir textura en la ampliacion (pelaje, pestanas, grano de madera) el modelo puede sintetizar informacion no presente en la fuente. La propia card advierte que las pestanas y los bigotes deben revisarse.
- No se documentan sesgos del modelo, idiomas soportados ni comportamiento con entradas fuera de distribucion.
- Las dimensiones de la imagen original se mantienen fijas en la traduccion; los cambios de tamano solo se producen a traves del upscaler latente, no del traductor.
- No hay benchmarks cuantitativos publicados que permitan estimar fidelidad o calidad frente a enfoques basados en recompresion en pixeles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-H3-to-AyVAE-2D
- Licencia: https://huggingface.co/TensorForger/Steppe-H3-to-AyVAE-2D/blob/main/LICENSE
- MiniMax-H3-Image (modelo fuente): https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Steppe-H3-to-Flux.2: https://huggingface.co/TensorForger/Steppe-H3-to-Flux.2
- Steppe-H3-Video: https://huggingface.co/TensorForger/Steppe-H3-Video
- Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- AyVAE-2D, pesos `ayvae_2d.safetensors`: https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
- ComfyUI-Steppe (repositorio): https://github.com/TensorForger/ComfyUI-Steppe
- Galeria interactiva (Space): https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Space de upscaling: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Dataset Axis-V1 (fuente de un ejemplo, CC BY 4.0): https://huggingface.co/datasets/refine-axis/axis-v1_1k/blob/main/Animals_Photo/animals_084.jpg
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
