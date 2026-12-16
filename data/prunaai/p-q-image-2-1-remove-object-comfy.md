# PrunaAI/P-Q-Image-2.1-Remove-Object-Comfy

## Resumen

P-Q-Image-2.1-Remove-Object-Comfy es un conjunto de adaptadores LoRA para el modelo de difusion Qwen-Image-2.1, desarrollado por PrunaAI, especializado en eliminacion de objetos (object removal) e inpainting sobre imagenes existentes. El modelo permite marcar un objeto con una mascara, indicar mediante texto que se desea eliminar, y el objeto se sustituye por lo que logicamente habria detras, dejando el resto de la imagen sin cambios. Esta exportacion concreta es la version para ComfyUI de `PrunaAI/P-Q-Image-2.1-Remove-Object`, con workflows listos para usar, un ejemplo y un nodo personalizado.

La relevancia de esta ficha radica en que PrunaAI ofrece variantes destiladas de pocos pasos (few-step) que reducen drasticamente el coste de inferencia: 6 u 8 pasos sin CFG, frente a los 40 pasos del modelo base. Esto hace viable la edicion de imagenes en GPU de consumo. El repositorio ocupa 0,5 GB y los pesos se distribuyen en formato safetensors en bf16, pensados para cargarse como LoRA sobre Qwen-Image-2.1 en ComfyUI.

La licencia es `qwen-research` (etiquetada como `other` en Hugging Face), lo que condiciona el uso comercial y debe revisarse antes de desplegar en produccion. El modelo no dispone de datos publicados sobre idiomas soportados ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion Qwen-Image-2.1 (image-to-image / inpainting) |
| Parametros totales | no disponible (adaptador LoRA; repo de 0,5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos del LoRA); el modelo base usa int8_convrot en los workflows |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiqueta `other`) |
| Formato de pesos | safetensors (formato LoRA de ComfyUI, bf16) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA disenado para acoplarse al modelo de difusion Qwen-Image-2.1, que actua como modelo base. La tarea es edicion de imagen condicionada por mascara e instruccion textual: el usuario pinta una mascara sobre el objeto a eliminar y escribe una descripcion ("Remove the phone and the raised arm holding it"), y el adaptador modifica unicamente la region enmascarada, reconstruyendo el fondo de forma coherente con el resto de la imagen.

Se distribuyen tres variantes: `6-step` (recomendada por defecto, fuerza 0,7), `8-step` (fuerza 0,7) y `base` (40 pasos, fuerza 1,0). Las variantes few-step se ejecutan sobre LoRAs de destilacion de `PrunaAI/P-Q-Image-2.1-Comfy`, con su propio numero de pasos y sigmas, y sin CFG. Los pesos son los de `PrunaAI/P-Q-Image-2.1-Remove-Object` convertidos al formato LoRA de ComfyUI en bf16. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si se emplearon tecnicas de RLHF/DPO.

## Capacidades

- Eliminacion de objetos en imagenes mediante mascara e instruccion textual.
- Inpainting: relleno de la region enmascarada con contenido coherente con el fondo.
- Preservacion del resto de la imagen: los cambios se limitan a la zona marcada.
- Funcionamiento con mascara opcional (la mascara puede pintarse en MaskEditor o cargarse de archivo).
- Ejecucion few-step sin CFG (6 u 8 pasos) mediante LoRA de destilacion.
- Integracion nativa con ComfyUI mediante workflows y nodo personalizado (Precise Removal Outline).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling ni agentes; el modelo es exclusivamente de edicion de imagen.

## Casos de uso

