# ThalisAI/solstice-film-lora

## Resumen
Solstice Film LoRA es un adaptador de bajo rango (LoRA) de estilo para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI. Su funcion concreta es aplicar un efecto de recoloreado que imita la impresion de pelicula de dos colores: al anteponer la frase activadora "orange and teal film" a un caption, los esbirros generados se recolorean como en una copia de pelicula antigua de dos tintas (rojos a salmon, azules a gris-verde azulado, amarillos a melocoton palido, verdes a oliva), manteniendo intactas formas, poses y contornos del modelo base.

El adaptador tiene rango 16 y 2,5 millones de parametros en fp32, publicados en formato safetensors (`film.safetensors` y `film.bf16.safetensors`). Pertenece a la familia de LoRAs de Solstice 62M y solo es compatible con los pesos de la release d62-1211 del modelo base, tanto en variante Regular como Turbo (donde el efecto puede ser mas intenso y conviene reducir la fuerza).

Es relevante como ejemplo de tecnica de curacion de estilo con datos sinteticos: el LoRA se entrena con esbirros del propio modelo base recoloreados mediante una edicion de imagen exacta, lo que permite controlar el estilo sin redibujar y manteniendo el mismo seed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo diffusion text-to-image (Solstice 62M, pesos d62-1211) |
| Parametros totales | Aproximadamente 2,5 millones (LoRA, rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica al LoRA; el modelo base maneja un teacher safetensors y un text encoder alternativo (Prism 60M) |
| Idiomas soportados | No disponible (los prompts del README estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`film.safetensors` en fp32 y `film.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de attention y MLP del modelo base Solstice 62M, ademas de las capas de pixeles. Se publica en fp32 (2,5M parametros) y en bf16 (la mitad de tamano). Es compatible unicamente con los pesos d62-1211 del modelo base; no sirve para otras releases.

El entrenamiento utiliza datos generados por el propio modelo base: 253 sujetos dibujados a partir de captions planos, de los que se conservaron 239 pares tras recolorear cada esbirro a dos tintas (naranja-rojo y verde-azulado) mediante una edicion exacta de imagen. El LoRA se entrena sobre el esbirro recoloreado bajo el caption original con la frase activadora antepuesta, de modo que el trigger aprende a sobreescribir las palabras de color del caption. El set de referencia (prior set) son los 239 esbirros planos sin trigger y constituye la mitad de cada batch. Se reservaron 24 pares para validacion; ninguno de los 16 sujetos mostrados en las imagenes de ejemplo pertenece al conjunto de entrenamiento.

Receta: AdamW con learning rate 2e-4, batch 16, 1500 pasos, mirroring activado. Se guardaron checkpoints cada 250 pasos; la perdida de validacion sobre los pares reservados bajo de 0.1231 (modelo base) a 0.1117 en el paso 750 y a 0.1079 en el paso 1500, que es la version publicada. Para las muestras de la model card se usaron 30 pasos de Heun con guidance 4.0 y seeds 42 y 43.

## Capacidades
- Aplicacion de estilo pixel art tipo pelicula de dos colores al anteponer "orange and teal film" en el caption.
- Recoloreado del esbirro manteniendo contornos, poses y sombreado del modelo base en el mismo seed.
- Efecto escalable con la fuerza: a 0.5 se obtiene un aspecto semitransparente de dos tintas, a 1.0 la paleta completa.
- Preservacion del comportamiento base para prompts sin trigger: los esbirros no activados se mantienen practicamente iguales, lo que permite dejar el LoRA cargado para otros sprites.
- Cambios minimos en sujetos neutros (espada de acero, craneo, tetera blanca) que apenas varian a fuerza 1.0.
- Compatibilidad declarada con las variantes Regular y Turbo del modelo base (ajustando la fuerza si el efecto se desborda).
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Generacion de texto a imagen en formato pixel art de 32px, con el prefijo `pixel art, 32px,` anadido automaticamente por `generate.py`.

## Casos de uso
- Generacion de sprites con paleta retro para juegos 2D: anteponer "orange and teal film" a captions de personajes u objetos para obtener assets coherentes en una paleta limitada, sin perder el diseno original.
- Prototipado rapido de variantes visuales: comparar el mismo esbirro con fuerza 0.0, 0.5 y 1.0 para elegir el nivel de efecto de pelicula antes de fijar una direccion de arte.
- Series de assets tematicos: mantener el LoRA cargado y activar o no el trigger segun la ficha de cada recurso, permitiendo producir en el mismo pipeline sprites con y sin estilo film.
- Integracion en ComfyUI para artistas tecnicos: usar el nodo LoRA de Pixel Art Nodes para exponer el control de fuerza como parametro de un grafo de generacion por lotes.
- Investigacion sobre curacion de estilo con datos sinteticos: reproducir la receta y comparar la perdida de validacion en los 24 pares reservados para estudiar la transferencia de paleta.
- Generacion de escenas con look de cine clasico en pixel art: introducir el trigger en captions de personajes y basis para obtener coherencia de paleta entre todos los sprites de una escena.
- Ensenanza y divulgacion de LoRA: usar el adaptador como ejemplo minimo (rango 16, 2,5M parametros) para explicar el entrenamiento con trigger y prior set en un modelo de difusion pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de optimizacion reportados son las perdidas de validacion sobre los 24 pares reservados:

| Checkpoint | Perdida de validacion |
|---|---|
| Modelo base | 0.1231 |
| Paso 750 | 0.1117 |
| Paso 1500 (publicado) | 0.1079 |

## Requisitos de hardware
- VRAM estimada: no disponible de forma especifica para el LoRA; el modelo base completo indica que se puede ejecutar en 1.0 a 1.4 GB de GPU si se usa el text encoder Prism 60M (`--text-encoder prism-60m`) en lugar del encoder gated por defecto.
- GPU recomendadas: no disponible; cualquier GPU consumer con al menos aproximadamente 1.4 GB de VRAM libre deberia poder ejecutar el modelo base con el text encoder alternativo, segun el README.
- Tamano del adaptador: `film.safetensors` (fp32, 2,5M parametros) y `film.bf16.safetensors` (bf16, la mitad de tamano).
- Opciones de despliegue: script `generate.py` del repo de Solstice 62M (con parametros `--lora` y `--lora-strength`); integracion en ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay modelos comparables directos en la informacion disponible. Se puede encuadrar en la familia de LoRAs de estilo de Solstice 62M:

| Modelo | Tipo | Parametros | Base | Licencia |
|---|---|---|---|---|
| Solstice Film LoRA | LoRA de estilo | 2,5M (rango 16) | Solstice 62M d62-1211 | Apache 2.0 |
| Otros LoRAs de Solstice 62M | LoRAs de material/estilo | no disponible | Solstice 62M d62-1211 | no disponible en la informacion | 
| LoRAs de estilo para SDXL | LoRAs de estilo | no disponible | SDXL | variable |

El README menciona que los LoRAs de material de Solstice cambian mas el dibujo que el de film, y que el efecto de film crece de forma uniforme con la fuerza a diferencia de aquellos; sin embargo, no ofrece cifras comparativas.

## Limitaciones y advertencias
- Es un cambio de paleta, no un redibujado: la forma, pose y sombreado son los del modelo base con el mismo seed.
- El efecto puede sobrepasar en las variantes Turbo del modelo base; hay que reducir la fuerza en ese caso.
- Los sujetos neutros (acero, craneo, tetera blanca) apenas cambian a fuerza 1.0.
- Solo compatible con los pesos d62-1211 del modelo base; no funciona con otras releases.
- El texto encoder por defecto del modelo base esta gated; para evitar esa descarga hay que usar Prism 60M.
- No se han encontrado datos de sesgo, riesgo de alucinacion ni de idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la licencia y las condiciones del modelo base Solstice 62M y del text encoder opcional.
- El adaptador esta especializado en estilo; no anade capacidad de generacion por si mismo ni funciona sin el modelo base.
- Sin datos de evaluacion automatica ni de rendimiento en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-film-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=film
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Perfil del autor en GitHub: https://github.com/thalismind
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRAs de Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo (Solstice Prism 60M): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
