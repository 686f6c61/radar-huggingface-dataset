# netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit

## Resumen

`netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit` es una cuantizacion de 4 bits en formato MLX del modelo `harness-hub/Qwen3.8-27B-pi-adapted`, una adaptacion del Qwen3.8-27B de 27.000 millones de parametros orientada al agente de programacion "pi". La publica netprojects (Paris Michalas) para Apple Silicon, con un esquema de cuantizacion propio denominado LayerFit que asigna bits de forma no uniforme por capa en lugar de aplicar la misma precision a todo el modelo.

El resultado ocupa 16,5 GB en disco y esta pensado para Macs de 32 GB de memoria unificada. Mantiene la torre de vision en bf16, soporta 262K tokens de contexto e incluye la cabeza de prediccion multi-token (MTP) del modelo original cuantizada a 8 bits, lo que permite decodificacion especulativa con el propio modelo como draft. Se carga con `mlx-lm`, `mlx-vlm` y LM Studio sin modificaciones, y la licencia es Apache-2.0.

La relevancia de esta ficha es practica: muestra como un modelo de 27B con vision y contexto largo puede ejecutarse en hardware de consumo Apple via cuantizacion selectiva por capa, con una perdida de fidelidad frente a bf16 menor que la de una cuantizacion 4-bit estandar del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques de atencion lineal (tag `qwen3_5`), torre de vision y cabeza MTP |
| Parametros totales | 27B (segun el nombre del modelo base; no verificado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 4-bit mixta por capa (LayerFit); torre de vision en bf16; cabeza MTP en 8-bit. Variantes 2-bit, 2.5-bit, 3-bit, 6-bit y 8-bit publicadas aparte |
| Idiomas soportados | no disponible (la model card menciona pruebas en ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`) |
| Tamano en disco | 16,5 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | Apple Silicon, 32 GB de memoria unificada |

## Arquitectura y entrenamiento

El modelo base es una adaptacion de Qwen3.8-27B realizada por harness-hub para el agente de programacion pi, con arquitectura de transformer que combina bloques de atencion estandar y bloques de atencion lineal (el tag `qwen3_5` apunta a la familia Qwen3.5), lo que reduce el coste de atencion en contextos largos de hasta 262K tokens. Incorpora torre de vision para entrada de imagen y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa usando el propio modelo como draft model.

Esta publicacion concreta no es un reentrenamiento: es una cuantizacion. LayerFit mide la sensibilidad de cada componente del modelo (MLP, atencion y atencion lineal de cada capa, embeddings y cabeza de salida) a la reduccion de bits y reparte el presupuesto de precision donde mas ayuda. Segun la model card, con el mismo tamano que un 4-bit estandar, la concordancia top-1 con bf16 sube del 92,7% al 94,1% y la divergencia KL baja de 0,0359 a 0,0224 (un 38% menos). La receta exacta de bits por capa esta en `layerfit-recipe.json` dentro del repositorio. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en contexto largo, con ventana de 262K tokens.
- Generacion de codigo, con enfasis declarado en tareas de agente de programacion (adaptacion pi).
- Entrada de imagen (pipeline `image-text-to-text`), con la torre de vision mantenida en bf16.
- Tool calling y function calling: la model card reporta 3/3 en pruebas de tool call y codigo.
- Modo de razonamiento con etiquetas think, con 2/2 en las pruebas del publicador.
- Decodificacion especulativa mediante la cabeza MTP incluida a 8 bits.
- Matematicas basicas: 44/50 en GSM8K-50 con el modo de razonamiento desactivado.
- Capacidades multilingues: la model card menciona evaluacion en varios idiomas, pero no se enumeran los idiomas soportados.

## Casos de uso

- Agente de programacion en local: el modelo esta adaptado al agente pi y su ventana de 262K permite mantener en contexto el arbol de ficheros, diffs y transcripciones largas de una sesion de desarrollo en un Mac de 32 GB.
- Asistencia de codigo con tool calling: la combinacion de soporte de function calling y cuantizacion 4-bit permite ejecutar un asistente que invoca herramientas (ejecucion de tests, lectura de ficheros, busqueda) en un portatil sin GPU dedicada.
- Analisis de imagenes con texto largo: al conservar la torre de vision en bf16, se pueden pasar capturas de pantalla, diagramas o documentos escaneados junto a prompts extensos, por ejemplo para extraer informacion de interfaces o graficos.
- Generacion de codigo acelerada con MTP: usando la cabeza de prediccion multi-token como draft model se reduce la latencia de generacion en tareas de codigo, donde la salida es larga y predecible.
- Prototipado de pipelines RAG en local: los 262K de contexto permiten insertar muchos fragmentos recuperados sin trocear en exceso, util para prototipos de busqueda documental antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye la receta LayerFit y pruebas reproducibles (GSM8K-50, tool call, thinking, imagen), lo que lo hace util como referencia para medir el impacto de la cuantizacion en un flujo real.
- Despliegue en LM Studio: al ser formato MLX estandar, se puede cargar directamente en LM Studio para uso interactivo por desarrolladores no familiarizados con la linea de comandos.

## Benchmarks y rendimiento

Datos reportados en la model card del publicador (no son benchmarks completos del modelo base):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 44/50 |
| Tool call y codigo | 3/3 |
| Modo thinking | 2/2 |
| Entrada de imagen | pass |

Comparativa de cuantizacion frente a bf16 (pesos de lenguaje, mismo tamano de presupuesto):

| Esquema | Concordancia top-1 con bf16 | Error KL |
|---|---|---|
| 4-bit estandar | 92,7% | 0,0359 |
| LayerFit 4-bit | 94,1% | 0,0224 |

No se han publicado resultados de benchmarks del modelo base en la informacion disponible; la model card remite a la ficha de `harness-hub/Qwen3.8-27B-pi-adapted`.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,5 GB de pesos; el publicador recomienda 32 GB de memoria unificada para dejar margen a macOS y a prompts largos (el peso del fichero es como maximo el 60% de la memoria).
- GPU recomendadas: Apple Silicon con 32 GB o mas (M-series Pro/Max/Ultra). Para 24 GB existe la variante 3-bit (13,1 GB); para 16 GB, las variantes 2-bit (9,1 GB, solo texto) y 2.5-bit (11,5 GB).
- No esta pensado para GPU NVIDIA; el formato es MLX, especifico de Apple Silicon.
- Opciones de despliegue: `mlx-lm` (texto), `mlx-vlm` (imagen y texto), LM Studio. La decodificacion especulativa con MTP se invoca con `--draft-model` y `--draft-kind mtp` en `mlx-vlm`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ajuste de memoria opcional en Macs de 16 GB: `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el limite de memoria cableada de la GPU, con la advertencia de cerrar otras aplicaciones y limitar los prompts a unos miles de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit | 27B | 262K | 4-bit LayerFit, MLX, 16,5 GB | Apache-2.0 | Vision en bf16, cabeza MTP 8-bit, para Apple Silicon |
| netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit | 27B | 262K | 3-bit LayerFit, MLX, 13,1 GB | Apache-2.0 | Misma familia, para Macs de 24 GB |
| netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit / 8bit | 27B | 262K | 6/8-bit MLX | Apache-2.0 | Builds estandar para 48 GB o mas; LayerFit aporta poco a partir de 6 bits |
| harness-hub/Qwen3.8-27B-pi-adapted | 27B | 262K | bf16 (modelo base) | Apache-2.0 | Referencia de fidelidad; requiere mas memoria |

No se dispone de datos para comparar contra modelos de otros ecosistemas (por ejemplo, cuantizaciones GGUF para llama.cpp) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion 4-bit: aunque LayerFit reduce la perdida frente a un 4-bit estandar, la concordancia top-1 con bf16 es del 94,1%, por lo que hay un 5,9% de divergencia en la prediccion del siguiente token; en tareas sensibles a precision conviene validar contra el modelo bf16.
- El modelo base es una adaptacion de terceros (harness-hub) sobre Qwen3.8-27B; el publicador declara no estar afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub.
- Los benchmarks reportados son pruebas reducidas (GSM8K-50, 3/3 en tool call, 2/2 en thinking, una prueba de imagen) y no sustituyen una evaluacion completa.
- Los idiomas soportados no estan enumerados; la evaluacion de LayerFit menciona varios idiomas pero sin detalle.
- La torre de vision se mantiene en bf16, lo que incrementa el tamano del repositorio respecto a una cuantizacion solo de texto (la variante 2-bit es text-only).
- En Macs de 16 GB solo caben las variantes 2-bit o 2.5-bit, con prompts cortos y posibles perdidas de calidad mayores.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a CUDA ni a servidores x86 sin conversion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como en cualquier modelo de 27B cuantizado, conviene aplicar verificacion en flujos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Variante 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2bit
- Variante 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit
- Variante 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit
- Variante 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Variante 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del publicador: https://huggingface.co/netprojects
- Sitio del publicador: https://netprojects.com
