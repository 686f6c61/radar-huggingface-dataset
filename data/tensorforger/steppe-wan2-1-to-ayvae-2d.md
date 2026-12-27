# TensorForger/Steppe-Wan2.1-to-AyVAE-2D

## Resumen
Steppe Wan 2.1 → AyVAE-2D es un traductor de latentes desarrollado por TensorForger que convierte representaciones latentes codificadas con el VAE de Wan 2.1 (16 canales) en latentes compatibles con el VAE AyVAE-2D (48 canales, con los ultimos 16 canales a cero para representar una imagen opaca). Resuelve un problema muy concreto en flujos de difusion: reutilizar imagenes y latentes generados por Qwen-Image, Krea 2, Anima o Wan 2.1 sin recodificarlas con el VAE original, lo que permite integrar esas salidas en el ecosistema de decodificacion y escalado de AyVAE-2D.

El modelo se distribuye como archivos `.safetensors` para ComfyUI, con variantes de 100M de parametros (traductor de un paso) y del orden de 0,9 GB en el repositorio. Su relevancia actual radica en que AyVAE-2D y los modelos Steppe de upscalado recursivo ofrecen una via de superresolucion latente (2x y 4x) mucho mas barata que regenerar la imagen, y este traductor es la pieza que conecta los generadores mas populares con esa via. La ficha es limitada porque la model card no publica parametros exactos, contexto, idiomas ni benchmarks; se indica explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (no disponible el detalle de bloques; se distribuye una variante de 100M de parametros) |
| Parametros totales | Variante principal: 100M de parametros; otras variantes de tamano no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | No disponible (unico formato documentado: pesos safetensors en punto flotante, precision exacta no disponible) |
| Idiomas soportados | No disponible (etiqueta del README: no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`steppe_wan_2_1_to_ayvae_2d_100M_1step.safetensors`) |
| Pipeline | image-to-image |
| Entrada / salida latente | `[B, 16, H/8, W/8]` → `[B, 48, H/8, W/8]` |
| Tamano del repositorio | 0,9 GB |
| Descargas / likes | 574 / 1 |

## Arquitectura y entrenamiento
El modelo es un traductor de latentes: recibe un tensor latente de 16 canales generado con el VAE de Wan 2.1 (o el VAE original de Qwen-Image) y produce un latente de 48 canales compatible con AyVAE-2D, manteniendo fijas las dimensiones espaciales `H/8 x W/8`. Los ultimos 16 canales se rellenan con ceros para senalar una imagen opaca. La model card menciona una variante de "1-step translator" de 100M de parametros que ignora la guia (`guidance`) y funciona con `steps=0`, `hff=-1` y ruido por defecto, ademas de una variante de 4 pasos usada en algunos ejemplos de la galeria.

La informacion publicada no detalla la arquitectura interna (bloques, capas de atencion, normalizacion), el numero de tokens ni la composicion del dataset de entrenamiento. Tampoco se documenta si hubo ajuste por refuerzo o preferencias. Comptible con entradas de Qwen-Image (original, 2512, Edit, Edit 2509, Edit 2511), Wan 2.1, Wan 2.2 A14B (T2V e I2V), Krea 2 Turbo, Anima Base 1.0, FireRed Image Edit 1.1 y JoyAI Image Edit, aunque Wan 2.2 TI2V-5B no es compatible por usar un VAE de 48 canales distinto. La innovacion principal es la interoperabilidad latente entre VAE heterogeneos sin recodificar la imagen, lo que permite encadenar generacion y upscalado recursivo (Steppe-AyVAE-2D) con una sola ejecucion del generador.

