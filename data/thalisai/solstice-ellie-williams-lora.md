# ThalisAI/solstice-ellie-williams-lora

## Resumen

Solstice Ellie Williams LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de pixel art, publicado por ThalisAI el 19 de diciembre de 2026 y actualizado el 30 de diciembre del mismo año. Se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art y especializa la generación en la representación del personaje Ellie Williams en sprites de 32×32 píxeles y retratos, con seis conjuntos de ropa distintos y control de vistas (frontal, trasera y retrato).

El adaptador resuelve un problema concreto de la generación de pixel art con modelos pequeños (62M de parámetros): la consistencia de identidad de un personaje concreto a través de prompts y semillas distintas. El LoRA se entrenó con datos sintéticos generados por Krea 2 y funciona tanto con los modos Regular y Turbo del modelo base como con los tres codificadores de texto disponibles (Prism 60M, Prism 140M y T5Gemma 2B).

Es relevante ahora porque muestra una técnica de especialización low-cost sobre un modelo de difusión de muy bajo parámetro, publicada con la configuración de entrenamiento completa, con atlas interactivos de pesos y de embeddings, y con una demostración reproducible de las comparativas entre modelo base y adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion de pixel art (Solstice 62M, pipeline text-to-image); rank y alpha 16 en capas de atencion y MLP |
| Parametros totales | No disponible (adaptador LoRA, no se indica el numero de parametros del adaptador; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a modelos de generacion de imagen en el sentido de LLM) |
| Tipos de cuantizacion | No disponible; se publican pesos en fp32 y bf16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`ellie-williams.safetensors` en fp32 y `ellie-williams.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (alpha también 16) aplicado sobre las capas de atención y MLP del modelo base Solstice 62M de pixel art. Se publica a su rango completo de entrenamiento y se carga mediante el nodo LoRA de Pixel Art Nodes de ComfyUI o mediante el script `generate.py` del checkout del modelo base.

El entrenamiento de la versión 1.0 (d62-1224) utilizó sprites sintéticos generados por Krea 2, tanto de cuerpo completo como retratos, reservando aproximadamente un octavo del conjunto para validación. Se aplicó un 50 % de preservación del conocimiento previo (prior preservation) usando sprites ordinarios generados por el modelo base sin el nombre del personaje. El optimizador fue AdamW con learning rate 2e-4, 100 pasos de warmup y programación constante después, batch de 16 y mirroring activado. Cada caption de entrenamiento se codificó con uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para el otro cuarto. El entrenamiento concluyó en el paso 5.000 de 5.000; la pérdida de validación pasó de 0.1051 a 0.0649, con un mínimo de 0.0614 registrado en la documentación (el texto de la model card se corta en ese punto).

## Capacidades

- Generación de sprites de pixel art de 32×32 píxeles en cuerpo completo y retratos con proporciones coherentes de personaje.
- Control de proporciones mediante prefijos en el prompt: `game proportions` (cabeza más grande, cuerpo más corto), `film proportions` (figura más alta) y sin prefijo para retratos.
- Seis conjuntos de ropa distintos: camisa vaquera con vaqueros oscuros y mochila; sudadera gris y vaqueros; abrigo verde de invierno y botas de nieve; camiseta gris y pantalones cargo oscuros; chaqueta de cuadros roja y vaqueros negros; camisa vaquera bordada, vaqueros y botas marrones.
- Vistas controlables: frontal, trasera (que aparece ligeramente girada hacia un lado), perfil lateral y retratos de cabeza y hombros.
- Coherencia de rasgos faciales y pelo castaño, con la coleta manteniéndose en todos los conjuntos de ropa según la documentación del autor.
- Compatibilidad cruzada: el mismo LoRA funciona con el modo Regular, el modo Turbo, y los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- El nombre del personaje (`Ellie Williams`) se coloca al inicio del prompt, con fuerza de LoRA de 1.0 recomendada como punto de partida.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto o audio: es exclusivamente un adaptador text-to-image.

## Casos de uso

- Generación de sprites para videojuegos 2D: el modelo produce sprites de 32×32 píxeles con el personaje en múltiples vistas y conjuntos de ropa, listos para hojas de sprites de juegos de estilo retro o pixel art.
- Creación de retratos de personaje para interfaces o diálogos: con el prompt de retrato (`head-and-shoulders portrait`) se obtiene un avatar coherente con la identidad del personaje para cajas de diálogo, fichas de personaje o pantallas de selección.
- Prototipado rápido de direcciones artísticas: los seis conjuntos de ropa permiten comparar estilos de vestuario para un mismo personaje antes de encargar arte final, con resultados reproducibles mediante semillas fijas.
- Generación de assets para narrativa interactiva o visual novels: el LoRA mantiene la identidad facial y la coleta en todos los prompted outfits y vistas, lo que permite construir un set de imágenes consistente para diálogos y escenas.
- Evaluación y estudio de adaptadores LoRA en modelos de difusión pequeños: la publicación incluye `train-config.json`, la configuración exacta de entrenamiento, los prompts y las imágenes de comparativa base frente a adaptador, lo que sirve como caso de estudio reproducible.
- Integración en flujos de ComfyUI o en scripts de generación por lotes: el nodo LoRA de Pixel Art Nodes o `generate.py` permiten generar cientos de variaciones con semillas controladas para curación manual posterior.
- Demostración de compartibilidad de codificadores de texto: investigar cómo un mismo LoRA se comporta con codificadores de distintos tamaños (Prism 60M, Prism 140M, T5Gemma 2B) es un escenario interesante para estudios de transferencia entre text encoders.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida de validación de 0.1051 a 0.0649 con mínimo de 0.0614, en el paso 5.000 de 5.000.

## Requisitos de hardware

- El adaptador LoRA es de tamaño muy reducido; la model card no publica el número exacto de parámetros ni el tamaño en bytes del archivo, pero el repositorio ocupa 0.0 GB. Al publicarse en fp32 y bf16, la versión bf16 pesa la mitad que la fp32.
- La VRAM necesaria para la inferencia viene determinada sobre todo por el modelo base Solstice 62M y por el codificador de texto: T5Gemma 2B es el más pesado de los tres disponibles (Prism 60M y Prism 140M son más ligeros). No se publican cifras de VRAM en la información disponible.
- El modo Turbo (20 pasos) con Prism 60M es el setup por defecto recomendado por el autor para iterar rápido; el modo Regular con T5Gemma 2B ofrece la mayor calidad según la documentación, a costa de velocidad y de un codificador gated.
- Al estar sobre un modelo de 62M de parámetros, el conjunto base + LoRA debería caber en GPUs de consumo como una RTX 3060/4060/4090, aunque la información disponible no confirma cifras concretas de VRAM ni qué codificador entra en cada tarjeta.
- Opciones de despliegue documentadas: nodo LoRA de Pixel Art Nodes en ComfyUI, y el script `generate.py` en el checkout del modelo base con los argumentos `--text-encoder prism-60m` o `--text-encoder t5gemma` y `--lora`.
- No se publican latencias ni throughput estimados.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información proporcionada. El ecosistema de LoRAs de pixel art para modelos de difusión de 62M no ofrece referencias cruzadas en la documentación disponible; la única comparación interna es entre el modelo base sin el adaptador y con el adaptador, documentada en la model card mediante las imágenes `base-model.png` y `untriggered.png`.

## Limitaciones y advertencias

- Riesgo de fuga de identidad en prompts no relacionados: el autor documenta que en prompts sin el nombre del personaje, ciertos disfraces (camisa vaquera y mochila) captan la cara y el pelo castaño de Ellie; una armadura de caballero intercambia el escudo por una espada levantada; una manzana apenas cambia. Conviene revisar este efecto al usar el adaptador en prompts ajenos al personaje.
- Las vistas traseras no son frontales exactas: el autor indica que la espalda "aparece girada un poco hacia un lado".
- No hay datos de sesgo, idiomas, ni contenido censurado en la información disponible.
- Licencia Apache-2.0: permite uso comercial y modificación sin restricciones adicionales, pero el modelo base (ThalisAI/solstice-62m-pixel-art) y el codificador T5Gemma 2B tienen sus propias licencias, que conviene revisar antes de producción; T5Gemma 2B es un descarga gated.
- La quality máxima requiere el modo Regular con T5Gemma 2B; el modo Turbo por defecto (20 pasos con Prism 60M) es más rápido pero es el setup con el que se generaron las demos, no necesariamente el óptimo.
- El repositorio indica tamaño 0.0 GB, lo que puede indicar pesos no subidos o metadatos no reflejados; verificar la disponibilidad real de los checkpoints antes de integrar.
- Modelo de generación de imagen únicamente: no apto para tareas de texto, razonamiento o agentes.
- El número exacto de parámetros del adaptador y de requementos de VRAM no está documentado, lo que dificulta el dimensionamiento de infraestructura sin prueba empírica.
- El texto de la model card aparece truncado en el apartado de entrenamiento, por lo que la descripción de la pérdida de validación puede estar incompleta.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ThalisAI/solstice-ellie-williams-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Atlas de LoRAs de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=ellie-williams
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos LoRA de Pixel Art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
