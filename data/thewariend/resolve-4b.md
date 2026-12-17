# thewariend/Resolve-4B

## Resumen

Resolve-4B es un modelo de clasificación de texto de 4.000 millones de parámetros desarrollado por TheWariend (bajo la línea de investigación TinyMind). Su propuesta diferencial es un componente llamado Experience Updater: una red neuronal entrenada que transforma decisiones pasadas de un flujo de trabajo en una modificación de pesos de una capa del modelo, en segundos y sin reentrenamiento. El modelo recibe evidencia, una pregunta y un conjunto de respuestas permitidas, y devuelve una decisión acompañada de una probabilidad calibrada por respuesta.

El modelo está construido sobre Qwen3.5-4B, aplicando la receta de entrenamiento publicada de JevK5 (Apache-2.0) con el código y los datos de sus autores. Soporta tres tipos de decisión: *judge* (sí o no sobre la evidencia), *choose* (selección de una opción de una lista, por ejemplo enrutado de peticiones) y *score* (puntuación de texto frente a una rúbrica en una escala definida por el usuario).

Es relevante porque aborda un problema práctico de los modelos congelados: la adaptación a dominios específicos sin reentrenamiento ni ingeniería de prompts extensa. El modelo reporta 202/231 aciertos (87,45%) en las 231 tareas públicas de JevBench, por delante de Jev 1.13.0 (86,58%) y de Qwen3.5-4B en el mismo esquema de decisión (80,09%). El acceso es mediante solicitud de early access, no mediante descarga abierta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (construido sobre Qwen3.5-4B según la receta de JevK5) |
| Parámetros totales | 4B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La información disponible indica que Resolve-4B es un *training run* de la receta publicada de JevK5, realizada por los autores de JevK5 (allebee y alibiserikbay), utilizando su código y sus datos de entrenamiento, partiendo de Qwen3.5-4B como modelo base. No se detallan en la model card la arquitectura interna (tipo de transformer, atención, etc.), el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable es el **Experience Updater**: una red neuronal aprendida que convierte el historial de decisiones de un flujo de trabajo en un cambio de pesos aplicado a una sola capa de Resolve-4B. Cada flujo de trabajo obtiene su propio cambio de pesos, y eliminarlo restaura el modelo original de forma inmediata. Según la model card, el proceso tarda segundos y no requiere reentrenamiento. En 53 tareas de decisión no vistas, con 32 decisiones pasadas, el modelo con las experiencias en los pesos alcanzó un 74,9% frente al 70,3% obtenido al insertar esas mismas decisiones en el prompt (diferencia de +4,7 puntos, con intervalo de confianza del 95% de [+0,8, +8,7]). En 27 tareas con etiquetas específicas de empresa, la diferencia fue de +7,5 puntos ([+3,7, +11,5]). Con 1.024 decisiones pasadas en 6 flujos de trabajo nuevos, la precisión en pesos alcanzó el 95,1%.

## Capacidades

- Clasificación de texto con salida de decisión y probabilidad calibrada por respuesta.
- Tres modos de decisión: *judge* (sí/no sobre evidencia), *choose* (selección entre opciones suministradas) y *score* (puntuación frente a rúbrica en escala definida).
- Aprendizaje continuo mediante el Experience Updater: adaptación a un flujo de trabajo concreto a partir de decisiones pasadas, sin reentrenamiento.
- Calibración de probabilidades: en 2.359 decisiones held-out, las probabilidades declaradas coinciden con la precisión observada con una desviación media de 1,2 puntos porcentuales.
- Enrutado de peticiones y clasificación con etiquetas personalizadas (por ejemplo, etiquetas propias de una empresa).
- No se mencionan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- **Enrutado de peticiones a equipos o departamentos**: el modelo recibe la petición del usuario como evidencia y una lista de equipos como opciones permitidas; devuelve el equipo elegido con su probabilidad, de modo que las decisiones con baja confianza se derivan a una persona.
- **Triaje de tickets de soporte**: con el modo *choose*, se clasifica cada ticket en categorías definidas por la organización; el Experience Updater permite ajustar el criterio con el historial de decisiones previas del equipo de soporte sin reentrenar.
- **Evaluación con rúbrica de textos o respuestas**: con el modo *score*, se puntúa un texto frente a una rúbrica y una escala definidas por el usuario, útil para control de calidad o evaluación de proveedores.
- **Verificación de evidencias en flujos documentales**: con el modo *judge*, se responde sí o no a preguntas como si un documento cumple un requisito, con probabilidad asociada para decidir si se escala a revisión humana.
- **Clasificación con etiquetas propias de empresa**: la model card reporta mejoras de +7,5 puntos frente a insertar las decisiones en el prompt en tareas con etiquetas específicas de empresa, lo que lo hace adecuado para taxonomías internas.
- **Adaptación progresiva a flujos de trabajo nuevos**: en flujos con reglas no escritas, la precisión en pesos pasa del 40,8% sin experiencias al 80,7% con 32 decisiones pasadas y al 93,8% con 128, lo que permite desplegar el modelo en dominios nuevos y mejorarlo con el uso.
- **Ejecución local en portátil**: la model card indica que el modelo corre en un MacBook Air, lo que permite escenarios de decisión en el dispositivo sin depender de la nube.

## Benchmarks y rendimiento

Resultados en las 231 tareas públicas de JevBench (tiers easy, original y hard):

