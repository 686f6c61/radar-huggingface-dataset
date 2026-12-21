# TensorForger/Steppe-H3-to-AyVAE-2D

## Resumen

Steppe-H3-to-AyVAE-2D es un traductor de latentes de un solo paso desarrollado por TensorForger que convierte directamente el latente de imagen generado por MiniMax-H3-Image al espacio latente del decodificador AyVAE-2D. No es un modelo generativo de texto ni de imagen desde cero: es un componente de traduccion entre dos VAEs con geometrias distintas, pensado para integrarse en flujos de trabajo de ComfyUI junto a los nodos de la extension ComfyUI-Steppe 2.0.

El modelo recibe un tensor de entrada con forma `[B, 24, H/16, W/16]` y produce un latente AyVAE de forma `[B, 48, H/8, W/8]`, manteniendo fijas la anchura y la altura originales. Los ultimos 16 canales se rellenan con ceros, lo que representa una imagen opaca. El repositorio ocupa aproximadamente 0,6 GB y el fichero principal de pesos es `steppe_h3_to_ayvae_2d_100M_1step.safetensors`, lo que sugiere un modelo del orden de 100 millones de parametros en su variante de un paso.

Su relevancia practica reside en que permite comparar visualmente la decodificacion nativa de MiniMax-H3-Image con la de AyVAE-2D a partir del mismo latente fuente, y encadenar pasos de reescalado latente (2x o 4x) antes de decodificar, sin volver a ejecutar el generador de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (latent translator) para image-to-image; arquitectura interna no disponible |
| Parametros totales | Del orden de 100M segun el nombre del fichero (`steppe_h3_to_ayvae_2d_100M_1step.safetensors`); cifra exacta no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors (el ejemplo de foto usa `minimax_h3_image_vae_fp16.safetensors` para el VAE de entrada) |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | `minimax-h3-image-community-license-agreement` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,6 GB |
| Entrada | Latente `[B, 24, H/16, W/16]` normalizado devuelto por el sampler de imagen de MiniMax-H3-Image |
| Salida | Latente AyVAE `[B, 48, H/8, W/8]` con los ultimos 16 canales a cero (imagen opaca) |
| Pasos de inferencia | 1 paso (el traductor de un paso ignora la guia; `steps=0`, `hff=-1`, `guidance=1`) |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo como un traductor de latentes de un solo paso: toma el latente normalizado producido por el sampler de imagen de MiniMax-H3-Image (24 canales, factor de compresion espacial 16) y lo proyecta al latente de AyVAE-2D (48 canales, factor de compresion espacial 8). La correspondencia espacial se conserva porque la resolucion de salida en pixeles es identica a la de entrada: H/16 con 24 canales se traduce a H/8 con 48 canales. Los 16 canales adicionales se dejan a cero para indicar opacidad total.

El modelo se distribuye como un fichero safetensors de aproximadamente 100M de parametros en su variante de un paso, y se carga en ComfyUI mediante el nodo "Load Steppe Translator" dentro de `models/latent_translate_models/`. La model card no detalla la arquitectura interna de la red (tipo de bloques, normalizacion, atencion), ni el numero de tokens o imagenes de entrenamiento, ni si se emplearon tecnicas de destilacion o perdidas perceptuales. Tampoco se documenta el proceso de entrenamiento ni la composicion del dataset. Todo ello debe considerarse no disponible.

La innovacion destacable es operativa: al traducir el latente en lugar de recomponer la imagen en pixeles, se evita una pasada generativa completa y se habilita el encadenado de reescaladores latentes (Steppe-AyVAE-2D de 500M, un paso) antes de la decodificacion final con AyVAE-2D. La model card tambien menciona una variante para video (Steppe-H3-Video) y otra para decodificador FLUX.2 (H3 to FLUX.2), lo que confirma que el proyecto es una familia de traductores entre espacios latentes.

## Capacidades

- Traduccion de latentes de MiniMax-H3-Image al espacio latente de AyVAE-2D en un solo paso.
- Decodificacion a la resolucion original para comparar directamente los dos VAE (MiniMax-H3-Image y AyVAE-2D) a partir del mismo latente fuente.
- Integracion con el nodo "Steppe Translate Latent" y "AyVAE Decode" de ComfyUI-Steppe 2.0.
- Soporte de encadenado con reescaladores latentes: insercion de "Steppe Upscale Latent" antes del decodificador para 2x con un modelo de 500M, y dos pasadas para 4x, ejecutando el generador una sola vez.
- Modos de decodificacion AyVAE High (mas detalle) y Medium (mas velocidad).
- Entrada desde latente de imagen o desde fotografia RGB mediante "Load Image" y "VAE Encode" con `minimax_h3_image_vae_fp16.safetensors`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un componente puramente visual.
- No se documenta soporte de vision por comprension ni audio.

## Casos de uso

