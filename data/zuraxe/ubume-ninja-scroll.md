# zuraxe/ubume-ninja-scroll

## Resumen

Ubume - Ninja scroll es un adaptador LoRA de personaje para modelos de difusion de imagen, no un modelo base autonomo. Lo publica NSFWstudio a traves de la plataforma Renderoverse, y este repositorio de Hugging Face (bajo el usuario zuraxe) actua como espejo de los pesos gratuitos de la version 1.0.0 sin modificar el archivo original. El adaptador esta etiquetado para la familia SDXL e Illustrious y su metadato interno identifica como base AnyIllustrious XL v0.1.1 con prediccion epsilon.

El modelo resuelve un problema acotado: reproducir de forma consistente el personaje Ubume (procedente del universo Ninja Scroll) en generaciones text-to-image, incluyendo su vestuario especifico mediante un segundo token de activacion. Es relevante para quien trabaje con pipelines de generacion de personajes consistentes sobre checkpoints SDXL/Illustrious y necesite un adaptador ligero (185,7 MB) con licencia permisiva.

Al tratarse de un LoRA de ~186 MB, no dispone de parametros totales publicados ni de ventana de contexto en el sentido de los modelos de lenguaje: sus "especificaciones" son el checkpoint base compatible, los tokens de activacion y el formato de pesos. La informacion tecnica disponible es escasa y se limita a lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre difusion SDXL / Illustrious |
| Parametros totales | no disponible (adaptador de 185.719.696 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts dependen del codificador de texto del checkpoint base) |
| Licencia | MIT |
| Formato de pesos | safetensors (archivo `ubume-renderoverse.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de personaje, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del UNet (y potencialmente del codificador de texto) de un checkpoint de difusion SDXL. El metadato embebido en el archivo identifica la base de entrenamiento como AnyIllustrious XL v0.1.1 con parametrizacion epsilon, lo que condiciona la compatibilidad: el adaptador esta pensado para checkpoints de la familia Illustrious/SDXL y puede degradarse con otras bases.

No se especifican en la informacion disponible el numero de imagenes de entrenamiento, la resolucion, el rango del LoRA, la tasa de aprendizaje ni si hubo regularizacion o tecnicas de captions especificas. La model card unicamente indica que el conjunto de entrenamiento incluye imagenes vestidas y desvestidas, motivo por el que el repositorio se marca como no apto para todas las audiencias. No se declara ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de imagenes text-to-image del personaje Ubume sobre checkpoints SDXL/Illustrious compatibles.
- Control de vestuario mediante el token de activacion secundario `Ubumeoutfit`.
- Activacion del personaje mediante el token `ubume_renderoverse`.
- Integracion como capa LoRA en ComfyUI mediante el nodo Load LoRA.
- Ajuste de intensidad (strength) del adaptador para modular el efecto sobre el checkpoint base.
- Compatibilidad con flujos de trabajo SDXL estandar (img2img, inpainting, ControlNet) en la medida en que lo permita el checkpoint anfitrion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada; es exclusivamente generativo de imagen.

## Casos de uso

- Ilustracion de personajes consistentes: usar el token `ubume_renderoverse` junto con un checkpoint Illustrious para mantener la identidad visual del personaje en una serie de ilustraciones, variando poses y escenarios mediante el prompt.
- Diseno de vestuario alternativo: combinar `Ubumeoutfit` con descripciones textuales para generar variaciones de indumentaria manteniendo el rostro y la silueta del personaje.
- Prototipado de arte conceptual para proyectos de animacion o videojuego: generar hojas de personaje y exploraciones visuales rapidas antes de encargar arte final.
- Creacion de assets para narrativa grafica: producir paneles ilustrados coherentes con el personaje en un comic o novela visual, ajustando la fuerza del LoRA para integrarlo con el estilo del checkpoint.
- Pruebas de pipelines de difusion: emplear el adaptador como caso de prueba ligero (185 MB) para validar la carga de LoRAs, la gestion de tokens de activacion y el ajuste de strength en ComfyUI u otras interfaces compatibles con SDXL.
- Generacion de material promocional o fan art: crear ilustraciones del personaje para comunidades o portfolios, respetando las limitaciones de derechos de terceros indicadas en la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que este espejo no incluye evaluacion de calidad de imagen ni metricas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: la determinante es el checkpoint SDXL base, no el LoRA. Un SDXL en fp16 requiere aproximadamente 8-10 GB de VRAM para generar a 1024x1024; el LoRA anade un consumo marginal (del orden de cientos de MB).
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para generacion comoda a 1024x1024 en fp16. GPU con 8 GB (RTX 3060 Ti, RTX 3070) pueden funcionar con tecnicas de offloading o fp16 optimizado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando el checkpoint base adecuado; con 6 GB sera necesario recurrir a offloading o resoluciones menores.
- Opciones de despliegue: ComfyUI (flujo recomendado por el autor, carpeta `ComfyUI/models/loras`), Automatic1111/Forge y otras interfaces compatibles con LoRA SDXL. No aplica vLLM, llama.cpp ni Ollama, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles; dependen enteramente del checkpoint base, la GPU y los pasos de muestreo configurados.

## Comparativa con modelos similares

No se dispone de informacion sobre otros LoRA de personaje directamente comparables en la documentacion proporcionada. La comparacion se limita a caracteristicas estructurales frente a alternativas genericas de la misma categoria.

| Modelo | Tipo | Base | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ubume - Ninja scroll | LoRA de personaje | AnyIllustrious XL v0.1.1 / SDXL | 185,7 MB | MIT | Hugging Face (espejo) y Renderoverse |
| LoRA de personaje SDXL generico | LoRA de personaje | SDXL | variable (50-300 MB) | variable | segun autor |
| Checkpoint SDXL completo | Modelo base | SDXL | varios GB | variable | segun autor |

No se dispone de datos de rendimiento comparativo entre estas opciones.

## Limitaciones y advertencias

- Es un adaptador, no un checkpoint autonomo: requiere un checkpoint SDXL/Illustrious compatible para funcionar.
- La calidad y el parecido del personaje dependen fuertemente del checkpoint base, del prompt y de los ajustes; no hay evaluacion publicada que garantice resultados.
- El metadato indica imagenes de entrenamiento vestidas y desvestidas, por lo que el repositorio esta marcado como no apto para todas las audiencias; conviene aplicar filtros y politicas de contenido en despliegues publicos.
- La licencia MIT cubre el artefacto del LoRA, pero no otorga derechos sobre el personaje, nombres o marcas de terceros; el uso comercial del personaje puede requerir autorizacion de los titulares de derechos.
- Riesgo de sobreajuste al estilo del checkpoint de entrenamiento (AnyIllustrious XL v0.1.1): con otras bases el personaje puede deformarse o perder fidelidad.
- No se declaran sesgos especificos, pero al ser un modelo de difusion hereda los sesgos del checkpoint base y de los datos de entrenamiento no documentados.
- No hay informacion sobre el numero de pasos, CFG, sampler o strength recomendados; sera necesario experimentar.
- El repositorio es un espejo de terceros (usuario zuraxe) de una publicacion original de NSFWstudio en Renderoverse; para soporte o actualizaciones conviene acudir a la fuente original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zuraxe/ubume-ninja-scroll
- Publicacion original en Renderoverse: https://renderoverse.com/model/ubume-ninja-scroll
- Renderoverse (plataforma): https://renderoverse.com/
