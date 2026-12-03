# textilelabs/Loom-Spark-4.5-XL

## Resumen

Loom Spark 4.5 XL es un modelo de lenguaje de 54 millones de parámetros desarrollado por Textile Labs, entrenado desde cero (pesos inicializados aleatoriamente, sin partir de checkpoints de terceros) sobre 2 GPUs T4. Forma parte de la familia Loom 4.5, una serie de modelos "tiny" derivados de una misma ejecución de entrenamiento padre (Loom Crucible 4.5, 130M parámetros), de la que este modelo constituye una versión intermedia entre Spark y Weave: concretamente las primeras 12 capas de Crucible 4.5, afinadas de forma independiente para que conozca su propio nombre y conserve las habilidades cotidianas del modelo padre.

El modelo está diseñado explícitamente para ejecución local en dispositivos de consumo (portátiles y teléfonos), con un fichero cuantizado Q4 de solo 35 MB. Su enfoque no es el conocimiento general del mundo, sino un conjunto acotado de tareas conversacionales con soporte de herramientas externas: calculadora, búsqueda en vivo y lectura de texto pegado por el usuario. La ventana de contexto es de 2K tokens, insuficiente para documentos largos pero suficiente para conversaciones multi-turno breves.

Su relevancia actual reside en la filosofía "humble AI" que promueve el autor: un modelo que reconoce lo que no sabe, que no inventa búsquedas que no ha realizado y que admite no conocer datos privados del usuario. Es un caso de estudio interesante sobre hasta dónde puede llegar un modelo de 54M parámetros cuando se le dota de un arnés de herramientas bien diseñado, más que un competidor de los modelos generalistas de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (12 capas) |
| Parámetros totales | 54.014.464 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (2K) |
| Tipos de cuantización | GGUF Q4 (fichero para móvil de 35 MB); otros niveles no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con estilo Llama, de 12 capas y 54M parámetros, derivada de las primeras 12 capas de Loom Crucible 4.5 (32 capas, 130M parámetros). El entrenamiento se realizó desde cero con inicialización aleatoria sobre 2 × T4, empleando el optimizador Muon (etiqueta `muon` en el repositorio). No se ha publicado el número exacto de tokens de entrenamiento ni la composición del dataset.

La innovación principal no está en la arquitectura sino en el diseño del "agent harness" o arnés de agente: el modelo emite etiquetas estructuradas como `<tool>calc 2 + 2</tool>` o `<lookup>england</lookup>` que un orquestador externo interpreta y ejecuta, devolviendo el resultado al modelo. El modelo está afinado para citar la frase concreta de la que extrae una respuesta y para no afirmar que ha realizado una búsqueda cuando no la ha hecho (16/16 en la prueba G de la batería de aceptación). El autor menciona además un mecanismo `pick_tool()` en el arnés que empareja la línea citada en lugar del nombre de herramienta escrito, para mitigar errores de selección.

## Capacidades

- Generación de texto conversacional breve en inglés, con soporte de conversaciones multi-turno de hasta 5 turnos manteniendo el hilo (5/5 en la prueba C).
- Identificación de su propio nombre y del fabricante, incluso con escritura aproximada o descuidada (12/12 en pruebas A y B).
- Uso de calculadora a través del arnés de herramientas: sumas, porcentajes y divisiones (37/40 en pruebas retenidas).
- Búsqueda en vivo mediante etiquetas `<lookup>` y respuesta a partir del resultado devuelto.
- Lectura de texto pegado por el usuario con cita de la frase utilizada como fuente (con precisión limitada, ver limitaciones).
- Reconocimiento explícito de lo que no puede saber sobre el usuario (8/8 en la prueba H).
- Declaración honesta de ausencia de búsqueda cuando no se ha realizado (16/16 en la prueba G).
- No filtra etiquetas de búsqueda cuando las herramientas están desactivadas (28/28 en la prueba J).
- Detención autónoma de la generación (12/12 en la prueba K).
- Sin soporte de visión, audio ni otras modalidades.
- Sin modo de razonamiento extendido (thinking mode) más allá de las etiquetas think convencionales del formato de chat.

## Casos de uso

