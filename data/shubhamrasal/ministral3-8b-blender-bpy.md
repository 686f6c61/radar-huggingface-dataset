# ShubhamRasal/ministral3-8b-blender-bpy

## Resumen

Ministral 3 8B for Blender bpy scripts es un ajuste fino supervisado (SFT) del modelo multimodal mistralai/Ministral-3-8B-Instruct-2512-BF16, especializado en generar scripts de Python para Blender 4.5 usando el modulo `bpy`. Lo desarrolla ShubhamRasal en el contexto de la White Circle Halo Competition (pista de post-entrenamiento, categoria Mistral), y su proposito es convertir una descripcion textual de una escena 3D en un script ejecutable en modo headless que construya esa escena desde cero: primitivas, materiales, filas de objetos, luces, modificadores y jerarquias de parenting.

Tecnicamente es un merge de un adaptador LoRA (rango 64, alpha 128, aplicado a las proyecciones de atencion y MLP del modelo de lenguaje) sobre el modelo base, del que hereda la arquitectura mistral3 y la capacidad image-text-to-text. El resultado son 8.918.026.240 parametros en safetensors (17,9 GB en BF16) y licencia Apache 2.0.

Su relevancia es acotada pero clara: demuestra un flujo completo de post-entrenamiento (dataset filtrado por validacion real en Blender, SFT con Halo, merge de adaptadores) aplicado a un dominio de generacion de codigo con verificacion objetiva. Es un modelo de nicho, no un modelo generalista, y su utilidad depende de que la tarea caiga dentro de las seis familias de tareas con las que se entreno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral3 (transformer multimodal image-text-to-text, segun tags del repo) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso max length 2048) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16 y le aplica un adaptador LoRA con rango 64 y alpha 128 sobre las proyecciones de atencion y MLP del modelo de lenguaje, que despues se fusiona con los pesos base mediante `merge_peft_adapters.py`. El pipeline declarado es image-text-to-text, por lo que conserva la torre de vision del modelo original, aunque el entrenamiento descrito se centra exclusivamente en la generacion de codigo Python.

El entrenamiento es un SFT sobre el dataset ShubhamRasal/halo-blender-bpy-sft, compuesto por 1.806 scripts generados por gpt-oss-120b que superaron todas las comprobaciones de escena en Blender 4.5; es decir, el filtrado del dataset es por ejecucion y validacion real, no por juicio humano ni por heuristica textual. La receta: dos epocas, 220 pasos, learning rate 1e-4 con decaimiento coseno, batch de 16, longitud maxima de 2048 tokens y una sola GPU B200. El prompt de entrenamiento fija el contrato de salida: un unico bloque de codigo Python y nada mas, ejecutable con `blender -b --python` sobre una escena vacia, en metros y con escala de unidad por defecto.

## Capacidades

- Generacion de scripts de Blender 4.5 con el modulo `bpy` a partir de una descripcion de escena en lenguaje natural.
- Creacion de primitivas, asignacion de materiales, generacion de filas de objetos, luces, modificadores y parenting entre objetos.
- Salida restringida a un unico bloque de codigo Python, lo que facilita el parseo y la ejecucion automatizada.
- Capacidad image-text-to-text heredada del modelo base (no consta entrenamiento especifico en esta modalidad).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Generacion automatizada de escenas 3D en pipelines de contenido: dado un catalogo de descripciones (por ejemplo, "una fila de diez sillas con materiales de madera"), el modelo produce el script `bpy` que construye la escena en headless, listo para renderizado por lotes.
- Pruebas de regresion de escenas: al fijar el contrato de salida a un unico bloque de codigo, el script se puede ejecutar en CI con `blender -b --python` y validar que la escena resultante cumple los checks esperados.
- Prototipado rapido de assets para artistas tecnicos: el modelo traduce una descripcion textual a codigo base que el artista despues retoca, reduciendo el trabajo boilerplate de luces, materiales y jerarquias.
- Generacion de datasets sinteticos de escenas: combinado con variaciones de prompt, permite producir lotes de escenas parametrizadas para entrenar otros modelos o para pruebas de motores de render.
- Educacion y documentacion de `bpy`: el modelo sirve para ilustrar patrones de construccion de escenas (parenting, modificadores, filas de objetos) con codigo ejecutable y verificable.
- Automatizacion de tareas repetitivas de scene setup: generacion de filas de objetos y jerarquias de parenting, que es una de las familias de tareas con las que se entreno y donde la model card reporta que la mejora se mantiene.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un writeup externo para la evaluacion e indica cualitativamente que la mejora se mantiene en las seis familias de tareas de entrenamiento, sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB en BF16 solo para pesos, mas overhead de activaciones y cache KV; con cuantizacion a 8 bits rondaria los 9-10 GB y a 4 bits los 5-6 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se hizo en una B200; para inferencia son adecuadas A100 40/80 GB, H100 y L40S.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto corto, y en GPUs de 12-16 GB solo con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servido; llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShubhamRasal/ministral3-8b-blender-bpy | 8,9 B | no disponible | Generacion de scripts `bpy` para Blender 4.5 | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | ~8 B | no disponible | Modelo generalista multimodal | Apache 2.0 (segun modelo base) | Hugging Face |
| gpt-oss-120b (generador del dataset) | no disponible | no disponible | Modelo generalista de gran tamano | no disponible | no disponible |

La comparativa directa con alternativas especializadas en generacion de codigo para Blender no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sobreajuste al dominio: en escenas abiertas escritas a mano (un muneco de nieve, una mesa de comedor, un faro) los scripts del adaptador fallaron; segun la model card, asume que un objeto nuevo ya tiene un slot de material.
- La mejora solo esta verificada en las seis familias de tareas de entrenamiento; fuera de ellas el comportamiento no esta caracterizado.
- Riesgo de alucinacion de API: puede generar llamadas a `bpy` inexistentes o incorrectas en Blender 4.5, ya que no hay verificacion en tiempo de inferencia.
- Entrenado con scripts generados por gpt-oss-120b y filtrados por ejecucion: hereda los sesgos y estilo de ese generador, y el dataset es pequeno (1.806 ejemplos).
- Longitud de contexto de entrenamiento limitada a 2048 tokens, lo que restringe descripciones de escena largas.
- Idiomas soportados no documentados; el prompt de entrenamiento esta en ingles.
- Sin datos de benchmarks publicados, por lo que las afirmaciones de calidad son cualitativas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShubhamRasal/ministral3-8b-blender-bpy
- Adaptador LoRA: https://huggingface.co/ShubhamRasal/ministral3-8b-blender-bpy-lora
- Dataset de SFT: https://huggingface.co/datasets/ShubhamRasal/halo-blender-bpy-sft
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio de Halo: https://github.com/whitecircle/halo
