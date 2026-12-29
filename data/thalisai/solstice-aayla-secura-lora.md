# ThalisAI/solstice-aayla-secura-lora

## Resumen

Solstice Aayla Secura LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de arte pixelado, desarrollado por ThalisAI sobre el modelo base Solstice 62M Pixel Art. Añade al modelo base la capacidad de generar sprites y retratos coherentes del personaje Aayla Secura (piel azul, dos colas largas en la cabeza y diadema de cuero marrón) en formato pixel art de 32×32 píxeles.

El adaptador se distribuye como un único fichero safetensors que se carga junto al modelo base de 62 millones de parámetros, y funciona tanto con el modo de muestreo Regular como con Turbo. Incluye varias combinaciones de vestuario descritas por prompt, vistas frontales y traseras, y proporciones de juego o de película.

Es relevante por su enfoque de entrenamiento: uso de datos sintéticos generados con Krea 2, preservación previa del 50 % para limitar el arrastre (drift) sobre prompts no relacionados, y reducción de rango de 16 a 4 para minimizar el tamaño del adaptador. La licencia Apache 2.0 cubre los pesos del adaptador, pero no los derechos sobre el personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre el modelo base de difusion Solstice 62M Pixel Art |
| Parametros totales | No disponible (adaptador de rango 4; se entrena en rango 16 y se reduce) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tarea de text-to-image) |
| Tipos de cuantizacion | fp32 (`aayla-secura.safetensors`) y bf16 (`aayla-secura.bf16.safetensors`, la mitad de tamano) |
| Idiomas soportados | No disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre las capas de atención y MLP (`all` blocks) del modelo base Solstice 62M Pixel Art. Se entrenó con rango y alpha 16, con preservación previa del 50 % (cada batch incluía dibujos del propio modelo base de las leyendas de entrenamiento sin el nombre del personaje), optimizador AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento, después constante), batch de 16 y espejado activado. Posteriormente se redujo a rango 4 con el comando `reduce` del entrenador de publicación, manteniendo una hoja de semilla fijada que coincide visualmente con el fichero de rango 16.

Los datos de entrenamiento son sprites sintéticos de Krea 2 (cuerpo completo y retratos), con aproximadamente uno de cada diez reservado para validación. Se publicó el paso 3.000 de una ejecución de 5.000, elegido visualmente sobre hojas de semilla fijadas. La pérdida de validación pasó de 0,1705 (modelo base) a 0,1039 con el guardado publicado. Sobre 256 sprites ordinarios no vistos generados por el modelo base de 1.0 sin el disparador, la pérdida cambió un +3,7 % respecto al base (aceptable: por debajo del 5 %); esta métrica mide deriva, no parecido.

## Capacidades

- Generacion de sprites pixel art a 32×32 de un personaje concreto (Aayla Secura) en cuerpo completo y retrato.
- Control de vestuario mediante prompt: brown outfit, blue bodysuit, cream robe, tan coat, light blue bodysuit y combinaciones con botas; generaliza a vestuarios no vistos como un impermeable amarillo.
- Control de proporciones mediante prompt: `game proportions` (cabeza más grande, cuerpo más corto), `film proportions` (figura más alta) y sin modificador para retratos.
- Vistas frontales y traseras; en las traseras las colas de la cabeza cuelgan sobre la espalda.
- Funciona en modo Regular y en modo Turbo sin cambios.
- Preservación de rasgos: piel azul, dos colas largas y diadema marrón en todas las combinaciones de vestuario.
- Compatible con el nodo LoRA de Pixel Art Nodes (ComfyUI) y con el script `generate.py` del modelo base.
- No dispone de tool calling, agentes, visión de entrada ni audio; es exclusivamente text-to-image.

## Casos de uso

