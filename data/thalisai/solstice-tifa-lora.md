# ThalisAI/solstice-tifa-lora

## Resumen
Solstice Tifa LoRA es un adaptador LoRA de bajo rango para generación de imágenes de texto (text-to-image) desarrollado por ThalisAI sobre el modelo base Solstice 62M en su versión de pixel art. Su función es incorporar el personaje Tifa Lockhart, de Final Fantasy VII, para generar sprites de 32×32 píxeles en distintas poses, vistas y vestuarios. El adaptador se integra en los pipelines de inferencia del modelo base mediante archivos safetensors y se combina con codificadores de texto como Prism 60M, Prism 140M o T5Gemma 2B.

El modelo resulta relevante ahora porque demuestra cómo adaptar con pocos parámetros (2,41M) un modelo difusor compacto de 62M al estilo pixel art, manteniendo coherencia de personaje y control de proporciones mediante palabras clave del prompt. Su licencia Apache 2.0 y su formato estándar facilitan su uso en herramientas de escritorio y nodos de ComfyUI, con un coste de almacenamiento reducido (0,1 GB el repositorio completo).

No se dispone de información sobre el número de pasos de entrenamiento, dataset completo ni resultados de benchmarks en la documentación proporcionada, por lo que los apartados correspondientes reflejan esta ausencia de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de bajo rango (rank 16) sobre Solstice 62M (modelo base text-to-image) |
| Parametros totales | 2,41M (adaptador LoRA); modelo base 62M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos del LoRA); derechos del personaje sujetos a la sección Sources and rights |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento
El adaptador es un LoRA con rango 16 y 2,41 millones de parámetros, diseñado para insertarse sobre las capas del modelo base Solstice 62M, concretamente sobre la versión d62-1224 (1.0) Regular y Turbo, y también sobre la beta d62-1211 mediante archivos separados en la carpeta correspondiente. La documentación indica que fue entrenado sobre sprites sintéticos y que es compatible con tres codificadores de texto distintos: Prism 60M, Prism 140M y T5Gemma 2B. No se especifican el número de tokens de entrenamiento, la composición del dataset más allá de la generación sintética, ni si se emplearon técnicas de refinamiento como RLHF o DPO.

La innovación técnica relevante es el uso de palabras clave de control de proporciones en el prompt: "game proportions" produce cabezas grandes y cuerpos cortos propios de sprites clásicos, mientras que "film proportions" genera figuras estilizadas de unos siete cabezas de altura. La documentación también advierte de que el adaptador funciona con fuerza 1.0 por defecto y puede requerir reducir la intensidad en los modelos Turbo si el efecto resulta excesivo.

## Capacidades
- Generación de imágenes de texto a imagen de sprites pixel art de 32×32 píxeles con el personaje Tifa Lockhart.
- Control de vestuario, pose, encuadre y vista mediante descripción en lenguaje natural.
- Control de proporciones mediante las palabras clave "game proportions" y "film proportions".
- Generación de retratos de medio cuerpo (head-and-shoulders) sin palabra clave de proporciones, ya que fueron entrenados sin ella.
- Compatibilidad con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B.
- No se describen capacidades de tool calling, razonamiento multi-paso, agentes ni multilingüismo más allá de la cobertura inherente del codificador de texto.
- No se indican capacidades de visión, audio ni modo de pensamiento.

## Casos de uso
- Creación de sprites para juegos indie: el LoRA permite obtener en segundos un sprite de Tifa en pose frontal, trasera o lateral con vestuario concreto, integrable directamente en motores de juego con resolución 32×32.
- Generación de hojas de personaje (character sheets): combinando prompts de distintas poses y vestuarios se obtienen conjuntos consistentes de vistas para documentación o prototipado.
- Prototipado rápido de assets pixel art para demos o maquetas de videojuegos: la inferencia en 20 pasos con Prism 60M y el modelo Turbo permite iterar con coste computacional mínimo en equipos de escritorio.
- Integración en pipelines de ComfyUI: mediante el nodo de LoRA de Pixel Art Nodes es posible insertar el adaptador en flujos ya existentes de generación de imagen para incorporar el personaje junto a otros LoRA y elementos de escena.
- Experimentación en investigación sobre LoRA de bajo rango: el tamaño reducido del adaptador (2,41M parámetros) y la existencia de un LoRA Atlas facilitan el estudio comparativo de adaptaciones sobre un modelo base pequeño.
- Generación de variantes de vestuario personalizadas: la documentación incluye ejemplos con vestuarios específicos como el top blanco con tirantes negros, la chaqueta de cuero, el vestido azul violáceo o el qipao negro, útiles para campañas de concept art temáticas.
- Exploración de embeddings de prompts: el Embedding Atlas referenciado en la model card permite analizar cómo distintas descripciones de personaje afectan a la salida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (62M) y del LoRA (2,41M), es esperable un consumo muy reducido, apto para GPU de gama media y consumer, aunque la documentación no proporciona cifras concretas.
- GPU recomendadas: no disponible; el modelo base de 62M sugiere que puede ejecutarse en GPUs consumer estándar (RTX 3060, RTX 4090, entre otras), pero no se confirma en la documentación.
- Ejecución en consumer GPU: presumiblemente sí, dado el tamaño reducido del modelo base y del adaptador, aunque no se ofrecen datos verificados.
- Opciones de despliegue: script `generate.py` incluido en el repositorio del modelo base Solstice 62M; integración en ComfyUI mediante Pixel Art Nodes; versión Turbo en 20 pasos con Prism 60M y versión Regular con T5Gemma 2B (requiere acceso al codificador de texto con verificación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables de la misma categoría (LoRA de personaje para pixel art sobre modelos difusores compactos) en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Tifa LoRA (ThalisAI) | 2,41M (LoRA); base 62M | no disponible | no disponible | Apache 2.0 | Hugging Face, ComfyUI |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos, pero, al igual que otros modelos text-to-image, la representación del personaje puede verse afectada por los datos sintéticos empleados para el entrenamiento.
- Riesgo de alucinación visual: no aplica como tal, pero el modelo puede generar variaciones del personaje que no se correspondan con la descripción del prompt, especialmente en poses o encuadres poco representados en los datos de entrenamiento.
- Restricciones de idioma: la documentación no especifica idiomas soportados; el rendimiento de los prompts puede depender del codificador de texto empleado (Prism o T5Gemma).
- Restricciones de licencia para uso comercial: los pesos del LoRA están bajo Apache 2.0, pero la model card remite a la sección Sources and rights para los derechos sobre el personaje Tifa Lockhart, que pertenece a Square Enix y puede restringir el uso comercial.
- Compatibilidad de versiones: los archivos del LoRA son específicos para la versión d62-1224 (1.0) del modelo base; los archivos de la beta d62-1211 no son intercambiables y están en una carpeta distinta.
- Intensidad del LoRA: en los modelos Turbo puede requerir reducir la fuerza por debajo de 1.0 si el efecto es demasiado marcado.
- Requisito de acceso: el codificador de texto T5Gemma 2B es una descarga con verificación (gated), lo que condiciona la reproducibilidad del modo de máxima calidad.

## Enlaces
- Repositorio del LoRA: https://huggingface.co/ThalisAI/solstice-tifa-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=tifa
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
