# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit es una compilación cuantizada en 6 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta, distribuida por el usuario netprojects y diseñada específicamente para ejecutarse en los chips de Apple Silicon mediante la librería MLX. El modelo original es un transformer denso de 30.000 millones de parámetros orientado a tareas de código y flujos agénticos, con una ventana de contexto de 1 millón de tokens y un modo de razonamiento de esfuerzo ajustable.

La build emplea la receta propia LayerFit v3, que busca el rango de redondeo óptimo de cada grupo de pesos según la importancia de sus entradas sobre texto de ejemplo y verifica empíricamente si asignar más bits a determinadas capas mejora el resultado. En este modelo la asignación uniforme de 6 bits resultó la mejor configuración según los tests del autor, por lo que el encoder de visión conserva los pesos de Meta (4 y 8 bits sin modificar) y el resto de la red usa 6 bits estándar, sin requerir runtime personalizado.

El interés actual de esta ficha reside en que permite ejecutar localmente un modelo multimodal de 30B con soporte de tool calling y entrada de imagen en Macs de 48 GB o más, con una fidelidad al modelo BF16 de referencia del 98,1% en coincidencia de siguiente token sobre las respuestas propias y del 95,4% sobre documentos, según las mediciones del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión), formato MLX para Apple Silicon |
| Parámetros totales | 30B (según model card del modelo base) |
| Parámetros activos | No aplica (denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | 6 bits LayerFit v3 (pesos del modelo principal); encoder de visión con pesos de Meta en 4 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 24,3 GB de descarga (24,4 GB de tamaño de repositorio) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Librería | mlx (con mlx-vlm para imágenes) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Se trata de un transformer denso de 30B parámetros, no MoE, pensado para programación y trabajo agéntico. El modelo original incluye un encoder de visión y dispone de un parámetro de esfuerzo de razonamiento ajustable (thinking mode), lo que permite regular la profundidad de la cadena de pensamiento. La ventana de contexto alcanza 1M de tokens. Los detalles concretos sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO no están disponibles en la información proporcionada.

La contribución específica de esta build es la cuantización LayerFit v3: NetProjects analiza la importancia de cada grupo de pesos sobre texto de muestra, busca el rango de redondeo óptimo y comprueba si conviene asignar más bits a capas concretas. Para Muse Glimmer 1.5 el resultado fue que la asignación uniforme por capa daba el mejor resultado en 3 y 4 bits, y esta build mantiene 6 bits de extremo a extremo (`layerfit-recipe.json`) con la mejora empírica correspondiente. El encoder de visión permanece sin cambios, con los pesos INT4 e INT8 originales de Meta, y el paquete es una build MLX convencional que no exige código remoto ni runtime personalizado.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento ajustable en profundidad mediante modo "thinking" (el modelo base admite configurar el esfuerzo de razonamiento).
- Generación y comprensión de código y tareas de programación (foco declarado del modelo base).
- Matemáticas y resolución de problemas (validado en las pruebas GSM8K del autor).
- Comprensión de imágenes: pipeline image-text-to-text, con entrada de imagen operativa en esta build (encoder de visión incluido).
- Tool calling y function calling: confirmado por el autor en la model card.
- Flujos agénticos multi-paso: el modelo está orientado a trabajo agéntico.
- Capacidades multilingües: no disponibles (idiomas no especificados en la información).
- Modo texto únicamente disponible en builds derivadas; en esta build la imagen está soportada.

## Casos de uso

- **Asistente de programación local en Mac.** Ejecutar en local un modelo de 30B con 1M de contexto permite mantener conversaciones largas sobre un repositorio completo sin enviar código a servicios externos. El tool calling posibilita ejecutar shell o peticiones a APIs desde el propio asistente.
- **Revisión de imágenes en escritorio.** La pipeline image-text-to-text y el encoder de visión intacto permiten describir capturas, diagramas o capturas de error en aplicaciones de soporte local sin salida a internet.
- **Automatización agéntica con herramientas.** Con tool calling y razonamiento ajustable, el modelo puede encadenar pasos multi-turno (leer archivos, ejecutar comandos, analizar resultados) en scripts sobre macOS mediante MLX.
- **Atención al cliente multilingüe de nicho.** La ventana de 1M tokens permite cargar historiales largos y documentación de producto; el modelo puede responder en múltiples idiomas si el base los soporta, aunque el caso de uso debe validarse porque los idiomas oficiales no están listados.
- **Generación y explicación de código en formación.** El modo de esfuerzo de razonamiento ajustable permite adaptar la longitud de la cadena de pensamiento a explicaciones didácticas o resoluciones rápidas para materiales de formación.
- **Procesamiento de documentación extensa en local.** Con 1M tokens de contexto, esta build es apta para resumir o extraer información de libros técnicos, informes o transcripciones completas en equipos Apple Silicon de 48 GB.
- **Resolución de problemas matemáticos asistida.** Validado en GSM8K con 193/200 aciertos (200 preguntas) según las mediciones del autor, útil como copiloto de cálculo en cuadernos académicos.
- **Prototipado de agentes locales sin cloud.** Ideal para investigadores que necesitan iterar sobre prompts agénticos con un modelo denso de 30B en su propio portátil, sin depender de claves de API ni de cuotas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en MacBook Pro M5 Max de 128 GB, entre el 19 y el 21 de diciembre de 2026). Las comparaciones se realizan frente a la versión BF16 de Meta ejecutada en MLX.

