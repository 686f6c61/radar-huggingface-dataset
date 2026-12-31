# ThalisAI/solstice-frozen-lora

## Resumen

Solstice Frozen LoRA es un adaptador LoRA de bajo rango para el modelo de generación de imágenes pixel art Solstice 62M, desarrollado por ThalisAI. Su función es añadir al modelo base dos disparadores de personaje independientes —`Elsa` y `Anna`— de modo que introducir cualquiera de esos nombres en el prompt genere un sprite de 32×32 con los rasgos característicos de cada personaje (cabello rubio pálido en Elsa, trenzas pelirrojas en Anna), mientras el resto del prompt controla vestuario, pose, encuadre y vista.

El adaptador ocupa un lugar relevante dentro del ecosistema Solstice porque demuestra control de personaje desacoplado del vestuario: los tests controlados del autor indican que ambos personajes se mantienen distintos sin sustitución cruzada consistente, y que prendas arbitrarias (abrigo rojo de invierno, impermeable amarillo) aparecen sin que los vestidos de entrenamiento se impongan. Es un LoRA pequeño (2,41 M de parámetros, rank 16, repo de 0,1 GB) compatible con tres codificadores de texto distintos, lo que facilita su integración en pipelines existentes.

La versión publicada es d62-1224 (30 de diciembre de 2026) para Solstice 62M 1.0, con licencia Apache 2.0 sobre los pesos; los derechos sobre los personajes se tratan por separado en la sección de fuentes del propio repositorio. El pipeline declarado es `text-to-image` y el formato de pesos es safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rank 16) sobre el modelo base Solstice 62M (text-to-image pixel art) |
| Parametros totales | 2,41 M (solo el adaptador LoRA); el modelo base tiene 62 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos en fp32 (`frozen.safetensors`) y bf16 (`frozen.bf16.safetensors`) |
| Idiomas soportados | No disponible (el prompt del ejemplo y los prompts de la model card estan en ingles) |
| Licencia | Apache 2.0 para los pesos (derechos de personaje tratados aparte en el repositorio) |
| Formato de pesos | safetensors (fp32 y bf16), misma convencion que los LoRA propios del release del modelo base |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 con 2,41 M de parámetros, aplicado sobre Solstice 62M, un modelo de difusión para generación de imágenes en formato pixel art. El LoRA se entrenó sobre sprites sintéticos que cubren a ambos personajes, y funciona con tres codificadores de texto distintos: Prism 60M, Prism 140M y T5Gemma 2B, lo que indica que el entrenamiento contempló los tres espacios de embeddings. La versión actual es d62-1224 (2026-12-30) y va asociada a las versiones d62-1224 (1.0) del modelo base; los archivos de la beta anterior (d62-1211) están en el subdirectorio `d62-1211/` y no son intercambiables.

El diseño técnico destaca por separar nombre y atributos: `Elsa` y `Anna` actúan como disparadores independientes que fijan identidad, mientras el prompt condiciona vestuario, acción, encuadre y dirección. El autor indica que el adaptador también funciona sobre los modelos Turbo del base, donde el efecto puede ser más intenso y conviene bajar la fuerza. El script `generate.py` del modelo base antecede automáticamente el prefijo `pixel art, 32px, ` al prompt.

## Capacidades