- Comparativa de VAE en investigacion de modelos de difusion: a partir del mismo latente de MiniMax-H3-Image, se decodifica con el VAE nativo y con AyVAE-2D para evaluar diferencias de detalle, color y artefactos sin regenerar la imagen.
- Reescalado de imagenes generadas sin reejecutar el generador: se traduce el latente, se aplica el reescalador latente de 500M (una o dos pasadas para 2x o 4x) y se decodifica con AyVAE-2D, ahorrando el coste computacional de una segunda generacion.
- Flujos de trabajo en ComfyUI con nodos personalizados: el modelo se carga desde ComfyUI-Manager o con `comfy node install steppe`, y se inserta en grafos existentes mediante los nodos "Load Steppe Translator", "Steppe Translate Latent" y "AyVAE Decode".
- Restauracion y mejora de detalle en fotografias: la model card documenta un ejemplo de una fotografia de 576x752 (reducida con Lanczos desde un recorte de 2304x3008) que, tras traduccion y dos pasadas de 2x, recupera textura de pelaje y detalles de pestanas y bigotes.
- Evaluacion de decodificadores en pipelines de imagen: permite medir el impacto de cambiar de VAE manteniendo constante el latente fuente, util para decidir que decodificador usar en produccion.
- Demos interactivas y galerias: el proyecto publica Spaces de galeria y de reescalado de imagenes, donde el traductor actua como paso intermedio invisible para el usuario final.
- Prototipado de pipelines image-to-image en ComfyUI: se pueden cargar workflows JSON o PNG de tarjeta a tamano completo directamente en el lienzo, con semillas fijas para reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye valores cualitativos de los ejemplos (por ejemplo, "Upscaler HFF 0.89 a 0.76" y "guidance 1.3 a 1" en el ejemplo del panda rojo), que son parametros de configuracion del reescalador, no metricas de calidad comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0,6 GB y el traductor tiene del orden de 100M de parametros, por lo que el peso en memoria es reducido; el consumo dominante proviene del VAE de entrada, del decodificador AyVAE-2D y de los reescaladores de 500M que se encadenen.
- GPU recomendadas: no disponible. La model card no especifica GPU objetivo.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del traductor (0,6 GB de repositorio), aunque no se documenta que tarjetas concretas se han probado.
- Opciones de despliegue: ComfyUI con la extension ComfyUI-Steppe 2.0 (instalable desde ComfyUI-Manager o con `comfy node install steppe`). Los ficheros se colocan en `models/latent_translate_models/` y el VAE `ayvae_2d.safetensors` en `models/vae/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La model card indica que el traductor es de un solo paso y que el generador se ejecuta una sola vez, pero no publica tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe-H3-to-AyVAE-2D | Traductor de latentes H3-Image a AyVAE-2D | ~100M (un paso) | Entrada `[B, 24, H/16, W/16]`, salida `[B, 48, H/8, W/8]` | MiniMax-H3-Image Community License | Hugging Face, ComfyUI-Steppe 2.0 |
| Steppe-AyVAE-2D | Reescalador latente (upscaler) | 500M (un paso) | 2x por pasada; dos pasadas para 4x | No disponible en la informacion proporcionada | Hugging Face |
| Steppe-H3-to-Flux.2 | Traductor de latentes H3-Image a FLUX.2 | 200M (un paso, segun Steppe 1.x) | Decodificacion con VAE completo de FLUX.2 | No disponible en la informacion proporcionada | Hugging Face |
| Steppe-H3-Video | Reescalador de video para MiniMax-H3 | No disponible | 24 canales, flujo de video | No disponible en la informacion proporcionada | Hugging Face |

Los cuatro componentes pertenecen a la misma familia Steppe 2 de TensorForger y se diferencian por el decodificador objetivo (AyVAE-2D frente a FLUX.2) y por el tipo de medio (imagen frente a video). No se dispone de datos de rendimiento comparativo entre ellos ni frente a alternativas de terceros.

## Limitaciones y advertencias

- Licencia restrictiva: se aplica la MiniMax-H3-Image Community License Agreement. La model card advierte de restricciones territoriales y de que los servicios alojados y ciertos usos comerciales requieren autorizacion previa por escrito.
- Dependencia del modelo fuente: solo acepta latentes normalizados devueltos por el sampler de imagen de MiniMax-H3-Image. No es compatible con latentes de video (que requieren Steppe-H3-Video) ni con otros generadores.
- Los ultimos 16 canales de salida se fijan a cero, por lo que el modelo no representa transparencia ni canal alfa.
- Variabilidad entre ejecuciones: la model card indica que, aunque las semillas son fijas, los detalles finos pueden variar entre pasadas; en reescalados de 4x (dos pasadas de 2x) los pelos individuales pueden desplazarse.
- Riesgo de alucinacion de detalle: en los ejemplos se observa que el numero y la forma de luces pequenas pueden cambiar durante el reescalado, aunque el color general se conserve.
- El traductor de un paso ignora la guia; configurar valores distintos de `steps=0`, `hff=-1`, `guidance=1` no produce el efecto esperado.
- No hay informacion sobre sesgos, idiomas ni evaluaciones de seguridad, al no ser un modelo de lenguaje.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy reciente y sin validacion comunitaria amplia.
- No se documentan requisitos minimos de hardware ni tiempos de inferencia, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-H3-to-AyVAE-2D
- Licencia: https://huggingface.co/TensorForger/Steppe-H3-to-AyVAE-2D/blob/main/LICENSE
- Galeria interactiva (Space): https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de reescalado de imagen (Space): https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Extension ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Modelo base MiniMax-H3-Image: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Traductor H3 a FLUX.2: https://huggingface.co/TensorForger/Steppe-H3-to-Flux.2
- Reescalador de video Steppe-H3-Video: https://huggingface.co/TensorForger/Steppe-H3-Video
- Reescalador Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- Decodificador AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- VAE de AyVAE-2D (ayvae_2d.safetensors): https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
- Dataset de origen del ejemplo fotografico (Axis-V1, CC BY 4.0): https://huggingface.co/datasets/refine-axis/axis-v1_1k/blob/main/Animals_Photo/animals_084.jpg
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