| Build | Tamaño | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K (200 preguntas) | Pico de memoria |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,001 | 0,011 | 193/200 | 34,6 GB |
| **6-bit LayerFit (esta build)** | 24,3 GB | 98,1% | 95,4% | 0,004 | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1% | 92,9% | 0,009 | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0% | 88,4% | 0,037 | 0,086 | 193/200 | 18,8 GB |
| 3-bit LayerFit | 13,9 GB | 88,2% | 80,7% | 0,137 | 0,220 | 195/200 | 15,3 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5% | 76,6% | 0,260 | 0,322 | 187/200 | 10,6 GB |

No se han publicado otros resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM/unified memory estimada para esta build:** aproximadamente 25,6 GB de pico medido en las pruebas del autor; se recomienda Mac de 48 GB para dejar margen al sistema operativo y a la caché KV.
- **GPU recomendadas:** excluye GPUs NVIDIA/AMD: los pesos en formato MLX están orientados a Apple Silicon. Equipo objetivo: MacBook Pro M5 Max de 128 GB o cualquier Mac con 48 GB o más unificados.
- **¿Cabe en consumer GPU?** En el ecosistema Apple, sí en Macs de 48 GB o superior. En GPUs NVIDIA consumer no aplica directamente; para ese caso hay que recurrir a la build GGUF del autor (Muse-Glimmer-1.5-30B-GGUF) orientada a llama.cpp.
- **Opciones de despliegue:** MLX (`mlx-vlm` para entradas multimodales, `mlx-lm` para la variante texto). La build GGUF del autor permite usar llama.cpp y, previsiblemente, Ollama. No se soportan vLLM ni TGI en este formato.
- **Latencia y throughput estimados:** no disponibles. Solo se publican tiempos de pico de memoria.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| **Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit** | 30B denso, 24,3 GB en 6 bits | 1M | Apache-2.0 | Hugging Face (MLX) | Fidelidad al BF16 del 98,1% en respuestas propias; GSM8K 193/200 |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-8bit (misma familia) | 30B denso, 33,4 GB | 1M | Apache-2.0 | Hugging Face | Mayor fidelidad (99,1%) y más memoria (34,6 GB) |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit (misma familia) | 30B denso, 17,4 GB | 1M | Apache-2.0 | Hugging Face | Menor memoria (18,8 GB), fidelidad 94,0% |
| Muse-Glimmer-1.5-30B-GGUF (misma familia) | 30B denso | 1M | Apache-2.0 | Hugging Face | Para llama.cpp, no MLX |

No se dispone de datos comparativos frente a modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- **Dependencia del ecosistema MLX:** este formato no se puede cargar en GPUs NVIDIA/AMD ni en CUDA; para esos entornos se debe emplear la versión GGUF del autor.
- **Pérdida de fidelidad frente al BF16:** la coincidencia del siguiente token cae al 95,4% en documentos y al 98,1% en respuestas propias, y la divergencia KL de 0,021 en documentos puede acumularse en contextos muy largos; para contextos de 1M tokens conviene validar la calidad con datos propios.
- **Idiomas no identificados:** la model card no enumera idiomas soportados oficialmente; no se debe asumir cobertura multilingüe completa sin validación.
- **Sesgos del modelo base:** no disponibles. Al heredar los datos de entrenamiento del Muse-Glimmer-1.5-30B original, se trasladan los sesgos de dicho modelo, aunque la model card no documenta sesgos medidos.
- **Riesgo de alucinación:** inherente a los modelos generativos; en tareas agénticas con tool calling conviene validar salidas antes de ejecutar acciones irreversibles.
- **Licencia Apache-2.0:** permite uso comercial y modificación con atribución, pero conviene revisar la licencia original del modelo base y los términos de LayerFit.
- **Marca y extractos de cuantización:** LayerFit es una marca registrada de NetProjects. Algunas builds de la familia (no esta) requieren `--trust-remote-code` por el uso de TCQ; esta build no lo necesita.
- **Restricción de hardware:** requiere Mac con Apple Silicon; en máquinas con menos de 48 GB hay que pasar a builds más pequeñas (4-bit, 3-bit o 2-bit), con la consiguiente pérdida de fidelidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Receta LayerFit (repositorio): https://github.com/internet-projects/layerfit
- Variante GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Variante 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Variante 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Variante 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Variante 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Addons de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
