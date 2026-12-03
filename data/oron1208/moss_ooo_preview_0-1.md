# oron1208/MOSS_OOO_preview_0.1

## Resumen

MOSS OOO preview 0.1 es un ajuste fino (fine-tune) de generacion de imagen a partir de texto orientado a anime e ilustracion, construido sobre OpenMOSS-Team/MOSS-Image-Base, un modelo de difusion con arquitectura DiT de 5B parametros. Lo publica el usuario oron1208 en Hugging Face bajo licencia Apache 2.0 y se distribuye como una version preliminar (preview 0.1) en formato cuantizado INT8 ConvRot de aproximadamente 5,1 GB, pensada para inferencia en ComfyUI.

El modelo no es de proposito general: esta especializado en ilustracion de personajes y estetica anime, y activa su estilo afinado mediante la etiqueta de manejo `@OOO` al inicio del prompt. Acepta tanto etiquetas estilo Danbooru como descripciones en lenguaje natural en ingles y japones, lo que lo hace util para flujos de generacion de arte conceptual y assets de personajes.

Su relevancia actual radica en que empaqueta un DiT de 5B en un formato cuantizado nativo de ComfyUI que reduce los requisitos de VRAM, y en que es compatible con LoRAs DMD de 8 pasos para generacion rapida. Al ser una preview, su dataset de entrenamiento y sus resultados de benchmarks no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MOSS-Image 5B DiT (Diffusion Transformer para text-to-image) |
| Parametros totales | 5B (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; sin contexto de texto documentado) |
| Tipos de cuantizacion | INT8 ConvRot (unico formato publicado); el text encoder asociado admite int8_convrot, bf16 y w4a8_gptq |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (INT8 ConvRot) |

## Arquitectura y entrenamiento

El modelo se basa en MOSS-Image-Base, un Diffusion Transformer (DiT) de 5B parametros para generacion de imagen condicionada por texto. El repositorio contiene unicamente los pesos del modelo de difusion (DiT) en formato INT8 ConvRot; el text encoder y el VAE se obtienen por separado desde Comfy-Org/MOSS-Image (el text encoder recomendado es qwen3.5_9b y el VAE es flux2-vae). El pipeline de inferencia en ComfyUI usa un latente tipo EmptyFlux2LatentImage con resoluciones multiplo de 16.

El ajuste fino se realizo con las herramientas de la familia kohya ss sobre un dataset de anime e ilustracion, con un total de 86.940 pasos de entrenamiento. La model card muestra una curva de perdida de entrenamiento pero no detalla la composicion del dataset, el numero de imagenes ni si hubo etapas de RLHF/DPO (no aplicables de forma estandar en difusion). La innovacion practica destacable es la cuantizacion INT8 ConvRot nativa de ComfyUI, que reduce el peso del DiT a unos 5,1 GB, y la compatibilidad con LoRAs DMD de 8 pasos (por ejemplo lodestones/MOSS-Image-SFT-8-steps-dmd o lodestones/Kromoss) para decodificacion acelerada.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) con estetica anime e ilustracion.
- Activacion de estilo afinado mediante la etiqueta `@OOO` al inicio del prompt.
- Soporte de prompts con etiquetas estilo Danbooru (1girl, solo, looking at viewer, etc.).
- Soporte de descripciones en lenguaje natural en ingles y japones.
- Generacion de arte de personajes y key visuals.
- Compatibilidad con LoRAs DMD de 8 pasos para generacion rapida (8-11 pasos, CFG 1.0).
- Generacion a resoluciones multiplo de 16 (1024x1024, 1024x1536, 1280x1920, etc.).
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o video (es un modelo de imagen).

## Casos de uso

