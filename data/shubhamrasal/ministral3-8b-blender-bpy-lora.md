# ShubhamRasal/ministral3-8b-blender-bpy-lora

## Resumen

Ministral 3 8B Blender bpy LoRA es un adaptador LoRA de tipo PEFT publicado por ShubhamRasal sobre el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`, el modelo instruct de 8.000 millones de parametros de la familia Ministral 3 de Mistral AI. El adaptador especializa el modelo en la generacion de scripts de Python para Blender 4.5 mediante el modulo `bpy`, partiendo de una descripcion en lenguaje natural de una escena (primitivas, materiales, filas de objetos, luces, modificadores y jerarquias de parentesco). Fue entrenado en el marco de la competicion White Circle Halo (pista de post-entrenamiento, categoria Mistral) con la herramienta Halo.

El adaptador tiene rango 64 y alpha 128, y aplica sobre las proyecciones de atencion y MLP del modelo base. El repositorio ocupa 0,4 GB y se distribuye con licencia Apache 2.0. No es un modelo autonomo: requiere cargar el modelo base en BF16 (aproximadamente 16 GB de pesos) y aplicar el adaptador encima.

Su relevancia es acotada pero clara: demuestra como un SFT pequeno (1.806 ejemplos, 220 pasos, una sola GPU B200) puede especializar un modelo instruct de 8B en una tarea de generacion de codigo muy concreta y con formato estricto, sin perder el modelo base. La model card reconoce explicitamente que la mejora se limita a las seis familias de tareas del entrenamiento y que falla en escenas abiertas escritas a mano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral 3 de 8B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el adaptador; el entrenamiento uso max length 2048 |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre las proyecciones de atencion y MLP del modelo base Ministral 3 8B Instruct (BF16). No modifica la arquitectura del transformer subyacente: se inyecta como capas de bajo rango y se combina con los pesos originales en tiempo de inferencia. El modelo base es un transformer decoder-only de Mistral AI con 8.000 millones de parametros, del que la model card no detalla configuracion de cabezas, capas ni contexto nativo.

El entrenamiento consistio en un SFT supervisado sobre el dataset `ShubhamRasal/halo-blender-bpy-sft`, compuesto por 1.806 scripts generados por gpt-oss-120b que superaron todas las comprobaciones de escena en Blender 4.5. Se realizaron dos epocas, 220 pasos, learning rate 1e-4 con scheduler coseno, batch de 16 y longitud maxima de 2048 tokens, en una unica GPU B200. La receta esta publicada como `examples/sft/ministral3/ministral3-8b-blender-bpy-lora.yaml` en el repositorio Halo. El prompt de entrenamiento exige una unica respuesta en un bloque de codigo `python`, con escena inicial vacia, unidades en metros y ejecucion headless mediante `blender -b --python`.

## Capacidades

- Generacion de scripts de Python para Blender 4.5 usando el modulo `bpy` a partir de una descripcion textual de escena.
- Creacion de primitivas (cubos, esferas, cilindros, etc.), asignacion de materiales, disposicion de filas de objetos, iluminacion, modificadores y parenting entre objetos.
- Salida con formato estricto: un unico bloque de codigo `python` y nada mas, adecuado para ejecucion headless.
- Razonamiento de escena limitado a las seis familias de tareas vistas en entrenamiento.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking especificas del adaptador.
- Capacidades multilingues: no disponibles; el prompt de entrenamiento esta en ingles.

## Casos de uso

- Generacion automatizada de escenas de prueba en Blender: el adaptador produce scripts `bpy` ejecutables de forma headless para crear escenas con primitivas, luces y materiales, util para pipelines de renderizado por lotes.
- Prototipado rapido de escenas en estudios pequenos: a partir de una descripcion en lenguaje natural se obtiene un script base que el artista puede retocar, reduciendo el trabajo boilerplate de `bpy`.
- Generacion de datasets sinteticos de escenas 3D: el modelo puede producir variaciones de escenas (filas de objetos, cambios de materiales) para alimentar entrenamientos de vision o robotica simulada.
- Educacion y tutoriales de Blender: el adaptador ilustra como traducir una descripcion de escena a codigo `bpy` concreto, util como material didactico de scripting.
- Automatizacion de tareas repetitivas de modelado: creacion de rejillas de objetos, jerarquias de parenting y modificadores encadenados que de otro modo requeririan escribir codigo a mano.
- Base para fine-tuning adicional: al ser un adaptador LoRA ligero (0,4 GB) sobre un modelo Apache 2.0, sirve como punto de partida para especializaciones mas amplias en generacion de codigo 3D.
- Evaluacion de pipelines de post-entrenamiento: el adaptador y su receta son un ejemplo reproducible de SFT con Halo sobre una sola GPU, util para equipos que disenan sus propios flujos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica que la mejora se mantiene en las seis familias de tareas del entrenamiento y que en escenas abiertas escritas a mano (muneco de nieve, mesa de comedor, faro) los scripts generados fallaron porque el adaptador asume que un objeto nuevo ya tiene un slot de material. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni metricas especificas de Blender.

## Requisitos de hardware

- El adaptador en si ocupa 0,4 GB en safetensors; el coste real esta en el modelo base.
- El modelo base en BF16 requiere aproximadamente 16 GB de pesos, mas memoria para el contexto y el runtime (estimacion orientativa).
- GPU recomendadas: B200 (usada en entrenamiento), A100 40/80 GB, H100; en consumer, RTX 4090 (24 GB) puede alojar el modelo base en BF16 con contexto corto, y con cuantizacion de 8 o 4 bits cabria en GPUs de 16 GB o menos.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador, vLLM o TGI para servir el modelo base fusionado, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF. No se documenta compatibilidad explicita con cada runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B Blender bpy LoRA (este) | 8B (base) + LoRA r64 | no disponible (entrenado a 2048) | Scripts `bpy` Blender 4.5 | Apache 2.0 | Hugging Face, 0 descargas |
| Ministral 3 8B Instruct (base) | 8B | no disponible | Generacion general | Apache 2.0 (segun model card del autor) | Hugging Face |
| Alternativas de generacion de codigo 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables en la misma tarea (generacion de scripts `bpy`) en la documentacion proporcionada.

## Limitaciones y advertencias

- El adaptador falla en escenas abiertas escritas a mano: asume que todo objeto nuevo ya tiene un slot de material, lo que provoca errores en escenas como un muneco de nieve, una mesa de comedor o un faro.
- La mejora esta acotada a las seis familias de tareas del entrenamiento; fuera de ellas el comportamiento es el del modelo base.
- Riesgo de alucinacion en APIs de `bpy` no vistas en entrenamiento: el dataset se filtro con comprobaciones de escena en Blender 4.5, pero el modelo puede generar llamadas invalidas en escenarios novedosos.
- Sesgos: no documentados; al heredar el modelo base, puede arrastrar los sesgos de Ministral 3 8B Instruct.
- Idioma: el prompt de entrenamiento esta en ingles; no se documenta soporte multilingue para esta tarea.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Ministral 3 8B Instruct antes de desplegar en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- No es un modelo autonomo: requiere cargar el modelo base y aplicar el adaptador, lo que anade complejidad operativa frente a un modelo fusionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShubhamRasal/ministral3-8b-blender-bpy-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/ShubhamRasal/halo-blender-bpy-sft
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio Halo: https://github.com/whitecircle/halo
