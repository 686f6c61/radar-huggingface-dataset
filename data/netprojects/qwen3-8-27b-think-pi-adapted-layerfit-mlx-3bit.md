# netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-3bit

## Resumen

Qwen3.8-27B-think-pi-adapted LayerFit MLX 3-bit es una cuantización de precisión mixta, publicada por netprojects, del modelo harness-hub/Qwen3.8-27B-think-pi-adapted, una adaptación del Qwen3.8-27B de 27.000 millones de parámetros orientada al agente de programación pi y con el modo de razonamiento (thinking) activado. El modelo base pertenece a la familia Qwen3.5 y es multimodal (image-text-to-text), con torre de visión conservada en bf16 en esta build.

La aportación principal es LayerFit, un procedimiento propietario de búsqueda por capa que reparte un presupuesto de bits fijo entre bloques MLP, atención, atención lineal, embeddings y cabeza de salida según la sensibilidad medida de cada uno, en lugar de aplicar la misma precisión a todas las capas. El resultado ocupa 13,1 GB en disco, cabe en Macs de 24 GB de memoria unificada y se carga con las herramientas estándar de MLX (mlx-lm, mlx-vlm y LM Studio), sin necesidad de kernels personalizados.

Es relevante porque demuestra que una cuantización a 3 bits bien asignada por capa puede acercarse bastante a la precisión del modelo en bf16 con el mismo tamaño en disco, y porque incluye la cabeza de predicción multi-token (MTP) en 8 bits para decodificación especulativa, lo que reduce la latencia en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3.5 (atención estándar y atención lineal), con torre de visión y cabeza MTP; cuantización mixta por capa (LayerFit) |
| Parametros totales | 27B (según el nombre del modelo; no verificado en la información disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits de precisión mixta por capa (LayerFit); torre de visión en bf16; cabeza MTP en 8 bits. Existen builds alternativas del mismo autor a 2, 2.5, 4, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 13,1 GB en disco (13,2 GB de tamaño de repo) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B-think-pi-adapted, una adaptación de Qwen3.8-27B (familia Qwen3.5) realizada por harness-hub para el agente de programación pi, con el modo de razonamiento activado. La arquitectura combina bloques de atención estándar con bloques de atención lineal, e incluye una torre de visión que convierte el modelo en un sistema image-text-to-text, además de una cabeza de predicción multi-token (MTP) para decodificación especulativa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La cuantización de netprojects aplica LayerFit: mide la degradación de cada componente (MLP, atención, atención lineal, embeddings y cabeza de salida de cada capa) a baja precisión y asigna más bits donde la pérdida es mayor, manteniendo el mismo presupuesto total de tamaño. La receta de bits se obtuvo para la base Qwen3.8-27B y se volvió a comprobar sobre esta adaptación; está documentada en `layerfit-recipe.json`. La torre de visión se mantiene en bf16 y la cabeza MTP en 8 bits, de modo que la decodificación especulativa sigue siendo utilizable.

## Capacidades

- Generación de texto conversacional en inglés, otros idiomas, código, llamadas a herramientas y matemáticas (según el conjunto de evaluación del autor).
- Razonamiento explícito mediante modo thinking, con etiquetas think en la plantilla del modelo base.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión en bf16.
- Generación de código y resolución de problemas matemáticos (GSM8K evaluado con thinking desactivado).
- Soporte de tool calling / function calling, verificado por el autor con una prueba de 3 casos.
- Decodificación especulativa mediante la cabeza MTP incluida en 8 bits.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local en Mac: el modelo está adaptado al agente pi y cabe en 24 GB de memoria unificada, por lo que puede ejecutarse sin conexión para autocompletar, refactorizar y explicar código en un flujo de trabajo de desarrollo diario.
- Revisión de capturas y diagramas: al conservar la torre de visión en bf16, puede describir imágenes, extraer texto de capturas o interpretar diagramas de arquitectura en un portátil Apple Silicon.
- Automatización de tareas con tool calling: su soporte de llamadas a funciones permite integrarlo en pipelines que consulten APIs, ejecuten comandos o encadenen pasos en agentes multi-turno.
- Razonamiento matemático asistido: con el modo thinking activado puede resolver problemas de varios pasos y, con thinking desactivado, mantener latencias bajas para consultas aritméticas rápidas.
- Generación de código con baja latencia: la cabeza MTP en 8 bits permite decodificación especulativa con mlx-vlm, útil en entornos interactivos donde importa el tiempo hasta el primer token y el throughput.
- Evaluación y experimentación en investigación: al ser una build de 3 bits con receta reproducible (`layerfit-recipe.json`), sirve para estudiar el impacto de la cuantización por capa frente a cuantizaciones uniformes.
- Despliegue en LM Studio: al usar formato MLX estándar, se puede cargar directamente en LM Studio para prototipado sin escribir código.

## Benchmarks y rendimiento

Datos publicados por el autor de la build (no son benchmarks oficiales del modelo base):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 46/50 |
| Coding 3/3, tool call | pass |
| Thinking 2/2 | pass |
| Image input | misma torre de visión que la build de 4 bits (comprobada allí) |

Comparación de la cuantización LayerFit frente a una cuantización uniforme del mismo tamaño (solo pesos de lenguaje, frente a la build bf16 del modelo base, con pasajes en inglés, otros idiomas, código, tool calls y matemáticas):

| Método | Acuerdo Top-1 con bf16 | Error (KL) |
|---|---|---|
| 3-bit estándar (mismos bits en todas las capas) | 84,4% | 0,1446 |
| LayerFit 3-bit | 88,8% | 0,0892 (38% menor) |

No se han publicado en la información disponible resultados de MMLU, HumanEval u otros benchmarks estándar del modelo base; el autor remite a la model card de harness-hub/Qwen3.8-27B-think-pi-adapted.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,1 GB de pesos en disco; el autor recomienda Macs de 24 GB para esta build, dejando margen para macOS y prompts largos (la descarga es como máximo ~60% de la memoria).
- Macs de 16 GB: build de 2 bits (9,3 GB, solo texto) o 2,5 bits (11,5 GB) como opción ajustada.
- Macs de 32 GB: build de 4 bits (16,5 GB).
- Macs de 48 GB o más: builds de 6 y 8 bits del mismo autor.
- GPU recomendadas: Apple Silicon exclusivamente (MLX); no está pensado para CUDA ni para GPU de consumo NVIDIA.
- Opciones de despliegue: mlx-vlm (imagen y texto), mlx-lm (solo texto), LM Studio; decodificación especulativa con `--draft-kind mtp` usando el propio modelo como draft.
- Latencia y throughput: no disponibles; el autor indica que la cabeza MTP en 8 bits acelera la decodificación, pero no publica cifras.
- Ajuste opcional de memoria: `sudo sysctl iogpu.wired_limit_mb=12800` para permitir que la GPU use más memoria (efecto hasta reinicio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects Qwen3.8-27B-think-pi-adapted LayerFit MLX 3-bit | 27B (no verificado) | No disponible | 3-bit mixta por capa | Apache-2.0 | Hugging Face, MLX |
| harness-hub/Qwen3.8-27B-think-pi-adapted (bf16) | 27B (no verificado) | No disponible | bf16 | Apache-2.0 | Hugging Face |
| netprojects Qwen3.8-27B-think-pi-adapted LayerFit MLX 4-bit | 27B (no verificado) | No disponible | 4-bit mixta por capa | Apache-2.0 | Hugging Face, MLX |
| netprojects Qwen3.8-27B-think-pi-adapted MLX 6-bit / 8-bit | 27B (no verificado) | No disponible | 6 y 8 bits | Apache-2.0 | Hugging Face, MLX |

La comparativa directa con otros modelos de la misma categoría (por ejemplo, otras familias Qwen3.x o Llama de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización a 3 bits: aunque LayerFit reduce la pérdida frente a una cuantización uniforme, el acuerdo Top-1 con bf16 es del 88,8%, por lo que hay degradación medible respecto al modelo original.
- El autor no publica resultados de benchmarks estándar (MMLU, HumanEval) para esta build; las pruebas incluidas son de conjuntos pequeños (GSM8K-50, 3 casos de tool call, 2 de thinking).
- La build de 3 bits está pensada para Macs de 24 GB; en equipos de 16 GB solo es viable en modo ajustado con la build de 2,5 bits o inferior.
- Requiere Apple Silicon y el ecosistema MLX; no es ejecutable en CUDA, ROCm ni CPU convencional sin conversión.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni riesgos específicos de alucinación del modelo base.
- Licencia Apache-2.0, igual que el modelo base; el autor indica que no está afiliado al publicador del modelo base y que LayerFit es una marca registrada de NetProjects.
- El modelo está adaptado al agente pi con thinking activado; su comportamiento fuera de ese contexto puede diferir del Qwen3.8-27B original.
- Los parámetros totales (27B) proceden del nombre del modelo y no están verificados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2.5bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Colección LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