| Sistema | Aciertos | Precisión |
|---|---:|---:|
| Resolve-4B | 202 / 231 | 87,45% |
| Jev 1.13.0 | 200 / 231 | 86,58% |
| Qwen3.5-4B (mismo esquema de decisión) | 185 / 231 | 80,09% |

Efecto del Experience Updater en 53 tareas de decisión no vistas con 32 decisiones pasadas:

| Tareas | Antes | En el prompt | En los pesos | Pesos − prompt |
|---|---:|---:|---:|---:|
| Tareas de decisión (53) | 66,1% | 70,3% | 74,9% | +4,7 [+0,8, +8,7] |
| Etiquetas específicas de empresa (27) | 44,7% | 63,3% | 70,8% | +7,5 [+3,7, +11,5] |

Rendimiento en 12 flujos de trabajo con reglas no escritas (64 preguntas nuevas cada uno):

| Decisiones pasadas | En el prompt | En los pesos |
|---|---:|---:|
| Ninguna | 40,8% | 40,8% |
| 32 | 77,2% | 80,7% |
| 128 | 85,8% | 93,8% |

Progresión con el volumen de experiencia en 6 flujos de trabajo nuevos:

| Decisiones pasadas | 32 | 128 | 512 | 1.024 |
|---|---:|---:|---:|---:|
| En los pesos | 56,0% | 78,4% | 91,4% | 95,1% |

Calibración: en 2.359 decisiones held-out, las probabilidades declaradas coinciden con la precisión observada con una desviación media de 1,2 puntos porcentuales.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. Con 4B de parámetros, la inferencia en precisión completa requeriría aproximadamente 8 GB de VRAM, y en cuantización de 4 bits alrededor de 2-3 GB, pero estos cálculos son estimaciones generales y no están confirmados por el autor.
- **GPU recomendadas**: no disponible.
- **Compatibilidad con GPU de consumo**: la model card indica que el modelo corre en un MacBook Air, lo que sugiere viabilidad en hardware de consumo, aunque no se especifican requisitos exactos.
- **Opciones de despliegue**: no disponible. El acceso es mediante solicitud de early access, y el autor configura el modelo sobre las decisiones del cliente.
- **Latencia y throughput**: no disponible. El Experience Updater aplica el cambio de pesos "en segundos", según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | JevBench (231 tareas) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Resolve-4B | 4B | no disponible | 87,45% | no disponible | Early access bajo solicitud |
| Jev 1.13.0 | no disponible | no disponible | 86,58% | no disponible | Resultados públicos en GitHub |
| Qwen3.5-4B (mismo esquema de decisión) | 4B | no disponible | 80,09% | no disponible en esta ficha | Público en Hugging Face |
| JevK5 (receta base) | no disponible | no disponible | no disponible | Apache-2.0 | Público en GitHub y Hugging Face |

## Limitaciones y advertencias

- **Acceso restringido**: el modelo no está disponible para descarga directa; requiere solicitud de early access y configuración por parte del autor.
- **Licencia no especificada**: la model card no indica la licencia de Resolve-4B, lo que impide evaluar su uso comercial.
- **Idiomas no especificados**: no se documenta el soporte multilingüe; los benchmarks presentados están en inglés.
- **Longitud de contexto no documentada**: no se indica la ventana de contexto máxima, relevante para evidencias largas.
- **Tipo de tarea acotado**: el modelo está diseñado para clasificación y decisión, no para generación libre, código, matemáticas ni visión.
- **Dependencia del Experience Updater**: las mejoras reportadas se obtienen con el componente Experience Updater; sin él, el rendimiento base es inferior (66,1% antes de experiencias en las 53 tareas no vistas).
- **Riesgo de alucinación**: no se documenta; al ser un modelo de clasificación con probabilidades calibradas, el riesgo se traslada a decisiones incorrectas con confianza alta, mitigable con umbrales y derivación a revisión humana.
- **Sesgos**: no se documentan sesgos conocidos ni la composición del dataset de entrenamiento.
- **Verificación independiente**: los resultados de JevBench y de los experimentos con el Experience Updater proceden del propio autor; no se han localizado evaluaciones independientes en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/thewariend/Resolve-4B
- Página del modelo: https://thewariend.com/research/tinymind/resolve-4b
- Solicitud de early access: https://thewariend.com/research/tinymind/resolve-4b/early-access
- Paper (Experience Updater): https://thewariend.com/research/experience-updater
- Paper (arXiv 2612.23287): https://arxiv.org/abs/2612.23287
- PDF (Zenodo, DOI 10.5281/zenodo.25177221): https://doi.org/10.5281/zenodo.25177221
- GitHub del proyecto: https://github.com/TheWariend/tinyMind
- Repositorio JevK5: https://github.com/allebee/jevk5
- Modelo JevK5 en Hugging Face: https://huggingface.co/alibiserikbay/JevK5
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- JevBench (resultados v1.2): https://github.com/fstandhartinger/jevbench/blob/609a664e81f46e03731600bd7bd9f1b7a61257c5/results/v1.2/jevbench-v1.2-per-task.json
- JevBench (datasets públicos): https://github.com/fstandhartinger/jevbench/tree/fd54ea7dc02bbe29c6ac8f6e015a54cdcff26805/datasets/public
- Web del autor: https://thewariend.com
