# ThalisAI/solstice-mavis-dracula-lora

## Resumen

Solstice Mavis Dracula LoRA es un adaptador LoRA de generacion de imagenes texto-a-imagen desarrollado por ThalisAI sobre el modelo base Solstice 62M Pixel Art, un modelo de difusion especializado en sprites pixel-art de 32x32. El adaptador anade al modelo base la capacidad de generar representaciones coherentes del personaje Mavis Dracula (de la franquicia Hotel Transylvania) en distintos atuendos, poses y vistas, manteniendo el estilo pixel-art del modelo original.

El LoRA funciona tanto con la variante Regular (normal) como con la variante Turbo del modelo base, y se activa colocando el nombre del personaje al inicio del prompt. Aunque el repositorio esta publicado bajo licencia Apache 2.0, el personaje en si pertenece a Sony Pictures Animation y el proyecto no esta afiliado ni respaldado por dicho estudio.

Con 0 descargas y 0 likes en el momento de la ficha, se trata de un adaptador muy reciente (creado el 19 de diciembre de 2026) y de nicho, orientado a desarrolladores de videojuegos independientes o artistas que necesiten generar sprites de personajes estilizados con un modelo de solo 62M de parametros y bajo requisito de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Solstice 62M |
| Parametros totales | No disponible (adaptador; el modelo base tiene 62M de parametros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; no aplica contexto de texto) |
| Tipos de cuantizacion | fp32 (archivo principal) y bf16 (archivo reducido a la mitad) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (solo sobre los pesos del adaptador) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M Pixel Art. Se entreno con rango y alpha 16, con un 50% de preservacion previa (prior preservation) usando sprites ordinarios generados por el modelo base sin el nombre del personaje. La optimizacion empleo AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y luego constante), batch de 16 y espejado (mirroring) activado. Tras el entrenamiento se redujo el rango a 6 mediante el comando `reduce` del trainer de publicacion.

Los datos de entrenamiento fueron sprites sinteticos de Krea 2 (cuerpo completo y retratos) generados con el LoRA de pixel-art de Krea 2 y adaptadores de personaje de la comunidad, con aproximadamente un octavo reservado para validacion. La version 1.0 (d62-1224) llego al paso 5.000 de 5.000, con perdida de validacion que paso de 0,1182 a 0,0615 (minimo 0,0577 en el paso 2.250). Sobre 156 sprites ordinarios retenidos, la perdida cambio un +0,5% respecto al modelo base, lo que mide deriva (drift) y no parecido (likeness).

## Capacidades

- Generacion de sprites pixel-art de 32x32 del personaje Mavis Dracula en cuerpo completo y retratos.
- Soporte de seis atuendos definidos: vestido de cuello alto negro con medias rayadas, vestido gotico largo, jersey morado con vaqueros, abrigo rojo de viaje, chaqueta roja y negra con alas de murcielago, y vestido de gala morado con motivos de murcielago.
- Control de proporciones mediante prefijos en el prompt: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguno para retratos.
- Compatible con las variantes Regular y Turbo del modelo base.
- Funciona con el nodo LoRA de Pixel Art Nodes en ComfyUI y con el script `generate.py` del modelo base.
- Soporte de vistas controladas por prompt (frontal, de lado izquierdo, tres cuartos) y poses (de pie, sentado).
- No dispone de tool calling, razonamiento multi-paso, agentes ni capacidades multilingues documentadas.

## Casos de uso

- Prototipado de sprites para videojuegos independientes: el adaptador genera hojas de sprites de 32x32 del personaje en varias poses y vistas que pueden usarse como base para animaciones en un juego 2D, ahorrando trabajo de pixel-art manual.
- Generacion de retratos para dialogos: con prompts de retrato ("head-and-shoulders portrait, three-quarter view"), se obtienen avatares coherentes del personaje para cajas de dialogo o menus de personaje.
- Creacion de variantes de vestuario para un mismo personaje: los seis atuendos documentados permiten generar conjuntos de sprites coherentes para distintas escenas o estados del personaje sin reentrenar.
- Iteracion rapida en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con otros nodos para experimentar con composiciones y estilos de pixel-art de forma visual.
- Pruebas comparativas de preservacion previa: investigadores pueden comparar la fila del modelo base con la del adaptador en prompts no relacionados para evaluar tecnicas de regularizacion en LoRA.
- Educacion y demostracion de tecnicas LoRA: el repositorio incluye configuracion de entrenamiento completa y una version beta, lo que lo convierte en un ejemplo practico de como entrenar adaptadores de rango bajo sobre modelos de difusion pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perdida de validacion del entrenamiento (0,1182 a 0,0615, minimo 0,0577 en el paso 2.250) y la deriva de +0,5% sobre 156 sprites ordinarios retenidos.

## Requisitos de hardware

- VRAM estimada: al tratarse de un adaptador sobre un modelo base de 62M de parametros, los requisitos son muy bajos; no hay cifras oficiales publicadas. El archivo principal es fp32 y existe una version bf16 de la mitad de tamano.
- GPU recomendadas: no disponible en la documentacion; por el tamano del modelo base (62M) es previsible que funcione en cualquier GPU consumer con suficiente VRAM para el modelo base.
- Cabe en GPU consumer: si, dado que el modelo base es de 62M de parametros, aunque no se especifican minimos exactos.
- Opciones de despliegue: nodo LoRA en ComfyUI (Pixel Art Nodes) y script `generate.py` del modelo base; no se documentan otros backends como vLLM, llama.cpp o TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (LoRA de pixel-art de 32x32 sobre un modelo de difusion de 62M).

## Limitaciones y advertencias

- El personaje Mavis Dracula es propiedad de Sony Pictures Animation; este repositorio no esta afiliado ni respaldado por dicho estudio, y la licencia Apache 2.0 sobre los pesos no concede derechos sobre el personaje, su nombre ni su parecido. Es obligatorio revisar las normas aplicables antes de cualquier uso comercial.
- La sombrilla de murcielago diminuto se fusiona con la mano formando una mancha marron; las alas de murcielago de la chaqueta roja si salen con claridad.
- Visto desde atras, el corte bob negro y el vestido negro se funden en una sola forma oscura.
- El parametro de fuerza (strength) recomendado es 1.0; no se documentan valores alternativos.
- La deriva sobre prompts no relacionados es de +0,5% en perdida sobre sprites retenidos, aunque esta medida no evalua el parecido del personaje.
- Riesgo de alucinacion o artefactos en prompts fuera de la distribucion entrenada: no documentado, pero previsible en un adaptador LoRA de rango reducido (rango 6 tras la reduccion).
- Los datos de entrenamiento son sinteticos (sprites generados con Krea 2); no se han usado fotogramas de juego, fotogramas de pelicula ni imagenes fuente, por lo que el parecido con el material original puede ser limitado.
- La version beta (d62-1211, paso 750 de 2.000) existe en el repositorio pero no se recomienda como version de produccion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ThalisAI/solstice-mavis-dracula-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=mavis-dracula
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs de pixel-art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-mavis-dracula-lora/blob/main/LICENSE
