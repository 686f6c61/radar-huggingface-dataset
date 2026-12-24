# ThalisAI/solstice-april-oneil-lora

## Resumen

Solstice April O'Neil LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de texto a imagen, publicado por ThalisAI sobre el modelo base ThalisAI/solstice-62m-pixel-art. Su propósito es especializar dicho modelo en la representación del personaje April O'Neil (de *Teenage Mutant Ninja Turtles*) en formato pixel art, con sprites de 32×32 píxeles y retratos, y con seis conjuntos de vestuario definidos mediante texto.

El adaptador se aplica sobre un modelo base de 62 millones de parámetros, una escala muy reducida que apunta a inferencia en hardware de consumo. El rango del LoRA es 16 y cubre las capas de atención y MLP, incluyendo los dos bloques de píxeles de 32×32. Según la model card, el entrenamiento se detuvo en el paso 5.000 de 10.000 y se entrenó con sprites sintéticos generados con Krea 2.

Es relevante ahora por dos motivos: demuestra el flujo completo de especialización de personajes sobre un modelo de pixel art de código abierto, y publica los pesos en safetensors bajo licencia Apache 2.0, aunque con una advertencia explícita sobre los derechos del personaje subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base de difusión de texto a imagen de 62M de parámetros; rango y alpha 16 |
| Parametros totales | No disponible de forma explícita; el adaptador se aplica sobre un modelo base de 62M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; se distribuyen pesos fp32 y bf16 |
| Idiomas soportados | No disponible (la tarea es texto a imagen; los prompts de la model card están en inglés) |
| Licencia | Apache 2.0 (solo sobre los pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango y alpha igual a 16 que se inyecta en las capas de atención y MLP del modelo base. La model card indica que cubre "all+pix", es decir, las capas habituales más los dos bloques de píxeles de 32×32. Se entrenó con un 50 % de preservación previa (prior preservation) para reducir la deriva del modelo base sobre prompts no relacionados con el personaje.

Los datos de entrenamiento son sprites sintéticos generados con Krea 2, junto con un conjunto de validación reservado. No se han incluido fotogramas de juego, imágenes de películas ni otras fuentes originales en el repositorio. El entrenamiento se detuvo en el paso 5.000 de 10.000. La model card reporta que, a fuerza 0.75, la pérdida sobre 256 sprites ordinarios sin el nombre del personaje cambió un +4,80 % respecto al modelo base; el propio autor aclara que esa métrica mide deriva y no parecido.

En la inferencia se recomienda una fuerza de 0.75 y escribir `April O'Neil` al principio del prompt. El modelo base admite dos modos, Regular y Turbo, y el mismo LoRA funciona con ambos. Se puede controlar la proporción con `game proportions` (cabeza más grande y cuerpo más corto) o `film proportions` (figura más alta), y omitir ambas para retratos.

## Capacidades

- Generación de sprites pixel art de 32×32 y retratos del personaje April O'Neil mediante prompts en texto.
- Producción de figuras de cuerpo completo en varias vistas (frontal, lateral, trasera) y poses.
- Seis conjuntos de vestuario controlables por texto: mono amarillo y botas blancas, gabardina beige, blazer verde, blusa blanca con falda lápiz, cazadora de cuero negra y vestido rojo de hombros desatados.
- Control de proporciones mediante etiquetas de prompt (`game proportions`, `film proportions`) y de encuadre (cuerpo completo, retrato de busto).
- Compatibilidad con los modos Regular y Turbo del modelo base.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión ni audio: la tarea es exclusivamente texto a imagen.

## Casos de uso

- Generación de sprites para videojuegos independientes: a 32×32 píxeles y con proporciones de juego, el adaptador permite obtener hojas de personaje consistentes para prototipos de juegos 2D sin trabajo de pixel art manual.
- Creación de retratos de busto para fichas de personaje o interfaces de juego: el prompt de retrato con el vestuario deseado produce imágenes coherentes con la estética del resto de sprites.
- Iteración de vestuario en un mismo personaje: los seis conjuntos documentados permiten generar variantes de atuendo sobre la misma base sin reentrenar, útil en narrativas o escenarios con cambios de ropa.
- Exploración de atención al personaje en un modelo pequeño: al tratarse de un LoRA de rango 16 sobre 62M, sirve como caso de estudio para investigar hasta qué punto un adaptador pequeño fija una identidad sin degradar el modelo base.
- Pruebas de pipelines de generación de pixel art en ComfyUI: el nodo LoRA de Pixel Art Nodes permite integrar el adaptador en flujos de nodos existentes y comparar Regular frente a Turbo.
- Evaluación comparativa de deriva: los pares de imágenes con y sin el nombre del personaje permiten medir empíricamente si el adaptador afecta a prompts no relacionados, útil para validar metodologías de entrenamiento con preservación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado es de pérdida durante el entrenamiento: a fuerza 0.75, la pérdida sobre 256 sprites ordinarios sin el nombre del personaje aumentó un +4,80 % respecto al modelo base, métrica que el autor califica de deriva y no de parecido.

## Requisitos de hardware

- El modelo base tiene 62M de parámetros, por lo que la inferencia debería caber con holgura en GPUs de consumo; no se publican cifras de VRAM.
- El repositorio ocupa 0,0 GB según los metadatos de Hugging Face; no se especifica el tamaño exacto de los pesos del adaptador.
- Se ofrecen dos ficheros de pesos, fp32 y bf16, siendo el segundo aproximadamente la mitad de tamaño.
- GPU recomendadas: no disponible. Por escala, cualquier GPU con soporte bf16 o fp32 y suficiente memoria para el modelo base de 62M sería candidata, pero no hay confirmación en la documentación.
- Opciones de despliegue documentadas: el nodo LoRA de Pixel Art Nodes para ComfyUI, y el script `generate.py` del repositorio del modelo base con las opciones `--lora` y `--lora-strength`.
- No se documentan vLLM, llama.cpp, Ollama ni TGI: el modelo es de difusión, no un LLM, y la model card solo menciona las dos rutas anteriores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Solstice April O'Neil LoRA | LoRA sobre difusión de texto a imagen | Adaptador rango 16 sobre base de 62M | No aplica | Apache 2.0 en el adaptador | Plantilla de personaje en pixel art; el personaje no está cubierto por la licencia |
| Solstice 62M Pixel Art | Modelo base de difusión de texto a imagen | 62M | No aplica | No disponible | Modelo sin especializar en personaje; es el punto de partida |
| Krea 2 (con Pixel Art LoRAs) | Difusión de texto a imagen | No disponible | No aplica | No disponible | Usado para generar los datos sintéticos; sus avisos de licencia aplican aparte |

No se dispone de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El personaje April O'Neil pertenece a *Teenage Mutant Ninja Turtles*; la licencia Apache 2.0 cubre únicamente los pesos del adaptador y no otorga derechos sobre el personaje, el nombre ni la imagen. El repositorio no está afiliado ni respaldado por Nickelodeon ni Paramount.
- Para uso comercial hay que revisar las reglas aplicables al personaje, además de las condiciones de Krea 2 y del pixel-art LoRA, que son independientes.
- El entrenamiento se interrumpió en el paso 5.000 de 10.000, por lo que la especialización del personaje está parcialmente entrenada.
- La métrica de deriva reportada (+4,80 % de pérdida en prompts sin el nombre) indica que el adaptador introduce cambios en prompts no relacionados; debe usarse a fuerza moderada (0.75 recomendado).
- La model card advierte de limitaciones concretas de control: el micrófono es más fácil de obtener que un gesto de saludo, y la vista trasera puede girar ligeramente hacia un lado.
- Los datos de entrenamiento son 100 % sintéticos, generados con Krea 2 y adaptadores de personaje de la comunidad, lo que puede introducir sesgos artísticos de esas herramientas.
- No hay resultados de benchmarks ni de calidad objetiva; la evaluación es cualitativa mediante hojas de muestra.
- No se documentan idiomas soportados ni calidad multilingüe de los prompts.

## Enlaces

- Repositorio del LoRA: https://huggingface.co/ThalisAI/solstice-april-oneil-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=april-oneil
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Licencia del adaptador: https://huggingface.co/ThalisAI/solstice-april-oneil-lora/blob/main/LICENSE
