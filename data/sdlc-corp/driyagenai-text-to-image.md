# SDLC-Corp/DriyaGenAI-text-to-image

## Resumen

DrushyaGen Fast v1 (publicado en Hugging Face como `SDLC-Corp/DriyaGenAI-text-to-image`) es un modelo de generacion de imagen a partir de texto derivado de Stable Diffusion 1.5. Lo desarrolla SDLC-Corp y su propuesta es sencilla: fusionar en los pesos el LoRA de Latent Consistency Model (`latent-consistency/lcm-lora-sdv1-5`) sobre la base DreamShaper 8 de Lykon, de modo que el modelo genere imagenes de 512x512 en 4-8 pasos de denoising en lugar de los 25-50 habituales en SD 1.5.

El resultado es un checkpoint de aproximadamente 859 millones de parametros (2,7 GB en fp16) que se carga con una unica llamada a `StableDiffusionPipeline.from_pretrained` de Diffusers, sin necesidad de cargar LoRAs por separado ni configurar el scheduler: el `LCMScheduler` ya viene como predeterminado. Esta pensado para entornos con recursos limitados, incluyendo CPU, Apple Silicon (MPS) y GPUs de consumo.

Su relevancia actual esta en el nicho de inferencia rapida y despliegue ligero: mantiene la calidad fotografica y artistica de DreamShaper 8 pero reduce el coste computacional del UNet entre 6 y 12 veces, lo que lo hace util para prototipado, demos educativas y aplicaciones que necesitan generacion de imagen en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP), con LCM-LoRA fusionado en el UNet |
| Parametros totales | 859.520.964 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el text encoder CLIP lee como maximo 77 tokens de prompt) |
| Tipos de cuantizacion | fp16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (formato Diffusers) |

## Arquitectura y entrenamiento

El modelo no entrena desde cero: es un merge de dos artefactos existentes. La base es DreamShaper 8, un fine-tune de Stable Diffusion 1.5 orientado a fotorrealismo y arte, con la arquitectura clasica de difusion latente (UNet, VAE y text encoder CLIP). Sobre esa base se fusiona el LCM-LoRA `lcm-lora-sdv1-5` en el UNet con un factor de escala (la model card se corta en ese punto y no detalla el valor exacto), lo que convierte el muestreo en un esquema de consistencia latente que permite saltos grandes entre pasos.

No se documentan en la informacion disponible ni el volumen de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF o DPO (no aplica a un modelo de difusion de este tipo). La innovacion tecnica es la fusion del LoRA LCM directamente en los pesos y la preconfiguracion del `LCMScheduler`, que elimina la carga manual de adaptadores y reduce los pasos de inferencia a 4-8 con `guidance_scale` entre 1.0 y 2.0. El modelo incluye el safety checker estandar de Stable Diffusion, activado por defecto.

## Capacidades

- Generacion de imagenes a partir de prompts de texto en ingles, a resolucion 512x512.
- Inferencia en 4-8 pasos de denoising, frente a los 25-50 de SD 1.5 estandar.
- Fotorrealismo (keywords como `professional photography`, `85mm`, `natural light`, `bokeh`).
- Estilos artisticos variados: acuarela, anime, concept art fantastico, miniatura india, cyberpunk.
- Generacion por lotes: acepta una lista de prompts y devuelve varias imagenes en una sola llamada.
- Resultados reproducibles mediante semilla (`torch.Generator().manual_seed`).
- Ejecucion en CPU, Apple Silicon (MPS) y GPU NVIDIA.
- Filtro de seguridad NSFW integrado y activo por defecto.
- No soporta tool calling, agentes, vision, audio ni modo thinking: es exclusivamente text-to-image.

## Casos de uso

- Prototipado rapido de ideas visuales: con 4 pasos y una sola llamada a `from_pretrained`, un equipo puede iterar decenas de variaciones de un concepto en minutos sobre una GPU de consumo.
- Generacion de imagenes para blogs y redes sociales: la base DreamShaper 8 produce resultados fotograficos y artisticos aceptables sin postprocesado, adecuados para ilustrar articulos.
- Concept art y mood boards: estilos como `fantasy concept art`, `watercolor` o `cyberpunk` permiten explorar direcciones visuales para videojuegos o guiones graficos antes de encargar arte final.
- Demos y docencia sobre modelos de difusion: el modelo ilustra el efecto de LCM-LoRA y del numero de pasos con una API minima, util en talleres y cursos.
- Aplicaciones en hardware modesto: al ejecutarse en CPU (unos 2 minutos por imagen de 4 pasos en el portatil de prueba del autor) o en MPS, sirve para herramientas de escritorio o entornos sin GPU.
- Storyboards y previsualizacion de escenas: la generacion por lotes con varios prompts permite producir rapidamente una secuencia de viñetas para revisar una narrativa.
- Generacion de imagenes en pipelines de CI o entornos contenedorizados sin aceleracion: el tamano de 2,7 GB y la ausencia de dependencias de LoRA externas simplifican el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos operativos: 4-8 pasos por imagen frente a 25-50 de SD 1.5 (entre 6 y 12 veces menos pasadas por el UNet) y un tiempo de aproximadamente 2 minutos por imagen de 4 pasos en CPU de portatil.

