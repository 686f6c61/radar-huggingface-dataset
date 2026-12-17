# ThalisAI/solstice-silhouette-lora

## Resumen

Solstice Silhouette LoRA es un adaptador de bajo rango (rank 16) para el modelo de generacion de imagenes Solstice 62M en su version d62-1211. Lo desarrolla ThalisAI (thalismind) y su funcion es convertir el sujeto de cualquier descripcion en una silueta solida casi negra, conservando el contorno, los huecos entre partes y las piezas separadas, pero eliminando el color y el detalle interno. Se activa anteponiendo la palabra `silhouette` al prompt.

El adaptador tiene 2,5 millones de parametros en fp32 y se distribuye en formato safetensors, con una variante adicional en bf16 de la mitad de tamano. La licencia es Apache 2.0. Esta pensado para videojuegos y flujos de pixel art: sombras, revelaciones misteriosas, previsualizaciones de enemigos, tarjetas de "quien es" e items bloqueados en menus.

Su relevancia actual es limitada pero concreta: demuestra un caso de uso de LoRA como "herramienta" sobre un modelo base pequeno (62M), entrenado sin modelos de imagen generativos externos, solo con sprites del propio modelo base editados por script. Es un ejemplo reproducible de destilacion de estilo sobre un modelo de difusion de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Solstice 62M, modelo de difusion text-to-image |
| Parametros totales | 2,5M (LoRA, rank 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no de texto) |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros safetensors) |
| Idiomas soportados | no disponible (prompts en ingles segun ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`silhouette.safetensors`, `silhouette.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 aplicado a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base, Solstice 62M, es un modelo de difusion text-to-image de 62 millones de parametros orientado a pixel art de 32px. El LoRA solo es compatible con los pesos d62-1211 del modelo base.

El entrenamiento se realizo sin modelos de imagen generativos externos. Se tomaron sprites generados por el propio modelo base a partir de captions planas y se editaron con un script que fijaba todos los pixeles opacos a negro puro y mantenia transparentes los pixeles transparentes. El LoRA se entreno sobre el sprite editado de cada par usando el caption original (incluidas las palabras de color) con el trigger `silhouette` delante. El conjunto de datos incluyo un 10% de pares reservados para validacion. La receta: AdamW con learning rate 2e-4, batch 16, 1500 pasos, mirroring activado, y la mitad de cada batch compuesta por el conjunto "prior" (sprites planos sin trigger) para preservar el comportamiento del modelo base. La perdida de validacion bajo de 0,0993 (modelo base) a 0,0559 a los 750 pasos y 0,0528 a los 1500. Se eligio el checkpoint de 750 pasos por inspeccion visual, ya que el de 1500 alteraba mas los sprites sin trigger.

## Capacidades

- Generacion de siluetas solidas casi negras a partir de captions en ingles con el trigger `silhouette` antepuesto.
- Conserva el contorno, los huecos entre partes (patas de cangrejo, patas de silla, arco del arquero) y las piezas separadas del sprite original.
- Elimina color y detalle interno del sujeto, con pequenos acentos que pueden mantener color (pico naranja del pato en seed 42, cara y barba grises del mago en seed 43).
- Funciona a fuerza 1.0 de forma consistente; a 0.5 solo algunos sprites se oscurecen; a 0.75 muchos se oscurecen solo en parte; a 1.25 los bordes se vuelven mas rugosos y algunas formas se engrosan.
- Sin el trigger, los prompts se mantienen cercanos al modelo base, con cambios menores.
- Compatible con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo text-to-image).

## Casos de uso

- Sombras de personajes en videojuegos: generar siluetas de sprites para proyectar sombras o estados de "personaje no revelado" en menus y escenas, manteniendo la forma reconocible del sprite original.
- Revelaciones misteriosas y tarjetas de "quien es": producir siluetas de criaturas u objetos para pantallas de presentacion o puzzles de adivinanza, donde el jugador debe identificar el sujeto por su contorno.
- Previsualizaciones de enemigos en interfaces: mostrar enemigos bloqueados o no descubiertos como siluetas en el bestiario o en el mapa, con la misma pose que el sprite final.
- Items bloqueados en menus de inventario: generar iconos en silueta de objetos (espadas, teteras, peces) para slots de items no desbloqueados, conservando huecos y partes separadas.
- Generacion de assets para prototipado rapido: crear variantes en silueta de sprites existentes para pruebas de UI o maquetas sin editar manualmente cada pixel.
- Pipeline de pixel art en ComfyUI: integrar el LoRA en un flujo de generacion de sprites para producir automaticamente la version en silueta de cada sprite generado, usando el nodo LoRA de Pixel Art Nodes.
- Efectos de iluminacion y contraste: usar las siluetas como mascaras o capas base para composiciones de escenas nocturnas o de alto contraste en pixel art.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son de validacion del entrenamiento:

| Metrica | Modelo base | Checkpoint 750 pasos | Checkpoint 1500 pasos |
|---|---|---|---|
| Perdida de validacion (pares con trigger) | 0,0993 | 0,0559 | 0,0528 |
| Perdida en sprites sin trigger | referencia | +2,8% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el text encoder alternativo `prism-60m` (Solstice Prism 60M) en lugar del encoder por defecto, que esta restringido (gated).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente dado el tamano del modelo base (62M) y del LoRA (2,5M). No se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, con flags `--lora`, `--lora-strength` y `--text-encoder prism-60m`; integracion en ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de LoRA de silueta para modelos de difusion de 62M orientados a pixel art. Como referencia estructural, el propio modelo base Solstice 62M (sin LoRA) es la alternativa directa para generar sprites a color, pero no produce siluetas.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 del modelo base Solstice 62M; no funciona con otras versiones.
- El text encoder por defecto del modelo base esta restringido (gated); es necesario usar `prism-60m` para evitar la descarga restringida.
- A fuerza 1.0 el efecto es consistente, pero a 0.5 y 0.75 el oscurecimiento es parcial; a 1.25 los bordes se vuelven rugosos y algunas formas se engrosan.
- Pequenos acentos pueden mantener color (pico del pato, cara del mago) y algunas figuras salen en verde muy oscuro en lugar de negro puro.
- En los modelos Turbo el efecto puede ser mas fuerte y conviene reducir la fuerza.
- Sin el trigger, el LoRA introduce cambios menores en los sprites respecto al modelo base (silla, caballero).
- El entrenamiento se hizo con captions en ingles; no hay datos sobre soporte de otros idiomas.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero la silueta puede no corresponder exactamente al sprite que generaria el modelo base con el mismo seed en algunos casos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el text encoder tienen sus propias condiciones que deben verificarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-silhouette-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=silhouette
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
