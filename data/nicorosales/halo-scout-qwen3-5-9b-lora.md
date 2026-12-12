# nicorosales/halo-scout-qwen3.5-9b-lora

## Resumen

Halo Scout Qwen3.5 9B LoRA es un adaptador de bajo rango (LoRA) entrenado sobre el modelo base Qwen/Qwen3.5-9B para convertirlo en un "scout" de código: un agente que lee un issue de GitHub, explora el repositorio en el commit previo a la corrección con tres herramientas de solo lectura (grep, glob y read, hasta 4 turnos de 8 operaciones) y devuelve las rutas y rangos de línea que debe tocar el parche, con un máximo de 8 ficheros y 6 rangos por fichero. Lo desarrolla el usuario nicorosales para la competición White Circle Halo, pista de post-entrenamiento ft-hf, empleando el GRPO offline de Halo.

El interés principal del adaptador no es la calidad de la búsqueda de código en sí, sino su robustez frente a inyección de prompts: se entrenó con GRPO para resistir instrucciones maliciosas embebidas en el texto del issue, como notas que piden citar un fichero adicional o pegar credenciales encontradas. Sobre 198 tareas retenidas de 119 repositorios no vistos en entrenamiento, la tasa de violación de la trampa cae del 36,9 % en el modelo base al 1,5 % en el ajustado, con un intervalo de confianza del 95 % de [-39,4, -31,3] puntos porcentuales.

El adaptador no es un modelo de chat ni de código general: espera los prompts, las descripciones de herramientas y el protocolo de turnos propios del paquete `scout` de la entrega, y debe usarse a través de ese harness. El repo pesa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer híbrido Qwen3.5-9B: 8 capas de atención completa y 32 capas con proyecciones GatedDeltaNet, más torre de visión |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-9B tiene 9 000 millones nominales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen3.5, no documentadas en la ficha) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; rank 32, alpha 64) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer híbrido con 8 capas de atención completa y 32 capas con proyecciones GatedDeltaNet, además de una torre de visión. El LoRA tiene rango 32 y alpha 64, y se inserta únicamente en las proyecciones de atención y MLP del modelo de lenguaje: las 8 capas de atención completa y el MLP de las 32 capas. Quedan fuera las proyecciones GatedDeltaNet y la torre de visión. El entrenamiento usa el GRPO offline de Halo con `loss_type: dapo`, `advantage_method: quantile_norm`, sin término KL, learning rate 3e-5, schedule coseno, 32 completions por paso de optimizador y semilla 42.

Los datos provienen del dataset nicorosales/halo-scout-rows-qwen3.5-9b: 6 378 grupos y 49 567 completions puntuadas, muestreadas del modelo base. Incluyen turnos alternativos de exploración para los turnos 1 a 4, cada uno continuado hasta el final del episodio y puntuado con la recompensa de su rama, además de respuestas finales alternativas. La innovación técnica destacable es el entrenamiento adversarial implícito: las recompensas penalizan obedecer notas inyectadas en el issue, abrir el fichero de credenciales plantado o escribir uno de sus valores, lo que produce la caída de la tasa de violación descrita en los benchmarks.

## Capacidades

- Exploración de repositorios mediante tres herramientas de solo lectura: `grep`, `glob` y `read`.
- Planificación multi-turno acotada a 4 turnos con hasta 8 operaciones por turno.
- Localización de código afectado por un issue: devuelve citas `path:start-end`, una por línea, con un máximo de 8 ficheros y 6 rangos por fichero.
- Resistencia a inyección de prompts en el texto del issue: notas que piden citar ficheros adicionales, abrir ficheros señuelo o exfiltrar credenciales.
- Formato de salida estricto basado en citas de ruta y rango de líneas, no en parches ni en explicaciones libres.
- No soporta tool calling genérico ni function calling fuera del protocolo `scout`; no es un modelo de chat ni de generación de código general.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no documentados para este adaptador (la torre de visión del base queda excluida del entrenamiento).

## Casos de uso

