# tajirisan/Flux-2-Klein-4B

## Resumen

Flux-2-Klein-4B es un repositorio de empaquetado (repackaging) publicado por el usuario tajirisan que redistribuye los pesos del modelo de difusion FLUX.2 [Klein] 4B de Black Forest Labs en un formato de archivo unico compatible con ComfyUI. No se trata de un modelo entrenado desde cero por tajirisan, sino de una reorganizacion de los ficheros originales (modelo de difusion, text encoder y VAE) para simplificar su carga en flujos de trabajo de generacion de imagenes.

El modelo subyacente es un generador texto-a-imagen de la familia FLUX.2, con aproximadamente 4.000 millones de parametros en su componente de difusion, acompanado de un text encoder Qwen 3 de 4B y un VAE especifico (flux2-vae). El repositorio pesa 27,7 GB e incluye variantes safetensors tanto del modelo base como del modelo destilado (klein-4B y klein-base-4B), ademas de una version del text encoder cuantizada a FP4.

Su relevancia practica radica en que facilita el despliegue local de FLUX.2 Klein en ComfyUI sin tener que descargar y organizar manualmente los componentes del repositorio oficial de Black Forest Labs, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image) con text encoder Qwen 3 4B y VAE flux2-vae |
| Parametros totales | ~4.000 millones en el modelo de difusion (4B, segun nombre); text encoder Qwen 3 de 4B adicional |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors en precision original y una variante FP4 del text encoder (qwen_3_4b_fp4_flux2.safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia FLUX.2 de Black Forest Labs, disenada para generacion de imagenes a partir de texto. El repositorio redistribuye dos variantes del modelo de difusion (flux-2-klein-4b y flux-2-klein-base-4b), un text encoder basado en Qwen 3 de 4B parametros en dos formatos (precision original y FP4) y el VAE flux2-vae. La nomenclatura "Klein" y la presencia de una variante "base" sugieren una version destilada o acelerada junto a su modelo base, aunque la model card no detalla el metodo de destilacion ni el numero de pasos de muestreo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otros metodos de alineacion. La model card del repackaging no incluye detalles tecnicos del entrenamiento original; unicamente indica la procedencia de los ficheros y las instrucciones de instalacion en ComfyUI.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image).
- Integracion directa con ComfyUI mediante archivos safetensors de carga unica.
- Dos variantes de modelo de difusion: klein-4b y klein-base-4b, lo que permite elegir entre el modelo destilado y el base.
- Text encoder Qwen 3 4B con soporte para prompts complejos en lenguaje natural.
- Variante FP4 del text encoder para reducir requisitos de memoria.
- No se documentan capacidades de edicion de imagen, inpainting, vision, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Generacion de imagenes en local con ComfyUI: el repositorio esta disenado especificamente para colocarse en las carpetas models/diffusion_models, models/text_encoders y models/vae de ComfyUI, permitiendo cargar los flujos de trabajo oficiales de FLUX.2 Klein sin configuracion adicional.
- Prototipado de pipelines texto-a-imagen en investigacion: al incluir tanto la variante klein-4b como la base-4b, permite comparar el comportamiento del modelo destilado frente al base en el mismo entorno.
- Despliegue en equipos con VRAM limitada: la disponibilidad de un text encoder en FP4 reduce el consumo de memoria del componente de codificacion textual, facilitando la ejecucion en GPUs de gama alta para consumo.
- Generacion de ilustraciones y material grafico para proyectos personales o pequenos estudios, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones adicionales.
- Integracion en flujos de trabajo automatizados de ComfyUI (por ejemplo, generacion por lotes a partir de listas de prompts) mediante los templates oficiales enlazados en la model card.
- Evaluacion comparativa de modelos de difusion de ~4B parametros: el formato single-file simplifica la carga y el intercambio de pesos entre entornos de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 27,7 GB en disco, lo que incluye todas las variantes; la inferencia con una sola variante del modelo de difusion de 4B mas el text encoder Qwen 3 4B y el VAE requiere presumiblemente entre 10 y 16 GB de VRAM en precision original, y menos con el text encoder FP4 (estimacion orientativa, no confirmada por la model card).
- GPU recomendadas: no disponible. Por el tamano de los componentes, GPUs con 16 GB o mas de VRAM (RTX 4080, RTX 4090, A100, H100) son las candidatas razonables.
- Compatibilidad con GPU de consumo: probable en RTX 4090 (24 GB) y posible en GPUs de 16 GB con el text encoder FP4; no confirmado en la informacion disponible.
- Opciones de despliegue: ComfyUI (soporte nativo mediante diffusion-single-file), con los templates oficiales de Comfy-Org para FLUX.2 Klein text-to-image.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flux-2-Klein-4B (este repackaging) | ~4B (difusion) + Qwen 3 4B (text encoder) | no disponible | no disponible | Apache 2.0 | Hugging Face (tajirisan/Flux-2-Klein-4B) |
| FLUX.2-klein-4B (original) | ~4B (difusion) | no disponible | no disponible | Apache 2.0 | Hugging Face (black-forest-labs/FLUX.2-klein-4B) |
| FLUX.2-klein-base-4B (original) | ~4B (difusion) | no disponible | no disponible | Apache 2.0 | Hugging Face (black-forest-labs/FLUX.2-klein-base-4B) |

Los dos modelos alternativos son los repositorios originales de Black Forest Labs a partir de los cuales se genero este repackaging. La diferencia principal es el formato: el repositorio original contiene los componentes por separado en su estructura nativa, mientras que este redistribuye los ficheros en un formato single-file orientado a ComfyUI. No se dispone de datos de benchmarks ni de comparativas con otros modelos de difusion de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es un repackaging no oficial: el autor (tajirisan) no es Black Forest Labs, por lo que la integridad y actualizacion de los ficheros depende del mantenedor del repackaging.
- No se documentan sesgos conocidos, tasas de alucinacion visual ni limitaciones de idioma en la informacion disponible.
- La model card no especifica el numero de pasos de muestreo, los schedulers compatibles ni los parametros de generacion recomendados; habra que consultar los templates oficiales de Comfy-Org y la documentacion del modelo original.
- El repositorio pesa 27,7 GB porque incluye multiples variantes; descargar solo los ficheros necesarios para el flujo de trabajo concreto.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar las condiciones de la licencia del modelo original de Black Forest Labs, ya que el repackaging hereda la licencia del modelo base.
- El modelo es exclusivamente texto-a-imagen; no debe esperarse soporte de otras modalidades (audio, video, edicion) salvo que se documente en el repositorio original.
- No hay informacion sobre requisitos minimos de VRAM ni sobre rendimiento en GPUs concretas; las estimaciones de hardware son orientativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tajirisan/Flux-2-Klein-4B
- Modelo original FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo original FLUX.2-klein-base-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Template de ComfyUI (text to image): https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_flux2_klein_text_to_image.json
- Repositorio de templates de Comfy-Org: https://github.com/Comfy-Org/workflow_templates
