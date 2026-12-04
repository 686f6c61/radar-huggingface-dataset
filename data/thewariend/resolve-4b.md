# thewariend/Resolve-4B

## Resumen

Resolve-4B es un modelo de clasificación de texto especializado en toma de decisiones estructurada, desarrollado por TheWariend bajo el paraguas de su proyecto TinyMind. Se trata de un modelo post-entrenado a partir de Qwen3.5-4B que, en lugar de generar texto libre, recibe tres entradas —evidencia, una pregunta y un conjunto de respuestas permitidas— y devuelve una decisión acompañada de una probabilidad calibrada por cada respuesta posible. Esto permite distinguir entre decisiones en las que el modelo tiene alta confianza y aquellas que conviene derivar a una persona.

Su rasgo diferencial es el llamado Experience Updater, una red neuronal aprendida que transforma decisiones pasadas de un flujo de trabajo en una modificación de pesos sobre una única capa del modelo, aplicable en unos dos segundos y sin reentrenamiento. Cada flujo de trabajo mantiene su propia modificación, verificada contra su historial antes de usarse y reversible de inmediato al eliminarla. El modelo maneja tres tipos de decisión: judge (sí o no sobre la evidencia), choose (seleccionar una opción de una lista) y score (puntuar texto contra una rúbrica).

Con 4.000 millones de parámetros, el modelo está pensado para ejecutarse en hardware de consumo, según el autor en un MacBook Air. Su relevancia actual radica en la combinación de clasificación calibrada con aprendizaje continuo ligero, un enfoque poco habitual frente a los modelos generativos congelados tras el entrenamiento. El acceso es por solicitud de early access, no abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (post-entrenado desde Qwen3.5-4B); incluye Experience Updater como red aprendida que modifica una capa |
| Parametros totales | 4B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

Resolve-4B parte de Qwen3.5-4B y se somete a un post-entrenamiento orientado a decisiones estructuradas, en lugar de a generación de texto abierta. La tarea se formula como clasificación: dada una evidencia, una pregunta y un conjunto cerrado de respuestas, el modelo emite una decisión con una probabilidad asociada a cada opción. El autor no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal es el Experience Updater, una red aprendida que convierte el historial de decisiones de un flujo de trabajo en un cambio de pesos aplicado a una sola capa del modelo. El proceso tarda aproximadamente dos segundos, no requiere reentrenamiento, mantiene intactos los pesos originales y es reversible: al eliminar la modificación se recupera el modelo base. Cada flujo de trabajo cuenta con su propia modificación, que se valida contra sus decisiones pasadas antes de activarse. El autor reporta que, con 128 decisiones pasadas, la precisión en flujos nuevos con reglas no escritas alcanza el 79,3 %, frente al 77,2 % obtenido al incluir esas mismas decisiones en el prompt, con un uso de tokens por decisión unas diez veces menor (143 frente a ~1.530).

## Capacidades

- Clasificación de decisiones estructuradas en tres modalidades: judge (sí/no sobre la evidencia), choose (selección de una opción de una lista aportada) y score (puntuación de texto contra una rúbrica con escala definida por el usuario).
- Salida con probabilidad calibrada por respuesta, lo que permite umbrales de confianza y derivación a revisión humana.
- Aprendizaje continuo mediante el Experience Updater: incorporación de decisiones pasadas de un flujo de trabajo en los pesos en unos dos segundos.
- Calibración verificada: en 2.359 decisiones reservadas, las probabilidades declaradas coinciden con la precisión observada con un margen medio de 1,2 puntos porcentuales.
- Ejecución en hardware de consumo (el autor cita un MacBook Air).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Enrutamiento de solicitudes a equipos: el modelo recibe la petición del usuario como evidencia y la lista de equipos como opciones en modalidad choose, devolviendo el equipo asignado con su probabilidad; las solicitudes con baja confianza se derivan a un humano.
- Verificación de cumplimiento normativo: en modalidad judge, evalúa si un documento o una acción cumple una política concreta (sí/no) sobre la evidencia aportada, con probabilidad calibrada para decidir si requiere revisión.
- Triaje de tickets de soporte: clasifica cada ticket contra un conjunto cerrado de categorías y prioridades, aprovechando el Experience Updater para adaptarse a los criterios específicos del equipo sin reentrenar.
- Puntuación de calidad de contenido: en modalidad score, evalúa textos contra una rúbrica definida por el usuario (por ejemplo, claridad o adecuación a guía de estilo) y devuelve una puntuación con probabilidad asociada.
- Moderación de contenido con criterios propios: clasifica publicaciones contra las reglas de una comunidad concreta, aprendiendo de las decisiones históricas de los moderadores mediante el Experience Updater.
- Automatización de decisiones repetitivas en operaciones: procesos con criterios estables (aprobación de gastos, validación de datos) donde el modelo aprende de decisiones pasadas y reduce el coste en tokens frente a incluir el historial completo en cada prompt.
- Asistencia a revisión documental: filtrado previo de documentos que requieren atención humana, usando la probabilidad calibrada para ordenar la cola de revisión.

