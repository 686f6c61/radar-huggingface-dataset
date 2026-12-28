# ThalisAI/solstice-rarity-lora

## Resumen

Solstice Rarity LoRA es un adaptador de estilo (LoRA) para el modelo de generacion de imagen texto-a-imagen Solstice 62M Pixel Art, desarrollado por ThalisAI (thalismind). Su funcion concreta es anadir un contorno luminoso ("glow") de color a sprites de pixel art segun un sistema de cuatro niveles de rareza: gris blanco para comun, azul para raro, morado para epico y naranja dorado para legendario. El sprite subyacente se mantiene practicamente igual al del modelo base; solo se anade el halo.

El adaptador se activa mediante prefijos de texto en el prompt (`common rarity glow`, `rare rarity glow`, `epic rarity glow`, `legendary rarity glow`) y no requiere cambios en el resto de la descripcion. El archivo principal tiene rango 4, 0,63 millones de parametros en fp32 (0,63M), con una variante en bf16 de la mitad de tamano. Es relevante para flujos de generacion de assets de videojuegos, donde marcar visualmente la rareza de un objeto debe ser consistente entre cientos de sprites sin edicion manual.

El adaptador esta pensado para la version d62-1224 (1.0) del modelo base; existe una carpeta `d62-1211/` con los pesos para la version beta. Se publica bajo licencia Apache 2.0 y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M Pixel Art, modelo de difusion texto-a-imagen |
| Parametros totales | 0,63M en el adaptador (rango 4); el modelo base tiene 62M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (aplica al modelo base, no publicado en la ficha) |
| Tipos de cuantizacion | no disponible; pesos en fp32 y bf16 |
| Idiomas soportados | no disponibles (el condicionamiento es por prompt de texto en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`rarity.safetensors` en fp32 y `rarity.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 que se inyecta sobre el modelo base Solstice 62M Pixel Art (release d62-1224, 1.0, modelo Regular). Segun la model card, los datos de entrenamiento se generaron a partir de los propios sprites del modelo base, aplicando el estilo mediante una edicion de imagen exacta. Esta version (1.0, "prior-set data") parte del conjunto publico de prior de la version 1.0 (`ThalisAI/solstice-prior-d62-1224-dataset`).

El adaptador tambien funciona sobre las variantes Turbo del modelo base, aunque el efecto del glow puede ser mas intenso, por lo que la model card recomienda reducir la fuerza del LoRA en ese caso. La fuerza recomendada esta entre 0,5 y 1,0; a 0,25 casi no se aprecia el efecto. Los pesos de `d62-1211/` corresponden a la version beta del modelo base y no son compatibles con los pesos d62-1224.

## Capacidades

- Generacion de sprites de pixel art con un contorno luminoso de color segun el nivel de rareza indicado en el prompt.
- Cuatro niveles de rareza diferenciados: comun (gris blanco), raro (azul), epico (morado) y legendario (naranja dorado).
- El glow sigue el contorno del sprite, incluidos huecos entre piernas y objetos sostenidos.
- Mantiene el sprite interior del modelo base (colores, sombreado y contorno oscuro), con pequenos cambios de pose a la misma semilla.
- Compatible con el nodo LoRA de Pixel Art Nodes en ComfyUI.
- Funciona con el codificador de texto por defecto (gated) o con Solstice Prism 60M para evitar la descarga con control de acceso y ejecutar en 1,0 a 1,4 GB de memoria de GPU.
- No incluye vision, audio, tool calling ni razonamiento multi-paso: es exclusivamente un adaptador de estilo texto-a-imagen.

## Casos de uso

- Generacion de iconos de inventario en videojuegos RPG: para cada objeto (espadas, armaduras, pociones) se anade el prefijo del nivel de rareza correspondiente y el sprite sale con el halo de color correcto, sin editar cada imagen a mano.
- Marcado de drops en prototipos de juego: durante el diseno de un sistema de loot se generan variantes comun/raro/epico/legendario del mismo objeto con una sola linea de prompt y una fuerza de LoRA de 1,0.
- Assets para tiendas y recompensas: los iconos de objetos destacados pueden llevar glow naranja dorado para diferenciarlos visualmente en la interfaz sin retoque posterior.
- Generacion por lotes en una pipeline de arte: el modelo base y el LoRA se ejecutan con `generate.py`, indicando semilla y prompt, lo que permite producir hojas de sprites con consistencia entre lotes (la model card documenta hojas con seed 42 y seed 43).
- Integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se aplica el adaptador dentro de un grafo de generacion de pixel art ya existente.
- Iteracion rapida de estilo de UI: se puede comparar el mismo objeto con y sin glow descargando o no el LoRA, lo que facilita decisiones de diseno sobre legibilidad de rarezas.
- Produccion con memoria limitada: con el codificador Solstice Prism 60M la inferencia cabe en 1,0-1,4 GB de VRAM, util para estaciones de trabajo modestas durante la generacion de assets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card describe evaluaciones cualitativas: en hojas de semilla fija (seeds 0 y 1, 42 y 43) los cuatro niveles se mantienen distintos a fuerza 1,0 y todos los sujetos de 16 pruebas reciben el color correcto para su nivel en ambas semillas; sin la palabra de nivel en el prompt no aparece glow. Las capturas de referencia corresponden a seeds 42 y 43.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de memoria de GPU cuando se usa el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`); con el codificador por defecto (gated) el requisito no esta publicado.
- GPU recomendadas: no disponibles de forma especifica; por el rango de memoria, cabe en GPU de consumo actuales (no se detallan modelos concretos en la informacion).
- Opciones de despliegue: script `generate.py` del modelo base con `--lora` y `--lora-strength`; nodo LoRA de Pixel Art Nodes para ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Rarity LoRA (este) | 0,63M (adaptador) sobre base de 62M | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Solstice 62M Pixel Art (modelo base) | 62M | no disponible | no disponible en la informacion | Hugging Face |
| Otros LoRA de Solstice 62M | no disponible | no disponible | no disponible | listados en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

No hay datos de rendimiento ni de modelos competidores equivalentes (LoRA de glow de rareza para pixel art) en la informacion disponible.

## Limitaciones y advertencias

- Un solo nivel de rareza por prompt; la combinacion de niveles no se ha probado.
- Fuerza recomendada de 0,5 a 1,0: a 0,25 casi no hay efecto y en variantes Turbo el efecto puede sobrepasarse.
- Las prompts sin palabra de nivel conservan los sujetos y colores del modelo base pero introducen pequenos cambios; si estos importan, hay que descargar el LoRA.
- La pose del sprite puede variar ligeramente a la misma semilla respecto al modelo base.
- Los sujetos que llenan el marco dejan menos espacio para el glow, que puede quedar recortado.
- Los pesos de esta version solo corresponden al modelo base d62-1224 (1.0); no son compatibles con la version beta (usar `d62-1211/`).
- El codificador de texto por defecto esta sujeto a acceso controlado (gated); la alternativa es Solstice Prism 60M.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion de dicha licencia; no hay restricciones adicionales publicadas.
- Repositorio con 0 descargas y 0 likes: sin validacion externa de la comunidad en la fecha consultada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-rarity-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M (codificador de texto alternativo): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Dataset de prior d62-1224: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=rarity
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia: https://huggingface.co/ThalisAI/solstice-rarity-lora/blob/main/LICENSE
