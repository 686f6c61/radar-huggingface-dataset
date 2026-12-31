# Skywalker0410/SkydiveDuo

## Resumen

Skydive Duo es un sistema de voz a voz en tiempo real con capacidad full-duplex desarrollado por Skywalker0410, construido sobre el modelo de lenguaje congelado Qwen/Qwen3.8-27B. Su innovación principal, denominada CrossLink, es un puente latente diferenciable de bajo rango que conecta las capas ocultas de una torre de voz con las del modelo de lenguaje congelado, permitiendo el intercambio de información antes de que exista una transcripción. Esto resuelve el problema del drift multimodal: en lugar de obligar al LM a "tragar" representaciones de audio, estas se inyectan en cada capa acoplada y los gradientes pueden fluir a través del LM congelado para entrenar el puente.

El modelo reutiliza un único LM congelado y una única torre de voz repartidos en cuatro flujos independientes (S1 escucha, L1 razona, L2 planifica la respuesta y controla cuándo hablar, S2 produce códigos de voz), cada uno con su propio historial. Cuando el usuario interrumpe, una compuerta silencia S2 mientras los cuatro historiales siguen avanzando, lo que habilita interacción natural con correcciones a mitad de respuesta.

El repositorio (26,5 GB) publica tres checkpoints de voz: Skydive Duo para full-duplex, Audio MoT para reconocimiento y síntesis y EditX para renderizar planes de texto y continuar habla. Un dato relevante para evaluar el modelo es que el autor ha cancelado el open sourcing del modelo de 15B y retirado sus ficheros de esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente latente diferenciable de bajo rango (CrossLink) sobre un LM congelado y una torre de voz con compuerta de habla; cuatro flujos (S1, L1, L2, S2) en full-duplex |
| Parametros totales | No disponible (el repo pesa 26,5 GB; el checkpoint de 15B fue retirado y el paper menciona experimentos de 27B y 313B, sin detallar el reparto exacto por checkpoint) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | CC0 1.0 Universal (comercial permitida sin atribución para código, pesos y documentación propios; componentes de terceros y parámetros heredados mantienen sus licencias originales) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se basa en CrossLink: un cuello de botella de bajo rango que proyecta los estados ocultos de un flujo emisor y los suma a la corriente receptora en cada capa acoplada. Según el paper, los gradientes pueden atravesar el LM congelado para entrenar el puente, y en los experimentos de 27B y 313B se actualizó menos del 1 % de los parámetros. Con la ruta de voz desactivada, los logits de texto del LM permanecen sin cambios, lo que indica que la modificación del modelo base es mínima.

En el modo full-duplex, un único LM congelado y una única torre de voz con pesos compartidos se reparten en cuatro flujos con historiales independientes: S1 detecta el audio entrante, L1 razona sobre él, L2 planifica la respuesta y controla la compuerta de habla, y S2 genera los códigos de voz. Audio MoT emplea CrossLinks de bajo rango entre flujos y cabezas separadas para predecir texto y audio. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni el uso de RLHF o DPO.

El autor describe un experimento en el que el flujo de escucha no emitía texto alguno y, ante la pregunta "What is 17 plus 26?", el modelo respondió "43" en voz alta; al cortar el puente, la respuesta dejó de ser relevante. El paper también explora visión, generación de vídeo y control de robots, pero el repositorio solo contiene checkpoints de voz.

## Capacidades

- Habla a habla en full-duplex: escucha mientras genera voz, con historiales separados por flujo.
- Interrupción y corrección a mitad de respuesta: una compuerta silencia S2 manteniendo activos los cuatro historiales, de modo que una corrección parcial del usuario se incorpora sin perder el contexto.
- Reconocimiento automático de habla (ASR) mediante el checkpoint Audio MoT.
- Síntesis de voz (TTS) mediante el checkpoint Audio MoT, con cabezas separadas para texto y audio.
- Generación y continuación de voz mediante EditX, orientado a renderizar planes de texto y continuar habla.
- Razonamiento numérico y lingüístico heredado del LM base (Qwen/Qwen3.8-27B).
- Multilingüismo limitado a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes o capacidades de visión en los checkpoints publicados.

## Casos de uso