- Arte conceptual de personajes anime: el modelo genera ilustraciones de personajes coherentes con la estetica `@OOO`, util para fases tempranas de diseno de videojuegos o series.
- Generacion de assets para novelas visuales: produce key visuals y retratos de personajes a 1024x1536 o 1280x1920, resoluciones adecuadas para pantallas verticales y fichas de personaje.
- Prototipado rapido en ComfyUI: con el LoRA DMD de 8 pasos y CFG 1.0 se obtienen imagenes en 8-11 pasos, lo que permite iterar sobre variaciones de prompt con baja latencia.
- Ilustracion de portadas y fan art: la combinacion de etiquetas Danbooru y lenguaje natural permite controlar composicion, pose y expresion con precision.
- Creacion de datasets sinteticos de anime: al ser Apache 2.0 y ejecutarse en local, se puede usar para generar lotes de imagenes de entrenamiento o aumentacion de datos.
- Integracion en pipelines automatizados de generacion por lotes: el formato INT8 ConvRot y los pesos safetensors facilitan el despliegue en flujos de ComfyUI con carga de modelo mediante UNETLoader.
- Exploracion de estilo y variaciones: el uso de prompts negativos estandar (worst quality, bad anatomy, watermark) permite filtrar artefactos en produccion de ilustracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el DiT cuantizado INT8 ConvRot ocupa aproximadamente 5,1 GB, a lo que hay que sumar el text encoder (qwen3.5_9b, disponible en int8_convrot, bf16 o w4a8_gptq) y el VAE.
- GPU recomendadas: no disponibles en la informacion; por el tamano del DiT y del text encoder, se requiere una GPU con VRAM suficiente para cargar ambos componentes (las opciones int8 o w4a8_gptq del text encoder reducen el consumo).
- Cabe en GPU de consumo: probable con las variantes cuantizadas del text encoder, pero no hay confirmacion ni cifras en la model card.
- Opciones de despliegue: ComfyUI (UNETLoader con weight_dtype default, CLIPLoader con type moss_image, VAELoader y EmptyFlux2LatentImage); requiere una version de ComfyUI con soporte para MOSS-Image y ConvRot.
- Latencia y throughput: no disponibles; con LoRA DMD de 8 pasos se usan 8-11 pasos y CFG 1.0, y sin DMD se recomiendan 30-50 pasos con CFG 3.0-6.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS OOO preview 0.1 | 5B (DiT) | no disponible | Anime/ilustracion, fine-tune de MOSS-Image-Base | Apache 2.0 | Hugging Face, formato INT8 ConvRot para ComfyUI |
| OpenMOSS-Team/MOSS-Image-Base | 5B (DiT) | no disponible | Text-to-image general (modelo base) | no disponible en la informacion | Hugging Face |
| OpenMOSS-Team/MOSS-Image-SFT | no disponible | no disponible | Text-to-image afinado (modelo base del fine-tune) | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una version preview (v0.1): la calidad y la estabilidad pueden ser inferiores a las de un lanzamiento final.
- El repositorio solo contiene los pesos del DiT; es imprescindible descargar el text encoder y el VAE desde Comfy-Org/MOSS-Image y usar una version de ComfyUI compatible con MOSS-Image y ConvRot.
- El estilo esta condicionado a la etiqueta `@OOO`; sin ella el resultado puede desviarse del estilo afinado.
- No hay informacion sobre la composicion del dataset de entrenamiento, por lo que no se pueden evaluar sesgos de representacion ni riesgo de sobreajuste a ciertos estilos o personajes.
- Riesgo de alucinacion visual y artefactos (anatomia incorrecta, manos deformadas, marcas de agua), mitigable parcialmente con prompts negativos.
- Soporte limitado a ingles y japones; el rendimiento en otros idiomas no esta documentado.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar tambien las licencias y condiciones del modelo base y de los componentes auxiliares (text encoder, VAE).
- No hay datos publicados de benchmarks ni de latencia, lo que dificulta estimar su rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oron1208/MOSS_OOO_preview_0.1
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo SFT de referencia: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Componentes (text encoder y VAE): https://huggingface.co/Comfy-Org/MOSS-Image
- LoRA DMD de 8 pasos: https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
- LoRA Kromoss: https://huggingface.co/lodestones/Kromoss
- Paper referenciado (arXiv): arxiv:2610.23374
