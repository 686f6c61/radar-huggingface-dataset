# waddie/cloudmini-3.3

## Resumen

Cloudmini 3.3 es un modelo multimodal conversacional desarrollado por el usuario waddie, publicado en Hugging Face bajo el identificador `waddie/cloudmini-3.3`. Se trata de un ajuste fino (finetune) de `waddie/cloudmini-3.2`, construido sobre la familia Gemma 4 (etiqueta `gemma4`) en su variante E4B, con pesos en precisión BF16 y una pipeline declarada de `image-text-to-text`. El modelo está orientado a respuestas breves, conversaciones multipersona, preguntas sobre imágenes y llamada a herramientas (tool calling).

Esta revisión 3.3 añade una pasada LoRA únicamente sobre texto, entrenada con 1.000 conversaciones originales más ejemplos breves de identidad, conocimiento general, uso de herramientas y engagement. La adaptación LoRA se aplicó exclusivamente a las capas de lenguaje 12 a 41. El objetivo declarado por el autor es que el modelo utilice la conversación inmediata en lugar de asumir un contexto cuando un mensaje resulta ambiguo.

Con 7.941.100.874 parámetros según los metadatos del Hub y un tamaño de repositorio de 47,7 GB, el modelo se posiciona como una opción de tamaño medio para despliegues conversacionales multimodales. Su licencia es Gemma, lo que condiciona el uso comercial a los términos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E4B); capas de lenguaje 12-41 adaptadas mediante LoRA |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 en su variante E4B, con capacidad multimodal de entrada imagen-texto (`image-text-to-text`). Los pesos se distribuyen en formato safetensors en BF16. La model card indica que esta revisión parte de los pesos previos de la versión 3.3 y aplica una pasada de ajuste LoRA solo sobre texto, adaptando únicamente las capas de lenguaje 12 a 41.

El conjunto de entrenamiento de esta pasada LoRA comprende 1.000 conversaciones originales junto con ejemplos breves centrados en identidad, conocimiento general, uso de herramientas y engagement. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional con respuestas breves.
- Comprensión de imágenes y respuesta a preguntas sobre ellas (pipeline `image-text-to-text`).
- Conversaciones multipersona.
- Llamada a herramientas (tool calling) con soporte para las acciones `react`, `edit_message` e `ignore`.
- Uso de la conversación inmediata para desambiguar mensajes, sin necesidad de prompt de identidad.
- Modo de razonamiento desactivable mediante el parámetro `enable_thinking=False` (etiquetas think).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional en chat grupal: el modelo está diseñado para conversaciones multipersona y respuestas breves, por lo que encaja en salas de chat donde varios usuarios interactúan y se requiere identificar el turno y el interlocutor.
- Atención al cliente con soporte de imágenes: al aceptar entrada imagen-texto, puede responder consultas de usuarios que adjuntan capturas o fotos, combinando la descripción visual con la conversación previa.
- Automatización de acciones en mensajería: el soporte de tool calling con `react`, `edit_message` e `ignore` permite integrarlo en flujos donde el modelo propone reacciones, ediciones de mensajes o descartar intervenciones, siempre validando permisos y propiedad del objetivo antes de ejecutar.
- Moderación y engagement en comunidades: los ejemplos de entrenamiento incluyen engagement, lo que lo hace adecuado para generar respuestas breves que mantengan la conversación activa en foros o canales.
- Preguntas sobre contenido visual en aplicaciones móviles: su naturaleza multimodal permite integrarlo en apps que reciben imágenes del usuario y necesitan respuestas concisas en tiempo real.
- Asistente de identidad y conocimiento general: los ejemplos de entrenamiento cubren identidad y conocimiento general, útil para bots con personalidad definida que responden preguntas básicas sin prompt de sistema extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 7.941.100.874 parámetros en BF16, los pesos ocupan aproximadamente 15,9 GB, por lo que se requiere al menos esa cantidad de VRAM más overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, una GPU con 24 GB o más (por ejemplo, RTX 4090, A100 40/80 GB, H100) sería necesaria para BF16 sin cuantizar.
- Cabe en GPU consumer: no confirmado en la información disponible; con cuantización a 8 bits o 4 bits podría caber en GPUs de 16-24 GB, pero no se documentan cuantizaciones publicadas.
- Opciones de despliegue: no disponibles en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base declarado es `waddie/cloudmini-3.2`, pero no se ofrecen datos de rendimiento ni especificaciones de alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| waddie/cloudmini-3.3 | 7.941.100.874 | no disponible | gemma | Hugging Face |
| waddie/cloudmini-3.2 (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: la model card advierte que los prompts cortos pueden llevar a contexto inventado o referencias erróneas; se recomienda verificar las afirmaciones factuales.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto ni idiomas soportados.
- Restricciones de licencia: la licencia es Gemma, por lo que el uso comercial está sujeto a los términos de dicha licencia.
- Caveat para producción: las acciones propuestas por el modelo (`react`, `edit_message`, `ignore`) deben tratarse como sugerencias y verificarse la propiedad y los permisos del objetivo antes de ejecutarlas.
- El ajuste LoRA solo afecta a las capas de lenguaje 12-41, lo que puede limitar la adaptación en otras capas.
- Sampling recomendado por el autor: `temperature=0.75`, `top_p=0.95`, `top_k=64`, `min_p=0.07`, `repetition_penalty=1.08`, `enable_thinking=False`.

## Enlaces

- Hugging Face: https://huggingface.co/waddie/cloudmini-3.3
- Modelo base: https://huggingface.co/waddie/cloudmini-3.2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
