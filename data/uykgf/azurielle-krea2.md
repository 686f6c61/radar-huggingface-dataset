# uykgf/azurielle-krea2

## Resumen

Azurielle-krea2 es un adaptador LoRA de tipo DreamBooth para el modelo de difusion text-to-image Krea 2, publicado por el usuario uykgf en Hugging Face. Se trata de un ajuste fino ligero (0,8 GB de pesos en safetensors) que se entrena sobre el checkpoint Krea-2-Raw y se ejecuta sobre Krea-2-Turbo, el checkpoint destilado de 8 pasos que Krea distribuye para inferencia rapida. El adaptador permite incorporar un concepto o estilo concreto mediante la palabra de activacion `TOK`.

El modelo no es un modelo base autonomo: es un adaptador que depende del pipeline `Krea2Pipeline` de la libreria diffusers y de los pesos de Krea 2. Su relevancia es practica para quien ya trabaja con Krea 2 y quiere personalizar la generacion de imagenes sin reentrenar el modelo completo, aprovechando la receta de entrenamiento DreamBooth documentada por Hugging Face para esta familia.

La informacion publicada es escasa: la model card es una plantilla autogenerada por el script de entrenamiento, sin galeria, sin ejemplos de uso y con secciones de limitaciones y datos de entrenamiento marcadas como pendientes. No se han publicado resultados de benchmarks ni detalles sobre el dataset utilizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image Krea 2 |
| Parametros totales | no disponible (pesos del adaptador: 0,8 GB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; la model card usa bfloat16 en el ejemplo de inferencia |
| Idiomas soportados | no disponible (los prompts dependen del codificador de texto de Krea 2) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (LoRA para diffusers) |

## Arquitectura y entrenamiento

El adaptador se entrena con DreamBooth sobre el checkpoint Krea-2-Raw, el modelo base no destilado de Krea 2, utilizando el entrenador oficial de Krea 2 en diffusers (`examples/dreambooth/README_krea2.md`). Segun la model card, Krea 2 se distribuye en dos variantes: Raw, pensada para ajuste fino, y Turbo, una version destilada de 8 pasos para inferencia rapida y de alta calidad. La recomendacion del autor es entrenar el LoRA sobre Raw y ejecutarlo sobre Turbo, ya que los LoRA entrenados en Raw se expresan con fuerza en Turbo.

No se especifican en la informacion disponible el numero de imagenes de entrenamiento, el numero de pasos, la tasa de aprendizaje ni la composicion del dataset. La unica indicacion concreta es la palabra de activacion `TOK`, definida como `instance_prompt` en la metadata del repositorio. El ejemplo de inferencia de la model card emplea la receta de Turbo: 8 pasos de inferencia y `guidance_scale=0.0` (sin classifier-free guidance), con carga de pesos en `torch.bfloat16` sobre CUDA.

## Capacidades

- Generacion de imagenes text-to-image condicionada por el concepto aprendido con la palabra de activacion `TOK`.
- Personalizacion de estilo o sujeto concreto mediante DreamBooth sobre Krea 2, sin reentrenar el modelo base.
- Compatibilidad con el ecosistema diffusers: carga mediante `pipe.load_lora_weights()`, con soporte documentado para ponderacion, fusion y combinacion de multiples LoRA.
- Inferencia rapida sobre Krea-2-Turbo con 8 pasos y sin guidance.
- No se documentan capacidades de vision, audio, tool calling ni agentes; es exclusivamente un modelo de generacion de imagenes.

## Casos de uso

- Personalizacion de marca: entrenar el LoRA con imagenes de producto o identidad visual de una marca y generar variaciones coherentes usando `TOK` como disparador en el pipeline de Krea 2.
- Retratos y avatares consistentes: DreamBooth esta disenado para fijar un sujeto concreto; el adaptador permitiria generar al mismo personaje en distintos escenarios y estilos.
- Ilustracion editorial: aplicar un estilo artistico propio a ilustraciones generadas con Turbo en 8 pasos, lo que reduce coste de inferencia en flujos de produccion de contenido.
- Prototipado rapido de conceptos visuales: integrar el LoRA en un pipeline diffusers para generar bocetos de diseno con una estetica consistente antes de pasar a produccion.
- Generacion de assets para videojuegos o narrativa visual: mantener coherencia de personajes o entornos entre multiples imagenes gracias al concepto fijado por DreamBooth.
- Investigacion en adaptacion de modelos de difusion: servir como ejemplo reproducible de entrenamiento DreamBooth sobre Krea 2 con el entrenador oficial de diffusers, util para estudiar como se transfieren los LoRA de Raw a Turbo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,8 GB en safetensors; el requisito real de VRAM lo determina el modelo base Krea-2-Turbo, no el LoRA.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el ejemplo oficial carga el pipeline en bfloat16 sobre CUDA, lo que en la practica exige una GPU con memoria suficiente para el modelo de difusion completo.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, compatible con GPUs Ampere o superiores (A100, H100, RTX 30xx/40xx) que soporten bfloat16.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles; la receta Turbo de 8 pasos sin guidance esta pensada para reducir el coste frente a la inferencia del modelo Raw.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria (LoRA DreamBooth para difusion text-to-image).

## Limitaciones y advertencias

- La model card es una plantilla autogenerada: las secciones de limitaciones, sesgos y detalles de entrenamiento estan sin completar (marcadas como TODO), por lo que no hay documentacion sobre sesgos del adaptador.
- Riesgo de sobreajuste al concepto de entrenamiento y de degradacion de la diversidad de las imagenes generadas, habitual en DreamBooth cuando el dataset es pequeno; no se especifica el tamano del dataset.
- El adaptador solo funciona junto con los pesos de Krea 2 (Raw para entrenamiento, Turbo para inferencia); no es util de forma aislada.
- No hay informacion sobre los idiomas de los prompts soportados; depende del codificador de texto de Krea 2.
- La licencia del adaptador es apache-2.0, pero el uso comercial debe verificar tambien la licencia de los checkpoints base Krea-2-Raw y Krea-2-Turbo, que no se detalla en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la calidad del ajuste.
- No se han publicado ejemplos visuales (galeria vacia), lo que impide evaluar cualitativamente el resultado del LoRA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uykgf/azurielle-krea2
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- DreamBooth (paper): https://dreambooth.github.io/
- Entrenador Krea 2 en diffusers: https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/README_krea2.md
- Documentacion de carga de LoRA en diffusers: https://huggingface.co/docs/diffusers/main/en/using-diffusers/loading_adapters