## Capacidades
- Conversion de latentes de Wan 2.1 (16 canales) a AyVAE-2D (48 canales) con dimensiones espaciales fijas.
- Traduccion de imagenes generadas por Qwen-Image 2512, Krea 2 Turbo y Anima Base 1.0 al espacio latente de AyVAE.
- Integracion con el ecosistema ComfyUI mediante los nodos `Steppe Translate Latent`, `Steppe Upscale Latent`, `Load AyVAE` y `AyVAE Decode`.
- Compatibilidad con upscalado recursivo 2x y 4x mediante el modelo Steppe-AyVAE-2D (Recursive 500M) y decodificacion AyVAE-2D en modo High o Medium.
- No realiza generacion de texto, razonamiento, codigo, matematicas ni tienen capacidades multilingues: es un componente de vision por difusion.
- No dispone de tool calling, agentes ni modos de razonamiento.
- Gestion de imagenes opacas mediante relleno a cero de los last 16 canales del latente de salida.

## Casos de uso
- Superresolucion 2x y 4x en pipelines de generacion: se genera una imagen con Qwen-Image o Krea 2, se traduce el latente al espacio AyVAE y se aplica `Steppe Upscale Latent` de forma recursiva, obteniendo una imagen de mayor resolucion sin volver a ejecutar el generador.
- Postprocesado de imagenes de Qwen-Image Edit: tras una edicion, se reutiliza el latente editado y se traduce a AyVAE para ampliarlo y decodificarlo con un VAE mas detallado.
- Integracion en ComfyUI: los workflows JSON provistos (`examples/opera.json`, `examples/mohair.json`, etc.) permiten arrancar flujos completos desde la galeria, tanto en 2x como en 4x.
- Almacenamiento eficiente de latentes: guardar los latentes de 16 canales del VAE original y traducirlos a AyVAE solo en el momento de la decodificacion, evitando redondear la imagen por un segundo VAE.
- Estandarizacion de pipelines mixtos: unificar la decodificacion de salidas generadas por Krea 2 Turbo, Anima 1.0 y Qwen-Image en un unico decodificador AyVAE-2D en lugar de mantenerse con varios VAE.
- Prototipado en cuadernos de investigacion: convertir latentes de Wan 2.1 a AyVAE para comparar visualmente el resultado de decodificar con dos VAE distintos a partir del mismo latente original.
- Generacion de tarjetas PNG con workflow incrustado: las tarjetas de la galeria incluyen el workflow completo, util como plantilla para reproducir figuras 2x o 4x.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card si aporta indicadores cualitativos por ejemplo (HFF y guidance usados en cada muestra):

| Ejemplo | Generador | Escala | Traductor | Upscaler | HFF | Guidance | Pasadas |
|---|---|---|---|---|---|---|---|
| Opera de Pekin | Qwen-Image 2512 | 4x | 1 paso | Recursive 500M | 0,94 | 1,35 | 2 |
| Dia ventoso en la ciudad | Krea 2 Turbo | 4x | 1 paso | Recursive 500M | 0,94 | 1,35 | 2 |
| Tren costero | Anima Base 1.0 | 4x | 1 paso | Recursive 500M | 0,81 | 1 | 2 |
| Lata de te Longjing | Qwen-Image 2512 | 2x | 4 pasos | Recursive 500M | 0,84 | 1,1 | — |
| Barcos rojos en el puerto | Krea 2 Turbo | 2x | 1 paso | Recursive 500M | 0,85 | 1 | — |
| Falconeiro | Anima Base 1.0 | 2x | 4 pasos | Recursive 500M | 0,84 | 1 | — |

