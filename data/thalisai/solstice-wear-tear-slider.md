# ThalisAI/solstice-wear-tear-slider

## Resumen

Solstice Wear and Tear Slider es un adaptador LoRA de rango 16 (2,5 millones de parametros en fp32) desarrollado por ThalisAI para el modelo de generacion de imagenes pixel art Solstice 62M. Su funcion es actuar como un control continuo de desgaste: al aumentar la fuerza del LoRA, los sprites generados desarrollan muescas, abolladuras, bordes rotos y piezas faltantes en la silueta, con las aristas expuestas re-outlineadas en el color de contorno original del sprite.

El adaptador resuelve un problema concreto en pipelines de generacion de assets pixel art: conseguir variantes danadas o envejecidas de un objeto manteniendo coherencia de estilo, sin reentrenar el modelo base ni introducir palabras gatillo. A diferencia de otros sliders del mismo autor (como el de suciedad, que no modifica la forma), este si altera la silueta del objeto.

Es relevante porque demuestra un patron de entrenamiento "double-ended": el mismo adaptador aprende a empujar hacia el sprite danado con fuerza positiva y hacia el sprite intacto con fuerza negativa, de modo que la fuerza 0 reproduce el modelo base pixel a pixel. Esto permite generar variantes de dano graduadas con una sola semilla y un unico LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion text-to-image (Solstice 62M, base d62-1211, modelo Regular/teacher) |
| Parametros totales | 2,5 millones (adaptador LoRA); modelo base: 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos del LoRA en fp32 y bf16 |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`wear-tear-slider.safetensors` en fp32 y `wear-tear-slider.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entreno sobre el modelo Regular (teacher) de Solstice 62M, version d62-1211, y solo es compatible con esos pesos. El modelo base es un generador text-to-image de pixel art de 62 millones de parametros que produce sprites a 32 px.

El entrenamiento utilizo 464 pares de imagenes generadas por el propio modelo base: 116 objetos fabricados (items, herramientas, muebles, vehiculos, armaduras y edificios), cada uno con su version intacta y cuatro variantes danadas mediante una edicion procedural (muescas, abolladuras y golpes recortados del borde, y en algunos casos una pieza faltante, con las aristas re-outlineadas en el color de contorno del sprite y sin anadir piezas nuevas). 48 sprites se reservaron para validacion. El recetario fue AdamW a 2e-4, batch 16, 750 pasos (guardado de una ejecucion de 1500), mirroring activado y sin prior set, de modo que la fuerza 0 equivale al modelo base por construccion. Cada batch mezclaba al 50 % sprites danados con el adaptador a +1 y sprites intactos a -1, emparejados por sujeto con el mismo ruido. La perdida de validacion sobre sprites danados retenidos bajo de 0,1532 (modelo base) a 0,1448 en el paso 750, mientras que los sprites intactos apenas cambiaron (0,1119 a 0,1126).

## Capacidades

- Generacion de sprites pixel art de 32 px con control continuo de desgaste mediante la fuerza del LoRA.
- Modificacion de la silueta: muescas, abolladuras, golpes y bordes rotos en el contorno del objeto.
- Control graduado con una unica semilla: la misma semilla con distinta fuerza produce la misma pieza en distintos estados de dano.
- Fuerza 0 reproduce el modelo base pixel a pixel; rango recomendado de 0 a +1.5.
- Sin palabra gatillo: la fuerza es el unico control.
- Entrenado especificamente sobre objetos fabricados (items, herramientas, muebles, vehiculos, armaduras, edificios); personas y animales sin probar.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes (acepta fuerzas de -8 a 8).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un adaptador de generacion de imagen).

## Casos de uso

- Generacion de assets para videojuegos roguelike o de gestion: producir variantes danadas de un mismo objeto (espada, silla, hacha) manteniendo la semilla y subiendo la fuerza del LoRA de 0 a +1.5, de modo que el inventario muestre estados de durabilidad coherentes sin reentrenar.
- Sprites de estado para HUD y menus: usar fuerza +0.5 o +1 para iconos de objetos con desgaste leve en barras de condicion, y +1.5 para el estado critico, aprovechando que el contorno se conserva.
- Prototipado rapido de entornos post-apocalipticos o de ruinas: generar mobiliario y edificios envejecidos con un pipeline text-to-image existente (Solstice 62M) anadiendo solo el LoRA y el parametro de fuerza.
- Variantes de armadura y equipo para juegos de rol: producir sets de armadura con golpes y piezas faltantes a partir de las versiones intactas, manteniendo el estilo pixel art del proyecto.
- Automatizacion de hojas de sprites: script que recorre una lista de prompts y fuerzas (0, +0.5, +1, +1.5) con la misma semilla para exportar una hoja de estados por objeto, integrable en un pipeline de build de assets.
- Demos interactivas en ComfyUI: cargar el LoRA en el nodo de Pixel Art Nodes y exponer la fuerza como slider en una interfaz para que disenadores ajusten el nivel de dano en tiempo real.
- Generacion de iconos para inventarios y crafting: objetos danados como material de reciclaje o componentes rotos, con control fino del grado de deterioro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. El autor reporta unicamente perdidas de validacion sobre sprites danados retenidos:

| Metrica | Modelo base | LoRA (paso 750) |
|---|---|---|
| Perdida de validacion en sprites danados | 0,1532 | 0,1448 |
| Perdida de validacion en sprites intactos | 0,1119 | 0,1126 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62 millones de parametros y el LoRA 2,5 millones, por lo que el conjunto es muy ligero y cabe en GPU consumer de gama baja.
- GPU recomendadas: cualquier GPU consumer con suficiente VRAM para el modelo base de 62M (no se especifican modelos concretos en la informacion disponible).
- Cabe en GPU consumer: si, al tratarse de un modelo de 62M de parametros mas un LoRA de 2,5M.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput: no disponibles; el autor indica 30 pasos Heun para las imagenes de muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Wear and Tear Slider (LoRA) | 2,5M (adaptador sobre base de 62M) | no disponible | perdida val. 0,1448 en sprites danados | Apache 2.0 | Hugging Face |
| Solstice 62M (modelo base) | 62M | no disponible | perdida val. 0,1532 en sprites danados | no disponible en la informacion | Hugging Face |
| Otros sliders de Solstice (p. ej. grime) | no disponible | no disponible | no disponible | Apache 2.0 (segun el autor) | Hugging Face |

No se dispone de datos de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El rango recomendado es 0 a +1.5; a +2 el sprite se rompe en motas dispersas y a +2.5 en ruido.
- El lado negativo hace poco: al entrenarse contra sprites intactos, -1 queda cerca del modelo base.
- Solo se ha probado con el modelo Regular (teacher); los modelos Turbo no estan probados.
- El LoRA solo encaja con los pesos d62-1211 del modelo base.
- Entrenado sobre objetos fabricados; personas y animales no estan probados.
- Al no tener palabra gatillo, cualquier fuerza distinta de 0 modifica todos los prompts, por lo que conviene cargarlo solo cuando se quiera el efecto.
- Riesgo de artefactos (pixeles sueltos) ya en +1.5, segun el autor.
- No hay datos sobre sesgos, idiomas soportados ni rendimiento fuera del dominio de sprites de objetos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-wear-tear-slider
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=wear-tear
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Repositorio GitHub del autor: https://github.com/thalismind
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Documentacion de fine-tuning y LoRAs: https://huggingface.co/ThalisAI/solstice-62m-pixel-art/blob/main/docs/fine-tuning.md#loras
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Configuracion de entrenamiento: `train-config.json` en el repositorio del LoRA