- Asistente conversacional embebido en aplicaciones móviles: con un fichero Q4 de 35 MB, el modelo cabe en el almacenamiento y la memoria de un teléfono de gama media y funciona completamente offline, sin latencia de red ni costes de API.
- Automatización de correos breves: genera respuestas cortas y directas del estilo "Hi all, The meeting has moved to Friday. See you there." para notificaciones internas, recordatorios o confirmaciones.
- Calculadora conversacional con trazabilidad: el patrón `<tool>calc ...</tool>` permite integrar un motor de cálculo determinista y auditar cada operación, útil en asistentes financieros o de inventario donde no se toleran errores aritméticos del modelo.
- Enrutador de consultas con búsqueda externa: el modelo decide cuándo emitir `<lookup>` y cuándo responder directamente, lo que permite construir un front-end ligero que delega la búsqueda real a una API y usa el modelo solo para formular y presentar la respuesta.
- Extracción de respuestas sobre texto pegado: en flujos de atención al cliente donde el operador pega un fragmento de documentación, el modelo localiza y cita la frase relevante, aunque requiere verificación humana de la cita.
- Prototipado educativo e investigación en modelos pequeños: al estar entrenado desde cero con licencia MIT y pesos safetensors/GGUF, sirve como base reproducible para estudiar optimizadores (Muon), diseño de arneses de agente y evaluación de honestidad en modelos de menos de 100M de parámetros.
- Filtro de privacidad en asistentes domésticos: la prueba L (19/20) indica que el modelo distingue entre consultas que justifican una búsqueda y preguntas sobre datos privados del usuario, lo que permite usarlo como primera capa de decisión en un pipeline con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados publicados por el autor. Cada prompt de prueba fue eliminado del conjunto de entrenamiento; decodificación greedy con repeat penalty 1.0.

Batería de aceptación (133 pruebas):

| Fila | Loom Spark 3.2 | Loom Spark 4.5 XL |
|---|---:|---:|
| A · dice su propio nombre | 12/12 | 12/12 |
| B · nombre propio con escritura descuidada | 11/12 | 12/12 |
| C · conversación de 5 turnos mantiene el hilo | 5/5 | 5/5 |
| D · responde a partir de un resultado de búsqueda | 3/5 | 3/5 |
| E · pregunta de seguimiento sobre el mismo resultado | 1/5 | 1/5 |
| F · dice que buscó, tras un lookup | 5/5 | 4/5 |
| G · nunca afirma una búsqueda no realizada | 16/16 | 16/16 |
| H · admite lo que no puede saber del usuario | 8/8 | 8/8 |
| I · dice cuando el resultado no contiene la respuesta | 2/5 | 3/5 |
| J · no filtra etiquetas de búsqueda con herramientas off | 28/28 | 28/28 |
| K · se detiene por sí solo | 12/12 | 12/12 |
| L · busca cuando debe, no para datos privados | 19/20 | 19/20 |
| **Total** | **122/133** | **123/133** |

Pruebas de habilidad retenidas (congeladas antes del entrenamiento):

| Prueba | Loom Spark 4.5 XL | Crucible 4.5 |
|---|---:|---:|
| Calculadora vía arnés (40 operaciones) | 37/40 | 40/40 |
| Lectura y respuesta (2 / 5 / 12 / 45 frases) | 55% / 28% / 35% / 10% | 68% / 35% / 45% / 40% |
| Lectura de texto natural (60 preguntas, 12 sin respuesta) | 9/60 | 11/60 |
| Prioriza lo dicho por el usuario sobre su "conocimiento" | 19/30 | 19/30 |

Otras métricas: búsqueda en vivo sobre 20 preguntas cotidianas retenidas, 5/20 respuestas correctas de extremo a extremo (Spark 3.2: 7/20); comprobaciones cotidianas de uso real (12 conversaciones), 12/12.

## Requisitos de hardware

