# Rupert-Griffin12/Naidan-Group-Action-Control

## Resumen

Naidan Group Action Control es un LoRA de control de composición para modelos de difusión de texto a imagen, publicado por el usuario Rupert-Griffin12 bajo la marca Naidan. Su función concreta es desacoplar las acciones individuales dentro de escenas con grupos de personas: fija el número de sujetos que aparecen en la imagen y asigna a cada uno una tarea distinta según su posición en el encuadre, evitando que las poses se copien entre personas o que una acción se filtre al sujeto equivocado.

El repositorio contiene dos variantes del LoRA, una para el checkpoint Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas con la misma palabra de activación `groupactioncontrol`. El autor lo entrenó sobre unas 150 escenas cotidianas de entre 3 y 12 personas realizando tareas, con anotaciones separadas para mano derecha y mano izquierda. Está pensado para su uso en ComfyUI y en flujos de trabajo de difusión en un solo archivo.

Es relevante porque el control de grupos multi-persona con poses independientes es un problema mal resuelto en la mayoría de LoRA de composición, y aquí se ataca con una convención de prompt muy estructurada (número de personas, lugar y un párrafo por persona con el detalle de cada mano). El tamaño reducido del repo (0,4 GB) y sus dos adaptadores permiten integrarlo en pipelines existentes sin cambiar de modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusión de texto a imagen |
| Parametros totales | no disponible (pesos de LoRA de 234,7 MB para Krea 2 y 148,7 MB para MOSS Image) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base y del encoder de texto) |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; la cuantización aplica al checkpoint base, no al LoRA) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | mitnc-1.0 (licencia "other" con nombre mitnc-1.0; enlace a LICENSE en el repo) |
| Formato de pesos | safetensors (archivos `groupactioncontrol_krea2--v3486684.safetensors` y `groupactioncontrol_moss--v3486690.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo completo: no define su propia arquitectura de red, sino que inyecta matrices de bajo rango en las capas de atención de un modelo de difusión preentrenado. El repositorio declara la librería `diffusion-single-file`, lo que indica que los pesos se cargan como archivos únicos de adaptador en ComfyUI. Existen dos builds específicos por checkpoint base: Krea 2 y MOSS Image, cada uno con su propio archivo y su propia configuración de muestreo de referencia.

El autor documenta que el entrenamiento se realizó sobre 150 escenas cotidianas con grupos de 3 a 12 personas trabajando en contextos como mudanzas de cajas, tendido de ropa, talleres de carpintería, marinas, jardines en azotea y salas de ensayo. La anotación separa explícitamente la mano derecha y la mano izquierda de cada sujeto (escurrir un paño, entregar una taza, tirar de una cuerda, sujetar una caja). No se especifica el número de pasos de entrenamiento, el rango del LoRA, la tasa de aprendizaje ni el dataset exacto. El LoRA está pensado como complemento de otro adaptador del mismo autor, `groupphotocontrol`, que gestiona número de personas, posiciones, altura y complexión; este se ocupa solo de las acciones.

## Capacidades

- Generación de texto a imagen con control de composición multi-persona: el LoRA impone que el número de sujetos indicado en el prompt coincida con el número de personas generadas.
- Asignación de acciones independientes por posición: profundidad (primer plano o plano medio), lado del encuadre y tarea concreta siguen lo especificado para cada persona.
- Detalle de manos por sujeto: el prompt permite describir qué hace la mano derecha y qué hace la mano izquierda de cada persona, con anotación separada en entrenamiento.
- Evita la copia de poses compartidas y la fuga de acciones entre sujetos, según la documentación del autor.
- Compatible con ComfyUI y con el formato de archivo único de difusión.
- Acepta prompts en inglés y chino (idiomas declarados en los metadatos).
- Compatible con otros LoRA cargados simultáneamente: el autor indica que varias de sus imágenes de ejemplo se generaron con LoRA adicionales y que la fuerza anotada corresponde solo a este archivo.
- Capacidad de manejo de escenas con contenido para adultos, según se documenta en las notas de publicación.

## Casos de uso

- Ilustración editorial de grupos: escenas de oficina, talleres o aulas con varias personas realizando tareas distintas. El LoRA permite dictar en el prompt el número exacto de sujetos y la tarea de cada uno, algo que los modelos base tienden a colapsar en poses repetidas.
- Storyboards y guiones gráficos: para secuencias con múltiples personajes en el mismo plano, la estructura de prompt por persona (posición, complexión, acción de cada mano) permite mantener coherencia entre viñetas.
- Creación de assets para videojuegos y juegos de mesa: generación de ilustraciones de escenas corales con roles diferenciados (cocinero, operario, marinero) sin necesidad de composición manual en editor de imágenes.
- Publicidad y materiales de marca: escenas de grupo en entornos concretos (cocina, azotea, almacén) donde cada figura debe estar haciendo algo distinto y coherente con el producto.
- Contenido para adultos con control de escena: el autor documenta que el adaptador mantiene la separación de acciones en escenas de cuatro o cinco personas donde parte del grupo realiza tareas domésticas y otra parte actividades privadas, sin fusionar figuras.
- Generación de datasets sintéticos etiquetados: al permitir controlar posición y acción por sujeto, sirve para producir imágenes de entrenamiento con anotaciones estructuradas derivadas del propio prompt.
- Flujos de trabajo en ComfyUI con múltiples LoRA: al ser un adaptador ligero y compatible con otros LoRA, se puede encadenar con adaptadores de estilo o de composición para producir variantes de una misma escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo aporta configuraciones de muestreo de referencia para las imágenes de ejemplo, que no constituyen una evaluación cuantitativa:

| Version | Checkpoint de prueba | Fuerza LoRA | Steps | CFG | Sampler · Schedule |
|---|---|---|---|---|---|
| Krea 2 | `darkbeast5C_K2T_bf16` | 1 | 8 | 1 | Euler · simple |
| MOSS Image | `pornmasterMoss_mix_v2_bf16` | 1 | 35 | 3 | er_sde · simple |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el LoRA; el consumo lo determina el checkpoint base (Krea 2 o MOSS Image) y no el adaptador, que pesa 234,7 MB o 148,7 MB respectivamente.
- GPU recomendadas: no disponibles en la documentación. Al ser un adaptador sobre un modelo de difusión de gran tamaño, se espera que requiera GPUs con VRAM suficiente para el checkpoint base; el autor no indica modelos concretos.
- Cabe en GPU consumer: no disponible; depende enteramente del checkpoint base y de la precisión utilizada (los ejemplos usan checkpoints en bf16).
- Opciones de despliegue: ComfyUI (soporte declarado mediante la etiqueta `comfyui` y la librería `diffusion-single-file`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de este tipo.
- Latencia y throughput estimados: no disponibles. Los pasos de muestreo de referencia (8 pasos para Krea 2, 35 pasos para MOSS Image) son el único dato operativo publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan Group Action Control | LoRA de control de acciones en grupo | no disponible (234,7 MB / 148,7 MB) | no disponible | sin benchmarks publicados | mitnc-1.0 | Hugging Face y Civitai |
| groupphotocontrol (mismo autor) | LoRA de control de composición de grupo | no disponible | no disponible | sin benchmarks publicados | no disponible | portfolio del autor |
| LoRA genéricos de pose/composición para SDXL y derivados | LoRA de control | no disponible | no disponible | sin benchmarks publicados | variables según autor | Civitai y Hugging Face |

No se dispone de datos cuantitativos para establecer una comparación de rendimiento con alternativas. La diferencia funcional documentada frente a `groupphotocontrol` es que este último controla número de personas, posiciones, altura y complexión, mientras que Group Action Control se centra en la acción individual de cada sujeto y en el detalle de manos.

## Limitaciones y advertencias

- No hay benchmarks públicos: el rendimiento se documenta solo con imágenes de ejemplo y ajustes de muestreo, sin métricas objetivas.
- El adaptador está acoplado a checkpoints concretos: existen builds separados para Krea 2 y MOSS Image, y no se garantiza su funcionamiento con otros modelos base.
- La calidad depende críticamente de la estructura del prompt: el autor exige empezar por `groupactioncontrol`, indicar número de personas y lugar, y luego un párrafo por persona con el detalle de cada mano. Fuera de ese formato el control puede degradarse.
- Sesgos conocidos: no disponibles. El dataset de entrenamiento se describe como 150 escenas cotidianas, sin información sobre diversidad demográfica, geográfica ni de composición.
- Riesgo de alucinación y artefactos: no documentado; como todo LoRA de difusión, puede producir anatomía incorrecta en manos y fusiones de figuras cuando el número de sujetos es alto (el rango entrenado llega a 12 personas).
- Limitaciones de idioma: solo se declaran chino e inglés; no hay evidencia de soporte para castellano en los prompts.
- Restricciones de licencia: la licencia es `mitnc-1.0`, una licencia "other" con nombre propio. Debe revisarse el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que no es una licencia estándar reconocida.
- Contenido para adultos: el autor documenta explícitamente el uso en escenas para adultos y los checkpoints de prueba tienen nombres asociados a ese tipo de contenido; conviene tenerlo en cuenta para políticas de producto y moderación.
- Repositorio con muy poca tracción (26 descargas, 1 like) y creado en diciembre de 2026: no hay historial de mantenimiento ni comunidad que valide su estabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Group-Action-Control
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Group-Action-Control/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Group-Action-Control/blob/main/SHA256SUMS.txt
- Descarga variante Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Group-Action-Control/resolve/main/groupactioncontrol_krea2--v3486684.safetensors?download=true
- Descarga variante MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Group-Action-Control/resolve/main/groupactioncontrol_moss--v3486690.safetensors?download=true
- Portfolio del autor (serie Control): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/control
- Portfolio del autor (grupos e interacción): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/control/control-groups
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Prompt y ajustes de portada: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/cover
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3063059
- Versión Krea 2 en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3486684
- Versión MOSS Image en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3486690
- Modelo en Civitai: https://civitai.com/models/3063059?modelVersionId=3486684
- Imagen de ejemplo 01 (MOSS Image): https://civitai.com/images/150035493
- Imagen de ejemplo 02 (Krea 2): https://civitai.com/images/150035157
- Imagen de ejemplo 03 (MOSS Image): https://civitai.com/images/150035481
- Imagen de ejemplo 04 (Krea 2): https://civitai.com/images/150035162
- Imagen de ejemplo 05 (MOSS Image): https://civitai.com/images/150035487
