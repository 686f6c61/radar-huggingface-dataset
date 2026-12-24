# ThalisAI/solstice-scary-slider

## Resumen

Solstice Scary Slider es un adaptador LoRA de doble dirección para el modelo de generación de imágenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su particularidad es que no funciona con un trigger word, sino mediante un control continuo de intensidad (strength) que va desde -1,5 hasta +1,5: los valores negativos hacen que el sprite generado sea más adorable (formas redondeadas, colores pastel, ojos grandes y sonrientes), mientras que los positivos lo vuelven más aterrador (colores oscuros, ojos brillantes, colmillos, contornos más agresivos). En strength 0 el modelo se comporta exactamente igual que el modelo base.

El adaptador tiene rango 16 y 2,5 millones de parámetros en fp32, y se distribuye en formato safetensors, tanto en fp32 como en bf16. Está entrenado específicamente sobre los pesos de la release d62-1211 del modelo Regular (teacher) de Solstice 62M, por lo que no es compatible con otras versiones del modelo base.

Es relevante porque propone un mecanismo de edición de estilo paramétrico y reversible —un "slider" bidireccional— que permite modificar la estética de un sprite manteniendo el sujeto, la pose y el contorno, sin necesidad de cambiar el prompt ni de usar palabras clave. Está pensado para flujos de trabajo de pixel art en ComfyUI mediante los Pixel Art Nodes del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión text-to-image |
| Parámetros totales | 2,5 millones (rango 16) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 y bf16 (archivos `scary-slider.safetensors` y `scary-slider.bf16.safetensors`) |
| Idiomas soportados | no disponible (el pipeline es text-to-image; los prompts del ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado sobre el modelo base Solstice 62M (release d62-1211, variante Regular/teacher). Se entrenó un único adaptador con ambos extremos: los sprites "scary" con el adaptador en strength positivo y los sprites "cute" con strength negativo, de modo que la dirección del slider queda codificada en el propio adaptador y no requiere trigger word. El rango 16 y los 2,5 millones de parámetros lo mantienen ligero y compatible con el formato de los LoRA propios de la release.

Los datos de entrenamiento consisten en 220 sujetos, mayoritariamente animales y monstruos con algunos objetos, dibujados por el modelo base o generados para el proyecto. Cada sprite se redibujó dos veces con Krea 2 y el LoRA de pixel art del autor (image-to-image a strength 0,7, misma semilla): una vez con prompt "cute" y otra con prompt "scary", de forma que ambas versiones comparten sujeto, pose y composición y difieren solo en el aspecto. Las palabras "cute" y "scary" solo aparecieron en los prompts de redibujado, no en las captions finales. Se reservaron 22 sujetos para validación y ninguno de los 16 sujetos mostrados en las imágenes de ejemplo está en el conjunto de entrenamiento.

## Capacidades

- Generación de imágenes pixel art (32 px) en estilo sprite a partir de texto, heredada del modelo base Solstice 62M.
- Control continuo de estilo mediante strength entre -1,5 y +1,5: valores negativos producen versiones más adorables y positivos versiones más aterradoras.
- Preservación del sujeto, la pose y el contorno principal en el rango ±0,5 y ±1; en ±1,5 se redibuja más contenido (por ejemplo, una calabaza gana cara tallada o un slime desarrolla pinchos).
- Efecto simétrico en ambas direcciones: el lado "cute" aclara el sprite y el lado "scary" lo oscurece en magnitud comparable por paso.
- Funciona mejor con animales, monstruos y criaturas; en objetos añade una cara en el extremo cute y dientes u ojos brillantes en el extremo scary.
- Integración con ComfyUI mediante el nodo LoRA de Pixel Art Nodes, que admite strengths de -8 a 8.
- No dispone de trigger word: cualquier strength distinto de cero afecta a todos los prompts.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento (es un adaptador de generación de imágenes).

## Casos de uso

- Generación de sprites para videojuegos con variantes de tono: un desarrollador puede generar un mismo enemigo en versión "cute" y "scary" con la misma semilla y el mismo prompt, obteniendo dos assets coherentes en pose y contorno para distintas zonas o dificultades del juego.
- Creación de variantes de personajes para juegos de terror o Halloween: aplicar strength +1 o +1,5 sobre criaturas existentes para obtener ojos brillantes, colmillos y contornos más agresivos sin rediseñar el sprite desde cero.
- Producción de assets para juegos infantiles o casuales: usar strength -1 o -1,5 para convertir criaturas en versiones redondeadas, pastel y con ojos grandes, adecuadas para audiencias jóvenes.
- Iteración rápida en pipelines de arte pixel art: al mantener la semilla y el prompt, el artista puede recorrer el slider de -1,5 a +1,5 y elegir el punto intermedio que mejor encaje, sin regenerar desde cero ni reescribir prompts.
- Integración en ComfyUI para artistas técnicos: el nodo LoRA de Pixel Art Nodes permite insertar el slider entre el model loader y el sampler y ajustar el strength en tiempo de generación, facilitando flujos de trabajo con lotes de sprites.
- Exploración de estilos en investigación de adaptadores: el diseño de un LoRA bidireccional sin trigger word sirve como caso de estudio para técnicas de edición continua de estilo en modelos de difusión pequeños (62M).
- Combinación con otros sliders: el autor indica que puede combinarse con el Light Slider para controlar el brillo por separado, útil para ajustar la iluminación de sprites manteniendo el tono cute/scary.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta observaciones cualitativas y cuantitativas parciales: sobre 16 captions de test y dos semillas, ambas direcciones mueven el sprite de forma aproximadamente equivalente por paso (el lado cute aclara y el scary oscurece en magnitud similar, y la silueta cambia de forma comparable en ambos sentidos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 2,5 millones de parámetros en fp32 (y la mitad en bf16), por lo que el coste adicional sobre el modelo base de 62M es mínimo.
- GPU recomendadas: no disponibles en la información proporcionada; al tratarse de un modelo base de 62M parámetros, es previsible que funcione en GPUs consumer, aunque el autor no especifica modelos concretos.
- Compatibilidad con GPU consumer: no confirmada explícitamente en la documentación.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M con los flags `--lora` y `--lora-strength`; integración en ComfyUI mediante Pixel Art Nodes (nodo LoRA entre model loader y sampler). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline text-to-image de este tipo).
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: el LoRA solo encaja con los pesos d62-1211 del modelo Regular (teacher); no se ha probado con los estudiantes Turbo (2, 5, 10 y 20 pasos), por lo que conviene verificar los extremos (±1,5) antes de confiar en ellos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la información proporcionada. La comparación se limita a aspectos estructurales:

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Scary Slider | LoRA sobre Solstice 62M | 2,5M (rango 16) | no disponible | Apache 2.0 | Hugging Face (ThalisAI) |
| Solstice Light Slider | LoRA sobre Solstice 62M | no disponible | no disponible | no disponible | Hugging Face (ThalisAI) |
| Krea-2-Pixel-Art-LoRAs | LoRA de pixel art para Krea 2 | no disponible | no disponible | no disponible | Hugging Face (ThalisAI) |

El Light Slider y los LoRA de Krea 2 son los únicos modelos relacionados mencionados por el autor; no se han encontrado benchmarks comparativos publicados.

## Limitaciones y advertencias

- El adaptador solo es compatible con los pesos d62-1211 del modelo Regular (teacher) de Solstice 62M; no funciona con otras releases ni se ha validado con los modelos Turbo.
- No tiene trigger word: cualquier strength distinto de cero modifica todos los prompts, por lo que debe cargarse únicamente cuando se desee el cambio.
- En ±1,5 se redibuja más contenido del sprite (caras talladas, pinchos, bocas abiertas), lo que puede alejarse del diseño original; para ediciones fieles se recomienda ±1 o menos.
- El tono "scary" es cartoon spooky, no gore; no está diseñado para contenido gore ni realista.
- El brillo está acoplado al estilo: el extremo scary oscurece y el cute aclara; para controlar la luminosidad por separado hay que combinar con el Light Slider.
- Funciona mejor en animales, monstruos y criaturas; en objetos el efecto es menos predecible (añade caras o dientes).
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni evaluación cuantitativa de calidad.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribución específicas más allá de la propia licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos pueden no estar publicados o la métrica no está actualizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-scary-slider
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M (text encoder alternativo): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice Light Slider: https://huggingface.co/ThalisAI/solstice-light-slider
- Krea-2-Pixel-Art-LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=scary
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