- Limpieza de fotografia de producto: eliminar objetos no deseados (cables, etiquetas, reflejos) marcando la mascara y dejando el resto de la imagen intacta, util para catalogos de e-commerce.
- Retoque fotografico profesional: quitar elementos distractores en retratos o paisajes (una senal, una papelera, una persona al fondo) sin regenerar toda la escena.
- Preparacion de imagenes para datasets de entrenamiento: eliminar marcas de agua, logotipos o texto superpuesto antes de reutilizar imagenes en pipelines de vision por computador.
- Edicion en flujos de diseno grafico: integrar el nodo *Precise Removal Outline* en un grafo de ComfyUI para limpiar composiciones antes de anadir nuevos elementos.
- Automatizacion de post-procesado en pipelines de medios: procesar lotes de imagenes con mascaras precalculadas para eliminar objetos recurrentes (por ejemplo, matricula en fotos de vehiculos).
- Prototipado rapido de edicion con pocos pasos: usar la variante 6-step para iterar en GPU de consumo sin CFG, reduciendo el coste frente a los 40 pasos del modelo base.
- Creacion de contenido para redes sociales: eliminar objetos temporales de una foto antes de publicarla, manteniendo la coherencia del fondo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador LoRA ocupa 0,5 GB en bf16, pero la inferencia requiere cargar el modelo base Qwen-Image-2.1 (int8_convrot en los workflows), el VAE y los text encoders (qwen3vl_8b y qwen3.5_9b en int8), por lo que el consumo total depende de esos componentes.
- GPU recomendadas: no disponible. La existencia de variantes few-step (6 y 8 pasos) sugiere que el diseno apunta a GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; la destilacion few-step reduce pasos, no necesariamente el pico de VRAM.
- Opciones de despliegue: ComfyUI con soporte nativo de Qwen-Image-2.1 (requiere actualizar ComfyUI), nodo personalizado `precise_removal_outline` con dependencia de OpenCV.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| P-Q-Image-2.1-Remove-Object-Comfy | LoRA object removal sobre Qwen-Image-2.1 | 6 / 8 / 40 | qwen-research | Hugging Face (ComfyUI) |
| PrunaAI/P-Q-Image-2.1-Remove-Object | LoRA object removal (original) | 6 / 8 / 40 | qwen-research | Hugging Face |
| PrunaAI/P-Q-Image-2.1-Comfy | LoRA de destilacion few-step | 6 / 8 | qwen-research | Hugging Face |
| Qwen/Qwen-Image-2.1 | Modelo base de difusion | 40 (base) | qwen-research | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `qwen-research`: restringe el uso comercial; es imprescindible revisar el enlace de licencia de Qwen-Image-2.1 antes de cualquier despliegue en produccion.
- La variante few-step puede introducir deriva (drift) respecto al resultado del modelo base; la model card recomienda la variante `base` si se quiere evitar ese efecto.
- La calidad de la eliminacion depende de la precision de la mascara y de la coherencia del fondo inferido; en escenas complejas puede generar artefactos.
- Requiere ComfyUI actualizado con soporte nativo de Qwen-Image-2.1 y la instalacion del nodo personalizado con OpenCV.
- El prompt-enhancer (qwen3.5_9b) esta desactivado en los workflows, pero ComfyUI exige que el archivo este presente.
- No hay informacion sobre sesgos, idiomas soportados ni limites de resolucion en la documentacion disponible.
- Al ser un adaptador LoRA, no funciona de forma autonoma: necesita el modelo base y los LoRAs de destilacion correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/PrunaAI/P-Q-Image-2.1-Remove-Object-Comfy
- Modelo original: https://huggingface.co/PrunaAI/P-Q-Image-2.1-Remove-Object
- LoRAs de destilacion: https://huggingface.co/PrunaAI/P-Q-Image-2.1-Comfy
- Modelo base Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Repositorio Comfy-Org: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- GitHub PrunaAI: https://github.com/PrunaAI/pruna
- Twitter/X: https://twitter.com/PrunaAI
- LinkedIn: https://www.linkedin.com/company/pruna-ai
- Discord: https://discord.com/invite/JFQmtFKCjd
- Imagen de ejemplo (Unsplash): https://unsplash.com/photos/person-recording-concert-under-red-lights-n24LASzjRgs
