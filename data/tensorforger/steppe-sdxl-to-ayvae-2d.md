# TensorForger/Steppe-SDXL-to-AyVAE-2D

## Resumen

Steppe · SDXL → AyVAE-2D es un traductor de latentes desarrollado por TensorForger que convierte la salida latente final de cuatro canales de un modelo SDXL en el espacio latente de 48 canales que espera el decodificador AyVAE-2D, manteniendo fija la resolución espacial de la imagen. No genera imagenes por si mismo: actua como puente entre dos familias de espacios latentes incompatibles y permite reutilizar el decodificador y el upscaler de AyVAE-2D sobre muestras generadas con checkpoints SDXL.

La pieza es relevante porque desacopla el modelo generador del decodificador: cualquier checkpoint con el diseno latente de SDXL (SDXL 1.0, Refiner, Turbo, Animagine XL 4.0, Juggernaut XL v9, Illustrious XL) puede beneficiarse de la calidad y el escalado propio de AyVAE sin reentrenar el UNet. El paquete se publica como safetensors de 0,5 GB con licencia MIT y se integra mediante el conjunto de nodos ComfyUI-Steppe 2.1.

La arquitectura subyacente del traductor no se detalla en la model card; si se explicita su regimen de inferencia: una proyeccion aprendida de la fuente y generacion del residual en espacio AyVAE, con dos variantes, una de un paso destilada de la de cuatro pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (proyeccion aprendida de la fuente + generacion de residual en espacio AyVAE); arquitectura interna no disponible |
| Parametros totales | 100M (segun el nombre de los ficheros de pesos); no se publica desglose detallado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible; los ficheros se distribuyen en safetensors y la model card menciona BF16 en las mediciones |
| Idiomas soportados | No disponible (sin etiquetas de idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (`steppe_sdxl_to_ayvae_2d_100M_1step.safetensors` y `steppe_sdxl_to_ayvae_2d_100M_base.safetensors`) |

Dimensiones de entrada y salida:

| Elemento | Valor |
|---|---|
| Entrada | Latente SDXL `[B, 4, H/8, W/8]` |
| Salida | Latente AyVAE `[B, 48, H/8, W/8]` |
| Canales finales | Los ultimos 16 canales se ponen a cero (imagen opaca) |
| Resolucion | Se mantiene la anchura y altura originales |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El traductor opera en espacio de latentes, no en pixeles. Toma el latente final de cuatro canales de un sampler SDXL y produce un latente de 48 canales compatible con AyVAE-2D a traves de una proyeccion aprendida de la fuente y la generacion del residual en el espacio de destino. Los ultimos 16 canales de la salida se rellenan con ceros para representar una imagen opaca, lo que evita que el decodificador interprete canales de transparencia no definidos.

Existen dos variantes. La version de cuatro pasos (`base`) aplica cuatro pasos correctivos de Euler con shift 1,25. La version de un paso fue destilada a partir de la de cuatro pasos y, segun la model card, ignora la guia (guidance); se recomienda dejar `steps=0`, `hff=-1`, `guidance=1` y el ruido por defecto al usarla. Respecto a los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), no se ha publicado informacion en la model card.

Puntos tecnicos destacables extraidos de la documentacion:

| Variante | Pasos | Tiempo a 1024² (mediana de 60 ejecuciones en RTX 5090, batch 1, BF16 eager) |
|---|---:|---:|
| `steppe_sdxl_to_ayvae_2d_100M_1step.safetensors` | 1 | 32,5 ms |
| `steppe_sdxl_to_ayvae_2d_100M_base.safetensors` | 4 | 125,2 ms |

El tiempo medido incluye la transferencia CPU-GPU y el retorno, segun la model card.

## Capacidades

