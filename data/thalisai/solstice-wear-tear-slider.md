# ThalisAI/solstice-wear-tear-slider

## Resumen

Solstice Wear and Tear Slider es un adaptador LoRA para generación de imágenes pixel art que se aplica sobre el modelo base Solstice 62M (release d62-1224, versión 1.0, modelo profesor/regular). Lo desarrolla ThalisAI (thalismind) y su función es actuar como un "slider" continuo de desgaste: a mayor fuerza positiva, los objetos generados acumulan muescas, abolladuras, golpes y bordes rotos que modifican la silueta del sprite, con un contorno oscuro en los bordes expuestos.

Es relevante porque introduce control granular de atributos sin palabra de activación: la fuerza del adaptador es el único mando, y con fuerza 0 el resultado es el modelo base píxel a píxel. El adaptador tiene rango 16 y 2,5 millones de parámetros en fp32 (hay también una versión bf16), y se entrenó con 464 pares de sprites de 116 objetos fabricados (herramientas, muebles, vehículos, armaduras y edificios), cada uno con cuatro variantes de daño generadas mediante edición procedural.

Su interés práctico reside en que el daño afecta a la silueta (no solo a la textura, a diferencia de un slider de suciedad), lo que permite producir variantes envejecidas de assets pixel art de forma reproducible manteniendo la semilla. La licencia es Apache 2.0 y está pensado para usarse conjuntamente con el pipeline de generación de Solstice 62M o con los Pixel Art Nodes de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base de difusion text-to-image; rango 16 aplicado a todas las capas lineales de atencion y MLP, mas las capas de pixeles |
| Parametros totales | 2,5 M (solo el adaptador LoRA; los parametros del modelo base Solstice 62M no se detallan en la informacion disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | no especificados; pesos del adaptador en fp32 y bf16 |
| Idiomas soportados | no disponibles (prompts en ingles en los ejemplos del autor) |
| Licencia | Apache License 2.0 |
| Formato de pesos | safetensors (`wear-tear-slider.safetensors` en fp32 y `wear-tear-slider.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atención y MLP del modelo base, además de las capas de píxeles. Se entrenó con AdamW a 2e-4, batch 16, con el guardado en el paso 750 de una ejecución de 2.500 pasos, con mirroring activado y sin conjunto de prioridad (por construcción, la fuerza 0 equivale al modelo base). El adaptador se entrenó en los dos extremos simultáneamente: los sprites desgastados con el adaptador a +1 y los sprites sin dañar a -1, la mitad de cada batch respectivamente, emparejados por sujeto con el mismo ruido.

Los datos son sprites del propio modelo base de 116 objetos fabricados (objetos, herramientas, muebles, vehículos, armaduras y edificios), redibujados por la versión 1.0 del modelo base (d62-1224) a partir de los mismos prompts y semillas, y dañados de cuatro maneras mediante edición procedural: muescas, abolladuras y golpes cortados del borde y, en algunos casos, la ausencia de una pieza, con los bordes expuestos re-delineados en el color de contorno del propio sprite y sin añadir partes nuevas. El conjunto total son 464 pares bajo el prompt sin prefijo especial, con 48 sprites reservados para validación; ninguno de los 16 objetos mostrados en las imágenes de ejemplo pertenece al conjunto de entrenamiento.

## Capacidades

- Edición controlada de atributos en pixel art: incrementa la fuerza para añadir muescas, abolladuras, golpes y bordes roturados que alteran la silueta del sprite, manteniendo el contorno oscuro en los bordes expuestos.
- Control continuo sin palabra de activación: la intensidad del adaptador (de 0 a +1,5, con +1 como opción limpia) es el único mando; cualquier fuerza distinta de cero afecta a todos los prompts.
- Reproducibilidad por semilla: con la misma semilla, un sprite se puede recorrer a lo largo del slider para obtener variantes consistentes.
- Funciona sobre objetos fabricados: se entrenó con objetos, herramientas, muebles, vehículos, armaduras y edificios.
- Compatibilidad con ComfyUI mediante el nodo LoRA de Pixel Art Nodes, que admite fuerzas de -8 a 8.
- Generación text-to-image pixel art (a 32 px, con el prefijo `pixel art, 32px, ` que añade `generate.py`).
- En el lado negativo el adaptador permanece cerca del modelo base (entrenado contra sprites sin dañar).
- No se documentan capacidades de tool calling, agentes, visión ni audio (es un adaptador de difusion text-to-image).

## Casos de uso

- Generación de assets envejecidos para juegos pixel art: aplicar el adaptador con fuerza entre +0,5 y +1,5 a sprites de espadas, hachas, cubos o armaduras para obtener variantes desgastadas listas para una hoja de sprites, manteniendo la semilla para comparar niveles de daño.
- Sistemas de progresión de daño en un videojuego: generar el mismo objeto a fuerza 0, +0,5, +1 y +1,5 para construir una secuencia de estados visuales (intacto, ligeramente usado, dañado, muy dañado) sin rehacer los prompts.
- Pipeline de generación por lotes en CI: invocar `generate.py` con `--lora` y `--lora-strength` fijados para producir de forma determinista conjuntos de sprites con distintos grados de desgaste a partir de un catálogo de prompts.
- Trabajo en ComfyUI para artistas de pixel art: cargar el archivo en `models/loras` y ajustar la fuerza del nodo LoRA de Pixel Art Nodes entre 0,0 y 1,5 para reelaborar sprites existentes de forma iterativa.
- Prototipado rápido de escenarios post-apocalípticos o de ruinas: combinar el slider de desgaste con prompts de edificios o vehículos para poblar escenas con elementos deteriorados.
- Variantes temáticas de un mismo asset: usar el desgaste para diferenciar versiones de un objeto entre facciones o zonas del juego (por ejemplo, objetos bien conservados con fuerza 0 frente a objetos reparados con +1), con la misma base y semilla.
- Exploración en los atlas del ecosistema Solstice: revisar los pesos del LoRA en el LoRA Atlas y los embeddings en el Embedding Atlas para comparar el efecto del adaptador con otros sliders del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor aporta, en su lugar, tablas cualitativas de fuerza validadas con hojas de 16 objetos fabricados en dos semillas (42 y 43), de -1,5 a +2:

| Fuerza | Resultado |
|---|---|
| -1,5 | Cerca del modelo base |
| 0 | Modelo base, píxel a píxel |
| +0,5 | Ligero |
| +1 | Muescas y arañazos en los bordes (borde de cubo, hoja de hacha, filo de espada) |
| +1,5 | Muescas, abolladuras y bordes rotos claros, con píxeles sueltos dispersos alrededor del sprite |
| +2 | No recomendado: los bordes se rompen en moteado y escombros sueltos |

## Requisitos de hardware

- No se especifican requisitos de VRAM en la información disponible.
- El adaptador en sí ocupa muy poco: 2,5 M de parámetros en fp32 (la versión bf16 mide la mitad), por lo que su coste de memoria adicional es mínimo frente al modelo base.
- El requisito real lo marca el modelo base Solstice 62M (62 M de parámetros según su nombre) y el codificador de texto: el README indica que el codificador por defecto está restringido (gated) y que se puede sustituir por `prism-60m` (Solstice Prism 60M) para evitar la descarga restringida.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible (no se publican medidas con RTX 4090 u otras).
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M con `--lora` y `--lora-strength`; ComfyUI con Pixel Art Nodes (`models/loras`, fuerza 0,0 a 1,5).
- Latencia y throughput: no disponible.
- Nota: los archivos de esta versión solo son compatibles con los pesos d62-1224 (1.0); los de `d62-1211/` encajan con la beta. La compatibilidad con modelos turbo no se comprobó con la versión 1.0.

## Comparativa con modelos similares

No se dispone de comparativa detallada con adaptadores equivalentes en la información proporcionada; la única referencia del ecosistema es el resto de LoRAs de Solstice 62M (se menciona un slider de suciedad que no altera la forma, frente a este, que sí cambia la silueta).

| Modelo | Parámetros | Contexto / formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Wear and Tear Slider (LoRA sobre Solstice 62M) | LoRA de 2,5 M, rango 16 | text-to-image, safetensors fp32/bf16 | Validado cualitativamente en 16 objetos, semillas 42 y 43 | Apache 2.0 | Hugging Face y ComfyUI |
| Slider de suciedad de Solstice 62M (mencionado en el README) | no disponible | text-to-image | No altera la forma, solo la textura | no disponible | En el ecosistema de LoRAs de Solstice 62M |
| Alternativas genéricas de LoRA pixel art | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El lado negativo del slider hace poco: incluso a -1,5 el resultado permanece cerca del modelo base, porque el adaptador se entrenó contra sprites sin dañar.
- A +1,5 el daño es claro pero cada sprite desprende algunos píxeles sueltos; hay que limpiarlos si se necesita un borde limpio.
- A +2 los bordes se rompen en moteado y escombros sueltos; no se recomienda su uso.
- Se producen pequeños desplazamientos de color: la tetera blanca adquiere un patrón azul (en ambos lados) y, desde +1,5, los objetos oscuros y rojos (la sartén, el libro) se oscurecen.
- El adaptador se entrenó con objetos fabricados (objetos, herramientas, muebles, vehículos, armaduras, edificios); no se comprobaron personas ni animales.
- No hay palabra de activación: cualquier fuerza distinta de cero modifica todos los prompts, por lo que conviene cargarlo solo mientras se desee el efecto.
- No se comprobó con modelos turbo con el archivo 1.0.
- Los pesos solo son compatibles con Solstice 62M d62-1224 (1.0); los de la beta, d62-1211, están en `d62-1211/`.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codificador de texto por defecto tienen sus propias condiciones (el codificador está restringido, gated).
- No se publican benchmarks cuantitativos ni datos de sesgo; el modelo es un adaptador de difusion text-to-image, por lo que es susceptible de alucinación visual (objetos mal formados) y de reproducir sesgos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-wear-tear-slider
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/ThalisAI/solstice-wear-tear-slider-dataset
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=wear-tear
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRAs de Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
