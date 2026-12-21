# TensorForger/Steppe-Wan2.1-to-AyVAE-2D

## Resumen

Steppe-Wan2.1-to-AyVAE-2D es un traductor de latentes (latent translator) desarrollado por TensorForger que convierte representaciones latentes generadas con el VAE de Wan 2.1 (16 canales) al espacio latente de AyVAE-2D (48 canales), manteniendo fijas las dimensiones espaciales originales de la imagen. Forma parte de la coleccion Steppe 2, una familia de utilidades orientadas a flujos de trabajo de generacion y escalado de imagenes en ComfyUI.

El modelo resuelve un problema concreto de interoperabilidad: permite reutilizar imagenes generadas por Qwen-Image (original, 2512, Edit, Edit 2509, Edit 2511), Wan 2.1, Wan 2.2 A14B, Krea 2 Turbo, Anima Base 1.0, FireRed Image Edit 1.1 o JoyAI Image Edit y decodificarlas con AyVAE-2D sin regenerar la imagen. El checkpoint distribuido en este repositorio es la variante 2D de 100M de parametros y un paso (`steppe_wan_2_1_to_ayvae_2d_100M_1step.safetensors`), con un tamano de repo de 0,7 GB.

Es relevante ahora porque el ecosistema de modelos de difusion de imagen ha fragmentado sus espacios latentes (16 vs 48 canales, distintos VAEs por familia), y herramientas de traduccion de latentes como esta evitan perder detalle al cambiar de decodificador o al encadenar escalados 2x/4x con el upscaler Steppe-AyVAE-2D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (latent translator) sobre espacios VAE; no disponible el detalle interno exacto |
| Parametros totales | 100M (variante 1-step incluida en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`steppe_wan_2_1_to_ayvae_2d_100M_1step.safetensors`) |

## Arquitectura y entrenamiento

El modelo actua como un traductor entre dos espacios latentes de autoencoder variacional: recibe un tensor de entrada de forma `[B, 16, H/8, W/8]` procedente del VAE de Wan 2.1 (o del VAE original de Qwen-Image) y produce un tensor de salida `[B, 48, H/8, W/8]` compatible con AyVAE-2D. Las dimensiones de anchura y altura se mantienen fijas, y los ultimos 16 canales de la salida se rellenan con ceros para representar una imagen opaca. El modelo opera sobre una unica imagen o un unico fotograma latente; para secuencias de video se indica usar la variante Steppe-Wan2.1 con el VAE de video original.

La variante incluida en este repositorio es de un solo paso (1-step) y 100M de parametros. La model card indica que el traductor de un paso ignora la guia (guidance), por lo que se recomienda dejar `steps=0`, `hff=-1`, `guidance=1` y el ruido por defecto. No se proporcionan datos sobre el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; esta informacion no esta disponible.

## Capacidades

- Traduccion de latentes de imagen desde el VAE de Wan 2.1 (16 canales) al espacio de AyVAE-2D (48 canales).
- Compatibilidad con latentes de Qwen-Image (original, 2512, Edit, Edit 2509, Edit 2511), Wan 2.1, Wan 2.2 A14B T2V/I2V, Krea 2 Turbo, Anima Base 1.0, FireRed Image Edit 1.1 y JoyAI Image Edit.
- Operacion sobre una unica imagen o un unico fotograma latente; no soporta video de forma nativa (para video se indica usar Steppe-Wan2.1).
- Integracion con ComfyUI mediante los nodos de ComfyUI-Steppe 2.0 (Load Steppe Translator, Steppe Translate Latent, Load AyVAE, AyVAE Decode, Steppe Upscale Latent).
- Encadenamiento con el upscaler Steppe-AyVAE-2D (modelo 500M one-step) para escalados 2x y 4x.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes; es un modelo exclusivamente de imagen.

## Casos de uso

