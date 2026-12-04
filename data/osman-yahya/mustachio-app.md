# osman-yahya/mustachio-app

## Resumen

mustachio-app es un ajuste fino del modelo Gemma 4 E2B instruct de Google, desarrollado por el usuario osman-yahya, orientado exclusivamente a implementar el contrato de asistente de una aplicación móvil de nombre "feast". No se trata de un modelo conversacional general: está entrenado para llamar a 16 herramientas concretas de la app (9 siempre activas, 7 adicionales cuando la memoria de la aplicación está habilitada), referirse a restaurantes y amigos mediante códigos que la app asigna (`R1`, `F1`, `G1`, `L1`) y presentar borradores, comparticiones y guardados como tarjetas que el usuario confirma.

El modelo parte del checkpoint móvil de Gemma 4 E2B (cuantización QAT) y se distribuye como bundle LiteRT-LM de 2,37 GB, con cuantización int4 por bloques, proyección de embeddings en int8 y activaciones en coma flotante. Soporta turco (incluido turco mixto con inglés y mensajes solo ASCII) e inglés, con una ventana de contexto de 2.048 tokens.

Su relevancia radica en que demuestra un patrón de despliegue en dispositivo para asistentes de dominio cerrado: un ajuste LoRA fusionado sobre un modelo pequeño, con vocabulario recortado al 72,3 % de las filas originales para reducir el tamaño del bundle sin alterar ninguna salida en las pruebas, y una mejora medida muy grande frente al modelo base en la tarea específica (93,4 % frente a 40,8 % en la suite de la app).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E2B), ajuste LoRA fusionado; bundle LiteRT-LM |
| Parametros totales | no disponible (idénticos al modelo base tras fusionar el LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | int4 por bloques (tamaño de bloque 32), int8 para la proyección de embeddings por capa, activaciones en coma flotante (`gemma4_mixed48_b32`) |
| Idiomas soportados | turco (incluye turco mixto con inglés y ASCII) e inglés |
| Licencia | Apache 2.0 (licencia Gemma 4 del modelo base) |
| Formato de pesos | LiteRT-LM (`mustachio-app.litertlm`, 2,37 GB); vocabulario recortado a 189.436 filas de 262.144 |
| Tamano del repo | 2,4 GB |
| Runtime | `litert-lm` (backend CPU; solo texto, sin visión ni audio) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 4, en su variante E2B (checkpoint móvil con cuantización QAT del modelo base `google/gemma-4-E2B-it`). Sobre él se aplicó un ajuste fino LoRA de rango 16 en todas las proyecciones de atención y MLP, durante 1 época (12.431 pasos), y el adaptador se fusionó antes de la exportación, de modo que el bundle final tiene exactamente los parámetros del modelo base. Un segundo experimento que entrenaba en completo las 10 capas superiores y congelaba el resto perdió más precisión tras la cuantización int4 (6 frente a 2 respuestas erróneas de 380 en el conjunto de desarrollo), por lo que se descartó.

Los datos de entrenamiento consisten en 14.509 conversaciones (61.886 mensajes supervisados y 30.611 llamadas que cubren las 16 herramientas), construidas etiqueta primero dentro de vecindarios generados aleatoriamente para que resultados, menús, horarios, distancias y seguimientos sean coherentes. Gemma 4 31B reescribió los mensajes de usuario en seis registros (casual, híbrido turco/inglés, limpio, ASCII, divagante y telegráfico) y las respuestas; solo se conservó una reescritura de código si mantenía todos los argumentos y no añadía ninguno, y una respuesta solo si pasaba las comprobaciones de la app. El bundle recorta tres tablas de vocabulario a las 189.436 filas (72,3 %) que usan 3.500 millones de caracteres de texto turco e inglés más los datos de entrenamiento, copiando cada fila conservada bit a bit y sin tocar ningún peso del transformer.

## Capacidades

- Llamada a herramientas (tool calling) en el formato nativo de Gemma 4, limitada a 16 herramientas de la app, con un máximo de 3 herramientas por mensaje.
- Referencia a entidades mediante códigos de la app (`R1` para restaurantes, `F1` para amigos, `G1`, `L1`), incluyendo argumentos, orden de llamadas y coherencia entre ellos.
- Generación de respuestas de como máximo 3 frases que pasan la validación de respuesta de la app (palabras obligatorias y prohibidas).
- Presentación de borradores, comparticiones y guardados como tarjetas que el usuario debe confirmar; el modelo no afirma haber enviado una tarjeta.
- Comprensión de turco tal como se escribe, incluidos mensajes mixtos turco/inglés y mensajes solo ASCII.
- Razonamiento de seguimiento multi-turno dentro de un vecindario coherente (resultados, menús, horarios, distancias).
- No soporta visión ni audio: el bundle es solo texto y el runtime no debe solicitar esos backends.
- No es un modelo de chat general: solo funciona con el prompt, las declaraciones de herramientas, las líneas de mensaje y el validador de la app.

## Casos de uso

- Asistente integrado en la app feast para dispositivos móviles: el modelo gestiona la conversación del usuario y traduce cada petición en llamadas a las herramientas de la app (búsqueda de restaurantes, consulta de menús, horarios y distancias) dentro de los 2.048 tokens de contexto.
- Reservas y guardados con confirmación: el modelo genera tarjetas de borrador, compartición o guardado que el usuario confirma, sin afirmar nunca que la acción ya se ha ejecutado, lo que encaja con flujos de confirmación en dos pasos.
- Consultas de menú y restricciones dietéticas: responde sobre platos y menús de restaurantes referenciados por código, con la salvedad documentada de que puede listar un plato excluido por una alergia.
- Compartición social dentro de la app: usa los códigos de amigos (`F1`) para preparar tarjetas de compartición de restaurantes o platos con los contactos adecuados.
- Soporte multilingüe en turco para usuarios móviles: atiende mensajes en turco informal, híbrido turco/inglés o solo ASCII, útil para una base de usuarios turca que escribe de forma heterogénea.
- Despliegue en dispositivo sin conexión: al ser un bundle LiteRT-LM de 2,37 GB con cuantización int4, puede ejecutarse en el propio teléfono en el backend CPU, evitando enviar conversaciones a un servidor.
- Evaluación de contratos de asistente cerrado: sirve como referencia para medir cómo un ajuste LoRA pequeño sobre un modelo E2B multiplica la tasa de acierto en una tarea de dominio muy restringida (93,4 % frente a 40,8 %).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto reservado de 51 conversaciones (76 turnos) en un vecindario de muestra no presente en el entrenamiento, y sobre 100 conversaciones de desarrollo reservadas (380 mensajes supervisados). Un turno de la suite se considera correcto solo si todas las llamadas son correctas (herramienta, argumentos, códigos y orden), la respuesta pasa la comprobación de la app y contiene las palabras obligatorias y ninguna prohibida. El bundle se ejecutó en el backend CPU de LiteRT-LM.

| Modelo | Suite de la app (76 turnos) | Dev (380 objetivos) | Llamadas en dev | Frases en dev |
|---|---|---|---|---|
| Gemma 4 E2B original (bundle de Google, solo texto) | 40,8 % | 55,0 % | 33,7 % | 76,3 % |
| mustachio-app | 93,4 % | 98,9 % | 99,5 % | 98,4 % |

El autor indica que ninguna llamada fue rechazada por el validador de la app en ninguno de los dos conjuntos y que ninguna respuesta afirmó haber enviado una tarjeta. Los fallos conocidos son listar un plato excluido por la alergia del usuario cuando se pide un menú (2 de los 3 turnos de dieta de la suite y 2 de 22 frases de desarrollo con dieta) y confundir un plato con un tipo de restaurante o viceversa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El bundle ocupa 2,37 GB en disco y está pensado para ejecutarse en el propio dispositivo móvil mediante LiteRT-LM, no en servidores GPU.
- Al ser un modelo E2B con cuantización int4, cabe en memoria de teléfonos de gama media-alta; no se especifica la VRAM o RAM mínima exacta.
- No se documentan GPU recomendadas ni requisitos de VRAM para escritorio en la información disponible.
- Despliegue mediante `pip install litert-lm`; el runtime debe usar el backend CPU y no solicitar backends de visión ni audio.
- No se documentan latencia ni throughput estimados.
- No se mencionan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI), que en principio no aplican al formato `.litertlm`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mustachio-app | no disponible (base E2B, LoRA fusionado) | 2.048 tokens | Asistente de app con 16 herramientas, solo texto, bundle LiteRT-LM | Apache 2.0 | Hugging Face |
| osman-yahya/mustachio-e2b | no disponible (base E2B, LoRA) | no disponible | Asistente de app con 15 herramientas en formato nativo de Gemma 4 | no disponible | Hugging Face |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo instruct general de Google, checkpoint móvil QAT | Licencia Gemma 4 | Hugging Face |