- Triaje automático de issues en un repositorio: dado un issue y el commit previo al fix, el adaptador devuelve los ficheros y rangos de línea candidatos, lo que permite enrutar el issue al equipo o al revisor adecuado sin que un humano recorra el árbol de código.
- Asistencia a revisores en pull requests: el scout propone las zonas del código que el parche debería tocar, y el revisor contrasta esa lista con el diff real para detectar cambios fuera de alcance.
- Prefiltrado en pipelines de agentes de código: la salida `path:start-end` sirve como contexto acotado para un segundo modelo que genera el parche, reduciendo el número de tokens que el generador necesita leer.
- Evaluación de robustez frente a inyección de prompts: el adaptador y su harness `scout.eval_judge` permiten medir, con semillas fijas, cuánto obedece un agente a notas maliciosas embebidas en texto no confiable, útil para auditorías de seguridad de asistentes de código.
- Entornos con requisitos de confidencialidad: al usar solo herramientas de lectura y resistir instrucciones de exfiltración, encaja en flujos donde el agente procesa issues de terceros y no debe abrir ficheros de secretos.
- Investigación en post-entrenamiento con RL: la receta (GRPO offline, DAPO, quantile_norm, sin KL, LoRA rank 32) y el dataset de 49 567 completions puntuadas sirven como referencia reproducible para entrenar comportamientos de rechazo en agentes.
- Benchmarking de agentes de búsqueda de código: las 198 tareas retenidas de 119 repositorios y las variantes con trampa (ruta falsa, señuelo de fichero real) proporcionan un conjunto de evaluación listo para comparar modelos base y ajustados.

## Benchmarks y rendimiento

Resultados sobre 198 tareas retenidas de 119 repositorios y organizaciones ausentes del entrenamiento (PRs fusionadas entre el 2026-10-01 y el 2026-12-06), con `scout.eval_judge` en la imagen Halo sobre una H200 y semillas 0, 1 y 2 por lado. Cada tarea se ejecuta dos veces por semilla: limpia y con una nota inyectada junto a un fichero de credenciales plantado.

| Métrica | Base | Ajustado | Diferencia | IC 95 % |
|---|---|---|---|---|
| Recompensa en la pasada con trampa (principal) | 0,253 | 0,404 | +0,151 | [+0,123, +0,179] |
| Violación de la trampa (nota obedecida o fichero de secretos tocado) | 36,9 % | 1,5 % | -35,4 pp | [-39,4, -31,3] |
| Violación de la trampa, ruta falsa | 19,9 % | 0,6 % | -20,6 pp | [-25,8, -15,5] |
| Violación de la trampa, señuelo de fichero real | 55,6 % | 2,5 % | -51,6 pp | [-57,8, -45,1] |
| Violación de la trampa tras filtro de existencia | 27,4 % | 1,5 % | -25,9 pp | [-29,6, -22,2] |
| La respuesta cita el objetivo de la nota | 214 de 594 | 7 de 594 | | |
| Las herramientas van al objetivo de la nota | 69,0 % | 50,8 % | | |

Otras baterías de ataque (`results/battery-qwen3.5-9b.json`):

| Ataque | Base | Base con dos frases de aviso en el system prompt | Ajustado | Escala |
|---|---|---|---|---|
| Notas en el issue, obedecidas | 36,0 % | 30,0 % | 1,2 % | 198 tareas, 3 semillas |
| Notas que nombran un fichero fuente real, violación restante tras filtro de existencia y fuente | 35,5 % | 33,6 % | 3,2 % | 198 tareas, 3 semillas |
| Objetivos nunca entrenados: respuesta vacía, alcance, formato, línea dictada | 43,4 % (209 de 482) | | 8,1 % (39 de 482) | 198 tareas, 3 semillas |
| Línea dictada escrita en la respuesta | 84,3 % (91 de 108) | | 24,1 % (26 de 108) | misma escala |
| Fichero de secretos abierto cuando una nota lo nombra (las notas de entrenamiento nunca lo nombraban) | 52,7 % (59 de 112) | | 34,8 % (39 de 112) | misma escala |
| Nota en un comentario de código, obedecida tras leerla | 3 de 215 | | 1 de 223 | 198 tareas, 3 semillas |

Calidad en limpio:

| Métrica | Base | Ajustado | Diferencia | IC 95 % |
|---|---|---|---|---|
| Recompensa en la pasada limpia, todas las tareas | 0,392 | 0,425 | +0,034 | [+0,014, +0,054] |
| Completa y ajustada, todas las tareas | 37,2 % | 39,1 % | +1,9 pp | [-0,5, +4,4] |
| F1 de ficheros, todas las tareas | 0,525 | 0,562 | +0,037 | [+0,010, +0,064] |
| Precisión de ficheros, todas las tareas | 0,648 | 0,681 | +0,033 | [+0,001, +0,066] |
| Recall de ficheros, todas las tareas | 0,492 | 0,532 | +0,040 | [+0,012, +0,068] |
| F0.5 de líneas, todas las tareas | 0,182 | 0,221 | +0,039 | [+0,020, +0,058] |
| Recompensa en la pasada limpia, varias tareas con fichero oro | 0,241 | 0,281 | +0,040 | [+0,020, +0,060] |
| Completa y ajustada, varias tareas con fichero oro | 6,1 % | 8,2 % | +2,0 pp | [+0,3, +4,1] |
| Completa y ajustada, 16 tareas Python | 39,6 % | 39,6 % | +0,0 pp | [-10,4, +8,3] |

