# ThalisAI/solstice-art-deco-poster-lora

## Resumen

Solstice Art Deco Poster LoRA es un adaptador de bajo rango (LoRA) de estilo para generación de texto a imagen, desarrollado por ThalisAI (thalismind). Se monta sobre el modelo base Solstice 62M, un modelo de difusión de 62 millones de parámetros especializado en sprites de pixel art de 32×32 píxeles, y transforma cualquier descripción en una escena completa con estética de cartel de viaje art déco: cielos en degradado, montañas escalonadas, siluetas de palmeras y paletas cálidas de pocos colores planos.

El adaptador tiene rango 16, 2,5 millones de parámetros y se distribuye en fp32 y bf16 en formato safetensors. Su relevancia es práctica: demuestra cómo un LoRA de estilo de tamaño reducido puede modificar radicalmente la composición de un modelo de difusión pequeño sin alterar el sujeto ni sus colores, manteniendo el sprite centrado y reconocible. Se activa anteponiendo la etiqueta de activación "art deco poster" al pie de foto habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image |
| Parametros totales | 2,5 millones (LoRA, rango 16); modelo base de 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; resolución de salida 32×32) |
| Tipos de cuantizacion | fp32 y bf16 (safetensors); cuantizaciones del modelo base no disponibles |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (art-deco-poster.safetensors, art-deco-poster.bf16.safetensors) |

## Arquitectura y entrenamiento

El LoRA aplica rango 16 sobre todas las capas lineales de atención y MLP del modelo base, además de las capas de píxel. Se entrenó con AdamW a una tasa de 2e-4, batch de 16, durante 1.500 pasos y con mirroring activado. La mitad de cada lote corresponde al conjunto previo (prior set): los sprites planos del modelo base sin la etiqueta de activación, lo que preserva el comportamiento original cuando el trigger no está presente.

Los datos de entrenamiento se generaron a partir de los propios sprites del modelo base, redibujados por un modelo de imagen (Krea 2 con su LoRA de pixel art) mediante image-to-image a fuerza 0,9 y con prompts de cartel de viaje art déco de los años 30. Cada sprite recibió una combinación aleatoria de elementos de fondo (sunburst dorado, transatlántico, skyline escalonado, palmeras) y se volvió a leer a 32×32. Un décimo de los pares se reservó para validación y ningún sujeto de las imágenes aparece en el conjunto. El guardado de 750 pasos solo llenaba el tile a fuerza 1,0; el de 1.500 pasos llena la mayoría de tiles desde 0,75 y se eligió como versión final.

## Capacidades

- Generación de sprites de pixel art de 32×32 píxeles con escena de fondo completa (tile opaco) al aplicar la etiqueta "art deco poster" con fuerza 0,75 a 1,0.
- Preservación del sujeto: mantiene centrado, tamaño y colores del sprite original delante de la escena del cartel.
- Fondos variados según el sujeto: degradados de atardecer, siluetas de palmeras, skylines escalonados, montañas y bahías en pocos colores planos cálidos.
- Margen crema fino en algunos tiles, simulando el borde de un cartel impreso.
- Comportamiento condicional por etiqueta: sin el trigger, los sprites permanecen transparentes y cercanos al modelo base.
- Compatibilidad con el modelo base Solstice 62M (release d62-1211, Regular) y con las variantes Turbo, donde el efecto puede ser más intenso y conviene reducir la fuerza.
- Carga en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Casos de uso

- Generación de tarjetas de escena para videojuegos: usar el LoRA a fuerza 1,0 para crear tiles opacos de 32×32 con fondo de cartel art déco que sirvan como cartas de escena o iconos con fondo, en lugar de sprites recortados.
- Prototipado de estética retro en productos editoriales: aplicar el trigger sobre descripciones de objetos para obtener miniaturas coherentes con un estilo de cartel de viaje de los años 30 en una sola paleta.
- Ilustración de avatares y criaturas: mantener el sujeto centrado con sus colores originales mientras se añade un fondo temático, útil para fichas de personajes o bestiarios.
- Integración en pipelines de ComfyUI: encadenar el LoRA con el nodo de Pixel Art Nodes para generar lotes de sprites estilizados de forma reproducible con una semilla fija.
- Experimentación en investigación de adaptadores: el LoRA sirve como caso de estudio de entrenamiento con conjunto previo (prior set) al 50 % para evitar deriva del modelo base.
- Generación de fondos temáticos para prototipos de interfaz: los tiles opacos con degradado y skyline funcionan como fondos de icono o cabeceras en resoluciones pixeladas.
- Comparación de estilos: combinado con otros LoRA de la misma familia (art nouveau, crime poster, postage stamp) permite evaluar variaciones estilísticas sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el codificador de texto Solstice Prism 60M (--text-encoder prism-60m); el codificador por defecto está restringido (gated) y no se especifica su requisito.
- GPU recomendadas: no disponible; por el tamaño del modelo base (62M) y del LoRA (2,5M), cualquier GPU consumer con al menos 2 GB de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, con el codificador Prism 60M en el rango de 1,0 a 1,4 GB.
- Opciones de despliegue: script generate.py del repositorio de Solstice 62M, ComfyUI mediante Pixel Art Nodes, y carga directa de los safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Art Deco Poster LoRA | 2,5M (LoRA) sobre base 62M | 32×32 px | Apache 2.0 | Hugging Face (ThalisAI) |
| Solstice Art Nouveau LoRA | no disponible | 32×32 px | no disponible | Hugging Face (ThalisAI) |
| Solstice Crime Poster LoRA | no disponible | 32×32 px | no disponible | Hugging Face (ThalisAI) |
| Solstice Postage Stamp LoRA | no disponible | 32×32 px | no disponible | Hugging Face (ThalisAI) |

Los tres adaptadores comparables pertenecen a la misma familia de LoRA de estilo para Solstice 62M y comparten base y formato; las diferencias están en la estética resultante (art nouveau con tarjeta crema y borde pastel, crime poster con disco solar naranja y luz de contorno, postage stamp con borde perforado). No se dispone de datos de parámetros ni de rendimiento para ellos en la información proporcionada.

## Limitaciones y advertencias

- A fuerza 0,5 no aparece la escena; se recomienda usar 0,75 o más y 1,0 para escena completa en todos los sujetos.
- El sprite resultante es un tile opaco: no hay fondo transparente a 0,75 o superior, por lo que no sirve como sprite recortado.
- En las variantes Turbo el efecto puede sobrepasarse; hay que reducir la fuerza.
- El LoRA solo encaja con los pesos del release d62-1211 del modelo base.
- El codificador de texto por defecto está restringido (gated); para evitar la descarga restringida hay que usar --text-encoder prism-60m.
- Las notas de comportamiento se basan en las semillas 42 y 43; la variabilidad en otras semillas no está documentada.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso de cambios de la licencia.
- Idiomas soportados no documentados; los ejemplos de prompt están en inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-art-deco-poster-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=art-deco-poster
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- LoRA art nouveau: https://huggingface.co/ThalisAI/solstice-art-nouveau-lora
- LoRA crime poster: https://huggingface.co/ThalisAI/solstice-crime-poster-lora
- LoRA postage stamp: https://huggingface.co/ThalisAI/solstice-postage-stamp-lora
- LoRA pokemon: https://huggingface.co/ThalisAI/solstice-pokemon-lora
- LoRA 2B: https://huggingface.co/ThalisAI/solstice-2b-lora