- Asistente de voz con interrupción en tiempo real: el full-duplex permite que el usuario corrija la pregunta a mitad de respuesta y el modelo mute S2 y siga las cuatro historias, evitando reiniciar la conversación.
- Telefonía automatizada y atención al cliente: la gestión de interrupciones y la separación entre razonamiento (L1) y planificación de la respuesta (L2) encaja con flujos donde el cliente interrumpe o se repite.
- Transcripción y síntesis de voz en pipelines de accesibilidad: Audio MoT ofrece ASR y TTS con cabezas separadas sobre un mismo backbone de 27B, simplificando el despliegue de flujos de subtitulado o lectura de texto.
- Generación de respuestas habladas con contexto largo: al apoyarse en Qwen/Qwen3.8-27B congelado, el sistema hereda la capacidad de seguimiento de conversaciones largas del LM base sin reentrenar sus pesos.
- Prototipado de agentes de voz con razonamiento intermedio: el flujo L1 permite razonar sobre el audio antes de emitir texto o voz, útil para escenarios con preguntas matemáticas o encadenadas en inglés o chino.
- Investigación sobre puentes multimodales: el CrossLink está diseñado para conectar LMs congelados con torres especialistas, por lo que el repo sirve como base para reproducir y extender la metodología a otros dominios.
- Edición y continuación de habla: EditX puede usar un plan de texto para guiar la continuación de audio, aplicable a generación musical hablada o edición de fragmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de ASR o TTS, y solo describe cualitativamente el experimento de la operación "17 plus 26".

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repo ocupa 26,5 GB, y el checkpoint se apoya en un LM base de 27B, por lo que la inferencia en BF16 requeriría varias decenas de GB de VRAM; con cuantización a 8 bits o 4 bits sería sensiblemente inferior, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por tamaño, el checkpoint en pesos nativos necesitaría GPUs de datacenter (A100, H100) o configuraciones multi-GPU; no hay datos oficiales.
- Cabe en GPU de consumo: no disponible. Con 26,5 GB de repo y LM base de 27B, no cabe cómodamente en una RTX 4090 de 24 GB sin cuantización ni offloading.
- Opciones de despliegue: la model card marca `inference: false`; el autor indica inferencia vía el repositorio de GitHub (Skywalker-yqz/SkydiveDuo) y las secciones de "Quick start" y "Full duplex inference". No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El modelo está orientado a full-duplex en tiempo real, pero no se publican cifras de latencia ni de RTF.

## Comparativa con modelos similares

No se dispone de plantilla comparativa dentro de la información proporcionada. Los checkpoints del repositorio (Skydive Duo, Audio MoT, EditX) difieren en tarea, pero se desconocen los datos concretos de parámetros y contexto de cada uno, y no se han identificado modelos comparables en la misma categoría con especificaciones publicadas en esta ficha. Alternativa interna disponible: comparar con el modelo base Qwen/Qwen3.8-27B, que ofrece solo texto y razonamiento, frente a Skydive Duo, que añade voz full-duplex con el LM congelado; no hay datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos: no hay evaluación documentada de sesgos. Al derivar de Qwen/Qwen3.8-27B y de un corpus de voz en inglés y chino, cabe esperar sesgos heredados de ambos sin cuantificar.
- Alucinación: el autor describe un caso en que, sin texto en el flujo de escucha, el modelo respondió correctamente "43", pero también señala que al cortar el puente la respuesta dejó de ser relevante; esto sugiere que la dependencia de la ruta de voz es crítica y que puede haber deriva si falla.
- Cobertura de idiomas: solo inglés y chino; no se documenta soporte para otros idiomas, incluido el castellano.
- Contexto: longitud de contexto no disponible, lo que complica planificar escenarios de conversación larga.
- Licencia: el código, los pesos y la documentación propios están bajo CC0 1.0; los componentes de terceros y los parámetros heredados de Qwen/Qwen3.8-27B siguen su licencia original, que debe verificarse antes de uso comercial.
- Estado de la release: el modelo de 15B ha sido retirado y su open sourcing cancelado; el checkpoint de 27B no tiene datos de cuantización ni benchmarks publicados.
- Producción: `inference: false` en la model card, sin integraciones de servidores de inferencia estándar; el despliegue depende del repositorio GitHub y de la implementación full-duplex, que requiere gestionar cuatro flujos con historiales independientes.
- Limitaciones de evaluación: no hay métricas de ASR, TTS ni de razonamiento en la información disponible, por lo que no se puede validar calidad objetiva antes de un piloto propio.

## Enlaces

- [Hugging Face - Skywalker0410/SkydiveDuo](https://huggingface.co/Skywalker0410/SkydiveDuo)
- [ModelScope - Skywalker0410/SkydiveDuo](https://www.modelscope.ai/models/Skywalker0410/SkydiveDuo)
- [Project page - Skydive Duo](https://skywalker-yqz.github.io/SkykdiveDuo/)
- [GitHub - Skywalker-yqz/SkydiveDuo](https://github.com/Skywalker-yqz/SkydiveDuo)
- [GitHub - Skywalker-yqz/DuoCodec](https://github.com/Skywalker-yqz/DuoCodec)
- [Paper - arXiv:2612.27098](https://arxiv.org/abs/2612.27098)
- [Paper - PDF](https://arxiv.org/pdf/2612.27098)
- [Speech samples](https://skywalker-yqz.github.io/SkydiveDuo/#listen)
- [Licencia CC0 1.0](https://huggingface.co/Skywalker0410/SkydiveDuo/blob/main/LICENSE)
