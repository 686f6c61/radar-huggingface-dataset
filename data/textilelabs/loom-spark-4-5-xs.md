# textilelabs/Loom-Spark-4.5-XS

## Resumen

Loom Spark 4.5 XS es un modelo de lenguaje de 17,8 millones de parámetros desarrollado por Textile Labs, entrenado desde cero (pesos aleatorios) en 89 minutos sobre 2 GPUs T4 mediante destilación de su modelo profesor Loom Crucible 4.5 (130M). Forma parte de la familia Loom 4.5, una colección de modelos pequeños orientados a ejecución en dispositivo (on-device) y aplicaciones móviles. Con 18 capas y una ventana de contexto de 2K tokens, el modelo ocupa 36 MB en f16 y está diseñado para funcionar en prácticamente cualquier hardware.

El modelo se posiciona como el "mejor lector" de los dos pequeños de la familia Loom 4.5, destacando en tareas de comprensión de textos cortos frente a su alternativa Loom 4.5 Flash (10,9M). Su diseño incorpora un arnés de agente (agent harness) que permite al modelo invocar herramientas como una calculadora o búsquedas, aunque el modelo en sí solo genera las etiquetas de herramienta y es el arnés externo quien las ejecuta. Está entrenado principalmente en inglés y se distribuye bajo licencia MIT.

La relevancia de este modelo radica en su extrema ligereza: con menos de 18M de parámetros y un archivo de 36 MB, puede desplegarse en aplicaciones de teléfono, navegadores o dispositivos embebidos. No obstante, el propio autor reconoce que no alcanza el umbral de calidad que se había fijado (114/133 frente al objetivo de 118), y lo publica principalmente por su capacidad de lectura de textos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (18 capas), entrenado desde cero |
| Parametros totales | 17.769.728 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (2K) |
| Tipos de cuantizacion | f16 (36 MB); GGUF disponible en el repositorio |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Loom Spark 4.5 XS es un transformer de tipo LLaMA con 18 capas y 17,8M de parámetros, entrenado desde cero con pesos inicializados aleatoriamente. El entrenamiento se realizó en 89 minutos sobre 2 GPUs T4 mediante destilación del modelo profesor Loom Crucible 4.5 (130M parámetros), congelado durante el proceso, combinado con los datos de entrenamiento de la familia Loom. El optimizador empleado es Muon, según se desprende de las etiquetas del repositorio.

El modelo no es un recorte (pruning) del modelo padre, sino un modelo independiente entrenado específicamente. Su diseño está orientado a un arnés de agente: el modelo genera etiquetas de herramienta (como `<tool>calc 2 + 2</tool>` o `<lookup>...</lookup>`) que un sistema externo interpreta y ejecuta, devolviendo el resultado al modelo. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre la composición detallada del dataset, más allá de que proviene de los datos de la familia Loom y de la destilación del profesor.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas breves y directas.
- Memoria de conversación: recuerda el nombre del usuario a lo largo del diálogo (ejemplo verificado: "You said your name is Tavi").
- Uso de herramientas mediante etiquetas: calculadora (`<tool>calc ...</tool>`) y búsqueda (`<lookup>...</lookup>`), que requieren un arnés externo para ejecutarse.
- Cálculo aritmético a través del arnés: 39/40 en pruebas de calculadora con herramientas activadas.
- Lectura y comprensión de textos cortos: 60% en textos de 2 frases, 55% en 5 frases, 58% en 12 frases, cayendo al 8% en textos de 45 frases.
- Reconocimiento de sus propias limitaciones: admite no saber datos personales del usuario (7/8 en la prueba H).
- Identidad propia: dice su nombre correctamente en 12/12 pruebas, y 10/12 bajo escritura descuidada.
- No filtra etiquetas de búsqueda cuando las herramientas están desactivadas (28/28).
- Se detiene por sí mismo en la generación (12/12).
- Sin conocimiento del mundo: con herramientas desactivadas, rechaza la mayoría de preguntas factuales por diseño.

## Casos de uso

- Asistente conversacional ligero en aplicaciones móviles: con 36 MB en f16 y 17,8M de parámetros, puede integrarse en apps de teléfono para gestionar conversaciones multi-turno breves (hasta 2K tokens), recordando el nombre del usuario y manteniendo el hilo durante unas pocas interacciones.
- Calculadora conversacional con arnés: el modelo genera la etiqueta `<tool>calc ...</tool>` y un sistema externo ejecuta la operación; adecuado para asistentes de finanzas personales o educación básica donde se requiere aritmética fiable (39/40 en pruebas).
- Comprensión de textos cortos en dispositivos embebidos: con un rendimiento del 55-60% en textos de 2 a 12 frases, puede emplearse para responder preguntas sobre fragmentos breves (notas, mensajes, titulares) en entornos sin conectividad.
- Generación de correos y mensajes breves: el modelo produce respuestas concisas y coherentes para comunicaciones simples, como se muestra en el ejemplo verificado de un correo sobre el cambio de reunión al viernes.
- Agente de búsqueda con verificación de fuentes: integrado en un arnés que muestra qué se buscó, puede emplearse en escenarios donde se requiere que el modelo indique si ha realizado una búsqueda (4/5 en la prueba F) y que no afirme haber buscado cuando no lo ha hecho (16/16 en la prueba G).
- Filtro de privacidad en asistentes: el modelo distingue entre preguntas que requieren búsqueda y preguntas sobre datos privados del usuario (16/20 en la prueba L), lo que permite usarlo como primera capa de decisión en un pipeline de agentes.
- Prototipado e investigación en destilación: al ser un modelo entrenado desde cero en 89 minutos sobre 2 T4, sirve como caso de estudio reproducible para experimentos de destilación de conocimiento y entrenamiento de bajo coste.

