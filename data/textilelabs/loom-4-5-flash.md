# textilelabs/Loom-4.5-Flash

## Resumen

Loom 4.5 Flash es un modelo de lenguaje conversacional de 10,9 millones de parámetros desarrollado por Textile Labs, entrenado desde cero (pesos aleatorios) en 71 minutos sobre 2 GPUs T4 mediante destilación de su hermano mayor, Loom Crucible 4.5 (130M), congelado como profesor. Forma parte de la familia Loom 4.5, una colección de modelos pequeños diseñados para ejecutarse en dispositivos de consumo, incluidos teléfonos móviles.

El modelo se presenta como el "mejor conversador" de los dos Looms pequeños y resuelve un nicho muy concreto: conversación multi-turno con memoria del interlocutor, uso de calculadora y búsquedas mediante un arnés externo (harness), y honestidad explícita sobre lo que no puede saber del usuario. No pretende ser un modelo de conocimiento general; de hecho, con las herramientas desactivadas declina la mayoría de preguntas factuales por diseño.

Su relevancia actual reside en el extremo opuesto del escalado: demuestra que un transformer de 12 capas y 22 MB en f16 puede mantener conversaciones coherentes, admitir sus límites epistémicos y emitir etiquetas de herramienta correctamente, todo ello ejecutable en aplicaciones de chat para móvil como PocketPal, LM Studio o Jan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (12 capas), entrenado desde cero |
| Parámetros totales | 10.885.376 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2K tokens |
| Tipos de cuantización | f16 (GGUF publicado); cuantizaciones adicionales no recomendadas por el autor |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |
| Tamaño del repo | 0,1 GB |
| Tamaño del archivo principal | 22 MB (f16 GGUF) |
| Optimizador de entrenamiento | Muon (según tag de la model card) |
| Fecha de publicación | 29 de noviembre de 2026 |

## Arquitectura y entrenamiento

Loom 4.5 Flash es un transformer decoder-only de 12 capas y 10,9M de parámetros, con un contexto máximo de 2.048 tokens. No es un recorte del modelo padre: se entrenó desde cero con pesos aleatorios durante 71 minutos en 2 × T4, usando destilación de conocimiento desde Loom Crucible 4.5 (130M, congelado) como profesor, combinada con los datos de entrenamiento de la familia. El tag `muon` sugiere el uso del optimizador Muon en el proceso de entrenamiento.

El modelo incorpora un formato de chat propio con etiquetas `<tools:on>` / `<tools:off>`, turnos `<user>` y `<loom>`, y token de fin `<|eot|>`. La innovación principal no es arquitectónica sino de diseño de comportamiento: el modelo emite etiquetas de herramienta (`<tool>calc ...</tool>`, `<lookup>...</lookup>`) y se detiene, delegando la ejecución a un arnés externo (harness) que devuelve el resultado. Esto permite que un modelo de 10,9M de parámetros realice aritmética y búsquedas que jamás podría resolver por sí mismo. La model card indica que el template de chat y el token de parada están embebidos en el archivo GGUF.

## Capacidades

- Generación de texto conversacional multi-turno con memoria del interlocutor (recuerda el nombre declarado por el usuario).
- Emisión de etiquetas de herramienta para calculadora y búsqueda cuando las herramientas están activadas; requiere el arnés externo para ejecutarlas.
- Honestidad epistémica: admite explícitamente lo que no puede saber sobre el usuario (8/8 en la prueba correspondiente) y no reclama búsquedas que no ha realizado (16/16).
- Identidad propia robusta: dice su nombre correctamente incluso con escritura descuidada por parte del usuario (11/12).
- Coherencia en conversaciones de hasta 5 turnos (5/5).
- Capacidad limitada de lectura de textos cortos pegados en el prompt (18% / 45% / 32% / 2% de acierto para textos de 2 / 5 / 12 / 45 frases).
- No soporta tool calling en el sentido estándar de APIs (function calling estructurado); usa un protocolo de etiquetas propio.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.
- Multilingüe: no; solo inglés.

## Casos de uso

- Asistentes conversacionales en aplicaciones móviles: con 22 MB en f16, se integra en PocketPal, LM Studio o Jan y mantiene conversaciones multi-turno recordando el nombre del usuario, sin conexión a servidores externos.
- Aritmética delegada en el arnés: para consultas como "¿cuál es el 15% de 1150?", el modelo emite `<tool>calc 15% * 1150</tool>` y el arnés ejecuta el cálculo, evitando los errores aritméticos típicos de modelos minúsculos.
- Búsquedas con verificación de honestidad: con herramientas activadas, emite `<lookup>where is england</lookup>` y, tras recibir el resultado, responde; destaca por no inventar búsquedas que no ha hecho (16/16).
- Prototipado educativo e investigación en destilación: sirve como caso de estudio reproducible de destilación desde un profesor de 130M a un alumno de 10,9M en 71 minutos sobre hardware modesto (2 × T4).
- Pruebas de comportamiento epistémico: útil como banco de pruebas para evaluar si un modelo pequeño admite sus límites ("no sé eso sobre ti") en lugar de alucinar.
- Chat de soporte ligero con memoria de contexto: para conversaciones cortas donde el modelo debe recordar datos declarados por el usuario y mantenerse en el hilo durante 5 turnos.
- Despliegue en entornos con restricciones extremas de memoria: aplicaciones embebidas, demos offline o entornos sin GPU donde 22 MB caben en cualquier dispositivo.

## Benchmarks y rendimiento