- Traduccion de latentes SDXL (4 canales) a latente AyVAE-2D (48 canales) a la misma resolucion de imagen.
- Compatibilidad con checkpoints de diseno latente SDXL: SDXL 1.0, SDXL Refiner, SDXL Turbo, Animagine XL 4.0, Juggernaut XL v9 e Illustrious XL.
- Con la variante de un paso, inferencia en un unico paso de traduccion y sin necesidad de guia.
- Con la variante `base`, refinamiento en cuatro pasos correctivos para mayor fidelidad de detalle.
- Integracion nativa en ComfyUI a traves de los nodos Steppe (loaders, `Steppe Translate Latent`, `AyVAE Decode`, `Steppe Upscale Latent`).
- Encadenamiento con el upscaler recursivo de 500M de Steppe-AyVAE-2D para 2x (`repeats` a 2 para 4x) antes del decodificador.
- Uso sobre latentes derivados de fotografias: `Load Image` y `VAE Encode` con `sdxl_vae.safetensors` producen un latente compatible al que aplicar la traduccion.
- **No** realiza generacion de texto, codigo, razonamiento, tool calling aptitud para agentes ni procesamiento multimodal de texto; no dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Actualizacion de calidad de un pipeline SDXL existente: si ya se dispone de generaciones en SDXL 1.0, Juggernaut XL v9 o Illustrious XL, se inserta el traductor entre el sampler y `AyVAE Decode` para reutilizar el decodificador de AyVAE sin reentrenar el UNet.
- Escalado de imagenes generadas con ComfyUI: combinacion de traductor + `Steppe Upscale Latent` con el modelo recursivo de 500M y `repeats=2` para obtener 2x o 4x manteniendo la misma semilla y el latente de origen.
- Reutilizacion de latentes de checkpoints de anime o ilustracion (Animagine XL 4.0, Illustrious XL): la model card muestra ejemplos con detalle fino (ojos, pelo, ropa) tras la traduccion y un paso posterior de ayvae.
- Trabajo desde fotografia native-super-resolution: codificacion de la imagen con `sdxl_vae.safetensors` y posterior traduccion y escalado, util cuando se necesita una ampliacion de 2x conservando textura (polen, estambres, superficies).
- Experimentacion subjectiva en investigacion sobre espacios latentes: la interpolacion entre espacios SDXL y AyVAE permite estudiar la influencia del decodificador sobre las mismas muestras con semilla fija.
- Evaluacion comparativa de decodificadores: mantener constantes generador y semilla y contrastar `sdxl_vae` frente a distintos ajustes de `AyVAE High` y `AyVAE Medium`, sobre todo en detalle fino y bordes.
- Reduccion del coste de migracion: modelos ligeros (100M) con tiempos de traduccion de 32,5 ms (1 paso) y 125,2 ms (4 pasos) permiten introducir la mejora sin cambios en la arquitectura del generador.
- Prototipado en ComfyUI: la galeria interactiva y los workflows JSON del repositorio (sunflowers, racer, anthers, knight) sirven como punto de partida reproducible para ajustar el upscaler (medianos como HFF).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos publicados son tiempos de latencia de la traduccion:

| Metrica | 1 paso | 4 pasos |
|---|---:|---:|
| Tiempo mediano a 1024² (RTX 5090, batch 1, BF16 eager) | 32,5 ms | 125,2 ms |

Ambos valores incluyen la transferencia movil CPU-GPU y vuelta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la documentacion. Por tamano de ficheros (repositorio de 0,5 GB) y precision BF16, el traductor de 100M ocupa el rango de centenas de MB en GPU; el modelo AyVAE y, en su caso, el upscaler recursivo de 500M y el UNet SDXL completan el presupuesto de memoria del pipeline.
- GPU de referencia de las mediciones: RTX 5090, con datos de latencia a 1024² y batch 1.
- Comprobacion de modelos similares: no disponible; la documentacion no incluye tablas por VRAM.
- Compatible con GPU de consumo: no se especifica; la inferencia BF16 del traductor es muy inferior a la del SDXL completo, por lo que la restriccion principal sera el presupuesto del generador.
- Despliegue: ComfyUI con el paquete ComfyUI-Steppe 2.1, instalable desde ComfyUI-Manager o con comandos de nodo (cite: `comfy node install steppe`).
- Rutas de ficheros para instalacion manual: el fichero de traductor va en `models/latent_translate_models/` y `ayvae_2d.safetensors` en `models/vae/`.
- Latencia y throughput: 32,5 ms y 125,2 ms respectivamente a 1024² en RTX 5090; el traductor no expone mas datos agregados.
- Nodo de streaming y ahorro de memoria: se recomienda elegir `Medium` en `AyVAE Decode` cuando prima la velocidad, y `High` cuando interesa detalle.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto (equiv. resolucion) | Licencia | Disponibilidad | Traduccion de latentes | Datos comparables |
|---|---|---:|---|---|---|---|---|
| Steppe · SDXL → AyVAE-2D | Traductor latente SDXL a AyVAE | ~100M (1 paso y 4 pasos) | Resolucion de imagen fija, ej. 1024² | MIT | Hugging Face, ComfyUI-Steppe | Nativa | 32,5 ms y 125,2 ms a 1024² |
| AyVAE-2D | Decodificador VAE (48 canales) | No disponible | No disponible | No disponible | Hugging Face | No (decodifica) | No disponible |
| Steppe-AyVAE-2D (Recursive 500M) | Upscaler latente recursivo | ~500M | Escalado 2x y 4x (repeats) | No disponible | Hugging Face | No (escala) | No disponible |
| SDXL VAE (`sdxl_vae.safetensors`) | Decodificador VAE de 4 canales | No disponible | No disponible | No disponible | Hugging Face (SDXL) | No | No disponible |

