# ThakiCloud/ThakiEdu-1.7B-v0.1

## Resumen

ThakiEdu-1.7B-v0.1 es un modelo de lenguaje especializado en tareas educativas en coreano, desarrollado por ThakiCloud. Se trata de un destilado del modelo base Qwen3-1.7B, entrenado a partir de un profesor autoalojado de 27B parámetros, y orientado a tres tareas concretas: redacción de ítems de examen, razonamiento sobre puntuaciones de rúbrica y generación de pistas de tutoría paso a paso. Se publica como vista previa de investigación (research preview) y los pesos se distribuyen tanto fusionados en la raíz del repositorio como en forma de adaptador PEFT LoRA en el subdirectorio `lora/`.

El modelo resuelve un problema acotado pero relevante para el sector educativo coreano: disponer de un modelo pequeño (1.720.574.976 parámetros) que quepa en hardware modesto y que ejecute tareas pedagógicas con un formato de salida consistente, algo que el Qwen3-1.7B base no hace de forma fiable. Según la model card, el checkpoint publicado supera 294 de 360 ítems (0,817) de un verificador interno específico de tarea, frente a 0,453 del modelo base, con una media de 0,830 en tres semillas.

Es relevante ahora porque demuestra una estrategia de destilación desde un profesor grande hacia un estudiante pequeño con formato de salida aprendido, y porque se publica bajo licencia Apache 2.0 con pesos abiertos, lo que permite evaluar y reproducir el pipeline. Conviene subrayar que las cifras provienen de un conjunto sintético interno, no de un benchmark sellado, y que el autor advierte explícitamente de que el modelo no es un calificador validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; los pesos se publican en bfloat16 |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados en la raiz) y adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros, y se obtiene mediante destilación desde un profesor autoalojado de 27B parámetros. El resultado se publica de dos formas equivalentes: pesos fusionados listos para cargar con `AutoModelForCausalLM` y un adaptador LoRA que puede aplicarse con PEFT sobre `Qwen/Qwen3-1.7B` en la revisión `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`. El entrenamiento y la evaluación se realizaron con el modo de razonamiento desactivado (`enable_thinking=False`), y el modelo aprende un formato de salida concreto con las secciones `[풀이 요약]` (resumen de la resolución) y `[최종 답변]` (respuesta final).

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el estudiante se entrenó sobre el formato de salida que exigen los verificadores, lo que explica que supere al profesor de 27B en esa métrica concreta; el propio autor aclara que esto no constituye una afirmación de que el modelo de 1,7B sea mejor que el de 27B. La evaluación se hizo con decodificación greedy sobre 360 ítems retenidos, con verificación sintética y no con evaluadores humanos.

## Capacidades

- Generación de texto en coreano orientada a contenido educativo.
- Redacción de ítems de examen y preguntas de evaluación.
- Razonamiento sobre puntuaciones de rúbrica (coincidencia con rúbricas sintéticas, no con evaluadores humanos).
- Generación de pistas de tutoría paso a paso, con formato de resumen de resolución y respuesta final.
- Formato de salida estructurado aprendido durante el entrenamiento (`[풀이 요약]` / `[최종 답변]`).
- Modo de razonamiento desactivable; el modelo fue entrenado y evaluado con las etiquetas think desactivadas.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes multi-paso ni capacidades multimodales (visión o audio).
- Capacidad multilingüe limitada al coreano según los metadatos del repositorio.

## Casos de uso

- Generación de borradores de ítems de examen: el modelo produce preguntas y enunciados en coreano siguiendo el formato aprendido, útil para que un equipo docente parta de un borrador y lo revise manualmente antes de publicarlo.
- Asistencia en la corrección con rúbrica: dado un texto de respuesta y una rúbrica, el modelo razona sobre la puntuación; debe emplearse como sugerencia para el docente y nunca como calificador automático, dado el QWK de 0,21-0,34 frente a evaluadores humanos.
- Tutoría con pistas graduadas: integrado en una plataforma de aprendizaje, genera pistas de un solo paso sin revelar la respuesta; requiere un guardián del lado del servidor que regenere o enmascare la salida cuando aparezca la respuesta directa.
- Prototipado de asistentes educativos en coreano: al ser un modelo de 1,7B con licencia Apache 2.0, permite desplegar un servicio de pruebas en una sola GPU consumer sin costes de licencia.
- Investigación sobre destilación: los pesos fusionados y el adaptador LoRA permiten reproducir y comparar el pipeline de destilación desde un profesor de 27B hacia un estudiante de 1,7B.
- Evaluación de formatos de salida estructurados: sirve como caso de estudio de cómo el ajuste fino sobre un formato concreto mejora la tasa de aprobación en verificadores que exigen ese formato.
- Filtrado y preclasificación de contenido educativo: puede generar metadatos o resúmenes de ejercicios en coreano antes de pasarlos a un modelo mayor o a un revisor humano.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto retenido interno de 360 ítems (verificadores sintéticos, no un benchmark sellado), decodificación greedy:

| Modelo | Tasa de aprobación en retenido | Nota |
|---|---|---|
| Qwen3-1.7B base | 163/360 = 0,453 | mismos prompts y verificadores |
| ThakiEdu-1.7B, checkpoint publicado (semilla 28) | 294/360 = 0,817 (repetición 296/360 = 0,822) | remedido sobre los pesos fusionados publicados |
| ThakiEdu-1.7B, media de 3 semillas | 0,830 (semillas 28/29/30 = 0,817/0,881/0,792) | cada semilla remedida sobre sus pesos fusionados |
| Profesor de 27B (autoalojado, sin razonamiento, mismos prompts) | 289/360 = 0,803 | línea de referencia, no cota superior |

Desglose por tarea (semilla 28, pesos fusionados): evaluación 141/190, examen 189/195, tutoría 170/194; el modelo base obtiene 74/190, 111/195 y 18/194 respectivamente. La variación al evaluar dos veces los mismos pesos fusionados es de ±2 ítems. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 3,5 GB solo para los pesos, más memoria para el contexto y las activaciones; con cuantización de 8 bits bajaría a unos 1,8 GB y con 4 bits a cerca de 1 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 con contexto moderado; A100 o H100 para despliegues con concurrencia alta.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090, y previsiblemente en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` en el repositorio), endpoints compatibles; llama.cpp, Ollama o vLLM no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea educativa coreana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiEdu-1.7B-v0.1 | 1,72B | No disponible | 0,817 en verificador interno (360 ítems) | Apache 2.0 | Pesos fusionados y adaptador LoRA en Hugging Face |
| Qwen3-1.7B (base) | 1,72B | No disponible | 0,453 en el mismo verificador | Apache 2.0 | Hugging Face |
| ThakiEdu-1.7B-v0.2 | 1,72B | No disponible | No disponible | No disponible en la informacion proporcionada | Solo adaptador PEFT en Hugging Face |
| Profesor de 27B (autoalojado, no publicado) | 27B | No disponible | 0,803 en el mismo verificador | No aplica (no publicado) | No disponible |

La comparación con modelos de propósito general de tamaño similar solo es posible en la métrica interna del autor, que mide el ajuste al formato de salida esperado y no la calidad pedagógica absoluta.

## Limitaciones y advertencias

- No es un calificador validado: la concordancia con puntuaciones humanas (QWK) fue de 0,21-0,34 en los estudios del autor (el estudiante de 1,7B, 0,21-0,27), frente a 0,638 entre evaluadores humanos. Coincidir con rúbricas sintéticas no equivale a corregir redacciones reales.
- Fuga de respuestas en tutoría: sin guardián, el modelo enuncia la respuesta directamente en aproximadamente el 11,8 % de los casos según un juez independiente; un guardián del lado del servidor lo reduce al 0,2 % a costa de un 5,6 % de fallback, pero ese guardián no forma parte del repositorio.
- Las cifras de rendimiento proceden de un conjunto sintético interno de 360 ítems y no de un benchmark sellado; la variación entre repeticiones es de ±2 ítems y entre semillas de casi 0,09.
- El modelo supera al profesor de 27B en la métrica interna porque fue entrenado sobre el formato exacto que exigen los verificadores; no debe interpretarse como una ventaja general de calidad.
- Idioma limitado al coreano; no se documenta rendimiento en castellano ni en otros idiomas.
- No se documenta longitud de contexto, soporte de tool calling ni capacidades multimodales; conviene verificar estos extremos antes de integrarlo en producción.
- Es una vista previa de investigación (research preview); la licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de calidad ni de idoneidad para evaluación educativa real.
- Riesgo de alucinación no cuantificado en la información disponible; en tareas de contenido educativo conviene validación humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Versión v0.2 (adaptador PEFT): https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.2
- ThakiEdu-Tutor-1.7B-v0.1: https://huggingface.co/ThakiCloud/ThakiEdu-Tutor-1.7B-v0.1
- ThakiEdu-Document-1.7B-v0.1: https://huggingface.co/ThakiCloud/ThakiEdu-Document-1.7B-v0.1
- ThakiEdu-Admin-1.7B-v0.1: https://huggingface.co/ThakiCloud/ThakiEdu-Admin-1.7B-v0.1
- ThakiEdu-Embedding-KO-v0.1: https://huggingface.co/ThakiCloud/ThakiEdu-Embedding-KO-v0.1
- ThakiEdu-Reranker-KO-v0.1: https://huggingface.co/ThakiCloud/ThakiEdu-Reranker-KO-v0.1
- ThakiEdu-Reranker-KO-v0.2: https://huggingface.co/ThakiCloud/ThakiEdu-Reranker-KO-v0.2
- ThakiEdu-Safety-KO-568M-v0.1: https://huggingface.co/ThakiCloud/ThakiEdu-Safety-KO-568M-v0.1
- ThakiEdu-Classifier-KO-568M-Top3-v0.1: https://huggingface.co/ThakiCloud/ThakiEdu-Classifier-KO-568M-Top3-v0.1
- Colección de la familia ThakiEdu: https://huggingface.co/collections/ThakiCloud/thakiedu-korean-education-and-statute-search-6b0d09302cbcb3cea9d70fc5
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.1/blob/main/MODEL_CARD.ko.md