- Generación de sprites para juegos 2D: el adaptador produce vistas frontales y traseras a 32×32 de un personaje con vestuario variable, listas para integrar como assets en motores como Godot o Unity.
- Retratos para interfaces y diálogos: la variante de retrato permite generar bustos del personaje coherentes con el resto del set, útil para cuadros de diálogo o fichas de personaje.
- Prototipado rápido de personajes con LoRA personalizados: permite evaluar un flujo de trabajo text-to-image con adaptadores de personaje de bajo rango antes de entrenar un LoRA propio.
- Creación de hojas de personaje consistentes: con semilla fijada y prompt estructurado se obtienen combinaciones de vestuario en cinco vistas por columna, útiles como referencia visual para artistas.
- Pipeline de assets en ComfyUI: integrando el nodo LoRA de Pixel Art Nodes, se puede automatizar la generación por lotes de sprites con distintos vestuarios y semillas en un flujo de trabajo reproducible.
- Docencia y experimentación en fine-tuning: el repositorio documenta configuraciones, métricas de pérdida y preservación previa, lo que lo convierte en material didáctico sobre ajuste de LoRA en modelos de difusión pequeños.
- Exploración de prompts y embeddings: enlaza con un atlas de embeddings y un atlas de LoRA para inspeccionar cómo responde el adaptador a distintos prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. La model card solo proporciona métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Guardado publicado | 3.000 pasos de una ejecución de 5.000 pasos |
| Tamano LoRA | Rango 4 (entrenado en rango 16, alpha 16, después reducido) |
| Tasa de aprendizaje, batch | 2e-4, batch 16 |
| Imagenes de preservación previa | 0,5 de cada batch (dibujos del modelo base sin el nombre) |
| Perdida de validacion | 0,1705 en el base, 0,1039 con el guardado publicado (sprites mantenidos fuera de este set) |
| Deriva sin el disparador | +3,7 % en 256 sprites ordinarios no vistos generados por el base 1.0, semilla 1234 |

## Requisitos de hardware

- VRAM estimada: no se dispone de cifras concretas; al ser un adaptador LoRA sobre un modelo base de 62 millones de parámetros, la huella es reducida y el cuello de botella será el modelo base, no el adaptador.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabida en GPU de consumo: probablemente sí, por el tamaño del adaptador (rango 4) y del modelo base (62M), pero no se aportan mediciones que lo confirmen.
- Opciones de despliegue: nodo LoRA en Pixel Art Nodes para ComfyUI, o el script `generate.py` del repositorio del modelo base con el parámetro `--lora`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un pipeline text-to-image de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores LoRA comparables de personajes para modelos de pixel art en los datos proporcionados.

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Aayla Secura LoRA (este) | Adaptador rango 4 sobre base de 62M | 32×32 sprites y retratos | Apache 2.0 | Hugging Face |
| Modelo base Solstice 62M Pixel Art | 62M | 32×32 pixel art | No disponible en esta ficha | Hugging Face |
| Alternativas equivalentes | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Aayla Secura es un personaje de Star Wars. El repositorio no está afiliado ni respaldado por Lucasfilm ni Disney, y la licencia Apache 2.0 de los pesos no otorga derechos sobre el personaje, su nombre o su semejanza.
- Restricciones para uso comercial: la model card advierte de revisar las normas aplicables antes de cualquier uso comercial, especialmente por los derechos sobre el personaje. Las licencias de Krea 2 y del LoRA de pixel art aplican de forma separada a esas herramientas.
- Los retratos salen más pálidos, más cerca de un gris azulado, que los sprites de cuerpo completo.
- En prompts no relacionados sin el nombre del personaje se observa cierta deriva: el modelo base mantiene al caballero y al mago cercanos al original, pero el caballero pierde su penacho rojo.
- El adaptador se entrenó con datos sintéticos generados por Krea 2 y adaptadores comunitarios de personajes; no se incluye ninguna imagen de juego ni fotograma de película.
- No se distribuyen pesos de otros adaptadores mezclados, pero la coherencia visual con el modelo base depende de su versión (1.0) y configuración.
- El tamaño del repositorio aparece como 0.0 GB en los metadatos; el fichero publicado corresponde a rango 4 y no al rango 16 original.
- No hay datos de idiomas soportados; los ejemplos de prompt están en inglés y el disparador es la palabra `Aayla` al inicio del prompt.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-aayla-secura-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=aayla-secura
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Licencia: https://huggingface.co/ThalisAI/solstice-aayla-secura-lora/blob/main/LICENSE
