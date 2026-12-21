# TensorForger/Steppe-SD1.5-to-AyVAE-2D

## Resumen

Steppe SD 1.5 → AyVAE-2D es un traductor de latentes (latent translator) desarrollado por TensorForger que convierte muestras latentes de Stable Diffusion 1.5 al espacio latente de AyVAE-2D. Su funcion es permitir que una imagen generada con SD 1.5 (o fine-tunes compatibles como DreamShaper 8, Realistic Vision V6.0 B1 o AbsoluteReality 1.81) se decodifique y amplie con AyVAE sin volver a muestrear el modelo de difusion. El modelo transforma un tensor de entrada de forma `[B, 4, H/8, W/8]` en una salida de forma `[B, 48, H/8, W/8]`, manteniendo fijas la anchura y la altura originales.

El repositorio incluye dos variantes: un modelo one-step de 100M de parametros (32,5 ms a 1024²) y un modelo base de cuatro pasos con Euler corregido (125,2 ms a 1024²). Es relevante porque desacopla la generacion (SD 1.5) del decodificado y escalado (AyVAE + Steppe-AyVAE-2D), lo que permite ampliar de 512×640 a 1024×1280 o 2048×2560 sin ejecutar de nuevo el generador de difusion. Se distribuye bajo licencia CreativeML OpenRAIL-M y esta pensado para su uso en ComfyUI mediante el nodo ComfyUI-Steppe 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (latent translator) entre espacios latentes de SD 1.5 y AyVAE-2D; arquitectura interna no disponible |
| Parametros totales | 100M (variantes one-step y base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (`steppe_sd_1_5_to_ayvae_2d_100M_1step.safetensors`, `steppe_sd_1_5_to_ayvae_2d_100M_base.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un traductor de latentes que opera sobre representaciones latentes de Stable Diffusion 1.5. La entrada tiene 4 canales en el layout latente de SD 1.5 (incluidos fine-tunes emparejados con un VAE de SD 1.5) y la salida tiene 48 canales en el espacio de AyVAE-2D; los ultimos 16 canales se rellenan con ceros, lo que representa una imagen opaca. La resolucion espacial se mantiene: `H/8` y `W/8` no cambian.

Se ofrecen dos variantes: una one-step (100M, 1 paso, 32,5 ms a 1024²), que ignora el guidance y es la recomendada para empezar, y una base (100M, 4 pasos con Euler corregido, 125,2 ms a 1024²). La model card no detalla la arquitectura interna de la red, el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco se indica si hubo RLHF, DPO u otras tecnicas de ajuste. La innovacion principal es el propio esquema de traduccion de latentes, que permite encadenar el upscaler Steppe-AyVAE-2D (500M one-step) para 2× y 4× sin volver a ejecutar el generador de difusion.

## Capacidades

- Traduccion de latentes de SD 1.5 al espacio latente de AyVAE-2D a resolucion nativa (1×).
- Compatibilidad con checkpoints SD 1.5 y fine-tunes: Stable Diffusion 1.5, DreamShaper 8, Realistic Vision V6.0 B1 y AbsoluteReality 1.81.
- Entrada de imagen RGB mediante VAE Encode con `sd15_vae.safetensors` (por ejemplo, una imagen de 576×704).
- Integracion con ComfyUI mediante los nodos Load Steppe Translator, Steppe Translate Latent, Load AyVAE, AyVAE Decode y Steppe Upscale Latent.
- Encadenamiento con Steppe-AyVAE-2D (500M one-step) para ampliacion 2× y 4× sin resamplear el modelo de difusion.
- Modos de decodificado AyVAE High (mas detalle) y Medium (mas velocidad).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de imagen.

## Casos de uso

- Ampliacion de imagenes generadas con SD 1.5: se traduce el latente nativo a AyVAE y se encadena Steppe-AyVAE-2D para pasar de 512×640 a 1024×1280 (2×) o 2048×2560 (4×) sin volver a muestrear el generador, lo que ahorra tiempo de inferencia de difusion.
- Flujos de trabajo en ComfyUI: el modelo se carga con ComfyUI-Steppe 2.0 y se conecta entre el sampler y el decodificador AyVAE, integrándose en pipelines existentes de generacion de imagen.
- Restauracion y mejora de detalle en imagenes de SD 1.5: la comparativa de la model card muestra mejoras en detalles finos (pelo, escamas, grabados, filigrana) frente a una ampliacion bicubica.
- Procesado de fotografias: a partir de una imagen RGB codificada con `sd15_vae.safetensors` (por ejemplo, 576×704), se traduce y amplia a 4× manteniendo patrones de escala y detalle de borde.
- Decodificado de alta fidelidad a resolucion nativa (1×): permite obtener una decodificacion con AyVAE High de una muestra SD 1.5 sin cambiar la resolucion, util para evaluar calidad antes de ampliar.
- Produccion de ilustraciones y arte digital: la galeria incluye ejemplos de estilo xilografia, Art Nouveau y paisajes, adecuados para flujos creativos que requieran ampliacion controlada.
- Integracion en pipelines de imagen a imagen: el pipeline declarado es image-to-image, por lo que encaja en tareas de traduccion de latentes entre modelos dentro de cadenas de postprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son los tiempos de inferencia de los traductores a 1024²:

| Fichero | Pasos | Tiempo a 1024² |
|---|---:|---:|
| `steppe_sd_1_5_to_ayvae_2d_100M_1step.safetensors` | 1 | 32,5 ms |
| `steppe_sd_1_5_to_ayvae_2d_100M_base.safetensors` | 4 | 125,2 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0,5 GB y los traductores tienen 100M de parametros, por lo que el peso en precision completa es del orden de cientos de MB; la VRAM total dependera del checkpoint SD 1.5, del VAE y del upscaler Steppe-AyVAE-2D (500M) que se carguen en el mismo flujo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no se especifica; por el tamano de los traductores (100M) es plausible en GPU consumer, pero no hay datos confirmados.
- Opciones de despliegue: ComfyUI mediante ComfyUI-Steppe 2.0 (instalable desde ComfyUI-Manager o con `comfy node install steppe`). Los traductores se colocan en `models/latent_translate_models/` y `ayvae_2d.safetensors` en `models/vae/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: 32,5 ms (one-step) y 125,2 ms (base) a 1024² para el traductor; no se proporcionan datos de throughput ni de latencia del flujo completo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe SD 1.5 → AyVAE-2D | Traductor de latentes SD 1.5 → AyVAE-2D | 100M | no aplica | CreativeML OpenRAIL-M | Hugging Face (TensorForger) |
| Steppe SDXL → AyVAE-2D | Traductor de latentes SDXL → AyVAE-2D | no disponible | no aplica | no disponible | Hugging Face (TensorForger) |
| Steppe-AyVAE-2D | Upscaler de latentes (500M one-step) | 500M | no aplica | no disponible | Hugging Face (TensorForger) |
| AyVAE-2D | VAE / decodificador | no disponible | no aplica | no disponible | Hugging Face (TensorForger) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La diferencia principal entre el traductor SD 1.5 y el de SDXL es el layout latente de entrada: SD 1.5 usa 4 canales y SDXL checkpoints usan otro layout, por lo que cada uno requiere su traductor especifico.

## Limitaciones y advertencias

- El uso esta sujeto al parrafo 5 y al Anexo A de la licencia CreativeML OpenRAIL-M; es necesario revisar las restricciones de uso comercial y de uso aceptable antes de desplegarlo.
- La model card indica que los detalles finos pueden variar entre ejecuciones aunque las semillas esten fijas.
- El traductor one-step ignora el guidance; para usarlo correctamente debe dejarse en `steps=0`, `hff=-1`, `guidance=1` y ruido por defecto.
- Solo es compatible con el layout latente de SD 1.5 (4 canales); los checkpoints SDXL de cuatro canales requieren el traductor SDXL separado.
- No se han publicado datos sobre sesgos, tasas de alucinacion (no aplica en el sentido textual) ni evaluaciones de calidad objetivas.
- No hay informacion sobre cuantizacion, requisitos minimos de hardware ni rendimiento en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 21 de diciembre de 2026; se trata de un lanzamiento muy reciente sin validacion comunitaria.
- No se especifican idiomas soportados (no aplica a un modelo de imagen) ni datos de entrenamiento que permitan evaluar su generalizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-SD1.5-to-AyVAE-2D
- Galeria interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de ampliacion: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Traductor SDXL: https://huggingface.co/TensorForger/Steppe-SDXL-to-AyVAE-2D
- Upscaler Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- DreamShaper 8: https://huggingface.co/Lykon/dreamshaper-8
- Realistic Vision V6.0 B1: https://huggingface.co/SG161222/Realistic_Vision_V6.0_B1_noVAE
- AbsoluteReality 1.81: https://huggingface.co/Lykon/absolute-reality-1.81
- Dataset Axis-V1 (fuente de ejemplo): https://huggingface.co/datasets/refine-axis/axis-v1_1k/blob/main/Animals_Photo/animals_056.jpg
