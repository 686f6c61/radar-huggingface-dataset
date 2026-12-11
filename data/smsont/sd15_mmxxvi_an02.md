# smsont/sd15_MMXXVI_an02

## Resumen

MMXXVI-an02_artstyle_v1 es un fine-tune completo del U-Net de Stable Diffusion 1.5, construido a partir del checkpoint DreamShaper 8 de digiplay. Lo desarrolla el usuario smsont y se publica en Hugging Face bajo el identificador smsont/sd15_MMXXVI_an02. El modelo resuelve un problema acotado: desplazar el estilo visual de DreamShaper 8 hacia un perfil de ilustracion y arte generico, sin necesidad de introducir palabras disparadoras en el prompt.

Tecnicamente se trata de un checkpoint completo (no un LoRA) entrenado con el script `fine_tune.py` de kohya en una GPU Colab T4. El entrenamiento se hizo sobre un dataset pequeno de 166 imagenes durante 40 epochs (unas 1680 iteraciones del optimizador), con el text encoder tambien entrenado y pesos guardados en fp16. El checkpoint publicado corresponde a la epoch 32 de 40.

Es relevante para quienes trabajan con pipelines de SD 1.5 y buscan un modelo de estilo con licencia CreativeML OpenRAIL-M, facil de cargar con `from_single_file` en diffusers y compatible con el ecosistema habitual (schedulers tipo DPMSolver++, hires fix, ADetailer). Al ser un derivado de SD 1.5, hereda su resolucion nativa de 512 px y su arquitectura de text-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (U-Net + text encoder CLIP + VAE), fine-tune completo |
| Parametros totales | no disponible (arquitectura SD 1.5, aproximadamente 860 M en U-Net; dato no publicado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; limite practico de 77 tokens CLIP, no confirmado en la model card) |
| Tipos de cuantizacion | pesos en fp16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (los prompts en ingles son el uso convencional en SD 1.5; no declarado) |
| Licencia | creativeml-openrail-m (ademas, sujeto a la licencia del modelo base DreamShaper 8) |
| Formato de pesos | safetensors (checkpoint unico `MMXXVI-an02_artstyle_v1-000032.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es la de Stable Diffusion 1.5: un U-Net con bloques de atencion cruzada que recibe embeddings del text encoder CLIP y genera latentes que el VAE decodifica a imagen. El autor realizo un fine-tune completo del U-Net (no un adaptador) con el script `fine_tune.py` de kohya, entrenando tambien el text encoder con un learning rate de 1e-06. El U-Net se entreno con LR 5e-06, scheduler coseno y 84 pasos de warmup, usando AdamW8bit, min-SNR gamma 5, flip augmentation y caption dropout de 0,05.

El dataset consta de 166 imagenes a resolucion con tope de area de 512 px, con buckets entre 256 y 768 y sin upscaling. Se entrenaron 40 epochs (aproximadamente 1680 pasos del optimizador) con batch 1 y acumulacion de gradientes 4, en precision mixta fp16 y guardando pesos en fp16. El checkpoint publicado es la epoch 32 de 40. No se documentan etapas de RLHF, DPO ni tecnicas de decodificacion especulativa; es un fine-tune supervisado clasico de difusion.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts descriptivos, con estilo de arte e ilustracion generico.
- No requiere palabra disparadora: el autor indica que basta con describir contenido y composicion, sin describir el estilo en el prompt.
- Entrenado con CLIP skip 1, que es el valor que debe usarse en inferencia para reproducir el comportamiento del entrenamiento.
- Compatible con el ecosistema SD 1.5: schedulers alternativos (DPMSolverMultistep con Karras y dpmsolver++), hires fix, ADetailer e inpainting para refinado de rostros.
- Soporte de prompt negativo (el ejemplo de la model card usa "low quality, blurry, watermark").
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento; no aplica a un modelo de difusion de este tipo.
- Capacidades multilingues no declaradas: no hay informacion sobre el rendimiento con prompts en idiomas distintos del ingles.

## Casos de uso

- Ilustracion de articulos y blogs: generar imagenes de acompanamiento con un estilo de ilustracion consistente usando prompts descriptivos, sin necesidad de mantener una palabra disparadora en cada peticion.
- Creacion de concept art y bocetos: producir variaciones rapidas de composiciones y personajes a 512x768 con 28 pasos y guidance 6,5, segun la configuracion recomendada por el autor.
- Generacion de assets para prototipos de producto: crear placeholders visuales con estetica de ilustracion para maquetas de interfaz o presentaciones internas.
- Pipelines de generacion por lotes en servidor: al ser un checkpoint SD 1.5 estandar en safetensors, se puede cargar con diffusers o integrar en flujos basados en ComfyUI/Automatic1111 para produccion por lotes.
- Refinado de retratos y caras: combinar la salida con ADetailer o inpainting a mayor resolucion, tal como recomienda el autor, para obtener ojos y rostros mas nitidos.
- Experimentacion e investigacion de estilos: servir como punto de partida para comparar el efecto de un fine-tune completo frente a LoRAs sobre DreamShaper 8 en estudios de estilo visual.
- Generacion de material para redes sociales: producir ilustraciones cuadradas o verticales con el scheduler DPMSolver++ y Karras para iterar rapido con pocos pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 2,1 GB en fp16; en la practica SD 1.5 completo suele requerir entre 4 y 6 GB de VRAM para generar a 512x768 con 28 pasos, aunque el autor no publica cifras concretas.
- GPU recomendadas: el autor entreno en una Colab T4, lo que indica que una T4 (16 GB) es suficiente para entrenamiento ligero e inferencia. Para inferencia comoda se puede usar cualquier GPU con 6 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, 4060, 4070 o superiores con 6-8 GB de VRAM; en GPUs con menos memoria puede requerir atencion eficiente o half precision.
- Opciones de despliegue: diffusers con `StableDiffusionPipeline.from_single_file`, Automatic1111, ComfyUI, InvokeAI y otras herramientas compatibles con checkpoints SD 1.5 en safetensors.
- Latencia y throughput: no disponibles; dependen de la GPU y del numero de pasos. La configuracion del autor es 28 pasos, guidance 6,5 y scheduler DPMSolverMultistep con Karras.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| smsont/sd15_MMXXVI_an02 | DreamShaper 8 (SD 1.5) | Fine-tune completo U-Net | SD 1.5 (~860 M U-Net, no confirmado) | 77 tokens CLIP (no confirmado) | creativeml-openrail-m | Hugging Face, 0 descargas |
| digiplay/DreamShaper_8 | SD 1.5 | Checkpoint base | SD 1.5 | 77 tokens CLIP | creativeml-openrail-m | Hugging Face, ampliamente usado |
| Stable Diffusion 1.5 (runwayml) | SD 1.5 | Checkpoint original | SD 1.5 | 77 tokens CLIP | creativeml-openrail-m | Hugging Face |

La comparacion de rendimiento cuantitativo no esta disponible: no hay benchmarks publicados para este fine-tune ni una evaluacion comparativa frente a DreamShaper 8 o SD 1.5 original. Las diferencias son de estilo y de dataset de entrenamiento (166 imagenes, 40 epochs), no de capacidad arquitectonica, ya que comparte la misma base.

## Limitaciones y advertencias

- Dataset muy pequeno (166 imagenes) y entrenamiento corto (40 epochs), lo que limita la diversidad de estilos y aumenta el riesgo de sobreajuste a las imagenes de entrenamiento.
- Riesgo de alucinacion visual: como cualquier modelo de difusion, puede generar anatomia incorrecta, texto ilegible y artefactos, especialmente en manos y rostros a 512 px; el autor recomienda un pase de detalle facial o hires fix.
- Resolucion nativa limitada a 512 px de area; generar a resoluciones mayores sin hires fix puede degradar la coherencia.
- El checkpoint publicado es la epoch 32 de 40, no el modelo final del entrenamiento; puede haber checkpoints posteriores no publicados.
- Licencia CreativeML OpenRAIL-M con restricciones de uso: prohibe usos daninos descritos en la licencia y exige cumplir tambien la licencia del modelo base DreamShaper 8; conviene revisar ambas antes de uso comercial.
- No hay informacion sobre sesgos demograficos ni sobre el rendimiento con prompts en idiomas distintos del ingles.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni evidencia de calidad fuera de la model card del autor.
- No se documenta el safety checker; el ejemplo de la model card lo desactiva explicitamente, lo que traslada al usuario la responsabilidad del filtrado de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smsont/sd15_MMXXVI_an02
- Modelo base DreamShaper 8: https://huggingface.co/digiplay/DreamShaper_8
- Script de entrenamiento kohya (fine_tune.py): https://github.com/kohya-ss/sd-scripts
- Documentacion de diffusers para carga desde single file: https://huggingface.co/docs/diffusers
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
