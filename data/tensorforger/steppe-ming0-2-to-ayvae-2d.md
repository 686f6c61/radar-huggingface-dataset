# TensorForger/Steppe-Ming0.2-to-AyVAE-2D

## Resumen

Steppe · Ming-Image 0.2 → AyVAE-2D es un traductor de latentes de 100M de parametros publicado por TensorForger. Su funcion es convertir latentes generados por los modelos Ming-Image 0.2 Design, Ming-Image 0.2 Design-Layer, Ming-Image 0.1 Design y Qwen-Image-Layered (espacio de 16 canales, resolucion H/8 × W/8) al espacio latente del VAE AyVAE-2D, de 48 canales, donde 32 canales codifican color y 16 codifican opacidad. El resultado permite decodificar directamente a PNG con canal alfa sin reentrenar ni volver a muestrear el modelo generador.

La pieza clave es que transporta color y opacidad de forma conjunta, de modo que un recorte generado por un modelo de capas puede llegar a un RGBA PNG o pasar antes por un upscaler latente. Se distribuye como safetensors de un solo paso (variante `steppe_ming_0_2_to_ayvae_2d_100M_1step.safetensors`) para el nodo Steppe Translate Latent de ComfyUI-Steppe 2.1, y esta disenado para encadenarse con Steppe-AyVAE-2D (Recursive 500M) para reescalados de 2× y 4×.

