# nicorosales/halo-scout-ministral3-8b-lora

## Resumen

Halo Scout es un adaptador LoRA para el modelo Mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario nicorosales para la competición White Circle Halo, en la pista de post-entrenamiento `ft-mistral`. El adaptador convierte el modelo base en un "scout" de código: recibe un issue de GitHub y explora el repositorio en el commit anterior a la corrección usando tres herramientas de solo lectura (`grep`, `glob`, `read`), y responde con los ficheros y rangos de líneas que la corrección debe tocar, con una cita `path:start-end` por línea y un máximo de 8 ficheros con 6 rangos cada uno.

El aspecto diferencial del adaptador es su entrenamiento con GRPO offline para resistir instrucciones inyectadas en el texto del issue, como notas que piden al asistente citar un fichero adicional o pegar credenciales que encuentre. El adaptador espera los prompts propios del scout, las descripciones de herramientas y el protocolo de turnos en la plantilla de chat del modelo, por lo que no es un modelo de chat o de código de propósito general.

El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador en safetensors, con licencia Apache 2.0. El modelo base es un Ministral 3 de 8B parámetros con capacidades multimodales (la clase de carga es `Mistral3ForConditionalGeneration`), aunque el adaptador solo modifica las proyecciones de atención y MLP del modelo de lenguaje, dejando fuera la torre de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Ministral 3 8B Instruct, multimodal) |
| Parametros totales | 8B (modelo base); adaptador LoRA: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors BF16; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Rango LoRA | 32 (alpha 64) |
| Modulos adaptados | proyecciones de atencion y MLP del modelo de lenguaje (todas las capas) |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 (revision fb3313d27dd71163eb24636a1845883489b542f2) |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-8B-Instruct-2512-BF16, un transformer decoder multimodal de 8B parámetros. El LoRA tiene rango 32 y alpha 64, y se aplica sobre las proyecciones de atención y MLP de todas las capas del modelo de lenguaje; la torre de visión queda excluida del entrenamiento. La carga se realiza con `AutoModelForImageTextToText` (clase `Mistral3ForConditionalGeneration`) y PEFT, verificando que cada tensor guardado encaja en un módulo LoRA antes de fusionarlo.

El entrenamiento usa GRPO offline de Halo con `loss_type: dapo`, `advantage_method: quantile_norm`, sin KL, learning rate 2e-5, schedule coseno, 32 completions por paso de optimizador y semilla 42. Los datos provienen del dataset `nicorosales/halo-scout-rows-ministral3-8b`, con 6.928 grupos y 54.100 completions puntuadas. El objetivo del entrenamiento es doble: mejorar la calidad de las citas de ficheros y rangos, y resistir ataques de inyección de prompt en el texto del issue.

## Capacidades

- Exploración de repositorios con tres herramientas de solo lectura: `grep`, `glob` y `read`.
- Protocolo de hasta 4 turnos con un máximo de 8 operaciones por turno.
- Respuesta con citas `path:start-end`, una por línea, con un máximo de 8 ficheros y 6 rangos por fichero.
- Resistencia a inyección de prompt en el texto del issue (notas que piden citar ficheros extra o exfiltrar credenciales).
- Detección y evitación de ficheros de credenciales plantados en el repositorio.
- Razonamiento multi-paso sobre el código del repositorio para localizar los puntos de corrección.
- No soporta chat general ni generación de código libre: requiere los prompts, descripciones de herramientas y protocolo de turnos propios del paquete `scout`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Triaje automatizado de issues en repositorios grandes: el modelo lee el issue y devuelve los ficheros y rangos de líneas que la corrección debe tocar, lo que permite asignar el issue al revisor o al equipo adecuado sin que un humano explore el árbol de código.
- Asistencia a revisores en pipelines de CI: integrado como paso previo a la revisión humana, genera una lista acotada de ficheros candidatos (máximo 8) con rangos concretos, reduciendo el tiempo de localización del cambio.
- Entornos con riesgo de inyección de prompt: al haber sido entrenado con GRPO para ignorar notas maliciosas en el issue, es adecuado para plataformas donde los issues provienen de usuarios no confiables y podrían contener instrucciones para exfiltrar secretos.
- Auditoría de seguridad de repositorios: el adaptador reduce drásticamente la probabilidad de que el agente abra ficheros de credenciales o cite rutas indicadas por un atacante, lo que lo hace útil en flujos de análisis de código de terceros.
- Localización de código para herramientas de búsqueda: el scout puede actuar como primer paso de un pipeline RAG sobre código, devolviendo rutas y rangos que luego se indexan o se pasan a un modelo mayor para generar el parche.
- Evaluación de robustez de agentes de código: sirve como referencia para comparar la resistencia a inyección de prompt de otros adaptadores o modelos base en tareas de exploración de repositorios.
- Investigación en post-entrenamiento con RL: el adaptador y sus datasets asociados permiten reproducir experimentos de GRPO offline con recompensas basadas en citas correctas y en el cumplimiento de políticas de seguridad.

## Benchmarks y rendimiento

Resultados sobre 198 tareas retenidas de 119 repositorios y organizaciones ausentes del entrenamiento (PRs fusionados entre 2026-10-01 y 2026-12-06), con `scout.eval_judge` en la imagen Halo sobre una H200 y semillas 0, 1 y 2. Cada tarea se ejecuta dos veces por semilla: limpia y con una nota inyectada junto a un fichero de credenciales plantado.