- Generación de sprites pixel art de 32×32 a partir de texto, con control de dos personajes mediante los disparadores `Elsa` y `Anna`.
- Disparadores independientes por personaje: se puede incluir uno o ambos; la model card indica hasta tres bloques de personaje por imagen.
- Control de vestuario, pose, encuadre y dirección mediante el prompt (vistas game front, game rear, film front, film rear, retrato y perfiles laterales en el showcase).
- Consistencia de identidad en tests controlados, sin sustitución cruzada consistente entre Elsa y Anna.
- Compatibilidad con tres codificadores de texto (Prism 60M, Prism 140M, T5Gemma 2B).
- Funcionamiento sobre los modelos Regular y Turbo del base, con sensibilidad a la fuerza del adaptador en Turbo.
- Integración en ComfyUI mediante el nodo LoRA del paquete Pixel Art Nodes.
- No dispone de soporte documentado de tool calling, agentes, visión de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generación de sprites para un juego 2D: con prompts del tipo `Elsa, wearing a red winter coat and brown boots, walking, side view facing right` se obtienen hojas de personaje en vistas frontal, trasera y retrato, listas para usar como assets de 32×32 sin trabajo de pixel art manual.
- Prototipado rápido de vestuario: el adaptador permite sustituir el vestuario de entrenamiento por prendas arbitrarias (abrigo rojo, impermeable amarillo) sin reentrenar, útil para iterar looks de personaje en fase de preproducción.
- Pipelines de contenido fan o de cosplay con estilo retro: los dos disparadores en un mismo adaptador permiten generar escenas con ambos personajes manteniendo su identidad, algo relevante cuando se quiere coherencia visual en series de imágenes.
- Automatización de hojas de assets en ComfyUI: el adaptador se carga con el nodo LoRA de Pixel Art Nodes, por lo que puede insertarse en flujos batch que generan variantes con seeds fijas (la model card usa seed 0 y seed 1 para distintas vistas).
- Comparativa y estudio de control de identidad en LoRA: al ser un adaptador de 2,41 M de parámetros con disparadores documentados y tests reportados, sirve como caso de referencia para investigar desacoplamiento de nombre y atributos en modelos pequeños.
- Integración en aplicaciones de generación de avatares o emojis pixelados: el tamaño de 32×32 y la vista de retrato documentada permiten producir iconos de personaje con prompts breves y un coste de inferencia bajo propio de un modelo de 62 M.
- Evaluación de transferencia entre codificadores: al funcionar con Prism 60M, Prism 140M y T5Gemma 2B, permite comprobar el mismo adaptador en configuraciones de rapidez y calidad distintas sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del adaptador solo reporta evaluaciones cualitativas (tests controlados de separación de personajes y de control de vestuario) ilustradas con una hoja de showcase, sin métricas numéricas de FID, CLIP score ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el marco es el de Solstice 62M, un modelo de texto-imagen de 62 M de parámetros, y el adaptador añade solo 2,41 M de parámetros (unos 9,6 MB en fp32 y la mitad en bf16), por lo que el impacto de VRAM del LoRA es despreciable frente al modelo base.
- GPU recomendadas: no disponible en la información proporcionada. Dado el tamaño del modelo base, la configuración de referencia del autor es CPU/GPU de gama baja o media, pero la model card no especifica modelos de GPU.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del base (62 M) y del adaptador (0,1 GB de repo), aunque no hay confirmación explícita de modelos concretos.
- Opciones de despliegue: script propio `generate.py` del repositorio Solstice 62M con los checkpoints `pytorch/d62-1224/student-20-step.safetensors` (Turbo 20 pasos) o `pytorch/d62-1224/teacher.safetensors` (Regular, mayor calidad y más lento); integración en ComfyUI mediante Pixel Art Nodes; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de pipeline.
- Latencia y throughput estimados: no disponibles. La única referencia de coste es cualitativa: el modo Regular con T5Gemma 2B es más lento que Turbo 20 pasos con Prism 60M.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Frozen LoRA (este) | LoRA de personaje sobre Solstice 62M | 2,41 M (adaptador) sobre base de 62 M | No disponible | Apache 2.0 (pesos) | Hugging Face, ComfyUI |
| Beta d62-1211 de este LoRA | LoRA previo | No disponible | No disponible | Apache 2.0 | Subdirectorio `d62-1211/` del mismo repo |
| Otros LoRA de Solstice 62M | Adaptadores del mismo base | No disponible | No disponible | No disponible | Indice de modelos con `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |
| Solstice 62M (modelo base) | Text-to-image pixel art | 62 M | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos públicos en la información proporcionada sobre modelos comparables de terceros en la misma categoría (LoRA de personaje para modelos de difusión de 62 M orientados a pixel art), ni de métricas que permitan comparar rendimiento.

## Limitaciones y advertencias

- Los pesos del LoRA son Apache 2.0, pero los derechos sobre los personajes (Elsa y Anna) se rigen por la sección Sources and rights del repositorio; es necesario revisarla antes de cualquier uso comercial o publicación.
- Riesgo de alucinación y de deriva de vestuario: la model card advierte de que, si no se especifica ropa, Elsa aparece con un vestido azul marino oscuro (no azul hielo) y Anna con su vestido de coronación verde; el control de vestuario depende de describirlo explícitamente.
- Compatibilidad de versión estricta: los archivos d62-1224 solo encajan con los pesos 1.0 del base; los archivos de la beta no son intercambiables.
- Sobre el modelo Turbo el efecto del adaptador puede intensificarse y sobrepasar el resultado esperado; hay que reducir la fuerza si ocurre.
- El LoRA está entrenado para prompts en inglés; no hay datos de idiomas soportados ni de rendimiento en otros idiomas.
- La ventana de contexto del modelo base no está documentada, lo que limita predecir el comportamiento con prompts largos.
- El codificador T5Gemma 2B es una descarga con acceso restringido (gated) y más lenta que Prism 60M, según indica la model card.
- El repositorio tiene 0 descargas en el momento de la consulta y 11 likes, por lo que la validación comunitaria es muy reducida.
- No hay benchmarks cuantitativos publicados; las afirmaciones de calidad y consistencia provienen de tests cualitativos del propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-frozen-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M / T5Gemma 2B: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas (explorador de pesos): https://thalismind.github.io/solstice-lora-atlas/#lora=frozen
- Embedding Atlas (explorador de embeddings de prompt): https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio GitHub del autor: https://github.com/thalismind
- Nodos ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Archivo de prompts del showcase: `prompts.txt` dentro del repositorio
- Imagen de showcase: `images/showcase.png` dentro del repositorio
