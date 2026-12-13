# sorryhyun/MOSS-I2I-LORAs

## Resumen

MOSS-I2I-LORAs es una colección de adaptadores LoRA de imagen a imagen (image-to-image) para el modelo de difusión MOSS-Image-Base, desarrollado por el usuario sorryhyun y publicado bajo licencia Apache 2.0. No se trata de un modelo base autónomo, sino de un conjunto de cuatro LoRAs especializadas en tareas concretas de edición y posprocesado de ilustraciones y páginas de manga: colorización, eliminación de texto y marcas de agua, retraducción de texto japonés a inglés o coreano, y eliminación de censura por barra y mosaico.

El interés de esta publicación radica en su enfoque práctico y muy específico: cada LoRA resuelve un problema recurrente en la digitalización y localización de manga, y viene acompañada de flujos de trabajo listos para ComfyUI, con nodos propios (ComfyUI-MOSS-Toolkit y Spectrum KSampler) y una herramienta de generación de subtítulos (MOSS Caption Helper) que construye automáticamente el JSON de layout que el adaptador espera. La entrada se inyecta en el DiT como latente de referencia VAE limpio, lo que permite preservar el contenido original de la imagen mientras se aplica la transformación.

El repositorio ocupa 1,8 GB e incluye los pesos safetensors de las cuatro LoRAs junto con los flujos de trabajo JSON. No se especifican parámetros totales, longitud de contexto ni idiomas soportados, ya que al ser adaptadores sobre un modelo de difusión estas métricas no aplican directamente. La relevancia actual está en la madurez del ecosistema ComfyUI y en la demanda de herramientas automatizadas para localización de cómic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT (modelo base MOSS-Image-Base) |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base no declara cifra en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion imagen a imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la cuantizacion depende del modelo base y del backend) |
| Idiomas soportados | no disponibles (el texto generado en swap_text es ingles o coreano; entrada japonesa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) + flujos de trabajo JSON |

## Arquitectura y entrenamiento

Cada LoRA se entrena sobre MOSS-Image-Base, un modelo de difusión con arquitectura DiT (Diffusion Transformer) y codificador VAE. La particularidad del entrenamiento, realizado con la herramienta anima_lora del mismo autor, es que la imagen de entrada se introduce en el DiT como latente de referencia VAE limpio (ref_timestep 0) y con aislamiento de referencia (ref_isolate), de modo que el adaptador aprende a transformar la imagen conservando su estructura y su paleta. Los flujos de trabajo fijan 50 pasos de muestreo, CFG 3, sampler er_sde y omisión de la rama unconditional en el bloque 22.

La model card indica que cada tarea se entrena con una única caption de entrenamiento (por ejemplo, «no sfx, no dialogue, no watermark» para sanitize, o «no bar censor, no mosaic censor, uncensored» para decensor), lo que explica que el helper de subtítulos genere exactamente esa cadena y que no deba escribirse un prompt libre. Para colorize y swap_text el adaptador espera un JSON de layout con cajas delimitadoras en formato yxyx con origen centralizado (abs_centralized), y el LoRA fue entrenado con ese JSON en una sola línea sin espacios. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, algo que no aplica a un adaptador de difusión.

## Capacidades

- Colorización de páginas de manga en blanco y negro o de ilustraciones line-art, conservando el texto de la página y manteniendo colores estables entre escenas.
- Colorización con control por personaje: permite definir cajas y colores por personaje mediante JSON de layout, y el adaptador conserva esas indicaciones y añade las cajas de texto detectadas.
- Eliminación de texto, efectos de sonido (SFX), texto de bocadillos y marcas de agua (sanitize), preservando el tono de color exacto del resto de la imagen.
- Retraducción de páginas de manga japonesas a inglés o coreano (swap_text), con diálogo natural en inglés y SFX inestables en coreano, según la propia model card.
- Eliminación de censura por barra y mosaico (decensor); no realiza inpainting libre.
- Integración con ComfyUI mediante nodos dedicados (moss-image, MOSS Spectrum KSampler, MOSS Caption Helper).
- Generación automática de captions y layout JSON a partir de la imagen de entrada con MOSS Caption Helper.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo.

## Casos de uso

