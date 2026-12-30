# VixoStudio/WinFoto-Pulse-1.0

## Resumen
WinFoto Pulse 1.0 es un modelo de generacion de imagen texto-a-imagen (text-to-image) publicado por VixoStudio, afinado a partir de LyliaEngine/waiIllustriousSDXL_v170 (que a su vez deriva de OnomaAIResearch/Illustrious-XL). Se presenta como la version "equilibrada" y universal de la linea WinFoto, orientada a anime, ilustraciones y semirrealismo, sin filtro NSFW ni safety checker integrados.

Tecnicamente es un modelo SDXL de tipo U-Net con codificador de texto dual y VAE, distribuido en un unico archivo safetensors de 6,94 GB en fp16; el repositorio pesa 6,9 GB. No es un modelo de lenguaje, por lo que no tiene ventana de contexto ni parametros activos tipo MoE: las referencias a contexto y parametros de esta ficha se marcan como no disponibles o se interpretan como capacidad de prompt.

Su relevancia radica en que amplia el ecosistema de modelos derivados de Illustrious con una licencia permisiva (CDLA-Permissive-2.0) y una configuracion de inferencia concreta (26 pasos DPM++ 2M Karras, CFG 6.0), pensada para ejecucion local en GPU de consumo. El modelo es de acceso publico pero tiene cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDXL (U-Net + codificador de texto dual + VAE), variante Illustrious; no disponible el desglose exacto de capas |
| Parametros totales | no disponible (peso del archivo safetensors fp16: 6,94 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; no disponible longitud maxima de prompt documentada |
| Tipos de cuantizacion | fp16 en el archivo publicado; no disponible la disponibilidad de cuantizaciones GGUF, fp8 o similares |
| Idiomas soportados | en (ingles); los prompts en otros idiomas requieren traduccion previa |
| Licencia | cdla-permissive-2.0 |
| Formato de pesos | safetensors (archivo unico, fp16, 6.938.040.682 bytes) |

## Arquitectura y entrenamiento
WinFoto Pulse 1.0 hereda la arquitectura SDXL: un U-Net difusor de ~2.600 M de parametros en combinacion con dos codificadores de texto (CLIP y OpenCLIP) y un VAE de decodificacion, trabajando sobre resoluciones base de 1024x1024. Al estar construido sobre Illustrious-XL (familia optimizada para anime con etiquetas estilizadas), el modelo espera prompts con etiquetas separadas por comas conteniendo tokens como "1girl", "silver hair" o menciones de personajes, y admite prefijos y sufijos de estilo propios: `masterpiece, best quality, amazing quality, very aesthetic, absurdres,` al inicio y `, WinFoto style, VixoStudio, sharp focus, detailed` al final.

No se dispone de datos sobre el proceso de entrenamiento del afinado: no se indica numero de pasos, dataset, tokens de imagen-texto, ni si hubo tecnicas de refuerzo como RLHF o DPO (no aplicables a un difusor, pero tampoco se documenta DreamBooth, LoRA o fine-tuning completo). La model card describe localmente la prueba en un rig con RTX 5060 Laptop de 8 GB de VRAM y 15,6 GB de RAM bajo Windows, pero no aporta detalles del entrenamiento ni del uso de decodificacion especulativa u otras innovaciones.

## Capacidades
- Generacion de imagenes anime, ilustracion y semirrealismo con resolucion nativa 1024x1024 (tambien 832x1216 y 768x1024 para retratos).
- Seguimiento de etiquetas y personajes segun la convencion de prompts de Illustrious.
- Sin safety checker ni filtro NSFW integrados; el contenido adulto no se bloquea.
- Entrada de prompt negativo (negativo por defecto: `bad quality, worst quality, worst detail, sketch, censor, lowres, bad anatomy, bad hands, extra digits, fewer digits, watermark, text, signature, jpeg artifacts`).
- Compatibilidad con el ecosistema diffusers y carga via `StableDiffusionXLPipeline.from_single_file`.
- Parametros de inferencia recomendados: 26 pasos, CFG 6.0, scheduler dpmpp_2m_karras.
- No dispone de tool calling, razonamiento multi-paso, vision ni audio: es exclusivamente un modelo de imagen.
- No documenta capacidades multilingues mas alla del ingles en los prompts.

## Casos de uso
- Generacion de ilustraciones de personajes para ficcion y videojuegos indies: el modelo responde bien a etiquetas de personaje y estilo propias de Illustrious, util en preproduccion de assets con prompts consistentes.
- Prototipado visual de portadas y banners: con la resolucion 1024x1024 y los sufijos de estilo WinFoto se pueden generar varias propuestas rapidamente en GPU de consumo.
- Creacion de contenido editorial 18+: al no incluir safety checker, es adecuado para material adulto dentro de un marco legal y consentido, siempre que todos los personajes sean adultos.
- Iteracion de estilo mediante variacion de seeds: la model card sugiere repetir seeds en escenas complejas para corregir artefactos de manos y anatomia, un flujo util para artistas digitales.
- Integracion en pipelines locales con diffusers: el archivo safetensors unico permite desplegar inferencia en scripts Python propios sin dependencias de servicios en la nube.
- Generacion de retratos en formato vertical: con 832x1216 o 768x1024 se obtienen composiciones de personaje adecuadas para redes sociales o mockups.
- Experimentacion con el ecosistema WinFoto: la model card enlaza versiones Ember (4 pasos, foto-realismo rapido) y Flare (foto-realismo de mayor calidad) para dividir cargas entre borradores y resultados finales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye FID, CLIP score, ni comparaciones cuantitativas con otros modelos; solo describe parametros de inferencia recomendados y una prueba local en un rig concreto.

## Requisitos de hardware
- VRAM estimada: 8 GB como minimo para SDXL en fp16 a 1024x1024; segun la model card es el umbral documentado en su rig de pruebas.
- GPU recomendadas: RTX 5060 Laptop (8 GB) como referencia probada; en general cualquier GPU con al menos 8 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) o GPUs de datacenter (A100, H100) para mayor throughput.
- Cabida en GPU de consumo: si, al menos en 8 GB en fp16; con menos VRAM la model card sugiere bajar a 768x768, activar `enable_model_cpu_offload()` o `enable_vae_tiling()`.
- Opciones de despliegue: diffusers (`StableDiffusionXLPipeline.from_single_file`), CLI WinFoto de VixoStudio, y, por compatibilidad con SDXL, herramientas del ecosistema habitual; el formato publicado es safetensors y no se documentan versiones GGUF.
- Latencia y throughput: no disponible; la model card solo reporta tiempos de ejecucion en el rig de pruebas descrito sin cifras.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WinFoto Pulse 1.0 (VixoStudio) | LyliaEngine/waiIllustriousSDXL_v170 | no disponible (archivo fp16 de 6,94 GB) | 1024x1024 nativo; 832x1216 y 768x1024 | CDLA-Permissive-2.0 | Hugging Face, diffusers |
| WinFoto Ember 1.0 (VixoStudio) | Pony Realism v2.1 Lightning 4-step | no disponible | no disponible; 4 pasos de inferencia | no disponible en la informacion | Hugging Face |
| WinFoto Flare 1.0 (VixoStudio) | Pony Realism v2.1 (MainVAE) | no disponible | no disponible; 26 pasos Euler a | no disponible en la informacion | Hugging Face |
| LyliaEngine/waiIllustriousSDXL_v170 | OnomaAIResearch/Illustrious-XL | no disponible | no disponible | CDLA-Permissive-2.0 (segun model card) | Hugging Face |

