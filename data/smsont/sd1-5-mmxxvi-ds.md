# smsont/sd1.5-MMXXVI-ds

## Resumen

sd1.5-MMXXVI-SD_photoreal_people_v3 es un ajuste fino completo (full fine-tune) del U-Net de Stable Diffusion 1.5, construido sobre el checkpoint DreamShaper 8 de digiplay. Lo desarrolla el usuario smsont y esta orientado especificamente a la generacion de personas fotorealistas y retratos, segun declara el autor en la model card. Se entreno con el script `fine_tune.py` de kohya en una GPU Colab T4, partiendo de 714 imagenes y 6 epocas.

El modelo resuelve un nicho concreto: quien necesita generar caras y cuerpos humanos con apariencia fotografica sobre la base de SD 1.5, sin recurrir a LoRAs adicionales. Al ser un checkpoint completo y no un adaptador, se puede cargar directamente en cualquier pipeline de `diffusers` o en interfaces como Automatic1111, ComfyUI o Forge, y combinarse despues con otros recursos.

Es relevante por su simplicidad operativa y su licencia CreativeML OpenRAIL-M, que permite uso comercial con restricciones. No obstante, conviene tener presente que se trata de un modelo de difusion de 1.5 (no un LLM), con contexto de prompt limitado a 77 tokens de CLIP, resolucion nativa de 512 px y un unico checkpoint de 2,1 GB en formato safetensors fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent Diffusion Model (U-Net + VAE + text encoder CLIP), base Stable Diffusion 1.5 |
| Parametros totales | no disponible (checkpoint completo de SD 1.5, ~983 M en U-Net) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de CLIP (limite estandar de SD 1.5) |
| Tipos de cuantizacion | fp16 (pesos guardados en fp16); fp32 posible al cargar; no se documentan GGUF ni otras variantes |
| Idiomas soportados | no disponible (los prompts en ingles son el estandar de facto para SD 1.5) |
| Licencia | CreativeML OpenRAIL-M (sujeta tambien a la licencia del modelo base DreamShaper 8) |
| Formato de pesos | safetensors (checkpoint unico, 2,1 GB) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura estandar de Stable Diffusion 1.5: un U-Net con atencion cruzada sobre embeddings de texto, un VAE para codificar y decodificar imagenes en el espacio latente y un text encoder CLIP congelado durante el entrenamiento. El autor indica que se trata de un full U-Net fine-tune, es decir, se actualizan los pesos del U-Net pero no los del text encoder, lo que limita la adaptacion del vocabulario y obliga a describir el estilo mediante prompts naturales en lugar de tokens nuevos.

Los detalles de entrenamiento documentados son: 714 imagenes, 6 epocas (unas 1074 iteraciones del optimizador), learning rate de 3e-06 con decaimiento lineal y 54 pasos de warmup, AdamW8bit, min-SNR gamma 5, flip augmentation activado, caption dropout de 0,05, precision mixta fp16 y batch de 1 con acumulacion de gradiente de 4. La resolucion se limito a un area de 640 px con buckets entre 384 y 896 y sin reescalado. No se mencionan etapas de RLHF, DPO ni decodificacion especulativa, algo esperable en un modelo de difusion.

## Capacidades