No hay comparaciones cuantitativas con FID, PSNR u otras metricas frente a bicubico u otros metodos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el traductor de 100M de parametros es pequeno; en precision de punto flotante estandar ocupa menos de 0,5 GB en pesos, pero el pico de memoria depende del latente de 48 canales `[B, 48, H/8, W/8]` y del decodificador AyVAE-2D. No se publican cifras exactas de VRAM.
- GPU recomendadas: no se indican. Por tamano del traductor es viable en tarjetas de consumo; el cuello de botella real esta en la resolucion del latente y en el modelo generador que se use antes (Qwen-Image, Krea 2, Wan 2.2 A14B, etc.).
- Cabe en GPU de consumo: previsiblemente si para el traductor por si solo; la model card no lo confirma explicitamente.
- Opciones de despliegue: nodos ComfyUI (`ComfyUI-Steppe 2.1`, instalable con `comfy node install steppe` o desde ComfyUI-Manager). No se documentan vLLM, llama.cpp ni TGI.
- Rutas de instalacion manual: traductor en `models/latent_translate_models/` y `ayvae_2d.safetensors` en `models/vae/`.
- Latencia y throughput: no disponible. La model card sugiere usar el modo Medium del decodificador AyVAE para ganar velocidad a costa de detalle.

## Comparativa con modelos similares
No hay en la informacion proporcionada modelos directamente comparables como traductores de latentes entre VAE de difusion. La comparativa se limita a los componentes con los que se encadena:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe Wan 2.1 → AyVAE-2D | Traductor latente 16→48 canales | 100M (variante principal) | No aplica | Apache 2.0 | Hugging Face, ComfyUI |
| Steppe-Wan2.1 | Traductor para video con VAE de video | No disponible | No aplica | No disponible | Hugging Face |
| Steppe-AyVAE-2D (Recursive 500M) | Upscaler latente recursivo | 500M | No aplica | No disponible | Hugging Face |
| AyVAE-2D | Decodificador VAE de 48 canales | No disponible | No aplica | No disponible | Hugging Face |

## Limitaciones y advertencias
- La model card no publica sesgos, composicion del dataset ni tasas de alucinacion; no hay datos para evaluarlos.
- Restriccion funcional importante: Wan 2.2 TI2V-5B no es compatible porque usa un VAE de 48 canales distinto. Tampoco es compatible con el VAE de video Wan 2.1 para secuencias: para eso hay que usar Steppe-Wan2.1.
- El traductor esta pensado para una sola imagen o un unico fotograma latente; no procesa secuencias de video.
- Los canales 32–47 del latente de salida son ceros para suponer imagen opaca; esta asumpcion puede no ser valida para flujos que esperen opacidad o transparencia distinta.
- Los detalles finos pueden variar entre ejecuciones aunque las semillas esten fijadas; los ejemplos de la galeria no garantizan reproducibilidad exacta.
- El traductor de un paso ignora la guia (`guidance`); fijar valores distintos de `steps=0`, `hff=-1` y `guidance=1` no afecta al resultado y puede confundir en la configuracion.
- Licencia Apache 2.0: permite uso comercial del traductor, pero los modelos generadores con los que se combine (Qwen-Image, Krea 2, Wan 2.1) tienen sus propias licencias que deben revisarse por separado.
- No se documenta precision ni rango de resolucion maximo del latente; los ejemplos van de 2x a 4x con un generador previo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/TensorForger/Steppe-Wan2.1-to-AyVAE-2D
- Galeria interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Espacio de upscalado: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Steppe-Wan2.1 (variante para video): https://huggingface.co/TensorForger/Steppe-Wan2.1
- Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
- Qwen-Image-2512: https://huggingface.co/Qwen/Qwen-Image-2512
- Qwen-Image-Edit: https://huggingface.co/Qwen/Qwen-Image-Edit
- Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Wan 2.1 T2V 1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Wan 2.2 A14B T2V: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
- Wan 2.2 A14B I2V: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Krea 2 Turbo (Comfy-Org): https://huggingface.co/Comfy-Org/Krea-2
- Anima Base 1.0: https://huggingface.co/circlestone-labs/Anima
- FireRed Image Edit 1.1 (ComfyUI): https://huggingface.co/FireRedTeam/FireRed-Image-Edit-1.1-ComfyUI
- JoyAI Image Edit: https://huggingface.co/Comfy-Org/JoyAI-Image-Edit
