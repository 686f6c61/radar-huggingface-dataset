# rodders81/h-ilee

## Resumen

h-ilee es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, desarrollado por el usuario rodders81 y publicado en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo base autonomo, sino de un conjunto de pesos de ajuste fino (aproximadamente 1 GB en el repositorio) que se carga sobre los checkpoints oficiales de Krea 2 para ensenar al modelo un concepto o estilo concreto activado mediante la palabra disparadora `TOK`.

El adaptador se entrena sobre la variante RAW de Krea 2 (el checkpoint base no destilado, pensado para fine-tuning) y se ejecuta en inferencia sobre la variante Turbo (checkpoint destilado de 8 pasos), siguiendo el flujo recomendado por el autor del modelo base: entrenar en RAW y desplegar en Turbo. Esta separacion permite aprovechar la calidad del modelo completo durante el ajuste y la velocidad del modelo destilado en produccion.

La relevancia de esta ficha es acotada: se trata de un LoRA comunitario con cero descargas y cero likes en el momento de la consulta, con una model card generada automaticamente y sin datos publicados sobre el dataset de entrenamiento, los hiperparametros o los resultados. Resulta util como ejemplo del ecosistema de personalizacion sobre Krea 2 y de la integracion con la libreria diffusers, pero no debe evaluarse como un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre un modelo de difusion texto-a-imagen Krea 2; pesos de adaptador de bajo rango, no un transformer de lenguaje |
| Parametros totales | no disponible (el repositorio ocupa 1,0 GB en safetensors; el numero de parametros del adaptador no se especifica) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; no hay ventana de contexto de tokens de texto documentada) |
| Tipos de cuantizacion | no disponible (los LoRA se distribuyen en safetensors; el modelo base admite los formatos que soporte Krea 2, no documentados en la informacion) |
| Idiomas soportados | no disponible (los prompts dependen del codificador de texto del modelo base Krea 2) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA para diffusers) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA aplicada a un modelo de difusion Krea 2, que se distribuye en dos checkpoints: RAW, el modelo base no destilado sobre el que se realiza el fine-tuning, y Turbo, un checkpoint destilado de 8 pasos disenado para inferencia rapida y de alta calidad. El entrenamiento se llevo a cabo con DreamBooth mediante el trainer de Krea 2 incluido en diffusers, con la palabra disparadora `TOK` como instance prompt. La model card indica que los LoRA entrenados sobre RAW se expresan con fuerza sobre Turbo, lo que justifica el flujo de entrenar en RAW y desplegar en Turbo.

No se dispone de informacion sobre el numero de imagenes del dataset, la composicion de los datos, el numero de pasos de entrenamiento, el rango del adaptador, la tasa de aprendizaje ni si se aplicaron tecnicas adicionales como regularizacion por clase o aumento de datos. La model card incluye secciones de detalles de entrenamiento y limitaciones marcadas como TODO, sin completar por el autor. Tampoco se documenta ninguna innovacion tecnica propia del adaptador; su interes tecnico reside en la integracion con el pipeline Krea2Pipeline de diffusers y en el patron RAW/Turbo del modelo base.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales, condicionada al concepto o estilo aprendido y activada con la palabra `TOK`.
- Personalizacion de un concepto concreto (persona, objeto, estetica) mediante DreamBooth, sin reentrenar el modelo base completo.
- Inferencia rapida en 8 pasos con el checkpoint Turbo y sin classifier-free guidance (guidance_scale=0.0), segun la receta del autor.
- Carga y composicion con otros adaptadores LoRA mediante las utilidades de diffusers (ponderacion, mezcla y fusion de LoRA).
- Ejecucion en bfloat16 sobre GPU CUDA a traves de la clase Krea2Pipeline.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni procesamiento de audio o video: es exclusivamente un modelo texto-a-imagen.
- Capacidades multilingues: no documentadas; dependen del codificador de texto del modelo base.

## Casos de uso

