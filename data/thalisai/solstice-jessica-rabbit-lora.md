# ThalisAI/solstice-jessica-rabbit-lora

## Resumen

Solstice Jessica Rabbit LoRA es un adaptador de bajo rango (LoRA) para generacion de pixel art de 32x32, disenado para reproducir al personaje Jessica Rabbit en forma de sprite y busto sobre el modelo base Solstice 62M Pixel Art. Lo publica el usuario ThalisAI en Hugging Face con licencia Apache 2.0 sobre los pesos del adaptador. El problema que resuelve es el de anadir un personaje concreto, consistente entre vistas (frontal, trasera y busto) y con varias prendas, a un modelo de difusion de pixel art muy pequeno (62 millones de parametros).

El adaptador se entreno unicamente con imagenes sinteticas renderizadas con Krea 2, un LoRA de pixel art y adaptadores de personaje de la comunidad, con un 50 % de preservacion previa para evitar deriva en prompts ajenos al personaje. El LoRA final es de rango 4, reducido desde un rango 16 inicial, y se recomienda usarlo con fuerza 1.0 y con la palabra `Jessica` al principio del prompt. Es relevante porque demuestra un flujo completo de personalizacion de modelos de difusion muy pequenos para pixel art, con metricas de deriva y validacion publicadas.

No dispone de idiomas declarados ni de elementos de lenguaje natural propios: es un adaptador text-to-image, no un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion text-to-image Solstice 62M Pixel Art |
| Parametros totales | No disponible (LoRA de rango 4; tamano del adaptador no indicado en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | fp32 y bf16 (ficheros `jessica-rabbit.safetensors` y `jessica-rabbit.bf16.safetensors`) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (sobre los pesos del adaptador) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre el modelo base ThalisAI/solstice-62m-pixel-art. Se entreno con rango y alpha 16 sobre las capas de atencion y MLP de todos los bloques (`all`), con un 50 % de preservacion previa (imagenes generadas por el propio modelo base a partir de los captions de entrenamiento sin el nombre del personaje), optimizador AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y luego constante), batch 16 y mirroring activado. Posteriormente se redujo a rango 4 mediante el comando `reduce` del trainer de la publicacion.

El conjunto de entrenamiento consistio en sprites sinteticos generados con Krea 2 (cuerpo completo, medio cuerpo, busto y retrato), con aproximadamente un 10 % reservado para validacion. La publicacion corresponde al paso 2.000 de una ejecucion de 5.000. La perdida de validacion bajo de 0.1550 (modelo base) a 0.0943. La deriva sin el disparador (el nombre `Jessica`) fue de +2.4 % sobre 256 sprites ordinarios generados por el modelo base, considerada aceptable (por debajo del 3 %); esta metrica mide deriva, no parecido al personaje.

## Capacidades

- Generacion text-to-image de pixel art de 32x32 con el personaje Jessica Rabbit en forma de sprite y busto.
- Consistencia de personaje entre vistas: frontal de juego, trasera de juego, frontal de pelicula, trasera de pelicula y busto.
- Varias prendas: vestido morado, vestidos rojos, vestido negro, bano rojo y vestido dorado; la model card reporta generalizacion a prendas no vistas (por ejemplo, un impermeable amarillo).
- Control de proporciones mediante palabras de prompt: `game proportions` (cabeza mas grande y cuerpo mas corto) y `film proportions` (figura mas alta).
- Control de encuadre: `portrait`, `bust`, `waist-up` y `full body`.
- Compatible con las variantes Regular (normal) y Turbo del modelo base.
- El pelo rojo largo cayendo sobre un ojo se mantiene en todas las prendas; las vistas traseras muestran el pelo cayendo sobre la espalda.
- No tiene capacidades de tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un adaptador de generacion de imagenes.

## Casos de uso