## Requisitos de hardware

- VRAM estimada: los pesos fp16 ocupan unos 2,7 GB; con el VAE, el text encoder y los tensores intermedios, la inferencia en GPU requiere del orden de 4-6 GB de VRAM (estimacion a partir del tamano de los pesos, no publicada por el autor).
- GPU recomendadas: cualquier NVIDIA con al menos 4-6 GB de VRAM; el modelo esta pensado para GPUs de consumo tipo RTX 3060, RTX 4060 o superiores. Funciona tambien en A100 y H100, aunque no los aprovecha especialmente por su tamano reducido.
- Cabe en GPU de consumo: si, es uno de sus objetivos de diseno.
- Alternativas sin GPU: CPU (unos 2 minutos por imagen de 4 pasos segun el autor) y Apple Silicon via MPS.
- Despliegue: Diffusers (via `StableDiffusionPipeline`), con soporte de `accelerate`; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a pipelines de difusion en este formato.
- Latencia y throughput: solo se documenta el dato de CPU mencionado; no hay cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos tipicos | Resolucion | Licencia | Notas |
|---|---|---|---|---|---|
| DrushyaGen Fast v1 | 859,5 M | 4-8 | 512x512 | CreativeML OpenRAIL-M | LCM-LoRA fusionado, scheduler preconfigurado |
| DreamShaper 8 (base) | 859,5 M | 25-50 | 512x512 | CreativeML OpenRAIL-M | Mayor calidad potencial, mucho mas lento |
| SD 1.5 + LCM-LoRA sin fusionar | 859,5 M + LoRA | 4-8 | 512x512 | CreativeML OpenRAIL-M | Mismo resultado conceptual, requiere cargar el LoRA y el scheduler a mano |
| SDXL (referencia moderna) | no disponible en esta ficha | 20-30 | 1024x1024 | CreativeML OpenRAIL++-M | Mayor calidad y resolucion, requisitos de VRAM muy superiores |

La comparativa con SDXL se incluye solo como referencia de categoria; no se dispone de datos de rendimiento comparativos publicados para este modelo.

## Limitaciones y advertencias

- Solo entiende prompts en ingles; el text encoder CLIP trunca a 77 tokens, por lo que prompts largos pierden informacion.
- Resolucion fija practica de 512x512; otras resoluciones degradan la calidad rapidamente.
- `guidance_scale` por encima de aproximadamente 2.0 sobresatura la imagen; el rango util es estrecho (1.0-2.0).
- El scheduler debe ser `LCMScheduler`; otros schedulers requieren 20 o mas pasos y no producen resultados correctos.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomias incorrectas, texto ilegible y detalles incoherentes, especialmente en escenas complejas.
- Hereda los sesgos de DreamShaper 8 y de los datos de entrenamiento de Stable Diffusion 1.5, incluyendo sesgos demograficos y culturales.
- La licencia CreativeML OpenRAIL-M permite uso comercial pero impone restricciones de uso (prohibicion de usos daninos y obligacion de propagar las restricciones); conviene revisar sus terminos antes de desplegar en produccion.
- El safety checker esta activado por defecto y puede bloquear imagenes legitimas; desactivarlo traslada al operador la responsabilidad del filtrado.
- El modelo tiene un uso muy limitado en Hugging Face (36 descargas, 2 likes) y la model card esta truncada, lo que reduce la trazabilidad sobre el proceso exacto de fusion.
- No es adecuado para tareas multimodales, agenticas ni de razonamiento: es exclusivamente generacion de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SDLC-Corp/DriyaGenAI-text-to-image
- Modelo base DreamShaper 8: https://huggingface.co/Lykon/dreamshaper-8
- LCM-LoRA para SD 1.5: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- Paper de LCM-LoRA (referencia arXiv incluida en los tags): https://arxiv.org/abs/2311.05556
- Libreria Diffusers: https://github.com/huggingface/diffusers