- Prototipado de estilos visuales: cargar el LoRA sobre Krea 2 Turbo con `pipe.load_lora_weights` y generar variaciones de un concepto concreto para explorar direcciones de diseno antes de invertir en un pipeline de produccion.
- Generacion de assets para branding: ensenar al modelo un logotipo, mascota o paleta mediante DreamBooth y producir ilustraciones coherentes con esa identidad usando el token `TOK` en los prompts.
- Creacion de contenido para redes sociales: generar imagenes de un personaje recurrente de forma consistente gracias a la personalizacion, con la ventaja de los 8 pasos de inferencia de Turbo para iterar rapidamente.
- Ilustracion editorial y conceptual: usar el adaptador como capa de estilo sobre Krea 2 para producir imagenes de acompanamiento en articulos, con control del concepto mediante el trigger word.
- Experimentacion academica con DreamBooth y LoRA: servir como caso de estudio reproducible del flujo RAW/Turbo de Krea 2 y de la API de adaptadores de diffusers para investigacion sobre personalizacion de modelos de difusion.
- Generacion de datasets sinteticos: producir imagenes de un concepto concreto para aumentar datasets de entrenamiento de otros modelos, siempre que la licencia Apache 2.0 y las condiciones del modelo base lo permitan.
- Pruebas de integracion en pipelines de difusion: validar el comportamiento de `load_lora_weights`, la fusion de adaptadores y la receta de 8 pasos en entornos de CI antes de desplegar personalizaciones a mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones con otros adaptadores o con el modelo base sin LoRA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para este adaptador; depende del checkpoint Krea 2 Turbo sobre el que se carga. El repositorio del LoRA ocupa 1,0 GB, pero la memoria necesaria la determina el modelo base, cuyas dimensiones no se detallan en la informacion.
- GPU recomendadas: no disponibles en la informacion. El ejemplo de la model card emplea `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que exige una GPU con soporte de bfloat16 (generaciones Ampere o posteriores en el caso de NVIDIA).
- Compatibilidad con GPU de consumo: no confirmada; no se indica si Krea 2 Turbo cabe en tarjetas como la RTX 4090 o la RTX 3090.
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights` es el unico metodo documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles. La receta de Turbo emplea 8 pasos de inferencia sin classifier-free guidance, lo que reduce el coste frente a un muestreo completo, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA para Krea 2 ni datos de modelos comparables de la misma categoria (personalizacion texto-a-imagen mediante DreamBooth). La comparacion con el modelo base Krea 2 RAW y Turbo carece de sentido como alternativa, ya que el LoRA es una capa de adaptacion sobre ellos y no un sustituto. Tampoco se dispone de metricas para comparar con adaptadores equivalentes de otras familias de difusion.

## Limitaciones y advertencias

- Model card incompleta: las secciones de detalles de entrenamiento, limitaciones y sesgos estan marcadas como TODO y no fueron completadas por el autor, por lo que se desconoce el dataset y el procedimiento exacto de entrenamiento.
- Sesgos desconocidos: al no documentarse los datos de entrenamiento, no es posible evaluar sesgos de genero, etnia, estilo o contenido; el adaptador hereda ademas los sesgos del modelo base Krea 2.
- Riesgo de sobreajuste al concepto: como todo LoRA de DreamBooth, puede reproducir de forma literal las imagenes de entrenamiento o degradar la diversidad de las generaciones si se usa con pesos altos.
- Dependencia del trigger word: el concepto solo se activa de forma fiable con el token `TOK`; su uso fuera de ese contexto puede producir resultados inconsistentes.
- Dependencia del modelo base: requiere descargar Krea 2 RAW o Turbo y respetar sus propios terminos, que pueden imponer condiciones adicionales a las de la licencia Apache 2.0 del adaptador.
- Idiomas no documentados: no se especifica que lenguas entiende el codificador de texto del modelo base, por lo que el comportamiento con prompts en castellano no esta garantizado.
- Sin validacion de la comunidad: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion ni de calidad verificada por terceros.
- Uso comercial: la licencia Apache 2.0 del adaptador lo permite en principio, pero debe verificarse de forma independiente la licencia y las restricciones del checkpoint Krea 2 sobre el que se carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rodders81/h-ilee
- Modelo base Krea 2 RAW: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Krea 2 Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Paper de DreamBooth: https://dreambooth.github.io/
- Trainer de Krea 2 en diffusers: https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/README_krea2.md
- Documentacion de carga de LoRA en diffusers: https://huggingface.co/docs/diffusers/main/en/using-diffusers/loading_adapters