## Benchmarks y rendimiento

Resultados publicados por el autor en JevBench (231 tareas públicas en los niveles easy, original y hard):

| Sistema | Correctas | Precision |
|---|---|---|
| Resolve-4B | 202 / 231 | 87,45 % |
| Jev 1.13.0 | 200 / 231 | 86,58 % |
| Qwen3.5-4B (mismo setup de decisión) | 185 / 231 | 80,09 % |

Resultados del Experience Updater en 12 flujos nuevos con reglas no escritas (64 preguntas nuevas cada uno):

| Decisiones pasadas | En el prompt | En los pesos |
|---|---|---|
| Ninguna | 40,8 % | 40,6 % |
| 8 | 67,2 % | 47,5 % |
| 32 | 77,2 % | 65,6 % |
| 128 | no disponible | 79,3 % |

Otros datos reportados: en 53 tareas de decisión no vistas, 32 decisiones pasadas elevaron la precisión del 66,1 % al 70,5 % (+4,5 pp, IC 95 % [+1,4, +7,8], 30 de 53 tareas mejoraron), y del 44,7 % al 67,9 % en etiquetas específicas de empresa. En 2.359 decisiones reservadas, la calibración presenta un error medio de 1,2 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 4B parámetros, una cuantización de 4 bits requeriría aproximadamente 2-3 GB y en FP16 en torno a 8 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; el autor indica que funciona en un MacBook Air, lo que sugiere viabilidad en hardware de consumo.
- Viabilidad en GPU de consumo: sí, según el autor, en equipos tipo MacBook Air; no se especifican modelos concretos de GPU.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponibles; el autor solo indica que el Experience Updater aplica cambios en unos dos segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Resolve-4B | 4B | no disponible | 87,45 % | no disponible | Early access por solicitud |
| Qwen3.5-4B | 4B | no disponible | 80,09 % (mismo setup) | no disponible | Público en Hugging Face |
| Jev 1.13.0 | no disponible | no disponible | 86,58 % | no disponible | Resultados públicos en GitHub |

Resolve-4B se compara directamente con Qwen3.5-4B, del que deriva, y con Jev 1.13.0 en el benchmark JevBench. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo.
- Riesgo de alucinación: el modelo está diseñado para clasificación sobre opciones cerradas, lo que reduce el riesgo de generar contenido libre, pero no se documentan evaluaciones específicas.
- Limitaciones de contexto o idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia no está disponible; el acceso es por solicitud de early access, lo que condiciona el uso comercial y la redistribución.
- El repositorio de Hugging Face figura con un tamaño de 0.0 GB, por lo que los pesos podrían no estar publicados en abierto.
- Los resultados de benchmarks proceden del propio autor y no se han verificado de forma independiente.
- El Experience Updater modifica los pesos por flujo de trabajo; conviene validar cada modificación contra el historial antes de usarla en producción, tal como indica el autor.
- La calibración reportada (1,2 pp de error medio) corresponde a un conjunto específico de decisiones reservadas y podría no generalizarse a otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thewariend/Resolve-4B
- Página del proyecto: https://thewariend.com/research/tinymind/resolve-4b
- Paper del Experience Updater: https://thewariend.com/research/experience-updater
- Repositorio GitHub: https://github.com/TheWariend/tinyMind
- Solicitud de early access: https://thewariend.com/research/tinymind/resolve-4b/early-access
- JevBench (resultados Jev 1.13.0): https://github.com/fstandhartinger/jevbench/blob/609a664e81f46e03731600bd7bd9f1b7a61257c5/results/v1.2/jevbench-v1.2-per-task.json
- JevBench (tareas públicas): https://github.com/fstandhartinger/jevbench/tree/fd54ea7dc02bbe29c6ac8f6e015a54cdcff26805/datasets/public
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