- Escalado de imagenes generadas con Qwen-Image 2512: se traduce el latente al espacio de AyVAE-2D y se decodifica con AyVAE en modo High para obtener detalle fino en zonas como joyeria, tejidos o texto, como ilustra el ejemplo de la opera de Pekin a 4x.
- Flujos de trabajo en ComfyUI con Krea 2 Turbo: se selecciona `qwen_image_vae.safetensors` y el traductor de Wan 2.1 para reutilizar imagenes generadas con Krea 2 sin regenerarlas, y se aplica el upscaler Steppe-AyVAE-2D para 2x o 4x.
- Migracion de pipelines heredados basados en Wan 2.1: permite seguir usando checkpoints y latentes existentes mientras se adopta AyVAE-2D como decodificador, evitando reentrenar o regenerar el banco de imagenes.
- Post-procesado de imagenes de Anima Base 1.0: el traductor acepta latentes de Anima y los lleva a AyVAE-2D, util para flujos de edicion que necesitan mayor fidelidad en bordes y texturas.
- Integracion en herramientas de edicion de imagen (FireRed Image Edit 1.1, JoyAI Image Edit): tras la edicion, el latente resultante se traduce y se decodifica con AyVAE para conservar detalle en la salida final.
- Experimentacion con decodificadores alternativos: investigadores que comparan la calidad de distintos VAEs pueden mantener el mismo latente fuente y decodificarlo con AyVAE-2D sin volver a ejecutar el generador, ya que el generador se ejecuta una sola vez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos cualitativos (galeria de escalado con comparaciones bicubic vs Steppe a 2x y 4x) y parametros de configuracion como HFF y guidance, pero no cifras de metricas estandar como PSNR, SSIM, LPIPS o FID.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint ocupa 0,7 GB en disco (100M de parametros), por lo que la huella en VRAM del traductor es pequena; el consumo dominante proviene del VAE de entrada, AyVAE-2D y el generador de imagen.
- GPU recomendadas: no disponible. Al ser un modelo de 100M de parametros, es previsible que quepa en GPU consumer, pero la model card no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en consumer GPU: no confirmado en la informacion disponible; el tamano del checkpoint sugiere que si, condicionado por el resto del pipeline.
- Opciones de despliegue: ComfyUI mediante ComfyUI-Steppe 2.0 (instalable desde ComfyUI-Manager o con `comfy node install steppe`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. La model card indica que los detalles finos pueden variar entre ejecuciones aunque las semillas sean fijas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada -> Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe-Wan2.1-to-AyVAE-2D | Traductor de latentes 2D | 100M (1-step) | 16 canales -> 48 canales | Apache 2.0 | Hugging Face (TensorForger) |
| Steppe-Wan2.1 | Traductor de latentes para video | no disponible | Latente Wan 2.1 -> VAE de video original | no disponible | Hugging Face (TensorForger) |
| Steppe-AyVAE-2D | Upscaler de latentes | 500M (1-step) | Latente AyVAE -> latente AyVAE escalado | no disponible | Hugging Face (TensorForger) |
| AyVAE-2D | VAE / decodificador | no disponible | Latente 48 canales -> imagen | no disponible | Hugging Face (TensorForger) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El traductor opera sobre una unica imagen o un unico fotograma latente; no es adecuado para video (para video se indica usar Steppe-Wan2.1).
- Wan 2.2 TI2V-5B usa un VAE de 48 canales distinto y no es compatible con este traductor.
- Los ultimos 16 canales de la salida se rellenan con ceros, lo que representa una imagen opaca; no se contempla transparencia.
- La variante 1-step ignora la guia (guidance); configurar valores distintos de `steps=0`, `hff=-1`, `guidance=1` puede degradar el resultado.
- Los detalles finos pueden variar entre ejecuciones aunque las semillas sean fijas.
- No se proporcionan datos de sesgos, alucinacion ni limitaciones de idioma porque el modelo no genera texto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos fuente cuyos latentes se traducen (Qwen-Image, Wan, Krea 2, Anima, FireRed, JoyAI), que pueden tener restricciones propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-21; se trata de un artefacto reciente sin validacion comunitaria extensa.
- No hay informacion sobre cuantizaciones ni sobre requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/TensorForger/Steppe-Wan2.1-to-AyVAE-2D
- Galeria interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de escalado: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Steppe-Wan2.1 (variante de video): https://huggingface.co/TensorForger/Steppe-Wan2.1
- Steppe-AyVAE-2D (upscaler): https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
- Qwen-Image-2512: https://huggingface.co/Qwen/Qwen-Image-2512
- Qwen-Image-Edit: https://huggingface.co/Qwen/Qwen-Image-Edit
- Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Wan 2.1: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Wan 2.2 A14B T2V: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
- Wan 2.2 A14B I2V: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Krea 2 Turbo: https://huggingface.co/Comfy-Org/Krea-2
- Anima Base 1.0: https://huggingface.co/circlestone-labs/Anima
- FireRed Image Edit 1.1: https://huggingface.co/FireRedTeam/FireRed-Image-Edit-1.1-ComfyUI
- JoyAI Image Edit: https://huggingface.co/Comfy-Org/JoyAI-Image-Edit
