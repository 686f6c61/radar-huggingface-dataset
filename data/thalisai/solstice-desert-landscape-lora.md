# ThalisAI/solstice-desert-landscape-lora

## Resumen

Solstice Desert Landscape LoRA es un adaptador de estilo (LoRA) de rango 16 desarrollado por ThalisAI para el modelo de generacion de pixel art Solstice 62M. Su funcion es transformar la generacion de sprites aislados en escenas completas de desierto: al anteponer la expresion "desert landscape" a cualquier caption, el sujeto principal se mantiene centrado sobre un fondo que llena toda la tesela de 32×32 con dunas, cactus saguaro, mesas rojas u oasis bajo cielos azules, de amanecer o de atardecer.

El adaptador tiene 2,5 millones de parametros en precision fp32 (con una version alternativa en bf16 de la mitad de tamano) y se distribuye en safetensors. Es relevante porque demuestra una tecnica de entrenamiento dual: la mitad de cada lote se compone de sprites planos sin el trigger (conjunto prior), de modo que el modelo aprende a activar la escena de desierto solo cuando aparece la palabra clave, sin degradar la generacion base cuando no se usa.

El modelo se apoya en Solstice 62M (release d62-1211), un generador text-to-image de pixel art de 62 millones de parametros, y funciona tambien sobre las variantes Turbo del mismo. La licencia es Apache 2.0 y el repo se publico el 16 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image de pixel art; rango 16 en todas las capas lineales de atencion y MLP y en las capas de pixel |
| Parametros totales | 2,5 millones (solo el adaptador) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`desert-landscape.safetensors` y `desert-landscape.bf16.safetensors`) |

| Parametro adicional | Valor |
|---|---|
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1211, Regular; compatible con los modelos Turbo) |
| Version del adaptador | d62-1211 (2026-12-16) |
| Resolucion de salida | 32×32 (tesela de pixel art) |
| Tamano del repo | 0,0 GB segun Hugging Face |
| Trigger | `desert landscape` antepuesto al caption |
| Fuerza recomendada | 0,75 a 1,0 |

## Arquitectura y entrenamiento

El adaptador sigue el esquema clasico de LoRA: matrices de bajo rango (rango 16) inyectadas en todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel especificas de Solstice 62M. Se entreno con AdamW a una tasa de aprendizaje de 2e-4, tamano de lote 16, 1.500 pasos y aumento por espejo (mirroring) activado. Todos los hiperparametros estan documentados en el fichero `train-config.json` del repositorio.

Los datos de entrenamiento proceden de los propios sprites del modelo base, redibujados por un modelo de imagen externo (Krea 2 con su LoRA de pixel art, image-to-image a fuerza 0,9). Cada sprite se amplio y se redibujo como caption frente a un paisaje desertico soleado, combinando cuatro tipos de fondo (dunas doradas en movimiento, arena plana con saguaros verdes, mesas de roca roja en el horizonte o dunas con un pequeno oasis de palmeras) y tres tipos de cielo (azul despejado, atardecer naranja brumoso o manana palida con algunas nubes); cada sprite recibio una opcion de cada conjunto. El LoRA se entreno con el sprite redibujado bajo el caption original, palabras de color incluidas, precedido del trigger. El conjunto prior eran los sprites planos bajo los mismos captions sin el trigger. Un 10 % de los pares se aparto para validacion y ningun sujeto de las imagenes aparece en el conjunto de entrenamiento.

La decision de numero de pasos se tomo visualmente: la ejecucion de 750 pasos dejaba franjas magenta en el borde superior de algunos sprites a fuerza 0,75 y solo rellenaba la tesela completa a 1,0; la de 1.500 pasos rellena desde 0,75 sin franjas.

## Capacidades

- Generacion de imagenes text-to-image en pixel art a 32×32.
- Activacion de escena desertica mediante el trigger `desert landscape` antepuesto a cualquier caption.
- Preservacion del sujeto principal: se mantiene centrado, con su forma, tamano y colores originales, sobre el fondo generado.
- Variacion automatica de fondo segun el sujeto: dunas, cactus saguaro, mesas rojas u oasis bajo distintos cielos.
- Compatibilidad tambien con los modelos Turbo del base (con efecto mas intenso, ajustable bajando la fuerza).
- Funcionamiento con el codificador de texto Prism 60M como alternativa al codificador gateado, reduciendo el uso de memoria a 1,0-1,4 GB de GPU.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Sin capacidades de lenguaje, razonamiento, codigo, vision ni tool calling.