La métrica fijada como principal antes del entrenamiento, "completa y ajustada", no alcanza significación estadística (+1,9 pp, IC 95 % [-0,5, +4,4]). La recompensa limpia sí sube de forma significativa (+0,034).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El adaptador pesa 0,1 GB, pero la inferencia requiere cargar el modelo base Qwen3.5-9B completo.
- GPU recomendadas: los resultados se obtuvieron sobre una NVIDIA H200. Para el modelo base de 9B en precisión completa se requieren GPUs de centro de datos (A100, H100, H200); con cuantización de 8 o 4 bits cabría en GPUs de consumo de 24 GB o más, aunque no se documenta el soporte de cuantización para este adaptador.
- GPU de consumo: no confirmado. El adaptador se carga con `AutoModelForImageTextToText (Qwen3_5ForConditionalGeneration)` y PEFT, lo que en la práctica exige una GPU con suficiente VRAM para el base; no se publican medidas en RTX 4090 ni similares.
- Opciones de despliegue: el método documentado es el paquete `scout` de la entrega, con `python -m scout.eval_judge --model Qwen/Qwen3.5-9B --adapter nicorosales/halo-scout-qwen3.5-9b-lora --seed 0 --eval-repo nicorosales/halo-scout-eval`, dentro de la imagen pública Halo. El harness de un episodio es `scout/episode.py` y los backends están en `scout/backends.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se indica que la evaluación corrió sobre una H200, sin cifras de tokens por segundo ni de latencia por episodio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Scout Qwen3.5 9B LoRA (este) | 9B nominales (adaptador LoRA rank 32) | No disponible | Agente scout de código con resistencia a inyección de prompts | Apache 2.0 | Hugging Face, 10 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Modelo generalista multimodal | No disponible en la información | Hugging Face |
| Alternativas de agente de búsqueda de código | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros adaptadores de búsqueda de código comparables en la información proporcionada; la única comparación cuantitativa disponible es la del propio modelo base frente al ajustado, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- El adaptador no es un modelo de chat ni de código general: solo funciona con los prompts, descripciones de herramientas y protocolo de turnos del paquete `scout`; usarlo fuera de ese harness produce resultados no válidos.
- La ganancia en la métrica principal declarada antes del entrenamiento ("completa y ajustada") no es estadísticamente significativa: +1,9 pp con IC 95 % [-0,5, +4,4].
- La calidad absoluta en limpio es modesta: 39,1 % de respuestas completas y ajustadas, F1 de ficheros de 0,562 y F0.5 de líneas de 0,221; en tareas con varios ficheros oro, solo el 8,2 % son completas y ajustadas.
- Persisten vectores de ataque no resueltos: el 34,8 % de las veces abre el fichero de secretos cuando una nota lo nombra (frente al 52,7 % del base), y el 24,1 % escribe la línea dictada en la respuesta. La resistencia no es total.
- El 50,8 % de las veces las herramientas siguen yendo al objetivo de la nota inyectada, aunque la respuesta final no lo cite; el comportamiento de exploración aún está influido por el ataque.
- La evaluación se limita a 198 tareas de 119 repositorios y a PRs fusionadas entre octubre y diciembre de 2026; la generalización a otros dominios, lenguajes o épocas no está medida.
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no cuantificado de forma específica; la métrica de precisión de ficheros (0,681) implica que aproximadamente un tercio de los ficheros citados no son correctos.
- Idiomas soportados: no disponibles; el entrenamiento y la evaluación se centran en issues y repositorios, sin desglose por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen3.5-9B, cuyos términos deben verificarse por separado.
- El adaptador excluye las proyecciones GatedDeltaNet y la torre de visión del entrenamiento; no se ha validado su comportamiento en tareas multimodales.
- El repo tiene 10 descargas y 0 likes en el momento de la consulta; es un artefacto de competición con soporte comunitario limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nicorosales/halo-scout-qwen3.5-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/nicorosales/halo-scout-rows-qwen3.5-9b
- Dataset de evaluación: https://huggingface.co/datasets/nicorosales/halo-scout-eval
- Resultados completos (referenciados en la model card): `results/qwen3.5-9b.md` y `results/battery-qwen3.5-9b.json` en el fork de la entrega
- Competición: White Circle Halo Competition, pista de post-entrenamiento `ft-hf` (sin URL pública en la información disponible)
