# NTRanch/wai-illustrious-sdxl-v170

## Resumen

WAI-Illustrious-SDXL v17.0 es un checkpoint de difusion de tipo SDXL (Stable Diffusion XL) orientado a la generacion de imagenes de estilo ilustracion, derivado mediante fine-tuning del modelo base OnomaAIResearch/Illustrious-XL-v1.1. Lo distribuye el usuario NTRanch en Hugging Face como "estate bank copy", es decir, una copia de archivo de un checkpoint obtenido originalmente de Civitai (model version id 2883731, file id 2763986) el 21 de octubre de 2026.

El modelo se presenta como un unico fichero `waiIllustriousSDXL_v170.safetensors` de 6.938.040.682 bytes (aproximadamente 6,9 GB) con 2.515 tensores y los codificadores de texto incluidos, lo que lo hace directamente cargable en pipelines SDXL. Su relevancia es limitada y de nicho: se trata de una copia de preservacion sin descargas ni interacciones registradas, con licencia no establecida y sin model card tecnica detallada, por lo que su interes principal es documental para quien necesite reproducir el checkpoint original.

No hay informacion sobre arquitectura interna detallada, datos de entrenamiento, idiomas ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDXL (checkpoint de difusion, fine-tune de Illustrious-XL v1.1); detalles internos no disponibles |
| Parametros totales | no disponible (fichero de 6.938.040.682 bytes, 2.515 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagenes) |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors (presumiblemente fp16/bf16, no confirmado) |
| Idiomas soportados | no disponible (prompts en texto; idiomas no documentados) |
| Licencia | unknown (no establecida en los registros de admision) |
| Formato de pesos | safetensors (fichero unico `waiIllustriousSDXL_v170.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un checkpoint de SDXL, familia de modelos de difusion latente con un UNet y dos codificadores de texto (CLIP), segun la convencion de los checkpoints SDXL de un solo fichero con text encoders incluidos. El checkpoint declara como base OnomaAIResearch/Illustrious-XL-v1.1, sobre el que se habria aplicado un fine-tuning del que no se documentan datos, numero de pasos, dataset ni tecnicas de entrenamiento (LoRA merge, DreamBooth, etc.).

La model card no aporta informacion sobre composicion del dataset, regimen de entrenamiento, uso de RLHF/DPO (no aplicable a un modelo de difusion) ni innovaciones tecnicas. El unico dato verificable es el hash sha256 `f116b0c78ff441467b0cdc8f1936e1ed18ea31e9997c7b132b1b8db533f0bd04` y el proceso de verificacion de integridad descrito en la procedencia.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image) en el ecosistema SDXL.
- Generacion de imagenes de estilo ilustracion, segun la denominacion "illustrious" heredada del modelo base.
- Compatible con pipelines SDXL estandar (por ejemplo, diffusers con `StableDiffusionXLPipeline`).
- Soporte de image-to-image, inpainting y ControlNet: no disponible en la informacion proporcionada (depende del pipeline, no del checkpoint).
- Tool calling / function calling: no aplica.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Generacion de ilustraciones para proyectos personales: el checkpoint se carga en un pipeline SDXL y se usa con prompts descriptivos para producir imagenes de estilo ilustracion, aprovechando el fine-tune sobre Illustrious-XL.
- Reproduccion y auditoria de resultados: al incluir hash sha256 y procedencia detallada (Civitai model version id 2883731), permite verificar que una imagen generada proviene exactamente de este checkpoint.
- Archivado y preservacion: su condicion de "estate bank copy" lo hace adecuado como copia de respaldo de un modelo que podria desaparecer de su distribucion original.
- Integracion en flujos de trabajo con ComfyUI o Automatic1111: al ser un safetensors unico con text encoders incluidos, se puede colocar en el directorio de checkpoints de estas herramientas sin conversiones adicionales.
- Experimentacion con fine-tunes de Illustrious: sirve como punto de partida para comparar variantes de la familia WAI-Illustrious o para aplicar LoRAs adicionales.
- Generacion de material visual para prototipos: util para equipos que necesiten imagenes de estilo anime/ilustracion en fase de diseno sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un checkpoint SDXL de 6,9 GB en fp16 requiere del orden de 8-12 GB de VRAM en funcion de la resolucion y del pipeline (estimacion general de la familia SDXL, no confirmada para este checkpoint).
- GPU recomendadas: no disponible en la informacion proporcionada; por familia SDXL, GPUs con 8 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100).
- Cabe en consumer GPU: previsiblemente si en GPUs de 8-12 GB o superiores, aunque no hay dato confirmado para este fichero concreto.
- Opciones de despliegue: pipelines SDXL de diffusers, ComfyUI, Automatic1111/Forge; no se documentan opciones especificas en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NTRanch/wai-illustrious-sdxl-v170 | 6,9 GB (2.515 tensores) | no aplica | no disponible | unknown | Hugging Face (0 descargas, 0 likes) |
| OnomaAIResearch/Illustrious-XL-v1.1 (modelo base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| SDXL base (Stability AI) | no disponible | no aplica | no disponible | no disponible en esta ficha | Ampliamente disponible |

No se dispone de datos de rendimiento ni de licencias de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a tamano y disponibilidad.

## Limitaciones y advertencias

- Licencia no establecida: la model card indica explicitamente que no se pudo determinar la licencia a partir de los registros de admision, por lo que el uso comercial queda sin garantia legal y debe consultarse la pagina de distribucion original (Civitai).
- Sin model card tecnica: no hay informacion sobre dataset, hiperparametros, sesgos ni limitaciones conocidas del fine-tune.
- Riesgo de sesgos y alucinacion visual: no documentado; los modelos de difusion de estilo ilustracion suelen heredar sesgos del dataset de entrenamiento del modelo base.
- Procedencia externa: el checkpoint se obtuvo de la API de descarga de Civitai y se sube como copia de archivo; no hay garantia de que el autor original haya autorizado esta redistribucion.
- Sin soporte ni mantenimiento: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad activa ni actualizaciones.
- Idiomas: no documentados; los prompts en idiomas distintos del ingles podrian funcionar peor, aunque no hay dato confirmado.
- Restricciones de contexto: no aplica, pero la calidad de generacion dependera de la longitud y estructura del prompt, sin datos especificos para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/NTRanch/wai-illustrious-sdxl-v170
- Modelo base: https://huggingface.co/OnomaAIResearch/Illustrious-XL-v1.1
- Distribucion original (Civitai, model version id 2883731): no se proporciona URL directa en la informacion disponible; debe buscarse en civitai.com por el identificador de version.
