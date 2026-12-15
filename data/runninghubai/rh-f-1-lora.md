# RunningHubAI/rh-f.1-lora

## Resumen

`rh-f.1-lora` es un adaptador LoRA de generación de imágenes texto-a-imagen publicado por RunningHub (autor identificado como @DQ) en su cuenta de Hugging Face. El modelo está etiquetado para ComfyUI y se presenta como un LoRA secundario de "F.1" orientado a personajes femeninos bidimensionales de estilo anime, pensado para diseño de personajes y producción de cortometrajes animados.

El adaptador se ajusta (finetune) sobre FLUX.1 S, según indica la propia model card, y se distribuye como un único archivo `xinggan01.safetensors` de 146 MiB dentro de un repositorio de 0,5 GB. No es un modelo base autónomo: requiere cargarse sobre el modelo subyacente FLUX.1 S en un entorno compatible (ComfyUI o la plataforma RunningHub) para producir imágenes.

Su relevancia es limitada y de nicho: se trata de un LoRA de uso comunitario con cero descargas y cero likes en el momento de la consulta, sin licencia explícita publicada y con documentación mínima. Resulta útil únicamente como ejemplo de adaptador de estilo para FLUX.1 o como recurso puntual para pipelines de generación de personajes anime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre FLUX.1 S |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que se sigue la licencia del proyecto original o upstream) |
| Formato de pesos | safetensors (`xinggan01.safetensors`, 146 MiB) |

## Arquitectura y entrenamiento

El modelo es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de un modelo base para adaptar su comportamiento sin reentrenar todos los pesos. La model card indica que está finetuneado desde FLUX.1 S, un modelo de difusión texto-a-imagen de Black Forest Labs, por lo que la arquitectura efectiva de generación es la del modelo base (transformer de difusión) y el LoRA actúa como modificación de estilo y concepto.

No se publican detalles del entrenamiento: no hay información sobre el número de imágenes, la composición del dataset, el rango del LoRA, la tasa de aprendizaje ni si se aplicaron técnicas como regularización o captions automáticos. La model card únicamente aporta parámetros de inferencia recomendados: muestreador Euler, coeficiente de guía (CFG) de 3,5, 28 pasos de muestreo y peso del LoRA de 0,8, junto con un prompt de ejemplo en inglés que describe un personaje anime con pelo azul largo, espada, medias altas, tatuajes en el brazo, orejas de gato y cola.

## Capacidades

- Generación de imágenes texto-a-imagen en estilo anime, condicionada por prompts en inglés (el prompt de ejemplo está en inglés).
- Diseño de personajes femeninos bidimensionales con atributos como color de pelo, vestuario, accesorios y rasgos fantásticos.
- Adaptación de estilo sobre el modelo base FLUX.1 S mediante pesos LoRA con fuerza ajustable (peso recomendado 0,8).
- Compatible con ComfyUI y con la plataforma RunningHub, según las etiquetas y la documentación.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, visión ni audio: es exclusivamente un adaptador de generación de imagen.
- No se documentan capacidades multilingües del prompt; el ejemplo proporcionado es en inglés.

## Casos de uso

- Diseño de personajes anime: cargar el LoRA sobre FLUX.1 S en ComfyUI con peso 0,8, CFG 3,5 y 28 pasos para generar hojas de personaje consistentes en estilo anime, usando prompts descriptivos en inglés.
- Producción de cortometrajes animados: generar fotogramas o ilustraciones de personajes secundarios con un estilo coherente aplicando el mismo LoRA y semilla en todas las tomas.
- Creación de material promocional o fan art: producir ilustraciones de personajes con atributos concretos (pelo azul, orejas de gato, cola) para redes sociales o portadas.
- Prototipado rápido de conceptos visuales: iterar sobre variantes de vestuario y rasgos cambiando solo el prompt mientras se mantiene el LoRA fijo, lo que acelera la exploración de diseños.
- Integración en pipelines de RunningHub: usar la API o la plataforma online de RunningHub para invocar el modelo sin montar infraestructura local, según los enlaces de la model card.
- Experimentación con adaptadores LoRA sobre FLUX.1: servir como referencia para estudiar cómo un LoRA de bajo rango modifica el estilo de un modelo de difusión base en tareas de generación de personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA en sí ocupa 146 MiB en safetensors, pero la inferencia requiere cargar el modelo base FLUX.1 S, cuyo consumo de VRAM no se detalla en la información proporcionada.
- VRAM estimada para inferencia: no disponible (depende del modelo base FLUX.1 S y de la cuantización empleada).
- GPU recomendadas: no disponible en la información proporcionada; en la práctica depende de los requisitos de FLUX.1 S.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si cabe en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: ComfyUI (etiqueta explícita), plataforma RunningHub y su API. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, cualquier LoRA de estilo para FLUX.1 comparte la misma categoría (adaptador de bajo rango sobre un modelo de difusión texto-a-imagen), pero no se aportan datos de parámetros, contexto, rendimiento ni licencia de alternativas concretas.

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| rh-f.1-lora | LoRA texto-a-imagen | FLUX.1 S | no disponible | Hugging Face / RunningHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: la model card remite a la licencia del proyecto original o upstream (FLUX.1 S), por lo que el uso comercial queda sujeto a las condiciones de Black Forest Labs y no está garantizado por el autor del LoRA.
- Documentación mínima: no hay datos de entrenamiento, dataset, rango del LoRA ni evaluación cuantitativa, lo que dificulta reproducir o auditar el adaptador.
- Sesgos conocidos: no documentados; al estar orientado a personajes femeninos anime, el estilo puede reproducir estereotipos visuales del dataset de entrenamiento.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomías incorrectas, artefactos en manos y rostros, o atributos no solicitados en el prompt.
- Dependencia del modelo base: el LoRA no funciona de forma aislada; requiere FLUX.1 S y una versión compatible de ComfyUI o RunningHub.
- Idiomas: no se documenta soporte multilingüe del prompt; el ejemplo está en inglés y no hay garantía de buen rendimiento con prompts en castellano.
- Adopción nula en el momento de la consulta (0 descargas, 0 likes), lo que implica ausencia de validación comunitaria.
- Restricciones de producción: no se especifican condiciones de uso, atribución ni límites de explotación comercial más allá de la remisión a la licencia upstream.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-f.1-lora
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/1965279009842057218
- Página del autor en RunningHub: https://www.runninghub.ai/user-center/1964327004055224322
- RunningHub (internacional): https://www.runninghub.ai
- RunningHub (China): https://www.runninghub.cn
- Documentación de la API de RunningHub (inglés): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentación de la API de RunningHub (chino): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento de modelos en RunningHub: https://www.runninghub.ai/page-model
- README en chino: README_cn.md (referenciado en la model card, sin URL absoluta en la información disponible)
