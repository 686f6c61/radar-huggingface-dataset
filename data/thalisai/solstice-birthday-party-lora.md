# ThalisAI/solstice-birthday-party-lora

## Resumen

Solstice Birthday Party LoRA es un adaptador de estilo (LoRA) de rango 16 desarrollado por ThalisAI para el modelo de generacion de imagenes pixel art Solstice 62M. Su funcion es anadir elementos tematicos de fiesta de cumpleaños —una tarta pequena con velas encendidas y un grupo de globos de colores con cuerdas— alrededor del sujeto indicado en el prompt, manteniendo la forma y los colores originales del sujeto. Se activa anteponiendo la etiqueta `birthday party, ` a cualquier caption.

El adaptador tiene 2,5 millones de parametros en fp32 (o la mitad en bf16) y se distribuye en formato safetensors, compatible con el flujo de generacion del modelo base mediante `generate.py` o con el nodo LoRA de Pixel Art Nodes en ComfyUI. Es relevante como ejemplo de LoRA de estilo especializado para modelos de difusion pequenos (62M de parametros) orientados a sprites de 32x32, un nicho donde el ajuste fino de bajo rango permite anadir vocabulario visual concreto sin reentrenar el modelo base.

La licencia es Apache 2.0 y el repositorio tiene un tamano de 0,0 GB (solo contiene los pesos del adaptador, no el modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5M (adaptador LoRA, rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no hay contexto textual) |
| Tipos de cuantizacion | fp32 (archivo principal) y bf16 (archivo `birthday-party.bf16.safetensors`) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entreno con AdamW a 2e-4, batch de 16, durante 1.500 pasos con mirroring activado. El modelo base es Solstice 62M (release d62-1211), un modelo de difusion text-to-image para sprites pixel art de 32x32.

Los datos de entrenamiento se generaron a partir de los propios sprites del modelo base: cada sprite se amplio y se redibujo con Krea 2 usando un LoRA de pixel art del mismo autor, en modo image-to-image con fuerza 0,9, con un prompt que describia el sujeto en una fiesta de cumpleaños con tarta y globos. El resultado se reescalo de vuelta a 32x32. El LoRA se entreno sobre el sprite redibujado bajo el caption plano (incluyendo palabras de color) con la etiqueta `birthday party, ` antepuesta. Como conjunto previo se usaron los sprites originales sin la etiqueta, que constituyen la mitad de cada batch. Un 10% de los pares se reservo para validacion y ninguno de los sujetos de las imagenes aparece en el conjunto de entrenamiento.

La seleccion del checkpoint se hizo por perdida de validacion en los pares reservados: 0,3176 para el modelo base, 0,2088 a 750 pasos y 0,2016 a 1.500 pasos. Se eligio el checkpoint de 750 pasos por inspeccion visual, ya que el de 1.500 anade tarta a mas sujetos pero satura el tile; sobre sprites reservados sin la etiqueta, su perdida es un 2,1% superior a la del modelo base. La generacion de las imagenes de muestra uso 30 pasos Heun, guidance 4,0 y semillas 42 y 43.

## Capacidades

- Generacion de imagenes pixel art de 32x32 con tematica de fiesta de cumpleaños: tarta blanca con velas de colores y globos azules, amarillos y rojos con cuerdas finas.
- Aplicacion sobre cualquier tipo de sujeto: objetos, animales y personas reciben los mismos accesorios de fiesta.
- Preservacion de la forma y los colores del sujeto original, que se dibuja ligeramente mas pequeno para dejar espacio a los accesorios.
- Control de intensidad mediante `--lora-strength`: a 0,5 aparece un solo globo o vela; a 0,75 la mayoria de sujetos reciben tarta y globos; a 1,25 se anade una segunda tarta y mas globos, saturando el tile.
- Comportamiento controlado sin la etiqueta: los prompts sin `birthday party, ` se mantienen cercanos al modelo base.
- Compatible con las variantes Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte y conviene reducir la fuerza).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de sprites tematicos para videojuegos: anteponer `birthday party, ` a un caption de personaje (por ejemplo, `birthday party, orange cat with a white chest, sitting, side view, facing left`) produce un sprite de 32x32 con tarta y globos listo para una escena de celebracion en un juego 2D.
- Ilustraciones para tarjetas de felicitacion retro: generar sprites de cumpleaños con estetica pixel art para tarjetas digitales o fisicas sin necesidad de un artista dedicado.
- Contenido para redes sociales de tematica festiva: crear rapidamente variaciones de un mismo sujeto (gato, pato, cangrejo) con accesorios de fiesta manteniendo coherencia visual entre publicaciones.
- Assets para mods o packs de sprites: ampliar un catalogo existente de sprites con versiones festivas de cada personaje sin reentrenar el modelo base, gracias a que el LoRA funciona sobre cualquier sujeto.
- Prototipado rapido de escenas de celebracion en prototipos de juego: combinar el LoRA con el modelo base para poblar una habitacion de fiesta con multiples sprites coherentes en estilo y paleta.
- Demostracion tecnica de ajuste fino de bajo rango: servir como referencia reproducible (configuracion en `train-config.json`) para entrenar LoRAs de estilo sobre modelos de difusion pequenos con datos sinteticos generados por image-to-image.
- Exploracion de embeddings y prompts: el autor ofrece un Embedding Atlas y un LoRA Atlas para inspeccionar como la etiqueta `birthday party` modifica el espacio de prompts del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. Los unicos datos cuantitativos son las perdidas de validacion del entrenamiento:

| Metrica | Modelo base | LoRA 750 pasos | LoRA 1.500 pasos |
|---|---|---|---|
| Perdida de validacion en pares con etiqueta | 0,3176 | 0,2088 | 0,2016 |
| Perdida en sprites reservados sin etiqueta | Referencia | +2,1% | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de memoria GPU usando el text encoder alternativo Solstice Prism 60M (`--text-encoder prism-60m`), segun la model card. El text encoder por defecto esta restringido (gated) y no se especifica su requisito de memoria.
- GPU recomendadas: no se indican modelos concretos; el rango de 1,0 a 1,4 GB permite ejecucion en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060 o superiores).
- Cabe en GPU consumer: si, con el text encoder Prism 60M.
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M con los flags `--lora` y `--lora-strength`; ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput estimados: no disponibles. La generacion de las muestras uso 30 pasos Heun con guidance 4,0, pero no se publican tiempos.

## Comparativa con modelos similares

No se dispone de informacion sobre otros LoRAs de tematica de cumpleaños para modelos de pixel art de 62M con los que comparar directamente. Como referencia del ecosistema del mismo autor, el LoRA de pixel art para Krea 2 se uso en la generacion de datos de entrenamiento, pero no es un adaptador equivalente para Solstice 62M. La comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: no aplica en el sentido textual, pero el LoRA puede introducir elementos de fiesta no solicitados cuando la fuerza es alta; a 1,25 anade una segunda tarta y satura el tile.
- Limitacion de contexto: el LoRA solo encaja con los pesos d62-1211 del modelo base; no es compatible con otras versiones de Solstice 62M.
- En las variantes Turbo el efecto puede ser mas fuerte de lo esperado y requiere reducir `--lora-strength`.
- Los prompts sin la etiqueta `birthday party, ` se mantienen cercanos al modelo base, con una perdida un 2,1% superior en sprites reservados; el efecto residual es pequeno pero no nulo.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveat para produccion: el tamano de 32x32 limita el detalle; los sujetos se dibujan mas pequenos para hacer sitio a los accesorios, lo que puede degradar la legibilidad de sujetos complejos. Los datos de entrenamiento son sinteticos (redibujados por Krea 2), lo que puede introducir artefactos propios del modelo generador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-birthday-party-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Listado de todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=birthday-party
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