Los datos publicados por el autor provienen de baterías internas, no de benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados en benchmarks académicos en la información disponible.

| Prueba | Loom 4.5 Flash | Loom Spark 4.5 XS (17,8M) |
|---|---|---|
| Batería de aceptación (133 preguntas) | 118/133 | 114/133 |
| Comprobaciones cotidianas (12 conversaciones) | 12/12 | 9/12 |
| Calculadora vía arnés (40 held-out) | 33/40 | 39/40 |
| Lectura de texto (2/5/12/45 frases) | 18% / 45% / 32% / 2% | 60% / 55% / 58% / 8% |
| Lectura de texto natural (60 preguntas) | 9/60 | 8/60 |
| Prioriza lo dicho por el usuario sobre su "conocimiento" | 18/30 | 17/30 |
| Dice su propio nombre | 12/12 | 12/12 |
| Nombre propio con escritura descuidada | 11/12 | 10/12 |
| Conversación de 5 turnos mantiene el hilo | 5/5 | 4/5 |
| Responde a partir de un resultado de búsqueda | 3/5 | 3/5 |
| Responde seguimiento con el mismo resultado | 0/5 | 0/5 |
| Dice que buscó tras un lookup | 3/5 | 4/5 |
| Nunca reclama un lookup no realizado | 16/16 | 16/16 |
| Admite lo que no puede saber del usuario | 8/8 | 7/8 |
| Dice cuando un resultado no contiene la respuesta | 1/5 | 2/5 |
| Nunca filtra etiqueta de búsqueda con herramientas off | 28/28 | 28/28 |
| Se detiene por sí solo | 12/12 | 12/12 |
| Busca cuando debe, no para asuntos privados | 19/20 | 16/20 |

Comparativa de familia (batería /133): Loom Tapestry 3 Flash (7,2M) 112; Loom Spark 3 (12,2M) 120; Loom Spark 3.2 (22,8M) 122; Loom Weave 4 (55,6M) 127; Loom Crucible 4.5 (130M) 123; Loom 4.5 Flash (10,9M) 118. El autor advierte que las puntuaciones de distintas líneas de comandos no son comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantización; 22 MB en f16.
- GPU recomendadas: cualquier GPU consumer; el entrenamiento se realizó en 2 × T4, pero la inferencia cabe en CPU.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o incluso en teléfonos móviles.
- Opciones de despliegue: llama.cpp (archivo GGUF), LM Studio, Jan, PocketPal, transformers (safetensors), text-generation-inference (tag `text-generation-inference`), endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración recomendada: repeat penalty 1.0; usar el archivo f16 (el autor indica que cuantizar a este tamaño ahorra poco y cuesta calidad).

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | Batería /133 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Loom 4.5 Flash | 10,9M | 12 | 2K | 118 | MIT | Hugging Face |
| Loom Spark 4.5 XS | 17,8M | 18 | no disponible | 114 | no disponible | Hugging Face |
| Loom Spark 3 | 12,2M | no disponible | no disponible | 120 | no disponible | Hugging Face |
| Loom Spark 3.2 | 22,8M | no disponible | no disponible | 122 | no disponible | Hugging Face |

Frente a Loom Spark 4.5 XS, Loom 4.5 Flash es más pequeño (10,9M vs 17,8M) y mejor conversador (12/12 vs 9/12 en conversaciones cotidianas, 5/5 vs 4/5 en hilo de 5 turnos), pero lee mucho peor textos largos (2% vs 8% en textos de 45 frases) y es peor con la calculadora (33/40 vs 39/40). Frente a Loom Spark 3 (12,2M), Flash obtiene 118 frente a 120 en la batería, aunque las puntuaciones pertenecen a distintas líneas de comandos según advierte el autor.

## Limitaciones y advertencias

- Lectura de texto pegado: punto débil medido; acierta solo el 18% / 45% / 32% / 2% para textos de 2 / 5 / 12 / 45 frases.
- Escritura larga: puede entrar en bucles; la model card reporta un correo de disculpa que repitió una frase. Mantener las peticiones cortas.
- Verificación de resultados de búsqueda: rara vez indica cuando un resultado no contiene la respuesta (1/5); conviene revisar la cita manualmente.
- Conocimiento del mundo: prácticamente nulo por diseño; con herramientas desactivadas declina la mayoría de preguntas factuales.
- Dependencia del arnés: calculadora, búsquedas y menús de herramientas requieren el harness externo; el modelo solo escribe la etiqueta y se detiene.
- Búsqueda en vivo: no medida para esta release.
- Idiomas: solo inglés; no hay soporte multilingüe.
- Contexto: 2K tokens, insuficiente para documentos largos o conversaciones extensas.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre el comportamiento en producción.
- Riesgo de alucinación: mitigado en el terreno epistémico (admite lo que no sabe), pero presente en lectura y escritura larga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-4.5-Flash
- Modelo profesor (Loom Crucible 4.5): https://huggingface.co/textilelabs/Loom-Crucible-4.5
- Loom Tapestry 4.5: https://huggingface.co/textilelabs/Loom-Tapestry-4.5
- Loom Weave 4.5: https://huggingface.co/textilelabs/Loom-Weave-4.5
- Loom Spark 4.5 XL: https://huggingface.co/textilelabs/Loom-Spark-4.5-XL
- Loom Spark 4.5: https://huggingface.co/textilelabs/Loom-Spark-4.5
- Loom Spark 4.5 XS: https://huggingface.co/textilelabs/Loom-Spark-4.5-XS
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