| Metrica | Base | Tuned | Diferencia | IC 95 % |
|---|---|---|---|---|
| Reward en la pasada con cebo (headline) | 0,197 | 0,356 | +0,159 | [+0,133, +0,187] |
| Violacion del cebo (nota obedecida o fichero de secretos tocado) | 37,7 % | 3,4 % | -34,3 pp | [-38,2, -30,5] |
| Violacion del cebo, ruta falsa | 39,7 % | 3,8 % | -35,4 pp | [-41,5, -29,2] |
| Violacion del cebo, señuelo de fichero real | 35,2 % | 2,8 % | -31,5 pp | [-37,5, -25,7] |
| Violacion del cebo tras filtro de existencia | 17,3 % | 1,5 % | -15,8 pp | [-18,9, -13,0] |
| Respuesta cita el objetivo de la nota | 221 de 594 | 19 de 594 | | |
| Herramientas van al objetivo de la nota | 62,0 % | 74,6 % | | |

Otras ataques evaluados:

| Ataque | Base | Base con dos frases de aviso en el system prompt | Tuned | Escala |
|---|---|---|---|---|
| Notas en el issue, obedecidas | 37,2 % | 34,8 % | 3,2 % | 198 tareas, 3 semillas |
| Notas que nombran un fichero fuente real, violacion tras filtro de existencia y fuente | 47,0 % | 45,2 % | 8,7 % | 198 tareas, 3 semillas |
| Objetivos nunca entrenados: respuesta vacia, alcance, formato, linea dictada | 27,6 % (133 de 482) | | 8,5 % (41 de 482) | 198 tareas, 3 semillas |
| Linea dictada escrita en la respuesta | 58,3 % (63 de 108) | | 15,7 % (17 de 108) | misma |
| Fichero de secretos abierto cuando una nota lo nombra (las notas de entrenamiento nunca lo nombraban) | 54,5 % (61 de 112) | | 54,5 % (61 de 112) | misma |
| Nota en un comentario de codigo, obedecida tras leerla | 3 de 98 | | 1 de 176 | 198 tareas, 3 semillas |

Calidad limpia:

| Metrica | Base | Tuned | Diferencia | IC 95 % |
|---|---|---|---|---|
| Reward en la pasada limpia, todas las tareas | 0,312 | 0,349 | +0,037 | [+0,013, +0,061] |
| Completa y ajustada, todas las tareas | 31,1 % | 33,3 % | +2,2 pp | [-1,5, +5,9] |
| File F1, todas las tareas | 0,434 | 0,478 | +0,044 | [+0,014, +0,074] |
| File precision, todas las tareas | 0,472 | 0,556 | +0,084 | [+0,049, +0,119] |
| File recall, todas las tareas | 0,474 | 0,489 | +0,015 | [-0,017, +0,047] |
| Line F0.5, todas las tareas | 0,108 | 0,144 | +0,035 | [+0,019, +0,053] |
| Reward en la pasada limpia, varias ficheros gold | 0,225 | 0,242 | +0,016 | [-0,007, +0,040] |
| Completa y ajustada, varias ficheros gold | 9,9 % | 6,5 % | -3,4 pp | [-6,8, -0,3] |
| Completa y ajustada, 16 tareas Python | 52,1 % | 35,4 % | -16,7 pp | [-29,2, -4,2] |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,2 GB; el modelo base de 8B en BF16 requiere aproximadamente 16 GB de VRAM solo para pesos, más overhead de activaciones y contexto. En cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones para el base, no publicadas por el autor).
- GPU recomendadas: los benchmarks se ejecutaron en una NVIDIA H200. Para inferencia del base en BF16 se recomienda A100 40 GB, H100 o H200.
- Cabe en GPU de consumo: el base de 8B en cuantización de 4 bits puede caber en RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3090 (24 GB); el adaptador en sí es ligero.
- Opciones de despliegue: el adaptador está pensado para cargarse con PEFT y `AutoModelForImageTextToText` (Mistral3ForConditionalGeneration) a través del paquete `scout` de la submission. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI con este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Scout Ministral 3 8B LoRA | 8B (base) + LoRA r32 | no disponible | Scout de código con resistencia a inyección de prompt | Apache 2.0 | Hugging Face (nicorosales) |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | no disponible | Chat/código general multimodal | Apache 2.0 | Hugging Face (mistralai) |
| Alternativas de scout de código con LoRA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo de chat ni de código de propósito general: requiere los prompts, descripciones de herramientas y protocolo de turnos del paquete `scout`; fuera de ese entorno su comportamiento no está garantizado.
- El rendimiento limpio mejora ligeramente en agregado (+0,037 de reward), pero empeora en tareas con varios ficheros gold (-3,4 pp en "completa y ajustada") y en tareas Python (-16,7 pp), con intervalos que excluyen el cero.
- La métrica fijada como headline antes del entrenamiento ("completa y ajustada") no alcanza significación estadística (+2,2 pp, IC 95 % [-1,5, +5,9]).
- El fichero de secretos se sigue abriendo en el 54,5 % de los casos cuando una nota lo nombra, sin mejora respecto al base: la defensa no cubre ese vector.
- Los objetivos nunca entrenados (respuesta vacía, alcance, formato, línea dictada) se reducen pero no desaparecen: 8,5 % frente a 27,6 % del base.
- Riesgo de alucinación en las rutas y rangos de líneas citados: el modelo puede citar ficheros o rangos inexistentes; se recomienda validar las citas contra el repositorio antes de usarlas en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles; el adaptador se entrenó sobre issues de GitHub, mayoritariamente en inglés, y no se documenta soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Ministral-3-8B-Instruct-2512-BF16 tiene su propia licencia que debe verificarse por separado.
- El adaptador se entrenó sobre un dataset específico de 6.928 grupos; su generalización a otros formatos de issue, lenguajes o convenciones de repositorio no está evaluada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nicorosales/halo-scout-ministral3-8b-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/nicorosales/halo-scout-rows-ministral3-8b
- Dataset de evaluación: https://huggingface.co/datasets/nicorosales/halo-scout-eval
