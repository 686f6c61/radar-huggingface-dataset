# RunningHubAI/rh-krea2-013-2500-lora

## Resumen

rh-krea2-013-2500-lora es un adaptador LoRA de edicion de imagen publicado por RunningHubAI, derivado del modelo base krea2. El nombre interno del artefacto es "Krea2-美女013-气质美女-2500", lo que indica que se trata de un ajuste fino orientado a la generacion de retratos femeninos con un estilo estetico concreto. El repositorio contiene unicamente los pesos del adaptador (218 MiB, un unico fichero safetensors), no el modelo completo.

El modelo se distribuye como complemento para flujos de trabajo de ComfyUI y para la plataforma RunningHub, que ofrece inferencia alojada y una API. La etiqueta de pipeline es image-text-to-image y la de tipo de modelo es LoRA de edicion de imagen, de modo que se carga sobre una instancia del modelo base para modificar su comportamiento generativo.

La relevancia de esta ficha es limitada desde el punto de vista de la investigacion: no hay model card tecnica detallada, no se declaran licencia ni idiomas, y el repositorio no registra descargas ni valoraciones. Es un artefacto de nicho, util para quien ya trabaje con krea2 en ComfyUI y quiera reproducir un estilo concreto, pero no un modelo autonomo evaluable de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; arquitectura del base no disponible |
| Parametros totales | no disponible (pesos del adaptador: 218 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a la licencia del proyecto original o upstream) |
| Formato de pesos | safetensors (fichero `Krea2-美女013-气质美女-2500.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base krea2 para especializar su comportamiento sin reentrenar todos los pesos. El fichero entregado pesa 218 MiB, coherente con un adaptador de rango moderado sobre un modelo de difusion de imagen. No se especifica en que capas se aplica el adaptador, ni el rango utilizado, ni la estrategia de entrenamiento.

La model card indica unicamente "Finetuned from: krea2" y el nombre del ajuste ("Krea2-美女013-气质美女-2500"), que sugiere un conjunto de datos centrado en retratos femeninos y un entrenamiento de aproximadamente 2500 pasos, aunque este ultimo dato es una inferencia a partir del nombre y no una confirmacion del autor. No se documentan el numero de imagenes de entrenamiento, la composicion del dataset, el uso de tecnicas como DreamBooth o captions automaticos, ni si hubo regularizacion o validacion. Tampoco se detalla la innovacion tecnica alguna mas alla del propio ajuste de estilo.

## Capacidades

- Generacion y edicion de imagenes a partir de texto e imagen de entrada (pipeline image-text-to-image), condicionada por el modelo base krea2.
- Especializacion estetica en retratos femeninos ("气质美女", mujer con presencia o estilo), segun el nombre del artefacto.
- Integracion en flujos de trabajo de ComfyUI como nodo LoRA.
- Ejecucion en la plataforma RunningHub, tanto en interfaz web como mediante API.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision analitica, audio ni modo de pensamiento.
- Capacidades multilingues no documentadas; al ser un modelo de imagen, la cuestion linguistica se limita a los prompts de texto.

## Casos de uso

- Retratos de estudio sinteticos: cargando el LoRA sobre krea2 en ComfyUI se pueden generar retratos femeninos con una estetica consistente para maquetas de webs, portfolios o material de presentacion.
- Variaciones de personaje para narrativa visual: el adaptador permite mantener un estilo de rostro reconocible entre ilustraciones de un mismo proyecto, util para comic, storyboards o novelas graficas.
- Pruebas de concepto de moda y belleza: generacion rapida de imagenes de referencia para equipos de diseno antes de una sesion fotografica real.
- Edicion de imagen asistida: partiendo de una foto y aplicando el LoRA en un pipeline image-text-to-image, se pueden explorar reestilizaciones controladas del retrato.
- Prototipado de assets para videojuegos o apps: generacion de avatares y retratos de personajes con un estilo homogeneo para equipos pequenos sin departamento de arte.
- Experimentacion en flujos ComfyUI: el adaptador sirve como ejemplo de LoRA de estilo para quienes construyen pipelines de generacion y quieren probar la combinacion de varios adaptadores y modelos de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende enteramente del modelo base krea2 y de la precision utilizada. El adaptador en si ocupa unos 218 MiB en disco.
- GPU recomendadas: no disponibles. Al tratarse de un LoRA de difusion de imagen, el requisito real lo marca el modelo base; en la practica se suele requerir una GPU con suficiente VRAM para el modelo completo, tipicamente en el rango de 8 a 24 GB segun el base y la resolucion.
- Cabe en GPU de consumo: probablemente si, siempre que el modelo base quepa; no confirmado por el autor.
- Opciones de despliegue: ComfyUI (soporte nativo de LoRA), plataforma RunningHub (web y API). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-krea2-013-2500-lora | LoRA de imagen sobre krea2 | no disponible (218 MiB de adaptador) | no disponible | no disponible | Hugging Face, RunningHub |
| LoRA de estilo genericos sobre SDXL | LoRA de imagen sobre SDXL | no disponible | no disponible | variable segun autor | Civitai, Hugging Face |
| LoRA de retrato sobre Flux.1 | LoRA de imagen sobre Flux | no disponible | no disponible | variable segun autor | Hugging Face, Civitai |

No se dispone de datos de rendimiento del modelo ni de comparaciones directas publicadas con alternativas, por lo que la comparativa se limita a la categoria y al formato de distribucion.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no se documentan datos de entrenamiento, hiperparametros, evaluacion ni limitaciones declaradas por el autor.
- Licencia no disponible: la model card remite a la licencia del proyecto original o upstream, de modo que el uso comercial queda condicionado por la licencia de krea2, que no se especifica. Conviene verificar antes de cualquier despliegue en produccion.
- Riesgo de sobreajuste al estilo: al ser un LoRA de nicho con nombre asociado a un tipo de retrato concreto, puede degradar la diversidad de salidas y reproducir sesgos esteticos del dataset de entrenamiento.
- Sesgos de representacion: un ajuste centrado en "mujer con estilo" tiende a sobrerrepresentar ciertos canones de belleza, edad y etnia; no hay documentacion sobre la diversidad del dataset.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir artefactos anatomicos, manos deformes o incoherencias en el fondo, especialmente en resoluciones altas o composiciones complejas.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; requiere una instancia compatible de krea2 en ComfyUI o RunningHub.
- Sin senal de adopcion: cero descargas y cero valoraciones en el momento de redactar esta ficha, lo que impide contrastar calidad con la comunidad.
- Idiomas no declarados: los prompts en castellano pueden comportarse de forma distinta a los prompts en ingles o chino, sin garantia documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RunningHubAI/rh-krea2-013-2500-lora
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/2131630229968920578
- Pagina del autor en RunningHub: https://www.runninghub.ai/user-center/2086779936668495874
- Plataforma RunningHub (internacional): https://www.runninghub.ai
- Plataforma RunningHub (China): https://www.runninghub.cn
- Documentacion de la API (ingles): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API (chino): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento de modelos en RunningHub: https://www.runninghub.ai/page-model