## Casos de uso

- Generacion de fondos de escena para videojuegos de pixel art: anteponiendo `desert landscape` al caption de un sprite, se obtiene un fondo completo de desierto que contextua al personaje sin trabajo manual de composicion.
- Creacion de tarjetas de escena para roguelikes o juegos de cartas: la salida es una tesela opaca a partir de fuerza 0,75, apta como escena cerrada o icono con fondo.
- Prototipado rapido de assets para spritesheets tematicos: combinando distintas semillas se obtiene variedad de dunas, mesas y cielos para un mismo sujeto en un desierto.
- Ilustraciones de perfil o iconos ambientados: con prompts como `desert landscape, orange cat with a white chest, sitting, side view, facing left` se producen iconos 32×32 con fondo integrado, listos para visualizacion directa.
- Generacion de fondos narrativos para cutscenes de juegos retro: personajes con vestimenta definida (por ejemplo, un mago de tunica azul con baston) sobre oasis o mesas rojas, manteniendo la identidad del sprite.
- Exploracion de espacio latente de estilos mediante los atlas publicos del autor (LoRA Atlas y Embedding Atlas), que permiten comparar visualmente este adaptador con otros del mismo modelo base.
- Produccion de sprites de ambientacion en pipelines automatizados: el LoRA se carga con el nodo correspondiente en ComfyUI y puede encadenarse tras otros nodos de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas evaluaciones descritas son visuales y cualitativas, realizadas sobre las semillas 42 y 43 (hoja adicional para la semilla 43 en el repositorio): el sujeto permanece centrado y con los mismos colores que sin el LoRA, el fondo varia por sujeto y los sujetos pequenos o finos (una brizna de hierba, una rama) pueden fundirse con las plantas del desierto.

## Requisitos de hardware

- Inferencia completa con el codificador de texto gateado: requisitos del base Solstice 62M, no detallados en la informacion disponible.
- Con `--text-encoder prism-60m` (Solstice Prism 60M): 1,0 a 1,4 GB de memoria de GPU.
- El adaptador en si anade 2,5 millones de parametros en fp32 (o la mitad en bf16), con impacto despreciable en memoria.
- Al ser un modelo de 62M parametros, cabe en practicamente cualquier GPU consumer; no se detallan modelos concretos.
- Opciones de despliegue: script propio `generate.py` del base, ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Desert Landscape LoRA | 2,5M (adaptador sobre base de 62M) | no aplica | sin benchmarks publicados; evaluacion visual en semillas 42 y 43 | Apache 2.0 | Hugging Face y atlas del autor |
| Otros LoRA de Solstice 62M (suite del autor) | rango 16, formato identico | no aplica | no disponible | Apache 2.0 | listados en el indice de adaptadores del base |
| Krea 2 con Pixel Art LoRAs del autor | no disponible | no disponible | no disponible | no disponible | Hugging Face (usado como redibujador en el entrenamiento) |

No se dispone de datos comparativos con otros modelos de pixel art de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Las notas de comportamiento cubren solo las semillas 42 y 43; la generalizacion a otras semillas no esta documentada de forma cuantitativa.
- Con fuerza 0,75 o superior la salida es una tesela completamente opaca: no hay fondo transparente, por lo que no sirve como sprite recortable.
- Los sujetos pequenos o finos (una brizna de hierba, una rama) pueden mezclarse con la vegetacion desertica del fondo.
- Los prompts sin el trigger se mantienen cercanos al modelo base; el trigger sin el LoRA solo tine al sujeto hacia tonos arena, sin generar escena.
- En los modelos Turbo el efecto puede ser mas intenso y sobrepasarse; se indica bajar la fuerza.
- El LoRA esta ajustado exclusivamente a los pesos d62-1211 del base y no se garantiza su funcionamiento con otras releases.
- El codificador de texto por defecto es gateado (requiere aceptar condiciones); se puede eludir descargando Prism 60M.
- El uso comercial esta permitido por Apache 2.0, sujeta a las condiciones de la licencia (atribucion y avisos).
- Riesgo de alucinacion o sesgos: no evaluado en la documentacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-desert-landscape-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Indice de todos los LoRA de Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=desert-landscape
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio GitHub del autor: https://github.com/thalismind
- Nodos Pixel Art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
