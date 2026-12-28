# ThalisAI/solstice-gold-lora

## Resumen

Solstice Gold LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es forzar que cualquier sujeto descrito en un prompt se represente como oro macizo ("solid gold") sin perder la forma, la pose ni los detalles especificados en el resto de la descripcion, independientemente de los colores que mencione el texto.

El adaptador resuelve un problema concreto del modelo base: este puede dibujar un objeto de oro si se reformula el prompt, pero al hacerlo se pierden detalles de la descripcion original; y anteponer la palabra clave al prompt sin LoRA solo funciona en algunos sujetos. El LoRA hace que el material prevalezca sobre las palabras de color manteniendo los detalles, con una intensidad ajustable de 0.25 a 1.0.

Es relevante porque demuestra un caso de uso muy especifico de personalizacion de modelos generativos pequenos: control de materiales en sprites pixel art de 32 px sobre un modelo de 62M de parametros, con un adaptador de tan solo 0.63M de parametros y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rank 4) sobre el modelo base ThalisAI/solstice-62m-pixel-art |
| Parametros totales | 0.63M (adaptador LoRA); modelo base: 62M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (gold.safetensors) y bf16 (gold.bf16.safetensors) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 4 (0.63M de parametros) disenado para el modelo base Solstice 62M en su version 1.0 (release d62-1224), un modelo de difusion text-to-image especializado en sprites pixel art de 32 px. El adaptador se publica en fp32 y bf16 en el mismo formato que los LoRA propios del release del modelo base. Existe tambien una version beta para el release d62-1211 en el directorio `d62-1211/`.

El entrenamiento se construyo a partir de sprites generados por el propio modelo base: cada sujeto se dibujo dos veces con la misma semilla, una desde un prompt plano con sus colores y otra como "<sujeto> made of solid gold". Los pares se revisaron a ojo y el LoRA se entreno sobre el sprite dorado usando el prompt plano con el disparador antepuesto, de modo que el disparador aprende a sobrescribir los colores del prompt. El conjunto previo (prior set) de la version 1.0 son los mismos prompts planos redibujados por el modelo base 1.0 sin disparador. Un 10 % de los pares se reservo para validacion y ninguno de los 16 sujetos mostrados en los ejemplos forma parte del conjunto de entrenamiento.

## Capacidades

- Inyeccion de material: con el disparador "solid gold," antepuesto al prompt, el sujeto se dibuja en oro macizo con independencia de los colores mencionados en el texto.
- Control de intensidad como slider: la fuerza del LoRA oscila entre 0.25 y 1.0; cada sujeto cambia a oro en un margen de aproximadamente 0.25 de fuerza, y a 1.0 todos los sujetos pasa a oro macizo.
- Preservacion de forma, pose y detalles: contorno, postura y accesorios del sprite se mantienen cercanos al sprite del modelo base (espada y escudo del caballero, capucha y arco del arquero, sombrero, barba y baston del mago).
- Sujetos humanos: requieren fuerzas altas (0.75-1.0) para convertirse en oro.
- Compatibilidad con modelos Turbo: el efecto puede ser mas intenso, recomendandose bajar la fuerza.
- Generacion text-to-image de sprites pixel art de 32 px (via modelo base).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Sin capacidades de tool calling, razonamiento multi-paso, vision ni audio: es un adaptador de generacion de imagenes.

## Casos de uso

- Generacion de sprites dorados para videojuegos: anteponer "solid gold," a cualquier prompt de personaje u objeto para obtenre variantes de oro (recompensas, objetos legendarios, estatuas) manteniendo la silueta y los detalles del sprite original.
- Consistencia de material en pipelines de assets: generar sets de enemigos, armas o props con un material homogeneo sin reescribir cada prompt ni perder detalles descriptivos.
- Prototipado rapido de variantes cosmeticas: aplicar el LoRA con fuerza graduada (0.25-1.0) para producir versiones parcial o totalmente doradas de un mismo sprite con la misma semilla.
- Integracion en ComfyUI: usar el nodo LoRA de Pixel Art Nodes para incorporar la conversion a oro como paso de un flujo de trabajo grafico de generacion de sprites.
- Investigacion sobre control de atributos en modelos pequenos: caso de estudio de como un LoRA de rango 4 sobre un modelo de 62M puede imponer un atributo global que gana sobre atributos conflictivos del prompt.
- Experimentos con el modelo base Solstice 62M: exploracion de prompt embeddings mediante el Solstice Embedding Atlas y comparacion de efectos con otros LoRA del Solstice LoRA Atlas.
- Generacion de iconos y miniaturas con tematica dorada (trofeos, monedas, medallas estilizadas) en 32 px.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card aporta observaciones cualitativas: a fuerza 1.0 los 16 sujetos de prueba (semillas 42 y 43) se dibujan en oro macizo; sin el disparador y con el LoRA a 1.0 algunos sprites conservan cambios menores (marcas del gato, pose del caballero, respaldo de la silla, patron azul en la tetera) pero no se vuelven dorados; y con el disparador pero sin LoRA solo algunos sujetos (manzana, espada, gato, caballero, silla) se vuelven dorados, mientras que la seta, el cangrejo y el mago conservan su color.

## Requisitos de hardware

- Inferencia en 1.0 a 1.4 GB de memoria GPU usando el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`) en lugar del codificador por defecto, que esta restringido (gated).
- Al ser un LoRA sobre un modelo de 62M de parametros, cabe en cualquier GPU de consumo moderna; la model card no especifica modelos de GPU concretos.
- Opciones de despliegue: `generate.py` del repositorio del modelo base, y ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput: no disponibles.
- El adaptador en bf16 ocupa la mitad que la version fp32.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA o modelos comparables con datos de rendimiento; el propio autor mantiene mas LoRA para Solstice 62M (enlazados mediante el filtro de modelos con `base_model:adapter:ThalisAI/solstice-62m-pixel-art` y en el Solstice LoRA Atlas), pero no se aportan sus especificaciones.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Gold LoRA | 0.63M (adaptador) | no disponible | observaciones cualitativas (16 sujetos) | Apache 2.0 | Hugging Face |
| Otros LoRA de Solstice 62M | no disponible | no disponible | no disponible | no disponible | Hugging Face (filtro de adaptadores) |
| Alternativas de otro tipo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador solo es compatible con los pesos del release d62-1224 (1.0); los archivos en `d62-1211/` son para la version beta.
- En prompts sin el disparador "solid gold" y con el LoRA cargado, los sprites conservan sus sujetos y colores pero con cambios pequenos; si esos detalles importan, hay que descargar el LoRA para otro tipo de trabajo.
- El disparador por si solo (sin LoRA) no convierte a oro todos los sujetos: seta, cangrejo y mago conservan su color.
- Los sujetos humanos necesitan fuerzas de 0.75 a 1.0 para volverse dorados.
- En los modelos Turbo el efecto puede ser mas fuerte y sobrepasarse; hay que reducir la fuerza.
- Pueden persistir pequenos acentos de color incluso a fuerza 1.0 (por ejemplo, la hoja verde de la manzana).
- El codificador de texto por defecto del modelo base esta restringido (gated); la alternativa documentada es Solstice Prism 60M.
- No se reportan datos de sesgos, alucinacion, idiomas soportados ni benchmarks cuantitativos; no disponibles.
- El repo figura con 0 descargas y 0 likes y con un tamano de repo de 0.0 GB: modelo de muy reciente publicacion y con poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-gold-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=gold
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Autor (GitHub): https://github.com/thalismind
- Otros LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
