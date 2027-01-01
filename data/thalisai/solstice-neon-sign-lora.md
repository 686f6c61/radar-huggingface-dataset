# ThalisAI/solstice-neon-sign-lora

## Resumen

Solstice Neon Sign LoRA es un adaptador de estilo (LoRA) para el modelo de generación de imágenes Solstice 62M Pixel Art, desarrollado por ThalisAI (thalismind). Su función es transformar cualquier sujeto descrito en un prompt de texto a imagen en un rótulo de neón: contornos de tubo luminoso de 1-2 píxeles en los colores propios del sujeto, un halo suave de 1 píxel y relleno oscuro, manteniendo el fondo transparente.

El adaptador se activa anteponiendo "neon sign" a la caption y funciona a partir de la versión 1.0 (d62-1224) del modelo base Solstice 62M. Es un LoRA de rango 4 con 0,63 millones de parámetros en fp32, distribuido en safetensors, con licencia Apache 2.0. Su relevancia radica en que permite un control de estilo muy específico y reproducible sobre un modelo de generación de pixel art de 62 millones de parámetros, sin necesidad de reentrenar el modelo base.

El repositorio no registra descargas ni likes en el momento de la consulta y no proporciona listado de idiomas ni datos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Solstice 62M Pixel Art; rango 4 |
| Parametros totales | 0,63 millones (solo el adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`neon-sign.safetensors` en fp32 y `neon-sign.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 4 con 0,63 millones de parámetros que se aplica sobre el modelo base Solstice 62M Pixel Art (release d62-1224, versión 1.0 Regular). El adaptador modifica el comportamiento de generación del modelo base para inducir un estilo visual concreto: tubos de neón de 1-2 píxeles con halo de 1 píxel y relleno oscuro, sin panel de fondo, de modo que la salida conserva transparencia fuera del sujeto.

La versión 1.0 (d62-1224, fechada el 2026-12-27) se entrenó con datos de un conjunto previo ("prior-set data"). Existe una versión beta en el directorio `d62-1211/` para los pesos beta del modelo base. La model card indica que el adaptador también funciona sobre las variantes Turbo del modelo base, aunque el efecto puede ser más intenso y conviene reducir la fuerza del LoRA. No se detallan en la información disponible el número de pasos de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de imágenes text-to-image en estilo pixel art con estética de rótulo de neón.
- Transformación de sujetos en contornos de tubo luminoso con colores derivados de la caption (por ejemplo, "red apple with a green leaf" produce tubos rojos y verdes).
- Halo suave de 1 píxel alrededor de los tubos y relleno oscuro del interior del sujeto.
- Fondo transparente: no dibuja panel de respaldo, por lo que el resultado puede componerse sobre cualquier fondo.
- Control de intensidad mediante el parámetro de fuerza del LoRA: entre 0,75 y 1,0 la mayoría de rellenos se oscurecen y en 1,0 se obtiene el efecto completo de rótulo; a 0,5 aparecen bordes luminosos pero se conservan los colores internos.
- Activación mediante el prefijo "neon sign" en la caption; sin ese prefijo, la salida se mantiene cercana al modelo base.
- Compatibilidad con el nodo LoRA de Pixel Art Nodes para ComfyUI.
- No dispone de soporte de tool calling, agentes, visión de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generación de sprites de neón para videojuegos: el modelo produce activos de pixel art con contorno luminoso y fondo transparente, listos para integrarse como sprites en escenas 2D sin trabajo de recorte adicional.
- Creación de iconos y señalética estilizada para interfaces: con el prefijo "neon sign" se obtienen iconos con apariencia de rótulo luminoso que pueden superponerse sobre fondos oscuros o claros gracias a la transparencia.
- Prototipado rápido de assets para prototipos de juegos indie: al requerir solo un prompt y un seed, permite iterar variantes de un mismo sujeto manteniendo el estilo consistente con el mismo seed.
- Producción de ilustraciones temáticas para merchandising o cartelería retro: sujetos como animales, objetos o figuras convertidos en tubos de neón encajan con estéticas arcade y synthwave.
- Automatización de pipelines de generación por lotes: el LoRA es un archivo safetensors pequeño que puede cargarse en scripts de generación (`generate.py`) con parámetros de fuerza y seed fijos para producir series coherentes.
- Integración en flujos de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar el adaptador con otros nodos de posprocesado para composición y exportación de sprites.
- Exploración de estilos y prompts: el repositorio incluye hojas de comparación por seed que sirven como referencia para calibrar la fuerza del LoRA y anticipar el comportamiento en sujetos grises, marrones o figuras humanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,63 millones de parámetros; en fp32 y bf16 el archivo es muy pequeño, por lo que el requisito real lo determina el modelo base Solstice 62M y el codificador de texto.
- La model card indica que, usando el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`) en lugar del codificador por defecto (que está restringido/gated), la inferencia se ejecuta en 1,0 a 1,4 GB de memoria de GPU.
- Al ser un modelo de 62M de parámetros, cabe en GPUs de consumo; no se especifican modelos concretos de GPU recomendados en la información disponible.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión text-to-image de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Neon Sign LoRA | LoRA de estilo sobre Solstice 62M | 0,63 M (adaptador) | No disponible | Apache 2.0 | Hugging Face (ThalisAI) |
| Solstice Rarity LoRA | LoRA de estilo sobre Solstice 62M | No disponible | No disponible | No disponible en la información | Hugging Face (ThalisAI) |
| Solstice 62M Pixel Art (base) | Modelo text-to-image | 62 M | No disponible | No disponible en la información | Hugging Face (ThalisAI) |

La diferencia clave frente a Rarity es que este último conserva el sujeto coloreado y sombreado y añade un anillo de brillo, mientras que Neon Sign sustituye el relleno por uno oscuro y dibuja el propio sujeto como tubos. No se dispone de comparativas con modelos de la misma categoría ajenos a la familia Solstice.

## Limitaciones y advertencias

- Los sujetos grises y blancos (por ejemplo, un caballero o una espada) generan tubos pálidos y pueden resultar difíciles de leer.
- Los sujetos marrones (bota, silla) tienden a producir tubos blancos cálidos o naranjas.
- Las figuras humanas o humanoides se convierten en siluetas de contorno y pierden los rasgos faciales.
- Los archivos de este repositorio solo son compatibles con los pesos d62-1224 (1.0); para la versión beta hay que usar los archivos de `d62-1211/`.
- Sobre las variantes Turbo del modelo base el efecto puede ser más intenso y requerir reducir la fuerza del LoRA.
- El codificador de texto por defecto del modelo base está restringido (gated); es necesario solicitarlo o usar el codificador alternativo Prism 60M.
- Sin el prefijo "neon sign", el LoRA deja la salida cercana al modelo base y no produce el efecto de rótulo; el modelo base por sí solo no dibuja un rótulo de neón a partir de las palabras.
- No se dispone de información sobre sesgos, tasas de alucinación ni cobertura de idiomas del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del codificador de texto empleados.
- El repositorio presenta 0 descargas y 0 likes, y su tamaño declarado es 0,0 GB; se trata de un artefacto reciente con validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-neon-sign-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Rarity: https://huggingface.co/ThalisAI/solstice-rarity-lora
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=neon-sign
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
