# TensorForger/Steppe-Flux.2-to-AyVAE-2D

## Resumen

Steppe · FLUX.2 → AyVAE-2D es un traductor de latentes (latent translator) desarrollado por TensorForger que convierte el latente empaquetado de 128 canales producido por modelos de generacion de imagen como FLUX.2, FLUX.3 o MOSS-Image en codigos AyVAE compatibles con el decodificador AyVAE-2D. El objetivo es permitir cambiar de decodificador o ampliar la imagen antes de decodificar, manteniendo fija la resolucion original. El repositorio ocupa 0,8 GB y se distribuye bajo licencia Apache 2.0, con integracion nativa en ComfyUI.

El artefacto principal es un modelo de un solo paso (`steppe_flux_2_to_ayvae_2d_100M_1step.safetensors`, 100M de parametros segun su nombre de archivo) que recibe un tensor `[B, 128, H/16, W/16]` y devuelve un latente AyVAE `[B, 48, H/8, W/8]`. Es relevante para flujos de trabajo de upscaling porque se combina con un modelo de upscaling recursivo (Recursive 500M, alojado en el repositorio Steppe-AyVAE-2D) para alcanzar 2x y 4x sin volver a ejecutar el generador de imagen.

No se trata de un modelo de lenguaje ni de un modelo de difusion generativo: es un componente de traduccion de representaciones latentes dentro del pipeline de imagen, por lo que su ambito de aplicacion es el ecosistema de ComfyUI y los modelos de imagen compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (latent translator) de un paso entre espacios latentes de imagen |
| Parametros totales | 100M (segun el nombre del archivo `steppe_flux_2_to_ayvae_2d_100M_1step.safetensors`) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tensor de entrada | `[B, 128, H/16, W/16]` (latente empaquetado y normalizado) |
| Tensor de salida | `[B, 48, H/8, W/8]` (codigos AyVAE; los ultimos 16 canales a cero para imagen opaca) |
| Tamano del repositorio | 0,8 GB |
| Pipeline | image-to-image |
| Pasos de inferencia | 1 paso (ignora guidance; usar `steps=0`, `hff=-1`, `guidance=1` en ComfyUI) |

## Arquitectura y entrenamiento

El modelo es un traductor de latentes que mapea el espacio latente empaquetado y normalizado de 128 canales de los generadores FLUX.2, FLUX.3 y MOSS-Image al espacio de codigos AyVAE de 48 canales, duplicando la resolucion espacial (de H/16 y W/16 a H/8 y W/8) sin alterar las dimensiones de imagen originales. Funciona en un unico paso de inferencia y no requiere guidance, lo que reduce el coste del cambio de decodificador frente a un re-muestreo completo.

La informacion disponible no detalla la arquitectura interna de las capas, el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco se documenta si hubo fases de ajuste como RLHF o DPO. Si se indica que el flujo completo combina este traductor con un modelo de upscaling recursivo (Recursive 500M) y el decodificador AyVAE-2D, y que en los ejemplos se emplean ajustes HFF (entre 0,81 y 0,94) y guidance (entre 1 y 1,35) que corresponden al upscaler, no al traductor.

## Capacidades

- Traduccion de latentes FLUX.2 (dev, Klein 4B, Klein 9B, Klein 9B KV, Base 4B, Base 9B) a codigos AyVAE.
- Traduccion de latentes FLUX.3 Image Klein e Image Klein Base.
- Traduccion de latentes MOSS-Image SFT y Base.
- Compatibilidad declarada con Ideogram 4, ERNIE-Image y Turbo, Lens y Turbo, y FIBO 2.0 Edit a traves de ComfyUI.
- Cambio de decodificador sin regenerar la imagen (mismo latente fuente, distinto VAE de salida).
- Habilitacion de upscaling 2x y 4x antes de decodificar mediante el modelo Steppe Upscale Latent (Recursive 500M).
- Integracion con ComfyUI mediante el paquete ComfyUI-Steppe 2.1 y el nodo Steppe Translate Latent.
- Inferencia de un solo paso sin guidance, con semillas fijas en los ejemplos (el autor advierte de que los detalles finos pueden variar entre ejecuciones).
- No dispone de capacidades de texto, vision, audio ni tool calling.

## Casos de uso