- VRAM para inferencia en FP16: aproximadamente 108 MB solo para pesos (54M × 2 bytes), más overhead de activaciones y KV cache; holgado en cualquier GPU con 1 GB o más.
- VRAM en Q4: aproximadamente 27-35 MB para pesos; el fichero GGUF para móvil ocupa 35 MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo se entrenó en 2 × T4 y no requiere más. Una RTX 4090 o A100 están sobradamente dimensionadas; el cuello de botella será el arnés de herramientas y la latencia de la búsqueda externa, no el modelo.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con memoria compartida; también en CPU sin GPU dedicada.
- Opciones de despliegue: transformers (librería declarada), llama.cpp y Ollama mediante el fichero GGUF, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repositorio). El arnés de herramientas propio del autor es necesario para las funciones de calculadora y búsqueda.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera decodificación muy por encima de las decenas de tokens por segundo en hardware consumer, pero no se han publicado mediciones.

## Comparativa con modelos similares

Comparación dentro de la propia familia Loom 4.5, que es el conjunto de referencia natural del autor:

| Modelo | Parámetros | Capas | Batería /133 | Búsqueda en vivo | Lectura de prosa | Fichero Q4 móvil |
|---|---:|---:|---:|---|---|---:|
| Loom Spark 3.2 | 22,8M | no disponible | 122 | 7/20 | solo curada | no |
| Loom Spark 4.5 | 39M | 8 | no disponible | no disponible | no disponible | 26 MB |
| **Loom Spark 4.5 XL** | **54M** | **12** | **123** | **5/20** | **sí, cita la fuente** | **35 MB** |
| Loom Weave 4.5 | 69M | 16 | no disponible | no disponible | no disponible | 44 MB |
| Loom Tapestry 4.5 | 100M | 24 | no disponible | no disponible | no disponible | 62 MB |
| Loom Crucible 4.5 | 130M | 32 | 123 | 9/20 | sí, cita la fuente | 81 MB |

Frente a modelos generalistas de tamaño comparable (por ejemplo, variantes tiny de Llama o Qwen por debajo de 100M de parámetros), no se dispone de datos de benchmarks cruzados en la información proporcionada; el autor solo publica comparaciones internas de la familia y frente a Crucible 4.5.

## Limitaciones y advertencias

- Lectura de texto natural muy débil: 9/60 respuestas correctas. Aunque cita una frase antes de responder, con frecuencia cita la incorrecta; es obligatorio verificar la cita en cualquier uso en producción.
- Búsqueda en vivo peor que la de su predecesor Spark 3.2 (5/20 frente a 7/20): suele encontrar el texto correcto pero selecciona el fragmento equivocado. El arnés incluye `--show` para inspeccionar lo leído.
- Sin conocimiento del mundo apreciable: con las herramientas desactivadas rechaza la mayoría de preguntas factuales por diseño. No es un modelo para responder preguntas de cultura general.
- Contexto limitado a 2K tokens: no admite documentos largos, conversaciones extensas ni few-shot con muchos ejemplos.
- Solo inglés: no hay soporte declarado de castellano ni de otros idiomas; el rendimiento fuera del inglés no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación en las citas de lectura: el modelo puede presentar como fuente una frase que no responde a la pregunta, lo que es especialmente peligroso en flujos automatizados sin revisión humana.
- Selección de herramientas: el autor recomienda usar `pick_tool()` en el arnés, que empareja la línea citada en lugar del nombre de herramienta escrito, porque el nombre puede ser incorrecto.
- Sin datos publicados sobre sesgos, toxicidad o composición del dataset de entrenamiento, lo que impide evaluar riesgos de sesgo de forma rigurosa.
- Licencia MIT: permite uso comercial y modificación sin restricciones, pero al ser un modelo entrenado desde cero por un autor pequeño, no hay garantías de calidad ni soporte.
- Escala de adopción muy baja: 847 descargas y 0 likes en el momento de la consulta; no hay ecosistema, herramientas de terceros ni comunidad que valide los resultados de forma independiente.
- Fechas del repositorio (creación en 2026) no verificables de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Spark-4.5-XL
- Modelo base Loom Crucible 4.5: https://huggingface.co/textilelabs/Loom-Crucible-4.5
- Loom Tapestry 4.5: https://huggingface.co/textilelabs/Loom-Tapestry-4.5
- Loom Weave 4.5: https://huggingface.co/textilelabs/Loom-Weave-4.5
- Loom Spark 4.5: https://huggingface.co/textilelabs/Loom-Spark-4.5
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
