# RunningHubAI/rh-krea2-049-2-2500-lora

## Resumen

rh-krea2-049-2-2500-lora es un adaptador LoRA de edicion de imagen publicado por RunningHubAI, la cuenta oficial de la plataforma RunningHub en Hugging Face. El modelo se distribuye como un unico fichero de pesos de 218 MiB y esta pensado para cargarse en ComfyUI o en la propia plataforma RunningHub, no como un modelo independiente. Su funcion es aplicar un estilo o identidad visual concreta sobre el modelo base krea2, del que se declara afinado.

El nombre interno del adaptador es "Krea2-美女049-豪门千金2-2500", lo que sugiere un LoRA de personaje o estetica entrenado sobre un conjunto de imagenes de referencia. El pipeline declarado es image-text-to-image, es decir, edicion de imagen guiada por texto: se parte de una imagen y una instruccion textual y el adaptador modula la salida del modelo base.

La relevancia de esta ficha es limitada desde el punto de vista de la investigacion: se trata de un artefacto de comunidad, sin model card tecnica detallada, sin licencia explicita y sin resultados de evaluacion. Resulta util, eso si, como ejemplo del ecosistema de LoRAs de difusion que se publican a gran velocidad en plataformas como RunningHub y que los desarrolladores deben saber integrar y auditar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion krea2; no se especifica la arquitectura interna del base |
| Parametros totales | No disponible (el fichero pesa 218 MiB en safetensors) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen); no disponible |
| Tipos de cuantizacion | No disponible; el unico peso publicado es safetensors de 218 MiB |
| Idiomas soportados | No disponible (los prompts de texto dependen del modelo base) |
| Licencia | No disponible; la model card remite a la licencia del proyecto original o upstream |
| Formato de pesos | safetensors (`krea2-meinv049-2500.safetensors`, 218 MiB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base krea2 mas alla de que es un modelo de difusion para edicion de imagen (pipeline image-text-to-image). El adaptador es un LoRA, es decir, una descomposicion de bajo rango que se inyecta en las capas del modelo base para modificar su comportamiento sin reentrenar todos los pesos. El fichero publicado contiene unicamente esos pesos de adaptador.

Tampoco se detallan los datos de entrenamiento: no se indica el numero de imagenes, la composicion del dataset, el rango del LoRA, la tasa de aprendizaje ni si hubo etapas de refinamiento. El sufijo "2500" del nombre podria corresponder a pasos de entrenamiento o a un identificador interno, pero no hay confirmacion en la model card. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un adaptador de difusion de este tipo.

## Capacidades

- Edicion de imagen guiada por texto (image-text-to-image): toma una imagen de entrada y una instruccion textual y genera una imagen modificada.
- Aplicacion de un estilo o identidad visual concreta aprendida por el LoRA, presumiblemente orientada a retratos o figuras femeninas segun el nombre interno.
- Integracion con ComfyUI mediante el nodo de carga de LoRA sobre el modelo base krea2.
- Ejecucion en la plataforma RunningHub, que ofrece el modelo como servicio y via API.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni modo de razonamiento; no aplican a este tipo de artefacto.
- Capacidades multilingues: no disponibles; la calidad con prompts en distintos idiomas dependera del codificador de texto del modelo base.

## Casos de uso

- Prototipado de personajes en ComfyUI: cargar el LoRA sobre krea2 y generar variaciones de un personaje coherente para bocetos de ilustracion o storyboards, aprovechando que el adaptador fija rasgos visuales concretos.
- Edicion de retratos en flujos de postproduccion: partir de una fotografia o render y aplicar el estilo del LoRA mediante prompts de edicion, util para pruebas de concepto de estudio.
- Generacion de material para redes sociales: producir variaciones estilizadas de una imagen base de forma rapida dentro de un grafo de ComfyUI ya montado.
- Experimentacion con LoRAs en docencia o investigacion: usar el adaptador como caso de estudio de bajo coste (218 MiB) para explicar como funciona la inyeccion de bajo rango en modelos de difusion.
- Integracion via API de RunningHub: llamar al modelo alojado desde una aplicacion propia sin gestionar infraestructura de GPU, adecuado para demos o MVPs.
- Automatizacion de pipelines de imagen por lotes: encadenar el LoRA en un flujo de ComfyUI que procese un directorio de imagenes con prompts predefinidos para generar catalogos de variantes.
- Comparacion de adaptadores: evaluar frente a otros LoRAs del mismo base krea2 para decidir cual encaja mejor en un proyecto de edicion concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; el consumo dependera del modelo base krea2 y de la resolucion de imagen. El LoRA en si ocupa 218 MiB en disco y una cantidad similar en memoria al cargarse.
- GPU recomendadas: no disponibles. Para modelos de difusion de imagen de tamano tipico se suelen emplear GPU con 8-24 GB de VRAM (RTX 3060/4070/4090, A10, L4, A100), pero no hay dato confirmado para krea2.
- Cabe en GPU de consumo: previsiblemente si, siempre que el modelo base quepa; el adaptador anade una sobrecarga minima. No confirmado por el autor.
- Opciones de despliegue: ComfyUI (soporte nativo de LoRA), plataforma RunningHub y su API. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-krea2-049-2-2500-lora | LoRA sobre krea2 | No disponible (218 MiB) | No aplica | No disponible | Hugging Face / RunningHub |
| Otros LoRAs de la familia krea2 en RunningHub | LoRA sobre krea2 | Variable | No aplica | No disponible | Hugging Face / RunningHub |
| LoRAs de comunidad sobre SDXL / Flux | LoRA sobre difusion | Variable (decenas a cientos de MiB) | No aplica | Variable (a menudo abierta) | Hugging Face, Civitai |

No se dispone de datos de rendimiento ni de parametros del base krea2 para establecer una comparativa cuantitativa fiable. La comparacion con LoRAs de SDXL o Flux es generica y solo ilustra la categoria de artefacto.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre dataset, hiperparametros, rango del LoRA ni evaluacion, lo que impide reproducir el entrenamiento.
- Licencia no declarada: la model card remite a la licencia del proyecto original o upstream, sin especificarla. El uso comercial es incierto y requiere contactar con el autor o con RunningHub.
- Sesgos potenciales: al tratarse de un LoRA de personaje o estetica entrenado sobre un conjunto no documentado, puede reproducir sesgos de genero, etnia o apariencia presentes en esas imagenes.
- Riesgo de sobreajuste al estilo: los LoRAs de este tipo suelen degradar la diversidad de las salidas y forzar la estetica aprendida, con posible perdida de fidelidad al prompt.
- Dependencia del modelo base: el adaptador solo funciona con krea2; no es portable a otros modelos de difusion.
- Idiomas: sin datos sobre el rendimiento con prompts en castellano; la calidad dependera del codificador de texto del base.
- Cero descargas y cero likes en el momento de la consulta: sin evidencia de uso ni de validacion por parte de la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-13): conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-krea2-049-2-2500-lora
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/2130319052496183297
- Pagina del autor: https://www.runninghub.ai/user-center/2086779936668495874
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentacion de la API (en): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API (cn): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
- README en chino: https://huggingface.co/RunningHubAI/rh-krea2-049-2-2500-lora/blob/main/README_cn.md
