# RunningHubAI/rh-krea2-cc-ins-lora

## Resumen

rh-krea2-cc-ins-lora es un adaptador LoRA de edicion de imagen publicado por RunningHubAI en nombre del usuario Cc, orientado a generar retratos con estetica de "influencer" de internet (estilo INS). No es un modelo base: se trata de un conjunto de pesos de bajo rango (327 MiB) que se aplica sobre el modelo krea2 para modificar el estilo visual de las imagenes generadas o editadas. El pipeline declarado es image-text-to-image, lo que indica que opera en flujos donde se combinan una imagen de referencia y una instruccion textual.

Su relevancia practica es acotada y muy especifica: sirve para quien ya trabaja con krea2 en ComfyUI o en la plataforma RunningHub y quiere un acabado estilistico concreto de retrato sin reentrenar el modelo base. El repositorio no documenta arquitectura interna, datos de entrenamiento ni evaluaciones, y no se ha publicado informacion sobre licencia, idiomas o formato de pesos mas alla del archivo safetensors incluido.

Dado que el autor recomienda un peso de aplicacion entre 0,7 y 1,2, se trata de un LoRA de intensidad moderada pensado para uso directo en inferencia, no para investigacion de arquitecturas. Los datos disponibles son escasos y esta ficha refleja esa limitacion de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; arquitectura del base no disponible |
| Parametros totales | no disponible (el archivo de pesos ocupa 327 MiB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor remite a la licencia del proyecto original o upstream) |
| Formato de pesos | safetensors (`krea2-Cc-Ins风-人像.safetensors`, 327 MiB) |

## Arquitectura y entrenamiento

El modelo es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base krea2 para desplazar su distribucion de salida hacia un estilo concreto. El repositorio no especifica en que modulos del transformer o del UNet se aplican los adaptadores, ni el rango utilizado, ni el numero de pasos de entrenamiento.

No se documenta el dataset de entrenamiento, el numero de imagenes, la resolucion, el uso de tecnicas como captions automaticos, regularizacion o fine-tuning con DPO. Tampoco se indica si el adaptador fue entrenado sobre la version completa del modelo base o sobre una variante destilada. La unica indicacion tecnica del autor es el peso recomendado de aplicacion (0,7-1,2) y el origen del fine-tuning (krea2).

## Capacidades

- Edicion y generacion de imagenes en el pipeline image-text-to-image, condicionada por una imagen de entrada y una instruccion textual.
- Transferencia de estilo hacia retratos con estetica de influencer de internet (estilo INS), que es el objetivo declarado del LoRA.
- Compatible con ComfyUI como nodo de carga de LoRA sobre el modelo base krea2.
- Compatible con la plataforma RunningHub, tanto en su version internacional como en la china, y con su API.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision analitica, audio ni modo thinking: es un adaptador puramente generativo de imagen.
- Capacidades multilingues: no disponibles; el prompt textual se procesa con el codificador del modelo base, cuyo soporte de idiomas no se detalla.

## Casos de uso

- Creacion de retratos para redes sociales: aplicar el LoRA con peso 0,7-1,2 sobre krea2 en ComfyUI para generar imagenes de perfil con estetica de influencer, partiendo de una foto base y un prompt de estilo.
- Produccion de contenido para marcas de moda o belleza: generar variaciones de una misma sesion de fotos con un acabado coherente, reduciendo el coste de un shooting adicional.
- Pruebas de concepto de campanas publicitarias: iterar rapidamente sobre distintas direcciones creativas de retrato antes de contratar fotografia y retoque profesional.
- Generacion de avatares para comunidades o foros: usar el adaptador en pipelines automatizados de ComfyUI para producir avatares estilizados a partir de imagenes de usuario.
- Integracion en flujos de trabajo de estudio fotografico: aplicar el LoRA como paso de postproceso estilistico sobre retratos ya existentes, dentro de un grafo de ComfyUI con control de peso ajustable.
- Demostraciones y talleres sobre LoRA en ComfyUI: el tamano reducido del archivo (327 MiB) y su naturaleza de adaptador lo hacen util como ejemplo didactico de carga y ajuste de pesos en un pipeline image-text-to-image.
- Prototipado en la plataforma RunningHub: ejecutar el modelo en linea mediante la API de RunningHub sin necesidad de infraestructura GPU propia, para validar el estilo antes de desplegarlo localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas objetivas (FID, CLIP score, similitud de identidad) ni comparaciones cuantitativas con otros LoRA de retrato.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el LoRA de forma aislada; depende enteramente del modelo base krea2, cuyos requisitos no se documentan en la informacion proporcionada.
- El archivo de pesos ocupa 327 MiB, un tamano que se suma a la memoria ocupada por el modelo base al cargar el adaptador.
- GPU recomendadas: no disponible. Al ser un adaptador, la GPU necesaria vendra determinada por el modelo base krea2.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar sin conocer el modelo base.
- Opciones de despliegue: ComfyUI (soporte nativo de LoRA), plataforma RunningHub (internacional y china) y su API. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de retrato comparables ni datos de rendimiento que permitan una comparacion cuantitativa. Como referencia estructural, cualquier LoRA de estilo para modelos de difusion de imagen (por ejemplo, adaptadores de estilo para SDXL o Flux) seria la categoria equivalente, pero no se dispone de datos de este repositorio para contrastarlos.

## Limitaciones y advertencias

- Informacion muy escasa: no se documentan arquitectura del base, dataset, licencia ni idiomas, lo que dificulta evaluar su idoneidad en produccion.
- Licencia no disponible: el autor remite a la licencia del proyecto original o upstream; antes de un uso comercial es imprescindible verificar la licencia de krea2 y del propio adaptador.
- Sesgos conocidos: no documentados, pero un LoRA entrenado para un estilo concreto de retrato puede reproducir sesgos de genero, etnia, edad y canon de belleza presentes en sus datos de entrenamiento.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir artefactos anatomicos, manos deformes o incoherencias en el fondo, especialmente con pesos altos.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; requiere krea2 y la version compatible del pipeline.
- Uso de peso fuera del rango recomendado (0,7-1,2) puede degradar la calidad o saturar el estilo.
- Sin garantias de soporte ni mantenimiento: repositorio con 0 descargas y 0 likes en el momento de la consulta, publicado por un tercero en nombre de un autor.
- No apto para tareas de texto, codigo, razonamiento o agentes: es exclusivamente un adaptador de imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RunningHubAI/rh-krea2-cc-ins-lora
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/2082085635376021506
- Pagina del autor en RunningHub: https://www.runninghub.ai/user-center/2079081497365180417
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentacion de la API (ingles): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API (chino): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento de modelos en RunningHub: https://www.runninghub.ai/page-model
- README en chino: https://huggingface.co/RunningHubAI/rh-krea2-cc-ins-lora/blob/main/README_cn.md
