# RunningHubAI/rh-zimage-turbo-121-10-3000-lora

## Resumen

rh-zimage-turbo-121-10-3000-lora es un adaptador LoRA para generacion de imagenes a partir de texto (text-to-image) publicado por RunningHubAI en Hugging Face. Se trata de un ajuste fino sobre el modelo base Z-image-turbo, orientado a un estilo visual concreto identificado en la model card como "美女121-豪门千金10-3000" (retratos de mujer, estetica de heredera de familia adinerada). El repositorio contiene unicamente los pesos del adaptador (162 MiB), no el modelo completo.

El modelo no es un LLM ni un modelo multimodal de proposito general: es un LoRA de difusion pensado para cargarse en ComfyUI o en la plataforma RunningHub junto al checkpoint base Z-image-turbo. Por tanto, sus "parametros" no son comparables a los de un transformer de lenguaje, y la informacion publicada no incluye arquitectura del backbone, numero de parametros del modelo base, resolucion nativa ni composicion del dataset de entrenamiento.

La relevancia de esta ficha es limitada pero concreta: sirve para evaluar rapidamente si este LoRA encaja en un flujo de generacion de retratos estilizados dentro de ComfyUI. La ausencia de licencia explicita, de idiomas declarados y de benchmarks publicados obliga a tratar el modelo con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Z-image-turbo; arquitectura del backbone no disponible |
| Parametros totales | no disponible (pesos del LoRA: 162 MiB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; longitud de prompt no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de la model card estan en chino) |
| Licencia | no disponible (la model card remite a la licencia del proyecto original o upstream) |
| Formato de pesos | safetensors (`Zimage Turbo-美女121-豪门千金10-3000.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base Z-image-turbo para modificar su comportamiento generativo sin reentrenar el checkpoint completo. El tamano del fichero (162 MiB) es coherente con un LoRA de rango moderado sobre un modelo de difusion de escala tipica, aunque no se especifica el rango, las capas objetivo ni el multiplicador recomendado.

No se publican datos sobre el dataset de entrenamiento: ni numero de imagenes, ni composicion, ni resolucion, ni si hubo tecnicas de regularizacion o captioning automatico. Tampoco se documenta el proceso de ajuste (learning rate, pasos, optimizer) ni si se aplico algun tipo de RLHF, DPO o filtrado de calidad. La unica referencia tecnica es "Finetuned from: Z-image-turbo" y la disponibilidad de entrenamiento en la propia plataforma RunningHub.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales, condicionada al estilo aprendido por el LoRA.
- Especializacion en retratos femeninos con estetica de "heredera de familia adinerada" segun la descripcion del autor.
- Integracion con ComfyUI mediante carga del fichero safetensors en el nodo de LoRA Loader.
- Ejecucion en la plataforma RunningHub, incluyendo API remota.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento, vision, audio ni procesamiento de lenguaje.
- Capacidades multilingues de prompt: no documentadas; los ejemplos disponibles estan en chino.

## Casos de uso

- Generacion de retratos estilizados para redes sociales: el LoRA aplica una estetica concreta de retrato femenino, adecuada para crear avatares o contenido visual coherente en series de imagenes.
- Ilustracion de personajes para ficcion o narrativa visual: permite mantener un estilo consistente de "personaje de alta sociedad" a lo largo de varias escenas generadas con el mismo prompt base.
- Pruebas de concepto de moda o estilismo: util para generar moodboards rapidos con una direccion estetica definida antes de producir fotografia real.
- Prototipado en ComfyUI: sirve como ejemplo de LoRA de estilo para validar pipelines de generacion por lotes con el checkpoint Z-image-turbo.
- Integracion via API de RunningHub: permite incorporar la generacion de retratos estilizados en una aplicacion web o bot sin infraestructura propia de GPU.
- Generacion de material para campanas creativas o presentaciones: util cuando se necesita un volumen alto de imagenes con una estetica homogenea y coste bajo.
- Experimentacion academica sobre personalizacion de modelos de difusion: el adaptador puede servir como caso de estudio de LoRA de estilo en modelos text-to-image.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el LoRA de forma aislada; depende del checkpoint Z-image-turbo, que no se documenta en esta ficha.
- GPU recomendadas: no disponible. Para modelos de difusion de escala similar se suele requerir una GPU con al menos 8-12 GB de VRAM, pero este dato no esta confirmado para Z-image-turbo.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: ComfyUI (carga del safetensors como LoRA) y la plataforma RunningHub (incluida su API). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-zimage-turbo-121-10-3000-lora | LoRA text-to-image sobre Z-image-turbo | no disponible (162 MiB) | no aplica | no disponible | Hugging Face, RunningHub |
| Alternativas de LoRA de estilo para difusion (p. ej., adaptadores para SDXL o Flux) | LoRA text-to-image | variable | no aplica | variable segun autor | Hugging Face, Civitai |
| Modelo base Z-image-turbo | text-to-image completo | no disponible | no aplica | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo ni de especificaciones del modelo base, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial del adaptador; la model card remite a la licencia del proyecto original o upstream, que tampoco se especifica.
- Sesgos conocidos: el LoRA esta entrenado para un estereotipo visual muy concreto (retrato femenino de "heredera"), lo que puede reproducir sesgos de genero, etnia y clase social en las imagenes generadas.
- Riesgo de sobreajuste al estilo: al ser un LoRA especializado, puede degradar la diversidad de las generaciones y producir resultados repetitivos fuera de su dominio.
- Dependencia del modelo base: sin el checkpoint Z-image-turbo y la version compatible, el adaptador no es funcional; no se documenta la version exacta del base.
- Idiomas: no se declaran idiomas soportados; los ejemplos estan en chino, por lo que el comportamiento con prompts en castellano no esta verificado.
- Ausencia de benchmarks: no hay evidencia publicada de calidad, fidelidad al prompt ni metricas objetivas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.
- Posible riesgo de contenido: la tematica del LoRA puede generar imagenes de personas que se asemejen a individuos reales; conviene revisar el cumplimiento de las politicas de contenido de la plataforma de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-zimage-turbo-121-10-3000-lora
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/2121596495932956673
- Pagina del autor: https://www.runninghub.ai/user-center/2064710712105979905
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentacion de la API (EN): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API (CN): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
- README en chino: https://huggingface.co/RunningHubAI/rh-zimage-turbo-121-10-3000-lora/blob/main/README_cn.md