- Digitalización y colorización de manga clásico: se carga la página en blanco y negro en el flujo colorize y el LoRA aplica color manteniendo el lettering original; útil para editoriales que quieren reediciones a color sin redibujar.
- Limpieza de escaneos para archivo: el LoRA sanitize elimina texto, SFX y marcas de agua de páginas escaneadas conservando el tono de fondo, piel y pelo, lo que permite obtener una capa limpia sobre la que volver a rotular.
- Localización de manga japonés a inglés: con swap_text y el helper de captions se detectan las líneas japonesas, se traducen y se vuelven a rotular en los bocadillos respetando las cajas originales.
- Localización a coreano: el mismo flujo con la caption «comic, korean text» y la codificación específica por sílaba Hangul que implementa el helper; útil para mercados coreanos con diálogo legible, aunque los SFX pueden quedar inestables.
- Restauración de material censurado para reediciones sin censura: el LoRA decensor elimina barras y mosaicos difusos, adecuado para editoras que publican versiones íntegras de obras previamente censuradas.
- Creación de material promocional a color: a partir de un line-art o de una ilustración, el flujo colorize con etiquetas de color y serie permite generar variantes coloreadas coherentes para merchandising o portadas.
- Automatización de pipelines editoriales en ComfyUI: los flujos JSON y los nodos permiten encadenar detección de texto, traducción externa, generación de layout y rotulación dentro de un mismo grafo, reduciendo el trabajo manual por página.
- Preprocesado para datasets de visión por computador: sanitize y decensor generan imágenes limpias y sin marcas que pueden usarse para entrenar detectores de texto o modelos de restauración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye comparaciones cualitativas mediante imágenes de ejemplo (showcase.webp y sanitize_split.webp) que muestran la continuidad de tono entre la mitad de entrada y la de salida en la tarea sanitize, sin métricas numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ejecutarse sobre MOSS-Image-Base en ComfyUI, los requisitos vienen determinados por el modelo base y por la resolución de trabajo (la model card fija resolution 1024, con área limitada a resolution²).
- GPU recomendadas: no disponibles en la información proporcionada; para modelos de difusión de este tipo se suele requerir GPU con al menos 8-12 GB de VRAM en cuantización FP16, pero este dato no está confirmado para MOSS-Image-Base.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base y de la cuantización empleada.
- Despliegue: ComfyUI con ComfyUI-MOSS-Toolkit 0.15.0 o superior, el nodo moss-image y el paquete ComfyUI-Spectrum-KSampler. La instalación vía ComfyUI Manager o el registro instala también anime-tools, necesario para MOSS Caption Helper.
- Parámetros de inferencia fijados por los flujos: 50 pasos, CFG 3, sampler er_sde, omisión de unconditional en el bloque 22.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| MOSS-I2I-LORAs (sorryhyun) | LoRA sobre DiT | Colorización, sanitize, swap_text, decensor de manga | Apache 2.0 | Hugging Face, 45 likes, 0 descargas declaradas |
| MOSS-Image-Base (OpenMOSS-Team) | Modelo base DiT | Generación y edición de imágenes | no disponible en la información | Hugging Face |
| Modelos de colorización manga genéricos | no disponible | Colorización | variable | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada que permitan una comparación cuantitativa rigurosa. La comparación más directa es con el propio modelo base MOSS-Image-Base, del que estos LoRAs son adaptadores especializados.

## Limitaciones y advertencias

- Al ser LoRAs y no un modelo autónomo, requieren el modelo base MOSS-Image-Base y una versión concreta del toolkit (0.15.0 o superior); versiones anteriores pueden no funcionar.
- La colorización con solo la caption «comic» produce poco color en páginas reales en blanco y negro; para obtener resultados útiles hay que escribir manualmente el JSON de layout con cajas y colores por personaje.
- En sanitize, lo que se elimina varía según la semilla, por lo que el resultado no es determinista entre ejecuciones.
- En swap_text a coreano, los SFX son inestables según la propia model card; solo el diálogo es fiable.
- El LoRA decensor elimina mosaicos difusos pero no realiza inpainting libre, por lo que no reconstruye detalle inventado.
- El JSON de layout debe ir en una sola línea sin espacios y con cajas en formato yxyx con origen centralizado; un formato incorrecto degrada el resultado.
- El texto coreano requiere la codificación específica del helper (un token por sílaba Hangul); un CLIP Text Encode estándar no lo codifica correctamente.
- Riesgo de sesgos y alucinaciones: no documentado en la información disponible; en tareas de traducción el modelo podría generar diálogo no fiel al original.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias (anime-tools, toolkit) deben verificarse por separado.
- El repositorio declara 0 descargas y 45 likes, lo que sugiere una adopción todavía muy limitada y poca validación comunitaria.
- No se documentan limitaciones de idioma más allá del inglés y el coreano en swap_text, ni restricciones de resolución más allá del límite de área de 1024².

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sorryhyun/MOSS-I2I-LORAs
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Herramienta de entrenamiento anima_lora: https://github.com/sorryhyun/anima_lora
- ComfyUI-MOSS-Toolkit: https://github.com/sorryhyun/ComfyUI-MOSS-Toolkit
- ComfyUI-Spectrum-KSampler: https://github.com/sorryhyun/ComfyUI-Spectrum-KSampler
- anime-tools: https://github.com/sorryhyun/anime_tools