- Upscaling de imagenes generadas con FLUX.2 o FLUX.3: el traductor convierte el latente del generador a codigos AyVAE y, combinado con Steppe Upscale Latent con `repeats=2`, permite obtener 4x sin volver a ejecutar el modelo de difusion.
- Migracion de decodificador en produccion: si un pipeline ya genera con FLUX.2 Klein y se quiere pasar a AyVAE-2D para obtener mayor detalle en la decodificacion, el traductor evita regenerar todas las imagenes ya muestreadas.
- Flujos de trabajo en ComfyUI: el nodo Steppe Translate Latent se conecta entre el sampler y AyVAE Decode, lo que permite experimentar con modos High y Medium del VAE segun el equilibrio entre detalle y velocidad.
- Postprocesado de imagenes de MOSS-Image: los ejemplos del autor parten de MOSS-Image SFT y aplican el traductor y el decodificador pequeno para la referencia nativa.
- Automatizacion por lotes con seed fija: el traductor no necesita guidance ni pasos adicionales, por lo que se puede encadenar en scripts de generacion masiva con coste de computo bajo.
- Evaluacion comparativa de decodificadores: al mantener el latente fuente, permite comparar visualmente la decodificacion nativa (FLUX.2) frente a AyVAE-2D sobre la misma muestra, util para seleccionar VAE en un estudio de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye galerias comparativas (bicubic frente a Steppe en ampliaciones 2x y 4x) con ajustes HFF y guidance, pero no cifras de metricas objetivas como FID, PSNR o SSIM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 100M de parametros en el traductor, el peso en precision completa ronda los 0,2-0,4 GB; el consumo dominante dependera del generador FLUX.2/FLUX.3 y del decodificador AyVAE-2D.
- GPU recomendadas: no especificadas por el autor. Por el tamano del traductor, es compatible con GPUs de consumo; el generador de imagen asociado condiciona el requisito real (FLUX.2 Klein 4B y 9B requieren GPUs con memoria suficiente para su inferencia).
- Cabe en GPU de consumo: si, el traductor en si; el pipeline completo depende del modelo generador elegido.
- Opciones de despliegue: ComfyUI mediante ComfyUI-Steppe 2.1 (instalacion con `comfy node install steppe` o desde ComfyUI-Manager), y carga manual en `models/latent_translate_models/` con `ayvae_2d.safetensors` en `models/vae/`.
- Latencia y throughput: no disponibles. El traductor esta disenado como un paso unico (`steps=0`) sin guidance, lo que minimiza su coste frente al muestreo completo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas de traductores de latentes, por lo que la comparativa se limita a los componentes del pipeline documentado.

| Modelo | Rol en el pipeline | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| Steppe · FLUX.2 → AyVAE-2D | Traductor de latente FLUX.2/FLUX.3/MOSS-Image a AyVAE | 100M (1 paso) | Apache 2.0 | Hugging Face y ComfyUI |
| Steppe-AyVAE-2D Recursive 500M | Upscaler de latente (2x/4x) | 500M | No disponible | Hugging Face (coleccion Steppe 2) |
| AyVAE-2D | Decodificador VAE | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de proposito general: solo transforma latentes entre espacios concretos y no genera texto, codigo ni imagenes por si mismo.
- Requiere el latente empaquetado y normalizado de 128 canales devuelto por ComfyUI; un formato incorrecto produce resultados invalidos.
- Los ejemplos dependen de modelos externos con acceso restringido en algunos casos (FLUX.2 Klein 9B FP8, FLUX.3 Image Klein en ComfyUI), lo que puede limitar su uso inmediato.
- El autor advierte de que los detalles finos pueden variar entre ejecuciones aunque las semillas esten fijas.
- Los ultimos 16 canales de salida se fijan a cero, por lo que la representacion asume imagenes opacas y no cubre transparencia.
- No hay informacion sobre sesgos, alucinacion (en el sentido generativo) ni cobertura de idiomas porque el artefacto no opera sobre texto.
- La licencia Apache 2.0 permite uso comercial, pero los modelos de generacion subyacentes (FLUX.2, FLUX.3, MOSS-Image) tienen sus propias condiciones que deben revisarse por separado.
- No se documentan requisitos de hardware ni metricas de calidad cuantitativas, por lo que la evaluacion depende de la galeria comparativa del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-Flux.2-to-AyVAE-2D
- Galeria interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de upscaling: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI: https://github.com/TensorForger/ComfyUI-Steppe
- Modelo de upscaling Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- Decodificador AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
- FLUX.2 dev: https://huggingface.co/black-forest-labs/FLUX.2-dev
- FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- FLUX.2 Klein 9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- FLUX.2 Klein 9B KV: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B-kv
- FLUX.2 Klein Base 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- FLUX.2 Klein Base 9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B
- FLUX.2 Klein 9B FP8: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B-fp8
- FLUX.3 Image Klein: https://huggingface.co/black-forest-labs/flux-3-image-klein
- FLUX.3 Image Klein Base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- FLUX.3 Image Klein ComfyUI: https://huggingface.co/black-forest-labs/flux-3-image-klein-comfy
- MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- MOSS-Image Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Ideogram 4: https://huggingface.co/Comfy-Org/Ideogram-4
- ERNIE-Image: https://huggingface.co/Comfy-Org/ERNIE-Image
- Lens: https://huggingface.co/Comfy-Org/Lens
- FIBO 2.0 Edit: https://huggingface.co/Comfy-Org/Fibo-2.0
