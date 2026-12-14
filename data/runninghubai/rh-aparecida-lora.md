# RunningHubAI/rh-aparecida-lora

## Resumen

rh-aparecida-lora es un adaptador LoRA de edicion de imagen publicado por RunningHubAI, plataforma de alojamiento y entrenamiento de modelos de difusion. El modelo se distribuye como un unico fichero de pesos de 218 MiB y esta afinado a partir de krea2, un modelo base de generacion de imagen. Su funcion es aplicar un estilo o concepto concreto (identificado por la palabra de activacion `aparecida-kr2`) sobre el modelo base, dentro de flujos de trabajo de ComfyUI.

El modelo se enmarca en la categoria image-text-to-image, es decir, recibe una imagen de referencia y una instruccion textual para producir una edicion. No se trata de un modelo de lenguaje: no procesa texto libre de forma general ni mantiene conversaciones, sino que actua como modificador de pesos sobre un modelo de difusion subyacente.

La informacion publicada es muy limitada. La model card apenas describe el contenido del LoRA, no indica licencia explicita, no documenta el dataset de entrenamiento ni publica resultados de evaluacion. Su relevancia practica depende enteramente del modelo base krea2 y del ecosistema ComfyUI, no de capacidades propias medibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion (base: krea2); no se especifica la arquitectura interna del modelo base |
| Parametros totales | no disponible (adaptador LoRA de 218 MiB; el numero de parametros del adaptador no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a la licencia del proyecto original o upstream) |
| Formato de pesos | safetensors (`aparecida-kr2-krea-2-base-epoch-05.safetensors`) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA, una tecnica de ajuste fino de bajo rango que congela los pesos del modelo base e inyecta matrices de rango reducido en determinadas capas. El fichero se denomina `aparecida-kr2-krea-2-base-epoch-05`, lo que sugiere un entrenamiento de al menos cinco epocas sobre el modelo base krea2. No se documenta el rango del LoRA, las capas objetivo, la tasa de aprendizaje ni el numero de pasos.

No hay informacion sobre el dataset de entrenamiento, su composicion, el numero de imagenes empleadas ni si se aplicaron tecnicas de regularizacion o aumento de datos. Tampoco se indica si el ajuste se realizo mediante DreamBooth, LoRA clasico u otro metodo. La unica referencia tecnica es la mencion a krea2 como modelo de partida y la palabra de activacion `aparecida-kr2`, que debe incluirse en el prompt para invocar el concepto aprendido.

## Capacidades

- Edicion de imagen condicionada por texto e imagen de entrada (pipeline image-text-to-image).
- Aplicacion de un concepto o estilo concreto mediante la palabra de activacion `aparecida-kr2`.
- Integracion en flujos de ComfyUI como nodo de carga de LoRA sobre el modelo base.
- Ejecucion en la plataforma RunningHub, con opcion de API.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; la unica entrada textual es el prompt de imagen.
- No se declaran modos especiales (thinking, vision, audio) mas alla del pipeline de imagen.

## Casos de uso

- Edicion de retratos con estilo consistente: cargando el LoRA sobre krea2 en ComfyUI y usando `aparecida-kr2` en el prompt, se puede aplicar el concepto aprendido a imagenes de entrada manteniendo coherencia entre generaciones.
- Produccion de variaciones de una imagen base: el adaptador permite generar multiples versiones de una misma composicion variando solo el prompt, util para exploracion creativa en diseno grafico.
- Integracion en pipelines de automatizacion via API de RunningHub: el modelo puede invocarse de forma programatica para procesar lotes de imagenes sin montar infraestructura propia.
- Prototipado rapido de estilos en equipos de diseno: al ser un fichero de 218 MiB, se puede probar y descartar rapidamente dentro de un flujo ComfyUI ya existente.
- Personalizacion de contenido visual para campanas: aplicar el concepto a fotografias de producto o modelos para generar material grafico con una estetica uniforme.
- Educacion y experimentacion con LoRA: sirve como ejemplo practico de adaptador de bajo rango sobre un modelo de difusion para quienes estudian tecnicas de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base krea2 y de la resolucion de imagen, no del LoRA (218 MiB adicionales sobre el modelo base).
- GPU recomendadas: no disponible; condicionado por el modelo base y por ComfyUI.
- Compatibilidad con GPU de consumo: no disponible; el LoRA en si es ligero, pero el modelo base determina si cabe en una GPU consumer.
- Opciones de despliegue: ComfyUI (principal), plataforma RunningHub y su API. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye adaptadores LoRA comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no especifica licencia; el uso comercial queda sujeto a la licencia del proyecto original y del modelo base krea2, que debe verificarse por separado.
- No se documenta el dataset de entrenamiento, por lo que se desconocen sesgos potenciales del concepto aprendido.
- Riesgo de sobreajuste al concepto: al ser un LoRA de estilo, puede degradar la fidelidad de la imagen de entrada si se aplica con pesos altos.
- La palabra de activacion `aparecida-kr2` es obligatoria; sin ella el adaptador puede no producir el efecto esperado.
- No hay garantias de calidad ni evaluaciones publicadas; el resultado depende del modelo base y de los parametros de muestreo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- La model card contiene texto minimo y poco informativo ("goooooo"), lo que limita la confianza en la documentacion.
- Uso restringido al ecosistema de difusion de imagen; no es adecuado para tareas de texto, codigo o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-aparecida-lora
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/2132252660056297474
- Pagina del autor: https://www.runninghub.ai/user-center/2097878914689880066
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentacion de la API (EN): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API (CN): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