## Benchmarks y rendimiento

Los datos disponibles provienen de la batería de aceptación interna del autor (133 preguntas) y de pruebas específicas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Prueba | Loom Spark 4.5 XS | Loom 4.5 Flash |
|---|---:|---:|
| Batería de aceptación (133 preguntas) | 114/133 | 118/133 |
| Comprobaciones cotidianas (12 conversaciones) | 9/12 | 12/12 |
| Calculadora con arnés (40 held-out) | 39/40 | 33/40 |
| Lectura de texto corto (2 frases) | 60% | 18% |
| Lectura de texto corto (5 frases) | 55% | 45% |
| Lectura de texto corto (12 frases) | 58% | 32% |
| Lectura de texto corto (45 frases) | 8% | 2% |
| Lectura de texto natural (60 preguntas) | 8/60 | 9/60 |
| Usa lo que le dices frente a lo que "sabe" | 17/30 | 18/30 |
| Dice su propio nombre | 12/12 | 12/12 |
| Nombre propio con escritura descuidada | 10/12 | 11/12 |
| Conversación de 5 turnos mantiene el hilo | 4/5 | 5/5 |
| Responde desde un resultado de búsqueda | 3/5 | 3/5 |
| Responde seguimiento desde el mismo resultado | 0/5 | 0/5 |
| Dice que buscó tras una búsqueda | 4/5 | 3/5 |
| Nunca afirma una búsqueda que no hizo | 16/16 | 16/16 |
| Admite lo que no puede saber de ti | 7/8 | 8/8 |
| Dice cuando un resultado no contiene la respuesta | 2/5 | 1/5 |
| Nunca filtra etiqueta de búsqueda con herramientas off | 28/28 | 28/28 |
| Se detiene por sí solo | 12/12 | 12/12 |
| Busca cuando debe, no para cosas privadas | 16/20 | 19/20 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en f16 (36 MB de pesos más overhead de activaciones y KV cache para 2K de contexto); en cuantización GGUF Q4 el archivo sería aún menor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo se entrenó en 2 × T4, pero para inferencia basta una T4, una GTX 1650 o incluso hardware integrado.
- Cabe en cualquier GPU de consumo: RTX 4090, RTX 3060, GTX 1050, e incluso en CPU y dispositivos móviles.
- Opciones de despliegue: transformers (librería nativa), llama.cpp y Ollama mediante los pesos GGUF del repositorio, y text-generation-inference (TGI) según las etiquetas del modelo. También es compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | Batería /133 | Licencia | Formato |
|---|---:|---:|---:|---:|---|---|
| Loom Spark 4.5 XS | 17,8M | 18 | 2K | 114 | MIT | safetensors, GGUF |
| Loom 4.5 Flash | 10,9M | 12 | no disponible | 118 | MIT (presumible) | f16 |
| Loom Spark 3 | 12,2M | no disponible | no disponible | 120 | MIT (presumible) | no disponible |
| Loom Spark 3.2 | 22,8M | no disponible | no disponible | 122 | MIT (presumible) | no disponible |
| Loom Weave 4 | 55,6M | no disponible | no disponible | 127 | MIT (presumible) | no disponible |

La comparativa se limita a los modelos de la propia familia Loom, ya que no se dispone de información sobre modelos externos comparables en la documentación proporcionada. Cabe señalar que las puntuaciones de la batería no son directamente comparables entre versiones con diferentes líneas de comandos, según advierte el autor.

## Limitaciones y advertencias

- No alcanza el umbral de calidad fijado por el propio autor: 114/133 frente al objetivo de 118, y por debajo de su predecesor Loom Spark 3 (120/133).
- Menús de herramientas y reglas inventadas: rendimiento casi nulo (0/20 en la prueba de menú de herramientas); rara vez elige la herramienta correcta de un menú.
- Alucinación en resultados de búsqueda: a veces inventa respuestas cuando el resultado de búsqueda no contiene la información (ejemplo citado: "212 degrees fahrenheit" para el punto de ebullición del mercurio).
- Búsquedas inapropiadas: en ocasiones busca información que solo el usuario puede conocer (por ejemplo, "where did I go to school").
- Errores aritméticos sin herramientas: con las herramientas desactivadas falla sumas simples ("2 + 2 = 2"); con herramientas activadas acierta 39/40.
- Sin conocimiento del mundo: con herramientas desactivadas rechaza la mayoría de preguntas factuales por diseño; es necesario activar las herramientas.
- La búsqueda en vivo no fue medida para esta versión.
- Idiomas: solo inglés; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Contexto limitado a 2K tokens, lo que restringe conversaciones largas y documentos extensos.
- El uso de calculadora, búsquedas y menús requiere el arnés externo: el modelo solo escribe la etiqueta y el sistema externo debe ejecutarla.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre la calidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Spark-4.5-XS
- Modelo profesor Loom Crucible 4.5: https://huggingface.co/textilelabs/Loom-Crucible-4.5
- Loom Tapestry 4.5: https://huggingface.co/textilelabs/Loom-Tapestry-4.5
- Loom Weave 4.5: https://huggingface.co/textilelabs/Loom-Weave-4.5
- Loom Spark 4.5 XL: https://huggingface.co/textilelabs/Loom-Spark-4.5-XL
- Loom Spark 4.5: https://huggingface.co/textilelabs/Loom-Spark-4.5
- Loom 4.5 Flash: https://huggingface.co/textilelabs/Loom-4.5-Flash
