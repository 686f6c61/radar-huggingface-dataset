# RunningHubAI/rh-cm-lora

## Resumen

rh-cm-lora es un adaptador LoRA para generacion de imagenes a partir de texto (text-to-image), publicado por RunningHubAI en su cuenta de Hugging Face. El adaptador se ha entrenado como fine-tuning del modelo base Qwen-image, segun indica la propia model card, y se distribuye en un unico archivo de pesos de aproximadamente 80 MiB. El repositorio ocupa 0,1 GB en total y esta orientado a su uso dentro de ComfyUI o en la plataforma RunningHub.

El modelo no es un modelo de lenguaje ni un sistema conversacional: es un LoRA de difusion que modifica el comportamiento visual del modelo base para producir un estilo o tematica concreta. La model card incluye una breve descripcion en chino ("清纯女主", que podria traducirse como "protagonista femenina de estilo puro/candido"), lo que sugiere que el LoRA esta especializado en la generacion de retratos o personajes femeninos con esa estetica.

La relevancia de esta ficha es limitada en terminos de documentacion tecnica: el autor no publica detalles sobre el dataset de entrenamiento, hiperparametros, licencia explicita ni resultados de evaluacion. Se trata, por tanto, de un artefacto creativo de la comunidad, no de un modelo de proposito general. A fecha de creacion (14 de diciembre de 2026) no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Qwen-image |
| Parametros totales | no disponible (el archivo de pesos ocupa 80 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a text-to-image) |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors (precision nativa del LoRA) |
| Idiomas soportados | no disponible (los prompts se procesan mediante el text encoder del modelo base) |
| Licencia | no disponible; la model card remite a la licencia del proyecto original y del modelo upstream |
| Formato de pesos | safetensors (`xm_c1-st6000.safetensors`, 80 MiB) |

## Arquitectura y entrenamiento

El modelo es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base Qwen-image para adaptar su comportamiento sin reentrenar todos los pesos. El nombre del archivo (`xm_c1-st6000.safetensors`) sugiere un entrenamiento con 6000 pasos, aunque este dato no se confirma en la model card. No se especifica el rango del LoRA, el optimizador, la tasa de aprendizaje ni la composicion del dataset de imagenes utilizado.

No hay informacion sobre el numero de imagenes de entrenamiento, el proceso de captcha o etiquetado, ni sobre si se aplicaron tecnicas de regularizacion o de preservacion de conocimiento previo. Tampoco se documenta si el LoRA afecta solo al UNet, al text encoder o a ambos. El unico dato tecnico verificable es el tamano del archivo de pesos (80 MiB) y su formato safetensors, compatible con ComfyUI y con los cargadores de LoRA habituales.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales, heredando las capacidades del modelo base Qwen-image.
- Especializacion estilistica o tematica orientada a retratos femeninos, segun la breve descripcion de la model card.
- Integracion con ComfyUI mediante el nodo de carga de LoRA.
- Uso en la plataforma RunningHub, incluyendo su API.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision ni audio como entrada; es un modelo generativo de imagen.
- Capacidades multilingues de prompt: no disponibles de forma explicita; dependen del text encoder del modelo base.

## Casos de uso

- Generacion de retratos de personajes femeninos en ComfyUI: el LoRA se cargaria sobre el modelo base Qwen-image para producir imagenes coherentes con la estetica aprendida, util para ilustracion y concept art.
- Creacion de assets para videojuegos o narrativa visual: permite generar variaciones de un personaje con un estilo consistente, reduciendo el trabajo manual de direccion de arte.
- Prototipado rapido de personajes para guiones o storyboards: con prompts descriptivos se obtienen bocetos visuales en segundos, utiles en fases tempranas de produccion.
- Generacion de contenido para redes sociales o marketing: el LoRA puede producir imagenes de marca con un tono visual concreto, siempre que se respete la licencia del modelo base.
- Experimentacion artistica y edicion de estilo: combinado con otros LoRA y con ControlNet en ComfyUI, permite explorar variaciones estilisticas sobre una misma composicion.
- Automatizacion mediante la API de RunningHub: el adaptador puede invocarse desde flujos programaticos para generar lotes de imagenes sin infraestructura propia.
- Docencia y demostraciones de fine-tuning con LoRA: sirve como ejemplo practico de como un adaptador de 80 MiB modifica el comportamiento de un modelo de difusion mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FID, CLIP score, evaluaciones humanas) ni comparaciones con otros LoRA o modelos base.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen-image, no del LoRA. El adaptador anade solo unos 80 MiB a la memoria ocupada por el modelo base.
- GPU recomendadas: las mismas que para Qwen-image en su configuracion habitual (gama alta con suficiente VRAM para el modelo de difusion completo). No se especifican requisitos concretos en la model card.
- Cabe en GPU de consumo: el LoRA en si es ligero, pero la viabilidad depende del modelo base. No hay datos confirmados para GPUs de consumo concretas.
- Opciones de despliegue: ComfyUI (principal), plataforma RunningHub y su API. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA comparables ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, podria compararse con otros LoRA de la comunidad para Qwen-image o para modelos como Stable Diffusion, pero no se dispone de sus especificaciones en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rh-cm-lora | no disponible (LoRA de 80 MiB) | no aplica | no disponible | Hugging Face / RunningHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de licencia explicita: la model card remite a la licencia del proyecto original y del modelo upstream, lo que genera incertidumbre sobre el uso comercial. Es imprescindible verificar la licencia de Qwen-image antes de cualquier despliegue productivo.
- Sesgos conocidos: no documentados. Al estar especializado en un tipo concreto de personaje, puede reproducir sesgos esteticos y de representacion del dataset de entrenamiento, que no se describe.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir artefactos, anatomias incorrectas o incoherencias en prompts complejos.
- Limitaciones de contexto: no aplica en el sentido de ventana de texto, pero la fidelidad al prompt depende del text encoder del modelo base.
- Limitaciones de idioma: no se especifican; los prompts en chino o ingles podrian funcionar mejor segun el modelo base.
- Documentacion insuficiente: no hay informacion sobre hiperparametros, dataset ni evaluacion, lo que dificulta la reproducibilidad.
- Cero descargas y likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion futura (2026): conviene verificar la vigencia y el estado del repositorio antes de confiar en el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RunningHubAI/rh-cm-lora
- Modelo original en RunningHub: https://www.runninghub.cn/model/public/2132026196232859650
- Pagina del autor en RunningHub: https://www.runninghub.cn/user-center/2110995901823938561
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentacion de la API (ingles): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API (chino): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
