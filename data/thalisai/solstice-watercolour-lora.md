# ThalisAI/solstice-watercolour-lora

## Resumen

Solstice Watercolour LoRA es un adaptador de estilo (LoRA) de rango 4 y 0,63M de parámetros desarrollado por ThalisAI para el modelo de generación de imágenes Solstice 62M. Su función es transformar el estilo visual de salida del modelo base, sustituyendo el característico contorno negro y los rellenos planos del estilo pixel art por aguadas de acuarela suaves, irregulares y con papel visible a través de la pintura. Se activa anteponiendo la palabra `watercolour` al caption, sin necesidad de modificar el resto del prompt.

El adaptador es relevante porque demuestra que un modelo de texto a imagen de tan solo 62M de parámetros puede admitir adaptadores de estilo de bajo rango entrenados con datos sintéticos generados por un modelo de imagen externo (Krea 2), lo que permite disponer de variantes estilísticas con muy poco coste computacional y de almacenamiento (0,63M de parámetros en fp32, o la mitad en bf16). La versión publicada es la d62-1224 (28 de diciembre de 2026), compatible con los pesos 1.0 de Solstice 62M; existe una versión beta previa en el directorio `d62-1211/` para la release anterior.

Es un adaptador de nicho, orientado a la generación de sprites de 32 píxeles con estética de acuarela, y su uso está restringido a la arquitectura y los pesos concretos del modelo base indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión Solstice 62M (`solstice-62m-pixel-art`) |
| Parametros totales | 0,63M (rango 4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto a imagen; no se especifica longitud de prompt máxima) |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible (los captions de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`watercolour.safetensors` en fp32; `watercolour.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de rango 4 con 0,63M de parámetros que se aplica sobre el modelo base Solstice 62M en su release d62-1224 (1.0), en la variante Regular. También funciona sobre la variante Turbo de 20 pasos cuando se empareja con el codificador de texto Prism 60M (`solstice-prism-60m-t5gemma2b`), aunque en ese caso el efecto es más suave y se recomienda usar fuerza 1.0, ya que a 0.5 y 0.75 muchos sujetos conservan un contorno oscuro fino. Los archivos de esta versión solo son compatibles con los pesos d62-1224; la versión beta para d62-1211 está en el subdirectorio `d62-1211/`.

Los datos de entrenamiento proceden de los propios sprites del modelo base, redibujados en acuarela por un modelo de imagen externo: cada sprite del conjunto de priors público de la versión 1.0 (`ThalisAI/solstice-prior-d62-1224-dataset`, generado por d62-1224) se amplió y se redibujó con Krea 2 usando el LoRA de pixel art del propio autor, en modo imagen a imagen con fuerza 0,8 y guiado por su caption. Se descartaron manualmente los redibujados que perdían o alteraban el sujeto (según la model card, ninguno). La versión publicada corresponde al guardado en el paso 4.000 sobre el conjunto de datos previo. La model card no indica el número de tokens, el uso de RLHF/DPO ni detalles del optimizador, la tasa de aprendizaje o el número total de pasos de entrenamiento más allá de esa referencia al paso 4.000.

## Capacidades

- Aplicación de un estilo de acuarela suelta sobre los sprites generados por Solstice 62M: aguadas suaves e irregulares, papel claro visible y eliminación del contorno negro.
- Control de intensidad del estilo mediante el parámetro `--lora-strength`: entre 0.75 y 1.0 se obtiene el estilo completo; a 0.5 la mayoría de sujetos ya pierden el contorno negro, aunque algunos lo conservan parcialmente (bota, arquero).
- Activación mediante la palabra clave `watercolour` antepuesta al caption; sin la palabra clave, el modelo base mantiene sus contornos y colores, con posibles cambios menores en detalles pequeños.
- Generación de sprites de 32 píxeles (el script `generate.py` añade automáticamente el prefijo `pixel art, 32px, `).
- Compatibilidad con la variante Regular d62-1224 y con Turbo de 20 pasos junto al codificador Prism 60M.
- Integración con ComfyUI mediante el nodo LoRA de `comfyui-pixel-art-nodes`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un adaptador de estilo puramente visual.

## Casos de uso

- Generación de assets para videojuegos con estética de acuarela: el adaptador permite producir sprites de 32 píxeles con aguadas suaves sin entrenar un modelo propio, usando una única línea de comando con el checkpoint `teacher.safetensors` y el flag `--lora-strength 1.0`. Apropiado porque el coste de inferencia se mantiene en el rango de 1.0 a 1.4 GB de VRAM usando Prism 60M como codificador de texto.
- Exploración rápida de variantes estilísticas en un pipeline de arte 2D: al ser un LoRA de rango 4 (0,63M de parámetros), se pueden mantener varios adaptadores de estilo intercambiables y comparar resultados con la misma semilla (la model card documenta 16 captions con seed 42 y una hoja adicional con seed 43).
- Prototipado de ilustraciones para documentación o material educativo: captions como `watercolour, green frog with a pale belly, sitting, front view` generan iconos legibles y con estilo pictórico sin necesidad de un modelo de difusión de gran tamaño.
- Integración en flujos de trabajo con ComfyUI: mediante el nodo LoRA de `comfyui-pixel-art-nodes`, el adaptador se inserta en un grafo existente de generación de pixel art y se ajusta la fuerza del estilo en tiempo de inferencia sin recargar pesos.
- Aumento de datos sintéticos para entrenamiento de clasificadores o detectores sobre sprites: permite generar el mismo conjunto de sujetos en dos estilos (pixel art con contorno y acuarela sin contorno) para evaluar la robustez de modelos de visión ante cambios de estilo.
- Demostraciones e investigación sobre adaptadores de bajo rango en modelos de difusión pequeños: el caso sirve para estudiar cómo un LoRA de 0,63M de parámetros modifica el estilo de un modelo de 62M entrenado con datos redibujados por un modelo externo de mayor capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe cualitativamente el efecto del adaptador (desaparición del contorno negro, aguadas irregulares, derivas de color en algunos sujetos como la silla de madera, la copa del árbol o el gato), pero no incluye métricas como FID, CLIP score ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada: entre 1.0 y 1.4 GB de GPU para inferencia cuando se usa el codificador de texto Prism 60M (`--text-encoder prism-60m`); con el codificador de texto por defecto, que está restringido (gated), la model card no indica el consumo de memoria. El adaptador en sí añade 0,63M de parámetros (unos 2,5 MB en fp32, la mitad en bf16).
- GPU recomendadas: no se especifican modelos concretos. Dado el rango de memoria indicado (1.0 a 1.4 GB), el modelo cabe en cualquier GPU de consumo con al menos 2 GB de VRAM.
- Cabe en GPU de consumo: sí, en el rango de 1.0 a 1.4 GB con Prism 60M, lo que incluye prácticamente cualquier GPU de gama media actual.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M (comando de ejemplo con `--lora`, `--lora-strength`, `--prompt`, `--seed` y `--output`); nodo LoRA de ComfyUI mediante `comfyui-pixel-art-nodes`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Estilo objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Watercolour LoRA (este) | 0,63M (LoRA rango 4) sobre 62M | No disponible; prefijo `pixel art, 32px, ` | Acuarela suelta, sin contorno | Apache 2.0 | Hugging Face (ThalisAI/solstice-watercolour-lora), 13 likes, 0 descargas |
| Solstice 62M base | 62M | No disponible; sprites de 32 px | Pixel art con contorno negro | No disponible en la información | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Otros LoRA de Solstice 62M (varios) | No disponible | No disponible | Varios estilos | No disponible | Índice en Hugging Face con `base_model:adapter:ThalisAI/solstice-62m-pixel-art`; explorables en el Solstice LoRA Atlas |
| Krea-2 Pixel-Art LoRAs | No disponible | No disponible | Pixel art | No disponible | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |

No se dispone de modelos comparables de otros autores en la información proporcionada. La comparación con otros LoRA de la misma familia es limitada porque la model card solo menciona su existencia y remite a un índice y a un atlas interactivo, sin ofrecer especificaciones de cada uno.

## Limitaciones y advertencias

- Deriva de color: algunos sujetos cambian de color con el adaptador activo. La silla de madera sale de un tono marrón rosado pálido, la copa del árbol recibe reflejos crema y el gato adquiere un naranja más brillante con hocico rosa. Además, el propio modelo base tiñe de azul algunos sujetos (silla en seed 43, tetera) solo por la palabra `watercolour`; si el color importa, conviene repetirlo en el caption.
- Aclaramiento global: a fuerza 1.0 los colores se vuelven más claros en general y las aguadas son más irregulares; la model card indica que los sujetos siguen siendo legibles, incluidos el caballero y el arquero, pero los detalles finos pueden perderse.
- Compatibilidad estricta de pesos: los archivos de esta versión solo funcionan con los pesos d62-1224 (1.0); los archivos de `d62-1211/` solo funcionan con la beta. Mezclarlos produce resultados incorrectos.
- Codificador de texto restringido: el codificador por defecto requiere aceptar una descarga con acceso restringido; la alternativa Prism 60M evita esa restricción a costa de un efecto de estilo más suave (se recomienda fuerza 1.0, y a 0.5 o 0.75 muchos sujetos conservan un contorno oscuro fino).
- Resolución y dominio limitados: el modelo está orientado a sprites de 32 píxeles con una vista frontal; no hay datos sobre su comportamiento en otras resoluciones, composiciones complejas o escenas con múltiples objetos.
- Idioma: los prompts de ejemplo están en inglés y no se documenta el soporte de otros idiomas.
- Sin métricas de calidad: no se han publicado benchmarks objetivos (FID, CLIP score, evaluaciones de alineación con el prompt), por lo que la evaluación del resultado es cualitativa y depende de inspección visual.
- Licencia: Apache 2.0 permite uso comercial del adaptador, pero no se especifica en la información disponible la licencia de los pesos del modelo base Solstice 62M ni del dataset de priors, que pueden imponer condiciones adicionales.
- Trazabilidad de los datos: el conjunto de entrenamiento se generó redibujando sprites con Krea 2 y el LoRA de pixel art del autor; los cambios de estilo dependen de la capacidad de ese modelo externo y de la selección manual de redibujados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-watercolour-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Dataset de priors d62-1224: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Repositorio del autor en GitHub: https://github.com/thalismind
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=watercolour
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
