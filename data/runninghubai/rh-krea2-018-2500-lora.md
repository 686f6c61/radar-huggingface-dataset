# RunningHubAI/rh-krea2-018-2500-lora

## Resumen

rh-krea2-018-2500-lora es un adaptador LoRA de edicion de imagen publicado por RunningHubAI en Hugging Face. Se trata de un peso auxiliar de 218 MiB que se aplica sobre el modelo base krea2 para modificar su comportamiento generativo en una direccion estetica concreta: el autor lo describe como "Krea2-Beauty018-Wealthy Lady-2500", es decir, un ajuste fino orientado a retratos femeninos de estilo "dama adinerada". No es un modelo autonomo, sino un complemento que requiere cargar el modelo base krea2 en un entorno compatible.

El repositorio tiene un tamano de 0,2 GB y contiene un unico archivo de pesos en formato safetensors. La pipeline declarada es image-text-to-image, y las etiquetas del repo (comfyui, lora) indican que el flujo de uso previsto es ComfyUI o la plataforma propia de RunningHub. El modelo se publico el 13 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes.

La relevancia de esta ficha es acotada: se trata de un artefacto de nicho, sin model card tecnica detallada, sin benchmarks y sin licencia explicita mas alla de la remision al proyecto original. Resulta util para quien quiera reproducir el estilo concreto en krea2, pero no aporta informacion sobre arquitectura, entrenamiento o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; arquitectura del base no disponible |
| Parametros totales | no disponible (pesos LoRA de 218 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos distribuidos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | no disponible; la model card remite a la licencia del proyecto original o upstream |
| Formato de pesos | safetensors (`Krea2-美女018-豪门贵妇-2500.safetensors`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del adaptador ni del modelo base krea2. Por la naturaleza del artefacto (LoRA, 218 MiB, safetensors) se trata de un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base para desplazar su distribucion de salida hacia el estilo entrenado. La model card no detalla en que capas se aplica, el rango utilizado ni el modulo de atencion afectado.

Tampoco se especifican los datos de entrenamiento: no hay numero de imagenes, composicion del dataset, resolucion, pasos de entrenamiento, learning rate ni uso de tecnicas como RLHF o DPO (habitualmente no aplicables a LoRA de difusion). El unico dato de procedencia es "Finetuned from: krea2" y que el entrenamiento se realizo en la plataforma RunningHub, que ofrece servicio de entrenamiento de modelos.

## Capacidades

- Edicion y generacion de imagen condicionada por texto, heredando la pipeline image-text-to-image del modelo base krea2.
- Especializacion estetica en retratos femeninos de estilo "dama adinerada" (wealthy lady), segun la denominacion del autor.
- Integracion con ComfyUI como nodo LoRA sobre el modelo base.
- Ejecucion en la plataforma RunningHub, tanto en su version internacional como en la china.
- No se documentan capacidades de texto, codigo, matematicas, vision analitica, tool calling, agentes ni modo de razonamiento.
- No se documenta soporte multilingue en la generacion (los prompts dependen del codificador de texto del modelo base, no disponible).

## Casos de uso

- Retratos de personaje para ficcion: aplicar el LoRA sobre krea2 en ComfyUI para generar retratos femeninos coherentes con una estetica de lujo, manteniendo el resto de la composicion bajo control del prompt.
- Pruebas de vestuario y estilismo: generar variaciones de una misma figura con distintos atuendos y accesorios, usando el LoRA para fijar el estilo de personaje y el prompt para variar la ropa.
- Creacion de assets para narrativa visual: producir ilustraciones de personajes recurrentes para comics, novelas ligeras o guiones, donde la consistencia estetica del LoRA reduce la deriva entre imagenes.
- Prototipado de campanas publicitarias: generar moodboards de moda o cosmética de gama alta antes de una sesion fotografica real, con el LoRA aportando el tono aspiracional.
- Experimentacion con edicion de imagen en flujos ComfyUI: integrar el LoRA en un grafo junto a otros nodos (ControlNet, inpainting) para editar retratos existentes hacia el estilo entrenado.
- Reproduccion de resultados en RunningHub: ejecutar el flujo publicado en la plataforma del autor para obtener salidas comparables sin montar infraestructura local.
- Docencia y demostracion de LoRA: usar el adaptador como ejemplo minimo (218 MiB) para explicar como un ajuste de bajo rango altera el sesgo estilistico de un modelo de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base krea2, cuyos requisitos no se documentan en esta ficha.
- GPU recomendadas: no disponible. El tamano del LoRA (218 MiB) es despreciable frente al modelo base, por lo que el cuello de botella sera la VRAM necesaria para krea2.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar sin conocer los requisitos del modelo base.
- Opciones de despliegue: ComfyUI (flujo declarado), plataforma RunningHub (internacional y china) y, potencialmente, cualquier runtime que cargue LoRA sobre krea2 en formato safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un LoRA de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA comparables ni datos del modelo base krea2 que permitan una comparacion cuantitativa de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base krea2 y un runtime compatible (ComfyUI o RunningHub). Sin ellos el archivo safetensors no es utilizable.
- Ausencia total de model card tecnica: no hay informacion sobre datos de entrenamiento, sesgos, resolucion nativa ni capas afectadas, lo que impide auditar el adaptador.
- Sesgo estetico evidente: el LoRA esta entrenado para un unico arquetipo ("dama adinerada"), por lo que empujara las generaciones hacia ese estilo y puede degradar la diversidad de salidas si se usa fuera de ese dominio.
- Riesgo de sobreajuste al concepto: al ser un ajuste de nicho, puede reproducir poses, encuadres o rasgos concretos del dataset de entrenamiento, con el consiguiente riesgo de memorizacion.
- Licencia no disponible: la model card remite a la licencia del proyecto original, de modo que el uso comercial queda condicionado a lo que establezca krea2 y a los terminos de RunningHub. No se puede asumir permiso de uso comercial.
- Idiomas no declarados: el comportamiento multilingue de los prompts depende del codificador de texto del modelo base, no verificado.
- Sin senales de adopcion: cero descargas y cero likes en el momento de la ficha, sin evidencia de validacion por parte de la comunidad.
- El nombre del archivo de pesos incluye caracteres no ASCII, lo que puede causar problemas en algunos pipelines o sistemas de archivos.
- No hay garantia de que el LoRA funcione con versiones distintas de krea2 a la usada en el entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RunningHubAI/rh-krea2-018-2500-lora
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/2131628413663576065
- Pagina del autor en RunningHub: https://www.runninghub.ai/user-center/2086779936668495874
- Plataforma RunningHub (internacional): https://www.runninghub.ai
- Plataforma RunningHub (China): https://www.runninghub.cn
- Documentacion de la API (en): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API (cn): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento de modelos en RunningHub: https://www.runninghub.ai/page-model
- Llamada a la API de Seedance 2.5: https://www.runninghub.ai/call-api/api-detail/2133100000000700025
