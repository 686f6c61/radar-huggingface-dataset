# Sqwish/Kettei-Dot

## Resumen

Kettei Dot es un modelo de decisión de 1.078 millones de parámetros desarrollado por Sqwish, afinado a partir del modelo base IFM/K2-Horizon-0.9B. No es un modelo generativo al uso: su función es puntuar un conjunto de alternativas frente a una pregunta y un contexto, devolviendo la opción seleccionada junto con puntuaciones normalizadas para todas las opciones. Se orienta a tareas de enrutamiento de soporte, verificación de reglas explícitas y selección de herramientas, donde el modelo debe elegir entre un conjunto cerrado de respuestas en lugar de generar texto libre.

El modelo emplea la arquitectura K2HorizonForCausalLM (según la model card) y requiere ejecutar código personalizado mediante `trust_remote_code=True`, además de un paquete de referencia propio (Kettei) que proporciona el renderizador de decisiones. La interfaz de referencia limita la entrada a 4.096 tokens por defecto y rechaza entradas más largas. Su licencia es la kettei-community-model-license-1.0, una licencia "other" que conviene revisar antes de cualquier uso comercial.

Es relevante ahora porque representa una categoría de modelos pequeños y especializados en decisiones discretas, más baratos de desplegar que un LLM generativo y con salida estructurada (opción, índice, puntuaciones, logits y número de tokens de entrada). No obstante, el propio autor advierte que las puntuaciones son preferencias normalizadas entre las opciones ofrecidas, no probabilidades calibradas de acierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (custom_code) |
| Parametros totales | 1.078.285.824 |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | 4.096 tokens de entrada por defecto (entradas más largas rechazadas) |
| Tipos de cuantizacion | no disponible (pesos en BF16; ~2,16 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | kettei-community-model-license-1.0 (other) |
| Formato de pesos | safetensors |
| Tamaño del repo | 2,2 GB |
| Modelo base | IFM/K2-Horizon-0.9B (finetune) |
| Salida | opción seleccionada, índice, puntuaciones por opción, logits, tokens de entrada |
| Librería | transformers |
| Pipeline | other |

## Arquitectura y entrenamiento

La model card indica que la arquitectura es K2HorizonForCausalLM, un modelo de la familia K2-Horizon del que no se detalla la estructura interna (transformer denso, MoE u otra). El modelo requiere ejecución de código personalizado, por lo que se recomienda revisar el código suministrado antes de habilitar `trust_remote_code=True`. El checkpoint se distribuye en safetensors con pesos en BF16 (aproximadamente 2,16 GB), y la ruta de referencia CUDA/BF16 se probó con NVIDIA RTX 6000 Ada, PyTorch 2.8.0+cu129 y Transformers 5.17.0.

Sobre el entrenamiento, la model card afirma explícitamente que no se incluye un informe completo de datos y procedimiento de entrenamiento. Menciona que el corpus asociado a ambos checkpoints incluye BANK (el texto se corta en la información disponible), sin más detalle sobre número de tokens, composición del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El modelo se apoya en un renderizador de decisión propio del paquete Kettei, que sustituye a una plantilla de chat genérica.

## Capacidades

- Puntuación de alternativas: dado un contexto y una pregunta, asigna puntuaciones normalizadas a cada opción y devuelve la elegida con su índice.
- Salida estructurada: opción, índice, lista de opciones, puntuaciones, logits e input_tokens, apta para integrarse en pipelines automatizados.
- Enrutamiento y clasificación cerrada: selección entre categorías predefinidas (por ejemplo, colas de soporte).
- Verificación de reglas explícitas: comprobación de condiciones frente a un contexto dado.
- Selección de herramientas: elección de una herramienta entre un conjunto ofrecido.
- Multilingüe: no disponible; la model card declara únicamente inglés.
- Tool calling generativo: no disponible; la selección de herramientas es una decisión entre opciones, no una llamada con argumentos.
- Generación de explicaciones: no soportada; la interfaz no genera justificaciones.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como contexto y la pregunta "¿qué cola debe recibir esta solicitud?" con opciones como Facturación, Soporte técnico y Envíos; devuelve la cola y una puntuación de preferencia por opción, útil para priorizar revisión manual cuando la puntuación es baja.
- Verificación de reglas de negocio: se plantea una regla y un contexto y se ofrecen opciones del tipo "cumple", "no cumple" o "requiere revisión", aprovechando la salida estructurada para automatizar comprobaciones en pipelines.
- Selección de herramientas en un agente: dado el estado de la conversación y una lista de herramientas disponibles, el modelo elige cuál invocar; encaja en orquestadores que luego ejecutan la herramienta elegida.
- Clasificación de intenciones en asistentes: con un conjunto cerrado de intenciones, el modelo asigna la más probable y permite umbralizar por puntuación para derivar casos ambiguos a un humano.
- Moderación o triaje de contenido: elección entre categorías de política predefinidas sobre un texto de entrada, con revisión adicional cuando las puntuaciones están repartidas.
- Enrutamiento en pipelines de datos: clasificación de documentos o registros en categorías fijas antes de procesamiento posterior, con la ventaja de una salida determinista y fácil de registrar (opción, índice y logits).
- Despliegue en hardware modesto: al ser un modelo de ~1.078 millones de parámetros en BF16 (~2,16 GB), puede ejecutarse en GPUs de consumo para tareas de decisión de baja latencia, siempre que se valide el comportamiento en el hardware objetivo.

## Benchmarks y rendimiento

La model card reporta evaluaciones separadas bajo recetas fijas, que no constituyen una puntuación combinada ni una afirmación de superioridad universal.

| Modelo | Correctas / 231 | Precisión | NLL (nats) | Brier | ECE10 |
|---|---:|---:|---:|---:|---:|
| Kettei Dot | 156 | 67,53% | 0,7524 | 0,4118 | 0,0681 |
| Kettei Core | 198 | 85,71% | 0,3711 | 0,2035 | 0,0496 |
| D3 Mini | 189 | 81,82% | 0,4162 | 0,2402 | 0,0678 |

En la muestra original fija DI-S12k (12.000 peticiones / 88.789 preguntas), Dot y Core obtuvieron 27,98 y 46,28 puntos bajo la fórmula histórica de skill-index 0.2.1; son puntos de índice, no porcentajes de acierto. El NLL/Brier/ECE10 macro por tarea fue de 1,1464 / 0,5513 / 0,1281 para Dot y 0,9476 / 0,4544 / 0,1023 para Core sobre 41 tareas elegibles.

| Componente local AA y denominador | Dot | Core | D3 Mini |
|---|---:|---:|---:|
| Precisión Omni, 600 | 11,50% | 24,17% | 34,50% |
| Precisión HLE, 513 | 18,13% | 15,59% | 11,89% |
| Precisión When2Call, 3.423 | 57,64% | 62,02% | 77,30% |
| F1 macro WildGuard, 2.396 campos / 801 peticiones | 84,96% | 91,74% | 95,21% |

La reconstrucción local de AA se completó con 5.588 peticiones / 7.227 preguntas por modelo sin errores en A100-SXM4-40GB; difiere del benchmark AA oficial y no se reclama índice AA. La diferencia de precisión Core–Mini es de +3,90 puntos, con intervalo pareado exploratorio del 95% de -1,30 a +9,09; los intervalos de NLL y Brier también incluyen cero. Los denominadores de los componentes no son agrupables.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 2,16 GB; la memoria en tiempo de ejecución es superior y no está cuantificada en la model card.
- GPU recomendadas: la ruta de referencia CUDA/BF16 se probó en NVIDIA RTX 6000 Ada; también se ejecutaron evaluaciones en A100-SXM4-40GB (M4 24 GiB para la evaluación Jev231).
- GPU de consumo: por tamaño de pesos, es plausible en GPUs de consumo con suficiente VRAM, pero la model card no establece rendimiento en hardware no probado.
- Opciones de despliegue: paquete de referencia Kettei (`pip install './kettei-0.1.0rc5-py3-none-any.whl[torch]'`) con `transformers` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card declara explícitamente que no hace afirmaciones de latencia ni de calidad por tarea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión Jev231 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kettei Dot | 1.078.285.824 | 4.096 tokens de entrada | 67,53% (156/231) | kettei-community-model-license-1.0 | Hugging Face (Sqwish/Kettei-Dot) |
| Kettei Core | no disponible | no disponible | 85,71% (198/231) | no disponible | referenciado en la model card |
| D3 Mini | no disponible | no disponible | 81,82% (189/231) | no disponible | referenciado en la model card |

Los tres modelos pertenecen a la misma familia de evaluación reportada por el autor. No se dispone de comparación con modelos de decisión de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones son preferencias normalizadas entre las opciones ofrecidas, no probabilidades calibradas de corrección ni de éxito de la acción.
- Cambiar el conjunto de opciones puede alterar todas las puntuaciones; la respuesta correcta puede no estar en la lista.
- El modelo no genera explicaciones; la interfaz devuelve solo la decisión y sus puntuaciones.
- Requiere ejecución de código personalizado (`trust_remote_code=True`); hay que revisar el código antes de habilitarlo.
- La entrada está limitada a 4.096 tokens por defecto y las entradas más largas se rechazan.
- Cobertura lingüística limitada al inglés; no se establece cobertura general de idiomas.
- No se ha publicado un informe completo de datos y procedimiento de entrenamiento, lo que dificulta auditar sesgos.
- La calibración universal no está establecida; el ECE10 es descriptivo y no garantiza calibración en aplicaciones concretas.
- Es necesario evaluar el orden y la redacción de las opciones, las entradas ambiguas y los ejemplos fuera de dominio antes de usar el modelo en producción.
- Las reglas de abstención o revisión deben validarse en datos reservados.
- La licencia kettei-community-model-license-1.0 es de tipo "other"; hay que revisar sus términos para uso comercial.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí el riesgo de elegir una opción incorrecta con puntuación alta.
- No se han establecido el rendimiento ni la latencia en hardware no probado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sqwish/Kettei-Dot
- Licencia: https://huggingface.co/Sqwish/Kettei-Dot/blob/main/LICENSE
- Artefactos (wheel de referencia): https://huggingface.co/Sqwish/Kettei-Dot/tree/main/artifacts
- Modelo base: IFM/K2-Horizon-0.9B (referenciado en la model card; sin URL explícita en la información disponible)
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
