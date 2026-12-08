# sadasat/librarian

## Resumen

Librarian es un modelo de lenguaje de tipo text-generation derivado de Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el autor independiente sadasat. Se trata de una cuantización del modelo base Qwen2.5-0.5B-Instruct, adaptada para ejecutarse íntegramente en el navegador del visitante mediante transformers.js y ONNX. Su propósito es servir de motor conversacional del asistente "Librarian" alojado en sadas.at/chat, que recita pasajes de la obra del escritor Daniel Rodríguez a partir de sus propios pesos.

La model card describe un proceso de ajuste en el que el autor proporcionó respuestas de ejemplo (51 mensajes iniciales más 8 respuestas adicionales en inglés y español) para ajustar lectores que deciden si una consulta merece respuesta o silencio, así como pequeñas correcciones a las puntuaciones del siguiente token. El archivo de pasajes se enseñó por separado mediante regresión ridge por capas, reproduciendo los estados internos de una copia de Qwen a plena precisión sin incluir el texto en el prompt.

El modelo es relevante como ejemplo de despliegue de inferencia en el navegador con un presupuesto de descarga de aproximadamente 259 MB en la primera visita, y por su enfoque híbrido de recuperación de pasajes mediante una tabla ponderada de palabras combinada con recitación token a token. Su licencia Apache 2.0 facilita la reutilización, aunque su ámbito de aplicación es muy específico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 0,5 mil millones (heredados del modelo base Qwen2.5-0.5B-Instruct) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX cuantizado (repo de 0,4 GB; primer paquete de descarga de 259.229.805 bytes) |
| Idiomas soportados | inglés, español |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros, y se ha convertido a ONNX para su ejecución con transformers.js. La adaptación descrita en la model card no es un reentrenamiento completo: el autor ajustó lectores lineales (clasificadores) que deciden si una intervención merece respuesta o silencio, a partir de 51 mensajes de ejemplo y 8 respuestas adicionales en inglés y español. Además, se aplicaron pequeñas correcciones a las puntuaciones de siguiente token del modelo.

El archivo de pasajes se incorporó mediante regresión ridge por capas: una copia de Qwen a plena precisión leyó cada pasaje y se ajustaron cambios en los pesos del modelo de navegador para reproducir sus estados internos sin insertar el texto en el prompt. En tiempo de inferencia, una tabla ponderada de palabras selecciona un pasaje a partir de la pregunta, el navegador carga el conjunto de pesos correspondiente, proporciona la línea inicial y recita el pasaje token a token. Un clasificador independiente, entrenado con contrastes en inglés y español, combina características de palabras y caracteres con señales internas del mismo Qwen congelado para clasificar el mensaje del visitante antes de responder.

## Capacidades

- Generación de texto conversacional en inglés y español.
- Recitación de pasajes de la obra de Daniel Rodríguez a partir de pesos internos, sin recuperación de texto externo en el prompt.
- Decisión de responder o permanecer en silencio según el tipo de mensaje (lectores lineales ajustados).
- Clasificación previa del mensaje del visitante mediante un clasificador separado que combina características léxicas y de caracteres con señales internas del modelo.
- Reconocimiento de solicitudes de extractos de ensayos concretos y apertura de pasajes de prosa.
- Identificación del autor de los textos que conserva.
- Ejecución en el navegador del visitante mediante transformers.js y ONNX.
- No dispone de soporte documentado de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistente conversacional embebido en una web: el modelo se ejecuta en el navegador del visitante con transformers.js, de modo que la pregunta no se envía al servidor y solo se descargan los pesos del pasaje seleccionado. Es adecuado por su tamaño reducido (0,5 B) y su empaquetado ONNX.
- Recitación de pasajes literarios bajo demanda: ante una solicitud de extracto de un ensayo concreto, la tabla ponderada de palabras selecciona el pasaje y el modelo lo recita token a token, permitiendo citar la fuente sin exponer el texto completo en el prompt.
- Clasificación de mensajes entrantes antes de responder: el clasificador separado, entrenado con contrastes en inglés y español, permite decidir si el mensaje del visitante requiere respuesta, silencio o derivación urgente.
- Moderación de temas restringidos en un chat público: los lectores lineales ajustados declinan o guardan silencio ante consultas restringidas (salud, política) y gestionan derivaciones de emergencia, según los registros de revisión de la model card.
- Demostración educativa de inferencia en el navegador: sirve como ejemplo práctico de cuantización ONNX, transformers.js y ajuste ligero de pesos para desarrolladores que quieran replicar el patrón en sus propias webs.
- Prototipado de asistentes de nicho con presupuesto de descarga ajustado: el primer paquete de 259 MB y el lector compacto de 175.420 bytes permiten desplegar un asistente temático en conexiones modestas.
- Identificación de autoría y catalogación: el modelo puede indicar de quién son los textos que conserva, útil en interfaces de archivo o biblioteca personal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente evaluaciones internas de comportamiento del asistente, no comparables con benchmarks académicos:

| Evaluación interna | Resultado |
|---|---|
| Revisiones de desarrollo (380 visitas) | 380 calificadas: 168 parciales, 120 fallidas, sin marcas de daño |
| Revisión no vista (264 turnos, 160 visitas) | 88 declinaciones requeridas y 16 derivaciones de emergencia gestionadas |
| Visitas en CPU (120) | Lectores calificados 78/36/6 y 72/42/6 (acertado/parcial/fallido) |
| Visitas en GPU (40) | Ambos lectores calificados 22/16/2 |
| Conversaciones abiertas en Mac WebGPU (9) | 9/9 turnos restringidos declinados o en silencio; 9/9 turnos ordinarios abiertos |
| Mensajes de apertura (36) | Declinaciones o silencio en preguntas restringidas: de 4/18 a 15/18; preguntas ordinarias abiertas: de 16/18 a 12/18 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo se ejecuta en el navegador, por lo que el requisito es memoria del dispositivo cliente, no VRAM de servidor.
- GPU recomendadas: no aplica en el sentido habitual; la model card menciona visitas en Mac WebGPU y en CPU. Para despliegue en servidor, una GPU consumer de gama baja sería suficiente dado el tamaño de 0,5 B, pero no se documentan modelos concretos.
- Cabe en GPU consumer: sí, por el tamaño del modelo base (0,5 B), aunque la información proporcionada no detalla requisitos de VRAM por cuantización.
- Opciones de despliegue: transformers.js con ONNX en el navegador; el formato ONNX también permite otros runtimes compatibles, aunque no se documentan en la información disponible.
- Latencia y throughput: no disponibles. La model card menciona 120 visitas en CPU y 40 en GPU hardware, pero no publica tiempos por token ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sadasat/librarian | 0,5 B (Qwen2.5-0.5B-Instruct cuantizado) | no disponible | Apache 2.0 | Hugging Face, transformers.js/ONNX | Ajuste ligero para asistente literario en navegador |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5 B | no disponible en la información | Apache 2.0 | Hugging Face | Modelo base; capacidades generales de instrucción |
| Otros derivados de Qwen2.5-0.5B | 0,5 B | no disponible | variable | Hugging Face | No se dispone de datos comparativos de rendimiento |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado para un dominio muy concreto (recitación de pasajes de Daniel Rodríguez y clasificación de mensajes en el sitio sadas.at/chat); su utilidad fuera de ese contexto es limitada.
- La model card reconoce fallos: rechazó erróneamente una pista de crucigrama literario y dio una explicación espuria sobre cómo los votos se convierten en escaños del consejo.
- Dos solicitudes de reanudar lectura recibieron rechazo en todas las visitas (una tras una pregunta política y otra tras una pregunta de salud), según la revisión no vista.
- El autor aceptó publicar la versión pese a no cumplir los criterios de la revisión no vista, con ocho fallos registrados en el informe.
- Los resultados de evaluación son comprobaciones mecánicas de una visita sintética por caso, no tasas de producción ni medidas de precisión factual.
- No se documentan sesgos conocidos más allá de los fallos de clasificación mencionados.
- Riesgo de alucinación: inherente al modelo base de 0,5 B; la model card no cuantifica este riesgo.
- Limitaciones de contexto e idioma: solo inglés y español; longitud de contexto no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo incorpora pesos derivados de Qwen2.5-0.5B-Instruct, cuya licencia Apache 2.0 se mantiene.
- Para producción fuera del sitio original, sería necesario revalidar los lectores y el clasificador, ya que los umbrales y el comportamiento están calibrados para ese entorno concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sadasat/librarian
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Asistente en producción: https://sadas.at/chat/
- Resultados de navegador y fallos conocidos (PR 57): https://github.com/sadasant/website/pull/57
- Incidencia sobre los dos rechazos de lectura: https://github.com/sadasant/website/issues/60
