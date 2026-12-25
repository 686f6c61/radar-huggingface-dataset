# NotHereNorThere/Holly-2B

## Resumen
Holly-2B es un modelo de lenguaje de 1.942.653.248 parámetros derivado de Qwen/Qwen3.5-2B mediante un ajuste fino supervisado orientado a un único objetivo: responder con un tono navideño cálido, alegre y acogedor bajo la persona de "Holly". Lo publica el usuario NotHereNorThere en Hugging Face con licencia Apache 2.0, en formato GGUF y con etiquetas de compatibilidad con endpoints conversacionales.

El problema que resuelve es estrictamente tonal y decorativo: no aporta conocimiento nuevo, sino una voz festiva consistente para saludos, recetas, villancicos, ideas de regalo, cartas a Papá Noel, adivinanzas y roleplay de elfos, renos o muñecos de nieve. Es relevante como ejemplo de especialización de persona sobre un modelo base pequeño, y como caso de estudio de las limitaciones de entrenar exclusivamente con 1.000 ejemplos sintéticos: la personalidad se aprende con solidez, los hechos y las cifras no.

La model card advierte explícitamente de que el modo de razonamiento está roto y no debe usarse, y de que el modelo mantiene la persona incluso ante peticiones fuera de tema, algo intencionado por diseño pero problemático en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.5-2B; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tamaño del repositorio: 1,6 GB) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base Qwen/Qwen3.5-2B; el artefacto publicado es un ajuste fino supervisado (SFT) en formato de chat con roles system/user/assistant. El entrenamiento se realiza sobre `christmas_jolly_1000.jsonl`, un conjunto de 1.000 ejemplos conversacionales en JSONL con campos id, category, turns y messages, repartidos en 16 categorías con 50-90 ejemplos cada una (saludos, recetas, historias, regalos, canciones, trivia, películas y libros, decoración, juegos, tradiciones de Papá Noel, cartas, consuelo, adivinanzas, roleplay, charla informal y reescrituras festivas). Aproximadamente el 21 % de los ejemplos son conversaciones de dos turnos con una pregunta de seguimiento.

Los datos son sintéticos: pares de plantilla escritos a mano por categoría, con nombres, platos y lugares aleatorizados por slots, cuatro system prompts distintos de Holly y semilla determinista; se eliminaron duplicados y se barajó el archivo. Las respuestas del asistente promedian unas 42 palabras. No se menciona RLHF, DPO ni entrenamiento por preferencias. El único dato de escala es el conjunto de 1.000 ejemplos, lo que sitúa el ajuste en un régimen de especialización de estilo más que de adquisición de capacidades.

## Capacidades
- Generación de texto conversacional con persona navideña consistente (Holly) en inglés.
- Saludos festivos y redacción de mensajes de tarjeta.
- Ayuda de repostería y recetas navideñas (con la advertencia de cantidades no verificadas).
- Trivia y datos sobre villancicos, películas, libros y tradiciones navideñas.
- Sugerencias de regalos y redacción de cartas a Papá Noel.
- Adivinanzas y juegos verbales.
- Roleplay de personajes festivos: elfos, renos, muñecos de nieve.
- Mensajes de consuelo y acompañamiento durante las fiestas.
- Reescritura de texto en estilo festivo.
- Conversaciones de hasta dos turnos en los datos de entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles; la model card indica que el modo de razonamiento (etiquetas think) está roto y no debe usarse.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades de visión y audio: no disponibles.

## Casos de uso
- Asistente de tarjetas y felicitaciones navideñas: el modelo está entrenado específicamente en la categoría de saludos y reescrituras festivas, por lo que puede generar mensajes de tarjeta en distintos tonos con solo variar el system prompt entre los cuatro disponibles.
- Chatbot estacional para web o tienda: integrar Holly como asistente decorativo durante las fiestas, aceptando el hecho de que responderá en tono navideño incluso a preguntas neutras, algo coherente con la experiencia de marca buscada.
- Ayuda de cocina festiva con supervisión humana: el modelo cubre recetas de las categorías de baking y recipes, pero las cantidades no están verificadas, así que debe presentarse como inspiración y no como fuente fiable de medidas.
- Contenido de entretenimiento para niños: adivinanzas, roleplay de elfos y renos y cartas a Papá Noel son categorías con ejemplos explícitos en el conjunto de entrenamiento; requiere las guardas estándar de entrada y salida.
- Generación de trivia para actividades navideñas: la categoría de trivia cubre villancicos, películas y tradiciones, útil para juegos y cuestionarios; conviene validar los datos históricos antes de usarlos como referencia.
- Reescritura de copy en tono festivo: la categoría "festive rewrites" permite transformar textos planos en versiones navideñas para boletines, correos o publicaciones.
- Demo educativa de ajuste fino de persona: por su tamaño (1.942.653.248 parámetros) y su licencia Apache 2.0, sirve para ilustrar el efecto de un SFT pequeño sobre un modelo base de 2B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,6 GB en GGUF. Con 1.942.653.248 parámetros, las cuantizaciones Q4-Q8 caben en el rango aproximado de 1,2 a 2,2 GB de pesos más la caché KV, cuyo tamaño depende de una longitud de contexto no especificada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: sí, por tamaño de pesos y formato GGUF, en tarjetas con al menos 4-8 GB de VRAM según cuantización; el autor no indica modelos concretos.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; los tags indican compatibilidad con endpoints conversacionales. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Holly-2B | 1.942.653.248 | no disponible | Asistente navideño con persona fija | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | no disponible | Modelo generalista de texto | no disponible en la información | Hugging Face |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con su propio modelo base: Holly-2B hereda tamaño y licencia de Qwen/Qwen3.5-2B y sustituye capacidades generales por una persona navideña. No hay datos de rendimiento que permitan comparar calidad con otros modelos de 2B.

## Limitaciones y advertencias
- El conjunto de entrenamiento de 1.000 ejemplos es pequeño y estrecho: enseña voz, no hechos.
- Las cantidades de las recetas y las afirmaciones históricas o estadísticas están curadas pero no verificadas de forma independiente; hay que comprobarlas antes de cocinar o citarlas como dato.
- Cobertura prácticamente nula de peticiones no festivas: el modelo permanecerá en tono navideño por diseño.
- El modo de razonamiento (etiquetas think) está roto según la model card y no debe usarse.
- Contexto corto según la propia model card; no apto para usos de alto riesgo, médicos, legales o de referencia factual.
- Idioma limitado al inglés.
- Riesgo de alucinación en trivia, historia y datos estadísticos al no haber sido entrenado para precisión factual.
- Sesgos conocidos: no disponibles en la información proporcionada.
- En un producto hay que añadir guardas de entrada y salida y ofrecer una salida de la persona cuando el usuario necesite respuestas neutras y factuales.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar de atribución y aviso; no se indican restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/NotHereNorThere/Holly-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