- Generacion de imagenes texto-a-imagen con enfasis en personas fotorealistas y retratos.
- Control de encuadre, pose, iluminacion y vestimenta mediante prompts en lenguaje natural, sin trigger word.
- Compatible con negative prompts para suprimir baja calidad, desenfoque o marcas de agua.
- Funciona con schedulers externos como DPMSolverMultistep con Karras sigmas (configuracion recomendada por el autor).
- Soporta resoluciones por encima de 512 px mediante hires fix o inpaint, aunque el entrenamiento se hizo con area cap de 640 px.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusion, no un LLM.
- Capacidades multilingues no documentadas; el prompt efectivo se espera en ingles.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Generacion de retratos para ficticios o avatares: el modelo esta afinado sobre caras y cuerpos, por lo que produce retratos coherentes con prompts descriptivos de pose, plano y luz, sin necesidad de LoRA adicional.
- Ilustracion de personajes para narrativa o videojuegos indie: permite iterar variaciones de un mismo personaje manteniendo el estilo fotorealista y usar negative prompts para controlar calidad.
- Previsualizacion de vestuario o maquillaje: util para equipos creativos que necesitan bocetos fotorealistas de personas con prendas y estilos concretos antes de una sesion real.
- Contenido para redes sociales o marketing: generacion de imagenes de personas en contextos cotidianos, con la ventaja de que el checkpoint es ligero (2,1 GB) y se ejecuta en GPUs de consumo.
- Base para nuevos fine-tunes o LoRAs: al ser un checkpoint completo y no un adaptador, sirve como punto de partida para entrenamientos posteriores centrados en un rostro o estetica concreta.
- Prototipado rapido en pipelines de difusion: se integra en `diffusers` con `from_single_file`, lo que facilita pruebas A/B frente a otros checkpoints de SD 1.5 en entornos de investigacion.
- Post-procesado con ADetailer o inpaint: el propio autor recomienda una pasada de detalle facial para obtener ojos nitidos, lo que encaja en flujos de retoque automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas FID, CLIP score ni comparaciones cuantitativas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4 y 6 GB en fp16 a 512x768 con `diffusers` y atencion eficiente; en torno a 8 GB si se usa hires fix o resoluciones mayores.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para lotes grandes; el propio autor entreno en una T4 de Colab (16 GB).
- Cabe en GPUs de consumo: si, practicamente cualquier GPU con 6 GB o mas, incluidas GTX 1660 Super o RTX 2060 con fp16.
- Opciones de despliegue: `diffusers` (StableDiffusionPipeline con `from_single_file`), Automatic1111 WebUI, ComfyUI, Forge, InvokeAI y Fooocus; tambien es posible convertirlo a ONNX o TensorRT para produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen fuertemente de la GPU, los pasos de inferencia (el autor recomienda 28) y el scheduler.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de prompt | Resolucion nativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sd1.5-MMXXVI-SD_photoreal_people_v3 | SD 1.5 (~983 M U-Net) | 77 tokens CLIP | 512 px (entrenado con area cap 640) | CreativeML OpenRAIL-M | Hugging Face (repo propio) |
| digiplay/DreamShaper_8 (base) | SD 1.5 | 77 tokens CLIP | 512 px | CreativeML OpenRAIL-M | Hugging Face |
| Stable Diffusion 1.5 (original) | SD 1.5 | 77 tokens CLIP | 512 px | CreativeML OpenRAIL-M | Hugging Face / Stability AI |
| Stable Diffusion XL | ~2,6 B U-Net | 77 tokens (doble encoder) | 1024 px | CreativeML OpenRAIL++-M | Hugging Face |

La comparativa se limita a modelos de la misma familia porque no se dispone de datos de benchmarks que permitan contrastar calidad. Frente a SDXL, este checkpoint ofrece menor resolucion nativa y menor calidad fotorealista potencial, pero requiere mucha menos VRAM y es mas rapido de iterar.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre 714 imagenes no documentadas, puede reproducir sesgos de representacion (edad, etnia, complexion) y estereotipos de belleza presentes en el dataset.
- Riesgo de alucinacion visual: es frecuente la aparicion de artefactos en manos, dedos, dientes y ojos; el autor recomienda una pasada de detalle facial para mitigarlo.
- Limitacion de contexto: el prompt esta limitado a 77 tokens de CLIP, lo que restringe la complejidad de las instrucciones; no admite prompt negativo largo sin truncado.
- Limitacion de resolucion: el entrenamiento se hizo con area cap de 640 px; generar a 1024 px sin hires fix puede producir duplicaciones de sujeto o anatomia incorrecta.
- Idiomas: no hay evidencia de soporte multilingue; los prompts deben formularse preferentemente en ingles.
- Licencia: CreativeML OpenRAIL-M permite uso comercial pero impone restricciones de uso (no generar contenido ilegal, danino o de desinformacion) y obliga a revisar tambien la licencia del modelo base DreamShaper 8.
- Repo sin descargas ni likes y creado en 2026: no hay validacion de la comunidad ni evidencia de calidad fuera de la model card; conviene evaluarlo con prompts propios antes de usarlo en produccion.
- El text encoder esta congelado, por lo que no aprendera conceptos nuevos que requieran tokenizacion especifica; para eso haria falta un LoRA o un fine-tune del encoder.
- Al ser un checkpoint completo, no se puede combinar con pesos de otros modelos mediante carga de LoRA de la misma forma que un adaptador; hay que usar tecnicas de merge de checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smsont/sd1.5-MMXXVI-ds
- Modelo base DreamShaper 8: https://huggingface.co/digiplay/DreamShaper_8
- Repositorio de kohya-ss (script `fine_tune.py`): https://github.com/kohya-ss/sd-scripts
- Documentacion de `diffusers` para carga de checkpoints: https://huggingface.co/docs/diffusers
- Stable Diffusion 1.5 (referencia de arquitectura): https://huggingface.co/runwayml/stable-diffusion-v1-5
