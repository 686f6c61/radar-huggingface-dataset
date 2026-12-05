# SupersonicLabs/Julia-2

## Resumen

Julia 2 es un modelo de decisión desarrollado por SupersonicLabs, segunda generación de la familia Julia. No es un modelo generativo al uso: recibe una situación (un ticket de soporte, una transacción, una traza de agente, un registro JSON, una conversación en curso) junto con un conjunto cerrado de preguntas y opciones, y devuelve una probabilidad calibrada para cada opción en una sola pasada sobre el estado. Al no generar texto libre, elimina el parseo posterior y la posibilidad de respuestas fuera del conjunto permitido.

El modelo tiene 1.061 millones de parámetros y combina atención híbrida con atención lineal, con raíces en la arquitectura qwen3_5. Soporta entradas multimodales (texto, JSON, imágenes y voz) en la misma pasada, sin pasos intermedios de transcripción o captioning, y ha sido probado con contextos de hasta 32k tokens. Está disponible en bf16, int8 e int4, y puede ejecutarse tanto en GPU como en CPU.

Su relevancia actual reside en el nicho que ocupa: decisiones pequeñas, frecuentes y estructuradas (enrutado, triaje, moderación, comprobaciones de política, selección de herramienta en agentes) que un modelo conversacional resolvería escribiendo, con el coste y la latencia asociados. Julia 2 mantiene la API de Julia 1 y Julia 1.5, por lo que las aplicaciones existentes funcionan sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida y atención lineal (linaje qwen3_5) |
| Parametros totales | 1.061.060.959 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32k tokens probados |
| Tipos de cuantizacion | bf16, int8, int4 |
| Idiomas soportados | en, pt, es, de, fr, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

Julia 2 emplea una arquitectura transformer con atención híbrida que combina mecanismos de atención lineal para el procesamiento del estado y atención estándar para las ramas de decisión. El diseño está optimizado para leer el estado una sola vez y responder múltiples preguntas como ramas cortas sobre esa representación compartida. Esta estructura permite además el procesamiento incremental: cuando el estado crece (una llamada, un chat, un flujo de eventos), las mismas preguntas se responden de nuevo tras cada fragmento sin releer lo anterior.

El modelo procesa texto, JSON, imágenes y audio en la misma pasada, lo que implica que las habilidades de decisión aprendidas sobre texto se transfieren a entradas de voz o fotografía sin necesidad de transcripción o captioning previo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa. El pipeline declarado en Hugging Face es image-text-to-text, aunque la tarea principal es clasificación de texto y decisión con opciones múltiples.

## Capacidades

- Decisión con opciones cerradas: devuelve probabilidades calibradas para cada opción de cada pregunta, sin generar texto libre.
- Procesamiento multimodal: texto, JSON, imágenes y voz en una sola pasada, sin pasos intermedios.
- Decisión en vivo: el estado puede crecer de forma incremental y las preguntas se re-responden tras cada fragmento sin releer el contexto previo.
- Múltiples decisiones por situación: el estado se lee una vez y el enrutado, la urgencia, el riesgo y las comprobaciones de política se resuelven como ramas cortas.
- Manejo de políticas y conjuntos de etiquetas reales: sigue reglas escritas, negaciones y números; lee los nombres de las opciones como significado, con hasta 255 opciones por pregunta y más en dos rondas.
- Clasificación zero-shot y multiple-choice sobre conjuntos de etiquetas definidos por el usuario.
- Capacidades multilingües en inglés, portugués, español, alemán, francés y otros idiomas.
- Soporte de contextos largos de hasta 32k tokens.
- No soporta generación de texto, razonamiento libre ni cálculo aritmético prolongado; esas tareas deben resolverse aguas arriba.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del ticket y devuelve la probabilidad de que corresponda a cada equipo (facturación, soporte técnico, etc.), permitiendo que el código derive el ticket con un umbral configurable.
- Moderación y comprobaciones de seguridad en tiempo real: sobre una conversación en curso, se pregunta repetidamente si el contenido es abusivo o fraudulento, aprovechando la capacidad de decisión incremental sin releer el historial.
- Detección de fraude en llamadas en vivo: mientras el interlocutor habla, el modelo evalúa si se está presionando al cliente para realizar una transferencia, procesando el audio en la misma pasada que el resto del estado.
- Comprobación de políticas y elegibilidad: dada una respuesta y un conjunto de reglas escritas con negaciones y números, el modelo devuelve la probabilidad de que la respuesta cumpla cada política.
- Selección de la siguiente herramienta en un agente: a partir de la traza del agente y el estado actual, el modelo puntúa cada herramienta disponible como siguiente paso, con latencias de decenas de milisegundos.
- Puntuación por rúbrica: evaluación de respuestas o documentos frente a criterios definidos, devolviendo probabilidades por criterio en lugar de texto justificativo.
- Clasificación de intenciones con conjuntos grandes de etiquetas: hasta 255 opciones por pregunta, ampliable en dos rondas, adecuado para taxonomías de atención al cliente o categorización de contenido.
- Triaje de urgencia en mensajes: priorización de colas de atención a partir de la probabilidad de que un mensaje sea urgente.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| SLCMB 3.0, split DEV (461 casos x 100 órdenes de opciones) | SLCMB score (DEV) | 67,7 |
| Typed decisions (held-out, 4 flujos de trabajo, 6.000 preguntas) | Accuracy | 0,772 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparaciones numéricas directas con Julia 1 y Julia 1.5 más allá de la gráfica incluida en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB en bf16, 1,1 GB en int8 y 0,6 GB en int4 para los pesos, más el estado de activaciones según la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; A100, H100, RTX 4090, RTX 3090 y similares ofrecen margen amplio para contextos largos y lotes grandes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU, según indica la model card.
- Opciones de despliegue: la model card no especifica integraciones con vLLM, llama.cpp, Ollama o TGI; la librería declarada es pytorch y el pipeline es image-text-to-text. El campo `inference: false` en la model card sugiere que la inferencia no está habilitada en el Hub.
- Latencia y throughput: la model card menciona respuestas en decenas de milisegundos, sin cifras concretas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Julia 2 | 1,06B | 32k | Modelo de decisión con opciones cerradas, multimodal | Apache 2.0 | Hugging Face |
| Julia 1.5 | No disponible | No disponible | Modelo de decisión, generación anterior | No disponible | Hugging Face |
| Julia 1 | No disponible | No disponible | Modelo de decisión, primera generación | No disponible | Hugging Face |

No se dispone en la información proporcionada de comparaciones con modelos de decisión de otros autores ni con clasificadores multimodales de tamaño similar. La model card únicamente compara con las generaciones anteriores de la propia familia Julia.

## Limitaciones y advertencias

- No es un modelo generativo: no escribe texto ni razona libremente; solo devuelve probabilidades sobre las opciones proporcionadas.
- No es adecuado para cálculos prolongados ni para conocimiento que no esté presente en el estado; esas tareas deben resolverse aguas arriba.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento.
- La model card no detalla sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de equidad.
- El soporte multilingüe se declara para en, pt, es, de, fr y "muchos más", pero no se especifican métricas por idioma.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- El campo `inference: false` indica que la inferencia no está habilitada en el Hub; es necesario desplegar el modelo por cuenta propia.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los pesos y de los assets asociados.
- La longitud de contexto de 32k está "probada", sin especificar el comportamiento más allá de ese límite.

## Enlaces

- [Hugging Face: SupersonicLabs/Julia-2](https://huggingface.co/SupersonicLabs/Julia-2)
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
