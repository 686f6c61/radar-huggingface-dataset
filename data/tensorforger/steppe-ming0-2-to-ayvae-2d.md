# TensorForger/Steppe-Ming0.2-to-AyVAE-2D

## Resumen

Steppe-Ming0.2-to-AyVAE-2D es un traductor de latentes (*latent translator*) desarrollado por TensorForger que convierte latentes de los modelos Ming-Image (versiones 0.1 Design, 0.2 Design y 0.2 Design-Layer) y de Qwen-Image-Layered al espacio latente del VAE AyVAE-2D. No es un modelo generativo de imagenes en sentido estricto, sino un modulo de traduccion entre dos representaciones latentes: recibe un tensor de 16 canales y lo transforma en uno de 48 canales, manteniendo fijas las dimensiones espaciales originales (H/8 x W/8). Los 48 canales resultantes incluyen 32 canales de color y 16 canales de opacidad, lo que permite obtener directamente imagenes RGBA con canal alfa.

El modelo esta disenado para integrarse en flujos de ComfyUI mediante el nodo Steppe Translate Latent, y su relevancia practica reside en que desbloquea la generacion de recortes con transparencia (cutouts RGBA) a partir de modelos que originalmente producen latentes sin canal alfa, ademas de habilitar el reescalado latente mediante el modelo complementario Steppe-AyVAE-2D. El repositorio ocupa 0,5 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (no disponible la arquitectura interna detallada) |
| Parametros totales | No disponible (el archivo de pesos principal es `steppe_ming_0_2_to_ayvae_2d_100M_1step.safetensors`, aproximadamente 100M segun el nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del traductor (tipo de red, numero de capas, mecanismo de atencion o convolution). Lo que si se especifica es su interfaz funcional: mapea un tensor de entrada de forma `[B, 16, H/8, W/8]` a un tensor de salida `[B, 48, H/8, W/8]`, preservando la resolucion espacial. Los 16 canales de entrada corresponden al espacio latente compartido por Ming-Image Design y Qwen-Image-Layered (que emplean un VAE RGBA), y los 48 canales de salida corresponden al espacio latente de AyVAE-2D.

El modelo se distribuye en variantes de uno y cuatro pasos (`1step` y `4step`), lo que sugiere un entrenamiento orientado a destilacion o a inferencia rapida con pocos pasos de muestreo. La model card indica que el traductor de un paso ignora los parametros de *guidance* y que, para uso manual, debe configurarse con `steps=0`, `hff=-1` y `guidance=1`. No se han publicado datos sobre volumen de entrenamiento, composicion del dataset ni uso de tecnicas como RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Traduccion de latentes entre espacios: convierte latentes de Ming-Image 0.1 Design, Ming-Image 0.2 Design, Ming-Image 0.2 Design-Layer y Qwen-Image-Layered al espacio de AyVAE-2D.
- Generacion de imagenes RGBA: el latente de salida incluye 16 canales de opacidad junto a 32 canales de color, lo que permite decodificar directamente PNG con transparencia.
- Soporte de capas: en el caso de modelos por capas (Design-Layer, Qwen-Image-Layered), se debe seleccionar una capa del stack antes de traducir.
- Compatibilidad con reescalado latente: el latente traducido puede pasar por el modelo complementario Steppe-AyVAE-2D para realizar ampliaciones de 2x (una pasada) o 4x (dos pasadas) sin volver a ejecutar el generador.
- Integracion en ComfyUI: nodos Steppe Translate Latent, Load Steppe Translator, Load AyVAE, AyVAE Decode y Steppe Upscale Latent.
- Salida dual: imagen RGBA y mascara de ComfyUI (donde el blanco indica transparencia).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Recortes con transparencia para diseno grafico: a partir de una muestra generada con Ming-Image Design, el traductor produce un latente con canal alfa que se decodifica como PNG RGBA, listo para componerse sobre fondos arbitrarios sin trabajo manual de segmentacion.
- Ampliacion de imagenes generadas: encadenando el traductor con Steppe-AyVAE-2D se obtienen ampliaciones de 2x o 4x del latente sin regenerar la imagen, lo que reduce coste computacional frente a un nuevo muestreo a mayor resolucion.
- Integracion en pipelines de ComfyUI: los nodos Steppe permiten insertar la traduccion y el reescalado en flujos existentes de generacion con Ming-Image o Qwen-Image-Layered, descargando los pesos automaticamente en el primer uso.
- Extraccion de capas individuales: en modelos por capas (Design-Layer, Qwen-Image-Layered), permite exportar una capa concreta como RGBA independiente para composicion por capas en herramientas de edicion.
- Flujos de imagen a imagen con transparencia: a partir de una fotografia codificada con el VAE de Ming-Image, el traductor y el upscaler generan una version ampliada; la model card muestra un ejemplo con una scooter blanca sobre estuco naranja.
- Prototipado de assets para videojuegos o interfaces: la salida RGBA directa evita pasos intermedios de recorte y permite generar sprites o elementos de UI con transparencia a partir de modelos generativos.
- Comparacion de decodificadores: el traductor permite evaluar la calidad de AyVAE-2D frente al decodificador nativo de Ming-Image sobre el mismo latente, util para decidir que VAE usar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparaciones visuales cualitativas (reyes pescadores, refresco de melocoton, reloj de bolsillo alado, galeon, scooter) con valores de HFF del upscaler (por ejemplo, 0,81 a 0,69 en el ejemplo del rey pescador), pero no tablas de metricas estandar como FID, PSNR o SSIM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,5 GB y el archivo de pesos principal ronda los 100M de parametros, por lo que la huella de memoria del traductor es pequena (del orden de cientos de MB en fp16/bf16), aunque el consumo total dependera del VAE y del generador que acompanen al flujo.
- GPU recomendadas: no disponible. Por el tamano del modulo, cualquier GPU consumer con suficiente VRAM para el pipeline completo de ComfyUI (generador + VAE + upscaler) deberia poder ejecutarlo.
- Cabe en GPU consumer: previsiblemente si, siempre que el resto del pipeline (Ming-Image o Qwen-Image-Layered y AyVAE-2D) quepa en memoria; no se especifican modelos concretos.
- Opciones de despliegue: ComfyUI (via ComfyUI-Steppe 2.0, instalable desde ComfyUI-Manager o con `comfy node install steppe`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un traductor de latentes).
- Latencia y throughput: no disponibles. La model card indica que la variante de un paso es mas rapida y que el decodificador AyVAE puede configurarse en modo High (mas detalle) o Medium (mas velocidad).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El unico modulo relacionado mencionado es Steppe-Wan2.1-to-AyVAE-2D, que cumple una funcion analoga para el VAE RGB de Qwen-Image (ruta Wan 2.1), pero no se ofrecen datos comparativos de rendimiento.

| Modelo | Funcion | Entrada | Salida | Licencia |
|---|---|---|---|---|
| Steppe-Ming0.2-to-AyVAE-2D | Traductor de latentes | 16 canales (Ming-Image / Qwen-Image-Layered) | 48 canales (AyVAE-2D, RGBA) | MIT |
| Steppe-Wan2.1-to-AyVAE-2D | Traductor de latentes | VAE RGB de Qwen-Image (ruta Wan 2.1) | AyVAE-2D | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo autonomo: requiere un latente de entrada producido por Ming-Image 0.1/0.2 Design, Design-Layer o Qwen-Image-Layered; no genera imagenes desde texto ni desde ruido.
- En modelos por capas es obligatorio seleccionar una capa del stack antes de traducir; no procesa el stack completo de una vez.
- Los detalles finos pueden variar entre ejecuciones aunque las semillas esten fijas, segun advierte la model card.
- El traductor de un paso ignora el parametro de guidance; usar valores distintos de los recomendados (`steps=0`, `hff=-1`, `guidance=1`) puede degradar el resultado.
- La salida RGBA depende de habilitar `decode_alpha` en el decodificador; sin esa opcion se obtiene RGB opaco.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no procesa texto; los sesgos heredados dependeran del generador de origen y del dataset de entrenamiento del traductor, que no se detalla.
- La licencia MIT permite uso comercial, pero los modelos de origen (Ming-Image, Qwen-Image-Layered) y el VAE AyVAE-2D tienen sus propias licencias que deben verificarse por separado.
- No hay informacion sobre cuantizacion ni sobre requisitos minimos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/TensorForger/Steppe-Ming0.2-to-AyVAE-2D
- Galeria interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de ampliacion: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Modelo complementario Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- VAE AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- Traductor Steppe-Wan2.1-to-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-Wan2.1-to-AyVAE-2D
- Ming-Image 0.2 Design: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Ming-Image 0.2 Design-Layer: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Ming-Image 0.1 Design: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design
- Qwen-Image-Layered: https://huggingface.co/Qwen/Qwen-Image-Layered
- Dataset Axis-V1 (fuente del ejemplo de la scooter): https://huggingface.co/datasets/refine-axis/axis-v1_1k/blob/main/Vehicles_Photo/vehicles_037.jpg