No se dispone de datos cuantitativos de rendimiento para establecer una comparativa por calidad entre estas alternativas; la comparativa se limita a base, licencia y disponibilidad.

## Limitaciones y advertencias
- Sesgos conocidos: el modelo esta afinado sobre datos de anime y etiquetas en ingles; puede reproducir sesgos estilisticos y de representacion propios de esos datasets.
- Riesgo de alucinacion visual: artefactos frecuentes en anatomias, manos, dedos y texto; la model card recomienda variar seeds en escenas complejas.
- Contenido 18+: el modelo no tiene safety checker ni filtro NSFW; es responsabilidad del usuario garantizar que todos los personajes sean adultos y que el contenido sea legal en su jurisdiccion.
- Restricciones de licencia: CDLA-Permissive-2.0 es permisiva, pero las condiciones de las licencias de las bases (LyliaEngine/waiIllustriousSDXL_v170 y OnomaAIResearch/Illustrious-XL) se mantienen; conviene revisar los terminos de Illustrious antes de uso comercial.
- Idioma: los prompts funcionan mejor en ingles; en otros idiomas requiere traduccion previa (la CLI de WinFoto puede usar un LLM local para ello).
- Solo texto-a-imagen: no soporta tareas de comprension, agentes, tool calling ni razonamiento; no debe emplearse para casos de uso de modelos de lenguaje.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte documentado; el rigor de la validacion externa es minimo.
- La model card esta escrita parcialmente en ruso y describe pruebas en Windows con una GPU portatil concreta; los resultados de rendimiento no son extrapolables sin replicacion.
- No se documenta uso seguro frente a personas reales sin consentimiento ni generacion de contenido ilegal; el propio autor lo prohibe de forma explicita.

## Enlaces
- Hugging Face: https://huggingface.co/VixoStudio/WinFoto-Pulse-1.0
- Repositorio de pesos (mismo ID): https://huggingface.co/VixoStudio/WinFoto-Pulse-1.0/tree/main
- Modelo base: https://huggingface.co/LyliaEngine/waiIllustriousSDXL_v170
- Version Ember 1.0: https://huggingface.co/VixoStudio/WinFoto-Ember-1.0
- Version Flare 1.0: https://huggingface.co/VixoStudio/WinFoto-Flare-1.0
