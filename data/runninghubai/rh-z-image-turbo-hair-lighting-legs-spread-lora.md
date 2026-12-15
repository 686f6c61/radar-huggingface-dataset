# RunningHubAI/rh-z-image-turbo-hair-lighting-legs-spread-lora

## Resumen

`rh-z-image-turbo-hair-lighting-legs-spread-lora` es un adaptador LoRA de generacion de imagen a partir de texto (text-to-image) publicado por RunningHubAI en su cuenta de Hugging Face. No es un modelo base autonomo: se trata de un fichero de pesos de ajuste fino (81 MiB, `test_01_z_image_turbo.safetensors`) pensado para cargarse sobre el modelo base Z-Image Turbo dentro de flujos de ComfyUI o en la plataforma RunningHub.

El adaptador esta orientado a un estilo visual concreto, activado mediante la palabra clave `my_style`, y segun la model card conviene aplicarlo con una fuerza de 1.0 o superior. Su relevancia es acotada: interesa a quienes ya trabajan con Z-Image Turbo y quieren incorporar ese estilo sin reentrenar, y no aporta nada a pipelines de texto, codigo o agentes.

La informacion publicada es muy escasa: no hay datos de arquitectura, entrenamiento, benchmarks, licencia explicita ni idiomas. Esta ficha refleja unicamente lo disponible y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base Z-Image Turbo (arquitectura del base no disponible) |
| Parametros totales | no disponible (fichero de pesos de 81 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a la licencia del proyecto original o upstream) |
| Formato de pesos | safetensors (`test_01_z_image_turbo.safetensors`, 81 MiB) |

## Arquitectura y entrenamiento

Se trata de un LoRA (Low-Rank Adaptation) de text-to-image, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base Z-Image Turbo para modificar su comportamiento generativo sin reentrenar todos los pesos. El repositorio solo contiene el fichero de adaptador; el modelo base no se distribuye aqui.

No se ha publicado informacion sobre el dataset de entrenamiento, el numero de pasos, la resolucion de las imagenes, el rank del LoRA ni si hubo tecnicas adicionales como regularizacion o captions automaticos. La model card indica que esta ajustado a partir de Z-Image Turbo (`Finetuned from: Z-image-turbo`) y que se recomienda una fuerza de 1.0 o superior, ademas de remitir a un workflow concreto de RunningHub para obtener mejores resultados.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) condicionada por el estilo aprendido en el LoRA.
- Activacion del estilo mediante la palabra clave `my_style` en el prompt.
- Integracion en ComfyUI como nodo de carga de LoRA sobre el modelo base Z-Image Turbo.
- Ejecucion en la plataforma RunningHub, tanto en la version internacional como en la china, y a traves de su API.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de ilustraciones con un estilo visual concreto: cargando el LoRA sobre Z-Image Turbo en ComfyUI con la palabra clave `my_style` y fuerza 1.0 o superior, se obtienen imagenes coherentes con el estilo aprendido sin necesidad de reentrenar el modelo base.
- Prototipado rapido de conceptos visuales: para equipos de diseno que quieren explorar variaciones de un personaje o escena manteniendo una estetica uniforme, el LoRA fija el estilo y reduce la dispersion entre generaciones.
- Produccion de assets para redes sociales o marketing: al ser un adaptador ligero (81 MiB), se puede versionar y desplegar junto al modelo base en un pipeline de generacion por lotes.
- Automatizacion via API de RunningHub: la model card enlaza la API de la plataforma, de modo que el flujo con este LoRA puede invocarse desde un servicio externo para generar imagenes bajo demanda.
- Experimentacion en investigacion de adaptadores: util como caso practico para estudiar como un LoRA de bajo rango modifica el comportamiento de un modelo text-to-image turbo sin alterar los pesos originales.
- Composicion de estilos: al ser un adaptador independiente, puede combinarse con otros LoRA sobre el mismo base en ComfyUI para mezclar esteticas, ajustando los pesos de cada uno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base Z-Image Turbo, cuyos requisitos no se detallan en la informacion proporcionada; el LoRA en si anade solo 81 MiB de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; vendra determinada por el modelo base.
- Opciones de despliegue: ComfyUI (formato nativo del adaptador), plataforma RunningHub (internacional y china) y su API. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un LoRA de difusion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de este adaptador frente a otros LoRA de text-to-image.

## Limitaciones y advertencias

- La licencia no esta explicitamente declarada: la model card indica que se sigue la licencia del proyecto original o upstream, por lo que el uso comercial depende de las condiciones de Z-Image Turbo y de RunningHub, que deben verificarse antes de produccion.
- No hay informacion sobre sesgos, datos de entrenamiento ni composicion del dataset, lo que impide evaluar riesgos de contenido no deseado o sesgos de representacion.
- Riesgo de alucinacion visual y artefactos propio de los modelos de difusion; la model card recomienda usar un workflow concreto de RunningHub para mejorar los resultados.
- El LoRA esta disenado especificamente para Z-Image Turbo; usarlo sobre otros modelos base puede degradar la calidad o no funcionar.
- La fuerza recomendada es 1.0 o superior, lo que sugiere que valores bajos pueden no reproducir el estilo; valores demasiado altos pueden saturar la imagen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia (15 de diciembre de 2026), por lo que no hay validacion comunitaria ni evidencia de estabilidad en produccion.
- La model card incluye enlaces promocionales con codigo de invitacion; no constituyen informacion tecnica del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-z-image-turbo-hair-lighting-legs-spread-lora
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/2132097505143148545
- Pagina del autor: https://www.runninghub.ai/user-center/1931299605898764290
- Workflow recomendado: https://www.runninghub.ai/post/1993873213671358466/?inviteCode=rh-v1220
- RunningHub internacional: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentacion de la API (ingles): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API (chino): https://www.runninghub.cn/runninghub-api-doc-cn/
- Llamada a la API: https://www.runninghub.ai/call-api?utm_source=huggingface&utm_medium=badge&utm_campaign=api_promotion&utm_content=rh-2132097505143148545
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