Tabla resumida: los modelos con los que se compara no tienen resultados publicados en esta informacion; la unica metrica numerica disponible es la del traductor de Steppe. No se dispone de modelos equivalentes de traduccion latente con resultados comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta ninguno; el modelo heredara sesgos de las imagenes generadas por SDXL y del decodificador procedente en cuanto a alucinaciones de rasgos y sesgos esteticos.
- Riesgo de alucinacion: en espacio de imagen, el traductor puede introducir artefactos y detalle inventado en zonas de textura lisa; la model card avisa de que, incluso con semillas fijas, los detalles finos pueden variar entre ejecuciones.
- Restriccion de compatibilidad: solo es valido con checkpoints que usen el diseno latente de SDXL. SD 1.5 tambien usa cuatro canales, pero los pesos de los traductores son distintos.
- Con el Refiner: se debe traducir la muestra final, no intermedios.
- Restricciones de configuracioon: la variante de un paso ignora la guia; usar `guidance` distinto de 1 no tiene efecto. La variante `base` aplica cuatro pasos Euler con shift 1,25 y no debe ser confundida con el traductor de un paso.
- Canal de transparencia: los ultimos 16 canales se rellenan con ceros (imagen opaca); no hay soporte de alpha real.
- Entrenamiento: los datos de entrenamiento no se publican, lo que impide auditar composicion, posible contaminacion de estetica ni cobertura de dominios.
- Licencias: la licencia del traductor es MIT; la de AyVAE-2D y las de los checkpoints SDXL involucrados (incluidos Refiner, Turbo, Animagine, Juggernaut, Illustrious) no estan resueltas en esta informacion y pueden imponer condiciones distintas para uso comercial. Verificar la licencia de cada componente.
- Rendimiento sujeto a variacion numericamente sensible de precision y backend: las mediciones se obtuvieron en eager BF16 y no justifican extrapolarse a otros backends.
- No apto para tareas de texto, codigo, razonamiento, tool calling ni para agentes.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-SDXL-to-AyVAE-2D
- Galeria interactiva (Space): https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Space de escalado: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Fichero de pesos de un paso: https://huggingface.co/TensorForger/Steppe-SDXL-to-AyVAE-2D/blob/main/steppe_sdxl_to_ayvae_2d_100M_1step.safetensors
- Fichero de pesos base: https://huggingface.co/TensorForger/Steppe-SDXL-to-AyVAE-2D/blob/main/steppe_sdxl_to_ayvae_2d_100M_base.safetensors
- AyVAE-2D en Hugging Face: https://huggingface.co/TensorForger/AyVAE-2D
- Fichero del decodificador: https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
- Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- Ejemplos de workflow citados en la model card: `examples/sunflowers.json`, `examples/racer.json`, `examples/anthers.json`, `examples/knight.json`, `examples/steppe_anthers.png`
- Imagen de referencia del conjunto Axis-V1: https://huggingface.co/datasets/refine-axis/axis-v1_1k/blob/main/Nature_%26_Macro%20Texture/nature%26macro_125.jpg
- Licencia CC BY 4.0 del ejemplo: https://creativecommons.org/licenses/by/4.0/
- Modelos compatibles: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0, https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0, https://huggingface.co/stabilityai/sdxl-turbo, https://huggingface.co/cagliostrolab/animagine-xl-4.0, https://huggingface.co/RunDiffusion/Juggernaut-XL-v9, https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0
