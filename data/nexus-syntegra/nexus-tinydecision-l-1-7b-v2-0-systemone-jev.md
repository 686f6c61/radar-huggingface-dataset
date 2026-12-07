# nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev

## Resumen

Nexus TinyDecision L 1.7B v2.0 SystemOne Jev es un modelo de decisión calibrada desarrollado por nexus-syntegra, un fine-tune del modelo base LiquidAI/LFM3-1.7B. No es un modelo generativo de texto en el sentido habitual: responde preguntas tipadas sobre un estado textual (elección entre opciones, sí/no, o un nivel de puntuación) devolviendo una probabilidad para cada respuesta en un único forward pass. La arquitectura subyacente es la de LFM3-1.7B (1.700 millones de parámetros), sobre la que se ha fusionado un adaptador LoRA de rango 256.

El modelo se presenta como un "System One": recibe el estado como texto y una pregunta tipada, y produce probabilidades calibradas sin escribir texto. Lee sus propias puntuaciones en un token reservado `<ans>`, restringido a las filas correspondientes a las respuestas de esa pregunta. Está pensado para tareas de clasificación de intención, análisis de sentimiento y enrutamiento de herramientas, donde una respuesta probabilística es más útil que una generación libre.

La relevancia de esta ficha es limitada: el modelo tiene cero descargas en el momento de la consulta, un solo "like" y no se ha publicado de forma independiente. Su interés técnico reside en el enfoque de decisión calibrada en un solo paso y en los resultados reportados en el Decision Index 0.3, aunque estos proceden únicamente de la model card del autor y no han sido verificados por terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/LFM3-1.7B) con LoRA fusionado de rango 256 |
| Parámetros totales | 1.700 millones (1,7B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona prompts de hasta 3.000 tokens leídos una vez, sin especificar el máximo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (formato de pesos de transformers; no se detalla explícitamente en la información disponible) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B y le aplica un LoRA de rango 256 con tasa de aprendizaje 4e-5 durante 2.744 pasos, entrenado exclusivamente en las posiciones de respuesta sobre los primeros 87.815 ítems de texto de la mezcla de entrenamiento v25 del autor. Además, se entrenan 273 filas de tokens reservados (ids 125.033 a 125.305 del embedding, compartido con la cabeza de salida), que sustituyen a las filas originales en esos ids. El tokenizador incluido en `jev/` es el original con esos tokens reservados añadidos.

Para preservar el comportamiento conversacional original, se aplica una penalización KL de peso 4,0 contra 8.366 completaciones que el modelo original generó por sí mismo. El resultado es un modelo que responde preguntas tipadas en un solo forward pass leyendo sus puntuaciones en el token reservado `<ans>`, limitado a las filas de las respuestas de la pregunta. El "layout" de lectura entrenado es `read_twice`, que escribe el estado y la pregunta dos veces y lee la respuesta tras la segunda copia; los prompts de más de 3.000 tokens se leen una sola vez.

## Capacidades

- Decisión calibrada en un solo paso: devuelve una probabilidad para cada respuesta posible (sí/no, elección entre hasta 255 opciones, o puntuación de hasta 10 niveles).
- Clasificación de intención (intent classification) y análisis de sentimiento.
- Enrutamiento de herramientas (tool routing): selección de la herramienta adecuada para una petición.
- Respuesta a preguntas de conocimiento en formato de letras (MMLU-Pro en formato estándar).
- No genera texto libre: escribe cero tokens de salida; toda la respuesta es probabilística.
- Capacidades multilingües: solo inglés.
- No se documenta soporte de tool calling en el sentido de function calling generativo, ni modo de razonamiento extendido, ni visión o audio.

## Casos de uso

- Clasificación de intención en asistentes conversacionales: dado un mensaje de usuario, el modelo devuelve la probabilidad de cada intención posible en un único forward pass, lo que permite umbrales de confianza y derivación a revisión humana cuando la probabilidad máxima es baja.
- Análisis de sentimiento en reseñas: con una pregunta tipada de sí/no o de nivel de puntuación, produce una probabilidad calibrada en lugar de una etiqueta dura, adecuada para agregación estadística.
- Enrutamiento de herramientas en pipelines de agentes: dado un estado textual y una lista de herramientas, selecciona la herramienta correcta entre hasta 255 opciones con una distribución de probabilidad, útil para desambiguar peticiones.
- Moderación o triaje de contenido: preguntas de sí/no sobre si un texto cumple una política, con probabilidad asociada para ajustar el umbral de escalado.
- Enriquecimiento de datos a bajo coste: clasificación masiva de registros de texto en lotes, con latencia de decenas de milisegundos por petición en una RTX 5090, según el autor.
- Evaluación de modelos de decisión: servir como referencia "System One" en experimentos que comparen decisión calibrada frente a generación libre en tareas de clasificación.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Nexus TinyDecision L 1.7B v2.0 | Modelo base LFM3-1.7B |
|---|---|---|
| Decision Index 0.3 (suite pública) | 24,89 | 4,78 |
| Tablero de 4.200 ítems (seis áreas) | 36,36 | 13,87 |
| MMLU-Pro (formato estándar de letras) | 1,16 puntos por debajo del original | referencia |
| MMLU-Pro (lectura propia del modelo) | 0,2951 | 0,1834 |
| Nexus SmallDecision 26B A4B (referencia del autor) | 53,54 | no aplica |

Según el autor, el modelo supera al base en 27 de 37 benchmarks del Decision Index, empata en 10 y no queda por debajo en ninguno. En latencia, reporta una mediana de 27,6 ms por petición en una RTX 5090, un cliente a la vez, con un pico de 5.113 MiB de memoria GPU y pesos de 3,46 GB.

## Requisitos de hardware

- Pesos: 3,46 GB según el autor, lo que permite inferencia en GPU de consumo.
- VRAM estimada: pico de 5.113 MiB en una RTX 5090 según la model card; en cuantizaciones menores no se dispone de datos.
- GPU recomendadas: RTX 5090 (medición reportada); por tamaño, cabe en GPU de consumo con al menos 8 GB de VRAM, aunque no se confirma en la información disponible.
- Opciones de despliegue: transformers (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 27,6 ms por petición en RTX 5090, un cliente a la vez; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus TinyDecision L 1.7B v2.0 | 1,7B | no disponible | Decisión calibrada en un paso | LFM Open License v1.0 | Hugging Face (0 descargas) |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | Generación de texto | LFM Open License v1.0 | Hugging Face |
| Nexus SmallDecision 26B A4B | 26B (A4B) | no disponible | Decisión calibrada en un paso | no disponible | Referencia del mismo autor |

No se dispone de información sobre otros modelos comparables de decisión calibrada en la búsqueda web realizada; los resultados de búsqueda sobre "Nexus" corresponden a sitios no relacionados (Nexus Mods, revistas y canales de YouTube).

## Limitaciones y advertencias

- Modelo no verificado: cero descargas y un solo "like" en el momento de la consulta; los benchmarks son autoinformados por el autor.
- Solo inglés: no soporta castellano ni otros idiomas.
- No genera texto: no es adecuado para tareas de generación libre, resumen o diálogo; su salida es exclusivamente probabilística sobre opciones predefinidas.
- Licencia restrictiva para uso comercial: gratuito solo para entidades con ingresos anuales inferiores a 10 millones de dólares; por encima, requiere licencia separada de Liquid AI.
- El modelo base no está avalado por Liquid AI, que no revisó ni respaldó este fine-tune.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de clasificación, el riesgo se traslada a probabilidades mal calibradas en dominios fuera de la distribución de entrenamiento.
- Dependencia del layout `read_twice`: los resultados reportados se obtuvieron con ese formato de prompt; otros formatos pueden degradar el rendimiento.
- Se reportaron errores de memoria (out-of-memory) en el runtime de referencia durante la evaluación del autor, lo que sugiere posibles problemas de robustez en despliegue.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo (los resultados corresponden a Nexus Mods, nexus.fr, Wikipedia y YouTube, sin relación con el modelo).