- Creacion de sprites para un videojuego: generar sprites de 32x32 de un personaje concreto en vistas frontal y trasera, usando `game proportions` y `full body`, para integrarlos directamente en el atlas de sprites de un juego 2D.
- Animacion de personaje con vistas coherentes: obtener las vistas frontal y trasera de una misma prenda para construir ciclos de andar o giros de 180 grados, gracias a la consistencia entre vistas reportada en la model card.
- Retratos y bustos para dialogos: usar `bust` o `portrait` para generar avatares de conversacion del personaje con encuadre de cabeza y hombros.
- Prototipado rapido de variantes de vestuario: generar la misma figura con distintas prendas (`purple dress`, `red dress`, `gold gown`, etc.) en una misma hoja de personajes para evaluar direccion de arte.
- Pruebas de generalizacion en investigacion de LoRA: reproducir el ajuste con la configuracion publicada (rank 4, alpha 16, prior preservation del 50 %) y comparar la deriva sin disparador con la metrica de +2.4 % publicada.
- Generacion en local en equipos modestos: al ser un adaptador sobre un modelo de difusion de 62M de parametros, se puede ejecutar en una GPU de consumo o incluso en CPU para barridos de semillas y prompt.
- Integracion en ComfyUI: usar el nodo LoRA de Pixel Art Nodes para incorporar el adaptador a un flujo de trabajo de generacion de pixel art automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, FID, etc.) en la informacion disponible. Los unicos datos cuantitativos publicados son las metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Guardado publicado | Paso 2.000 de una ejecucion de 5.000 |
| Tamano del LoRA | Rango 4 (entrenado a rango 16, alpha 16, luego reducido) |
| Tasa de aprendizaje y batch | 2e-4, batch 16 |
| Imagenes de preservacion previa | 0.5 de cada batch (dibujos del modelo base de los captions de entrenamiento, sin el nombre) |
| Perdida de validacion | 0.1550 para el modelo base, 0.0943 con el guardado publicado |
| Deriva sin disparador | +2.4 % (considerado bueno): perdida sobre 256 sprites ordinarios del modelo base 1.0 sin el disparador, frente a la perdida del modelo base sobre los mismos sprites y ruido (semilla 1234) |

## Requisitos de hardware

- No se publican requisitos de VRAM ni latencias en la informacion disponible.
- El modelo base tiene 62 millones de parametros; un adaptador LoRA de rango 4 anade una cantidad muy pequena de pesos, por lo que la inferencia requiere el mismo presupuesto de memoria que el modelo base.
- El repo ocupa 0.0 GB, y se ofrecen los pesos del adaptador en fp32 y bf16; la version bf16 ocupa la mitad.
- El modelo base se ejecuta con el script `generate.py` del repositorio de Solstice 62M o mediante el nodo LoRA de Pixel Art Nodes en ComfyUI.
- No se indican GPUs recomendadas (A100, H100, RTX 4090, etc.) ni si cabe en GPU de consumo; al tratarse de un modelo de difusion de 62M de parametros, es razonable esperar que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- No se conocen datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables (otros LoRA de pixel art para el mismo modelo base o adaptadores de personaje de tamano similar).

## Limitaciones y advertencias

- El adaptador solo funciona sobre el modelo base ThalisAI/solstice-62m-pixel-art y sus variantes Regular y Turbo; no es un modelo autonomo.
- La palabra `Jessica` debe colocarse al principio del prompt para activar el personaje; sin ella, el modelo se comporta mayoritariamente como el modelo base, aunque aparece una ligera deriva.
- Los prompts de ejemplo estan en ingles; no hay informacion sobre el comportamiento con prompts en otros idiomas.
- No se garantiza un parecido exacto al personaje: las metricas publicadas miden deriva sin disparador, no fidelidad al personaje.
- Riesgo legal: Jessica Rabbit es un personaje de *Who Framed Roger Rabbit*. El repositorio no esta afiliado ni respaldado por Disney ni Amblin, y la licencia Apache 2.0 sobre los pesos del adaptador no concede derechos sobre el personaje, el nombre ni la imagen. Deben revisarse las normas aplicables, especialmente en uso comercial.
- El entrenamiento uso imagenes sinteticas generadas con Krea 2, un LoRA de pixel art y adaptadores de personaje de la comunidad de Krea 2; las licencias de esas herramientas aplican por separado y no se ha fusionado ni incluido ningun peso de adaptador en este LoRA.
- No se incluyen fotogramas de juego, stills de pelicula ni otras imagenes originales en el repositorio.
- No hay datos publicados sobre sesgos, tasa de alucinacion visual ni calidad fuera de los 32x32 sprites.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- [ThalisAI/solstice-jessica-rabbit-lora en Hugging Face](https://huggingface.co/ThalisAI/solstice-jessica-rabbit-lora)
- [Modelo base ThalisAI/solstice-62m-pixel-art](https://huggingface.co/ThalisAI/solstice-62m-pixel-art)
- [Solstice LoRA Atlas](https://thalismind.github.io/solstice-lora-atlas/#lora=jessica-rabbit)
- [Solstice Embedding Atlas](https://thalismind.github.io/solstice-embedding-atlas/)
- [Pixel Art Nodes para ComfyUI](https://github.com/thalismind/comfyui-pixel-art-nodes)
- [Krea-2-Pixel-Art-LoRAs](https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs)
- Ficheros de la ficha: [train-config.json](https://huggingface.co/ThalisAI/solstice-jessica-rabbit-lora/blob/main/train-config.json), [prompts.txt](https://huggingface.co/ThalisAI/solstice-jessica-rabbit-lora/blob/main/prompts.txt), [LICENSE](https://huggingface.co/ThalisAI/solstice-jessica-rabbit-lora/blob/main/LICENSE)