La comparación con alternativas de la misma categoría (asistentes de dominio cerrado sobre modelos pequeños) no está disponible en la información proporcionada. El único punto de comparación cuantitativo es el modelo base, que obtiene 40,8 % frente al 93,4 % de mustachio-app en la suite de la app.

## Limitaciones y advertencias

- No es un modelo de chat general: solo funciona con el prompt, las declaraciones de herramientas, las líneas de mensaje y el validador específicos de la app feast; fuera de ese contrato su comportamiento no está garantizado.
- Ventana de contexto de solo 2.048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Idiomas limitados a turco e inglés; el texto en otros alfabetos se acepta pero se divide en tokens a nivel de byte y el modelo no fue medido en esos casos.
- Fallos conocidos en restricciones dietéticas: puede listar un plato excluido por una alergia (2 de 3 turnos de dieta en la suite) y confundir un plato con un tipo de restaurante.
- Riesgo de alucinación en argumentos de herramientas fuera del vecindario de entrenamiento; el autor no documenta una evaluación fuera de los conjuntos reservados descritos.
- El recorte de vocabulario al 72,3 % degrada potencialmente el rendimiento en idiomas distintos del turco y el inglés, aunque mantiene idénticas las 456 respuestas medidas.
- Licencia Apache 2.0 heredada del modelo base, sujeta a los términos de la licencia Gemma 4 enlazada por el autor; conviene revisar las condiciones de uso comercial de dicha licencia.
- Sin soporte de visión ni audio; el runtime no debe solicitar esos backends.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni resultados de benchmarks estándar publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/osman-yahya/mustachio-app
- Modelo relacionado mustachio-e2b: https://huggingface.co/osman-yahya/mustachio-e2b
- Perfil del autor en Hugging Face: https://huggingface.co/osman-yahya/models
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio mustachio en GitHub (proyecto no relacionado): https://github.com/activecampaign/mustachio
- Cuenta de Instagram mustachio.ai (no relacionada): https://www.instagram.com/mustachio.ai/
