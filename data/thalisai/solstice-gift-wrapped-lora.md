# ThalisAI/solstice-gift-wrapped-lora

## Resumen

Solstice Gift Wrapped LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes Solstice 62M, especializado en pixel art. Lo desarrolla ThalisAI (thalismind) y su proposito es anadir un estilo festivo concreto: envolver al sujeto del prompt como si fuera un regalo, con un lazo rojo y un gran moño rojo encima. Se activa anteponiendo la palabra clave `gift wrapped` al pie de foto.

El adaptador tiene rango 16, 2,5 millones de parametros en fp32 y se distribuye en formato safetensors. Se aplica sobre los pesos del modelo base Solstice 62M (release d62-1211, variante Regular), que genera sprites de pixel art a 32x32 pixeles. Es relevante porque demuestra un caso de uso muy acotado de personalizacion de estilo mediante LoRA sobre un modelo pequeno de difusion, con un coste de entrenamiento reducido y sin modificar los pesos base.

La ficha describe un adaptador de estilo, no un modelo de lenguaje: no hay datos de parametros totales del modelo base en la informacion proporcionada, ni de contexto, idiomas o benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 millones (adaptador); modelo base: 62M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixeles. El modelo base, Solstice 62M, es un modelo de difusion text-to-image para pixel art de 32x32 pixeles. El adaptador se entrena con AdamW a 2e-4, batch 16, 1.500 pasos y mirroring activado. La mitad de cada batch corresponde al conjunto previo (prior set), formado por 239 sprites planos sin la palabra clave, para preservar el comportamiento original del modelo base.

Los datos de entrenamiento se generaron a partir de 239 sprites del propio modelo base, redibujados como regalos por un modelo de imagenes (Krea 2) con un LoRA de pixel art del mismo autor, en modo image-to-image a fuerza 0,9, con el prompt de cada sprite anadido de "gift wrapped" con lazo rojo y moño. Cada par (sprite plano, sprite envuelto) se entreno bajo el pie de foto original con la palabra clave delante. Se reservaron 24 pares para validacion. La perdida de validacion bajo de 0,1626 (modelo base) a 0,1270 a los 250 pasos y se mantuvo entre 0,122 y 0,125 hasta los 1.500 pasos. En 256 sprites ordinarios sin la palabra clave, la perdida del adaptador es un 3,2% superior a la del modelo base.

## Capacidades

- Generacion de pixel art de 32x32 pixeles a partir de texto, heredada del modelo base Solstice 62M.
- Aplicacion de un estilo festivo concreto: envolver el sujeto como regalo con lazo rojo y moño rojo.
- Transformacion de objetos rigidos en cajas envueltas con lazo cruzado, manteniendo los colores del sujeto.
- Preservacion de la forma de animales y personas, anadiendo moño y lazo, o un pequeno regalo en las manos.
- Comportamiento controlable mediante la fuerza del LoRA (0,5 a 1,25): a 0,5 aparecen moños en la mayoria de sujetos; a 1,25 se anade mas lazo y empieza a ocultar el sujeto.
- Los colores del lazo y el moño son siempre rojos; el resto de colores proviene del pie de foto.
- Prompts sin la palabra clave permanecen cercanos al modelo base.
- Compatible con las variantes Turbo del modelo base, donde el efecto puede ser mas intenso y conviene reducir la fuerza.
- No dispone de tool calling, razonamiento multi-paso, agentes ni capacidades multilingues: es un adaptador text-to-image.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Casos de uso

- Generacion de sprites navidenos para videojuegos: anteponer `gift wrapped` a pies de foto de objetos del inventario (sillas, botas, setas) para obtener sprites envueltos como regalo listos para un evento o temporada festiva en el juego.
- Creacion de iconos de recompensa en interfaces: generar cajas de regalo pixeladas coherentes con el estilo del juego, usando el modelo base para el resto del arte y el LoRA solo para los elementos de recompensa.
- Prototipado rapido de assets para tarjetas o postales: producir imagenes de animales o personajes con moño y lazo en segundos, sin necesidad de artistas dedicados, gracias a la generacion en 32x32 pixeles.
- Ilustraciones para merchandising o pegatinas: generar sujetos envueltos con la fuerza ajustada (0,75 a 1,0) para obtener el efecto completo y exportar los sprites a mayor escala.
- Pruebas de personalizacion de estilo sobre modelos pequenos: usar este LoRA como referencia de como un adaptador de rango 16 y 2,5M de parametros puede imponer un estilo concreto sin reentrenar el modelo base.
- Integracion en pipelines de generacion en ComfyUI: cargar el LoRA con el nodo de Pixel Art Nodes y encadenarlo a otros LoRAs del mismo modelo base para combinar estilos festivos con otros efectos.
- Generacion de conjuntos de datos tematicos: producir variaciones envueltas de sprites existentes para aumentar datasets de entrenamiento de otros modelos de pixel art.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. Los unicos datos cuantitativos son de entrenamiento y validacion del propio adaptador:

| Metrica | Valor |
|---|---|
| Perdida de validacion, modelo base | 0,1626 |
| Perdida de validacion, LoRA a 250 pasos | 0,1270 |
| Perdida de validacion, LoRA a 500-1.500 pasos | 0,122 a 0,125 |
| Perdida en 256 sprites sin trigger (vs. base) | +3,2% |
| Pasos de muestreo usados en las imagenes | 30 (Heun) |
| Guidance usado en las imagenes | 4,0 |
| Seeds de las imagenes de muestra | 42 y 43 |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU si se usa el text encoder `prism-60m` en lugar del encoder por defecto (que es gated).
- GPU recomendadas: no se especifican modelos concretos; el consumo de 1,0 a 1,4 GB permite ejecutarlo en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: si, segun el consumo indicado de 1,0 a 1,4 GB con `prism-60m`; no se detalla para el encoder gated por defecto.
- Opciones de despliegue: script `generate.py` del modelo base, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput: no disponibles.
- El LoRA solo encaja con los pesos d62-1211 del modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Gift Wrapped LoRA | LoRA de estilo sobre difusion text-to-image | 2,5M (adaptador) | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Solstice 62M (base) | Modelo de difusion text-to-image | 62M | no disponible | no disponible en la informacion | Hugging Face |
| Solstice Prism 60M | Text encoder opcional | 60M | no disponible | no disponible en la informacion | Hugging Face |
| Otros LoRAs para Solstice 62M | Adaptadores de estilo | no disponible | no disponible | no disponible | Listado en Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria con metricas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo funciona con los pesos d62-1211 del modelo base Solstice 62M; no es compatible con otras versiones.
- El lazo y el moño son siempre rojos, por lo que en sujetos rojos (manzana, cangrejo) el efecto es menos visible.
- A fuerza 1,25 se anade demasiado lazo y puede ocultar el sujeto; en variantes Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza.
- El modelo base tiene solo 62M de parametros y genera a 32x32 pixeles, con la limitacion de detalle que ello implica.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre sesgos del modelo base ni sobre calidad en sujetos fuera del dominio de entrenamiento.
- El conjunto de entrenamiento es pequeno (239 pares) y los 16 sujetos de las imagenes de muestra no estan en el conjunto; puede haber menor fidelidad en sujetos no vistos.
- El text encoder por defecto es gated, lo que anade un paso de acceso y descarga restrictivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- No hay datos de idiomas soportados ni de comportamiento con prompts en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-gift-wrapped-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor: https://github.com/thalismind
- Nodos ComfyUI de pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