Es relevante porque resuelve el problema practico del desacoplamiento entre VAEs en pipelines de imagen por capas: en lugar de forzar al generador a trabajar en el espacio de un VAE distinto, se inserta un traductor ligero entre ambos. El repo ocupa 0,5 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (latent-to-latent) de 100M de parametros, disenado para operar en ComfyUI |
| Parametros totales | 100M (segun el nombre del fichero de pesos `..._100M_1step.safetensors`) |
| Parametros activos | no disponible (no consta que sea un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en bf16 segun el ecosistema Ming-Image; el repo no detalla variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica: modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension latente de entrada | 16 canales, H/8 × W/8 |
| Dimension latente de salida | 48 canales (32 color + 16 opacidad), H/8 × W/8 |
| Pasos de inferencia | 1 paso (variante `_1step`), con ejemplos tambien de 4 pasos |
| Pipeline declarado | image-to-image |
| Tamano del repositorio | 0,5 GB |
| Fecha de creacion | 2026-12-21 |
| Ultima actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

Se trata de un traductor de latentes, no de un modelo generativo completo: mapea `[B, 16, H/8, W/8]` a `[B, 48, H/8, W/8]` manteniendo fijas la anchura y la altura originales. El modelo no reconstruye la imagen en espacio de pixeles, sino que transforma el latente de origen al espacio de 48 canales de AyVAE-2D, donde los 16 canales adicionales representan la canal de opacidad. La arquitectura interna concreta (tipo de bloques, atencion o convolucion) no se detalla en la informacion disponible.

El entrenamiento se orienta a la compatibilidad con el ecosistema: los modelos Ming-Image Design y Qwen-Image-Layered comparten el VAE RGBA de 48 canales, por lo que el traductor cubre la entrada de 16 canales de los modelos Ming-Image y de Qwen-Image-Layered. La variante publicada funciona en 1 paso; la documentacion indica que los pasos, `hff` y `guidance` deben quedarse en `steps=0`, `hff=-1`, `guidance=1`, porque el traductor de un paso ignora la guia. Se documentan tambien ejemplos con traductor de 4 pasos y con HFF en valores como 0,81 y 0,84 (parametro del upscaler, no del traductor). No se publican datos sobre el numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Traduccion de latentes 16 → 48 canales entre Ming-Image 0.2 Design, 0.2 Design-Layer, 0.1 Design y Qwen-Image-Layered hacia AyVAE-2D, sin alterar las dimensiones espaciales.
- Carga conjunta de color (32 canales) y opacidad (16 canales), habilitando decodificacion directa a PNG RGBA mediante `decode_alpha`.
- Salida opcional de mascara de opacidad nativa de ComfyUI (el blanco indica transparencia), aprovechable en composicion posterior.
- Compatibilidad con seleccion de una sola capa antes de la traduccion cuando la entrada proviene de una pila de capas de Qwen-Image-Layered.
- Traduccion en 1 paso, con variante de 4 pasos documentada para mayor fidelidad.
- Encadenamiento con `Steppe Upscale Latent` (Recursive 500M de Steppe-AyVAE-2D) para 2× y 4×, manteniendo el generador ejecutandose una sola vez.
- Integracion con ComfyUI via ComfyUI-Steppe 2.1, instalable desde ComfyUI-Manager o con `comfy node install steppe`, y carga automatica de pesos en el primer uso.
- Capacidad de trabajar tanto con latentes de imagen generada como con latentes de una fotografia codificada con `ming_image_vae_bf16.safetensors` (flujo RGB opaco).

## Casos de uso

- Generacion de recortes con transparencia: a partir de una muestra de Ming-Image 0.2 Design-Layer, se selecciona una capa, se traduce al espacio AyVAE-2D y se decodifica con `decode_alpha` para obtener un PNG RGBA listo para composicion. Es adecuado porque el traductor transporta los canales de opacidad junto con los de color.
- Upscaling de assets en pipeline unico: se genera una imagen, se traduce una sola vez y se aplica dos pasadas de Recursive 500M con `repeats=2` para obtener 4× sin reejecutar el modelo generador, lo que reduce el coste de generacion en produccion.
- Migracion de pilas de capas de Qwen-Image-Layered: cada capa se traduce por separado y se decodifica en RGBA, permitiendo reconstruir composiciones multicapa con alfa real en lugar de mascaras aproximadas.
- Reconstruccion de fotografias: el flujo documentado con `Load Image → VAE Encode` usando `ming_image_vae_bf16.safetensors` sobre una imagen de 608×832 y posterior traduccion y reescalado a 1216×1664 muestra que el modelo sirve para ampliar fotos reales manteniendo coherencia en lineas repetidas.
- Produccion de assets para ComfyUI: los workflows JSON incluidos y las tarjetas PNG a tamano completo permiten arrastrar y soltar en el canvas, lo que agiliza el prototipado de material grafico con transparencia en equipos que ya trabajan con el nodo Steppe.
- Prototipado de interfaces y material de merchandising: la combinacion de recorte RGBA y reescalado 2×/4× es utilisable para iconografia, pegatinas o estampados donde se requiere fondo transparente y bordes limpios.
- Evaluacion comparativa de VAEs: el propio autor documenta galerias con recortes emparejados frente a una ampliacion bicubica del decode nativo, por lo que el modelo sirve como referencia tecnica para medir el impacto de cambiar de espacio latente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card aporta valores de parametros operativos de los ejemplos (HFF 0,81 y 0,84, guidance 1 y 1,1, 1 y 4 pasos de traductor, Recursive 500M con nivel High), pero no cifras de metricas cuantitativas como PSNR, SSIM, LPIPS ni FID.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 100M de parametros en bf16, el peso del traductor ocupa aproximadamente 0,2 GB; el consumo total lo dominan el modelo generador (Ming-Image o Qwen-Image-Layered) y el VAE AyVAE-2D.
- En una resolucion de ~608×832, los latentes que se manejan son de 16 o 48 canales a H/8 × W/8, por lo que el overhead del traductor es bajo frente al del decodificador.
- GPU recomendadas: no disponible. El repositorio no publica una lista de GPU recomendadas; el cuello de botella es el generador y el VAE, no el traductor.
- Compatibilidad con GPU de consumo: no disponible. No hay datos en la informacion proporcionada.
- Opciones de despliegue: ComfyUI mediante ComfyUI-Steppe 2.1 (nodo **Steppe Translate Latent**), instalado desde ComfyUI-Manager o con `comfy node install steppe`. En instalacion manual, el traductor va en `models/latent_translate_models/` y `ayvae_2d.safetensors` en `models/vae/`.
- Latencia y throughput: no disponibles. Solo se indica que la variante de 1 paso es la mas rapida y que el traductor ignora `guidance` y opera con `steps=0`, `hff=-1`, `guidance=1`.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada → salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Steppe · Ming-Image 0.2 → AyVAE-2D | Traductor de latentes 100M, 1 paso | 16 ch → 48 ch (32 color + 16 opacidad) | MIT | Hugging Face, ComfyUI |
| Steppe · Wan 2.1 → AyVAE-2D | Traductor de latentes para el VAE RGB de Qwen-Image | Segun la model card, ruta para el VAE trasero RGB de Wan 2.1 | MIT (mismo autor) | Hugging Face |
| Steppe-AyVAE-2D (Recursive 500M) | Upscaler latente, 1 paso | Latente AyVAE-2D → latente AyVAE-2D (2×/4×) | MIT (mismo autor) | Hugging Face |
| AyVAE-2D | VAE de 48 canales | Latente 48 ch ↔ imagen RGBA | MIT (mismo autor) | Hugging Face |

No se dispone de una comparativa cuantitativa (parametros, contexto, rendimiento) frente a traductores de latentes de terceros: los datos disponibles solo cubren los componentes del propio ecosistema Steppe. No disponibles resultados numericos de comparacion.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; al ser un traductor latente, hereda las sesgos del modelo generador de origen (Ming-Image o Qwen-Image-Layered) que produzca el latente.
- Alucinacion: al operar sobre latentes y no sobre pixeles, el modelo puede introducir artefactos en detalles finos; la propia documentacion advierte de que con semillas fijas los detalles finos pueden variar entre ejecuciones.
- Restriccion de entrada: solo acepta latentes de 16 canales de los modelos listados (Ming-Image 0.2 Design, 0.2 Design-Layer, 0.1 Design y Qwen-Image-Layered). El VAE RGB original de Qwen-Image requiere la ruta distinta Steppe-Wan2.1-to-AyVAE-2D.
- Seleccion de capa: cuando la entrada es una pila de capas hay que seleccionar una antes de traducir; no se documenta el comportamiento sobre pilas completas.
- Parametros de inferencia: el traductor de 1 paso ignora la guia; dejar `steps=0`, `hff=-1`, `guidance=1`. Los valores de HFF y guidance que aparecen en las galerias corresponden al upscaler, no al traductor, y confundirlos puede degradar el resultado.
- Resolucion: la anchura y altura originales se mantienen fijas; no hay reescalado dentro del traductor y cualquier ampliacion depende de Steppe-AyVAE-2D.
- Licencia: MIT, permisiva para uso comercial y modificacion, con la obligacion habitual de conservar el aviso de copyright y la declaracion de licencia. No se declaran restricciones adicionales de uso.
- Entrenamiento y evaluacion: no se publican detalles del dataset de entrenamiento ni metricas de calidad; la ausencia de benchmarks limita la validacion objetiva en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-Ming0.2-to-AyVAE-2D
- Galeria interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de reescalado: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Extension ComfyUI: https://github.com/TensorForger/ComfyUI-Steppe
- VAE AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- Pesos del VAE: https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
- Upscaler Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- Ruta Wan 2.1: https://huggingface.co/TensorForger/Steppe-Wan2.1-to-AyVAE-2D
- Ming-Image 0.2 Design: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Ming-Image 0.2 Design-Layer: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Ming-Image 0.1 Design: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design
- Qwen-Image-Layered: https://huggingface.co/Qwen/Qwen-Image-Layered
- Ejemplo de workflow (Kingfisher): examples/kingfisher.json (en el repositorio del modelo)
- Ejemplo de workflow (Peach soda): examples/peach_soda.json (en el repositorio del modelo)
- Ejemplo de workflow (Pocket watch): examples/pocket_watch.json (en el repositorio del modelo)
- Ejemplo de workflow (Galleon): examples/galleon.json (en el repositorio del modelo)
- Ejemplo de workflow (Scooter): examples/scooter.json (en el repositorio del modelo)
- Fotografia de origen (Axis-V1): https://huggingface.co/datasets/refine-axis/axis-v1_1k/blob/main/Vehicles_Photo/vehicles_037.jpg
- Licencia CC BY 4.0 de la fotografia de origen: https://creativecommons.org/licenses/by/4.0/
