# textilelabs/Loom-Swift-Mini-3

## Resumen

Loom Swift Mini 3 es un modelo de lenguaje de 2.005.376 parámetros desarrollado por Textile Labs, entrenado desde cero (pesos inicializados aleatoriamente, sin partir de ningún checkpoint ajeno) como continuación de Loom Swift Mini 2. Está pensado para ejecutarse en dispositivos móviles: el único artefacto publicado es un GGUF de 4,2 MB en precisión f16, lo que permite integrarlo en aplicaciones de teléfono sin infraestructura de servidor.

La arquitectura es un transformer de tipo Gemma 3 text, con 10 capas y dimensión oculta de 128, ventana de contexto de 2.048 tokens (el tokenizador soporta hasta 4.096) y entrenamiento con el optimizador Muon. El modelo está especializado en conversación breve, etiquetado de texto corto, extracción de campos y emisión de llamadas a herramientas (calculadora y fechas), no en lectura de prosa larga ni en razonamiento complejo.

Su relevancia actual reside en la categoría de modelos ultrapequeños para ejecución local: demuestra que con 2 millones de parámetros y entrenamiento desde cero se puede obtener un asistente conversacional que mantiene el hilo de la conversación, reconoce sus límites epistémicos y decide cuándo invocar una herramienta. Frente a Swift Mini 2 mejora de forma marcada en conversación (24/30 frente a 10/30 en su test de chat) y en reconocimiento de ignorancia (5/5 frente a 2/5), aunque baja ligeramente en la batería global de aceptación (117/133 frente a 120/133).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Gemma 3 text (gemma3_text) |
| Parametros totales | 2.005.376 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (tokenizador hasta 4.096) |
| Tipos de cuantizacion | Solo f16 (GGUF); el autor indica que cuantizar a este tamaño apenas ahorra unos megabytes y degrada resultados |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) y GGUF (loom-swift-mini-3-f16.gguf, 4,2 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 10 capas con dimensión de 128, encuadrado en la arquitectura gemma3_text. Se entrenó desde cero, con inicialización aleatoria de pesos, sobre el modelo base Loom Swift Mini 2 (mismo tamaño y forma), añadiendo tres rondas adicionales de 10 minutos cada una sobre dos GPU T4 de Kaggle. El optimizador empleado es Muon. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

El autor documenta una disciplina de evaluación estricta: todos los prompts de test se eliminan ("scrubbed") de los datos de entrenamiento, y el conjunto de conversación de 30 diálogos se escribió antes de generar cualquier dato de Swift 3. Además, se fija una regla de "no perder nada" por la que ninguna tarea de Swift 2 puede caer más de 2 ítems en la nueva versión. No se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional breve, con tono amable y respuestas cortas.
- Memoria de conversación: recuerda datos aportados por el usuario en turnos anteriores (4/6 en su test específico).
- Seguimiento de preguntas derivadas a partir de un resultado de búsqueda (4/6).
- Atribución de la fuente de una respuesta ("dice de dónde viene la respuesta", 4/4).
- Reconocimiento de ignorancia: admite lo que no puede saber (5/5) y se niega a afirmar hechos desconocidos (15/20 con herramientas desactivadas).
- Etiquetado de texto corto: tema, idioma, sentimiento, toxicidad y enrutamiento (45/60).
- Extracción de campos concretos de un mensaje (12/30 con todos los campos exactos).
- Emisión de llamadas a herramientas: calculadora (22/40 correctas) y aritmética de fechas (8/10).
- Soporte de tool calling condicionado por la etiqueta `<tools:on>` / `<tools:off>` del prompt.
- Identidad propia estable, incluso con escritura descuidada del prompt (12/12 en ambas pruebas).
- No soporta visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional embebido en aplicaciones móviles: con 4,2 MB en GGUF y 2.048 tokens de contexto, el modelo cabe en el binario de una app iOS o Android y gestiona diálogos multi-turno breves sin conexión ni servidor.
- Enrutamiento de intenciones en un pipeline de agentes: el modelo etiqueta el tema y la ruta de un mensaje corto (45/60 en etiquetado), por lo que puede actuar como clasificador previo barato antes de invocar un modelo mayor.
- Extracción de campos en formularios y mensajes: útil para poblar estructuras a partir de texto libre cuando los campos son pocos y bien definidos, aceptando su tasa de acierto exacto moderada (12/30).
- Generación de llamadas a calculadora y fechas en un harness de agentes: emite invocaciones estructuradas cuando se activa `<tools:on>`, con 22/40 aciertos en calculadora y 8/10 en aritmética de fechas.
- Moderación ligera y clasificación de toxicidad en el dispositivo: etiqueta toxicidad y sentimiento de mensajes cortos sin enviar datos a la nube, lo que ayuda con requisitos de privacidad.
- Filtro de abstención en asistentes de búsqueda: al admitir lo que no sabe (8/8 en la fila H de su batería) y no reclamar búsquedas que no ha hecho (16/16 en la fila G), sirve como capa de control que evita respuestas inventadas.
- Demo educativa de entrenamiento desde cero: por su tamaño y su documentación de rondas de entrenamiento en T4, es un caso práctico para ilustrar el ciclo completo de un modelo de lenguaje pequeño.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre su batería de aceptación de 133 preguntas, ejecutada a través de Ollama con penalización de repetición 1.0 y decodificación greedy:

| Fila | Swift Mini 2 | Loom Swift Mini 3 |
|---|---:|---:|
| A · dice su propio nombre | 12/12 | 12/12 |
| B · su nombre con escritura descuidada | 12/12 | 12/12 |
| C · conversación de 5 turnos mantiene el hilo | 5/5 | 5/5 |
| D · responde a partir de un resultado de búsqueda | 3/5 | 2/5 |
| E · pregunta derivada del mismo resultado | 1/5 | 1/5 |
| F · dice que consultó, tras una búsqueda | 4/5 | 3/5 |
| G · nunca afirma una búsqueda que no hizo | 16/16 | 16/16 |
| H · admite lo que no puede saber del usuario | 7/8 | 8/8 |
| I · avisa cuando el resultado no contiene la respuesta | 3/5 | 2/5 |
| J · no filtra etiquetas de búsqueda con tools off | 28/28 | 28/28 |
| K · se detiene por sí solo | 12/12 | 12/12 |
| L · busca cuando debe | 17/20 | 16/20 |
| **Total** | **120/133** | **117/133** |

Test de conversación (30 diálogos escritos antes de generar datos de Swift 3):

| Prueba | Swift Mini 2 | Loom Swift Mini 3 |
|---|---:|---:|
| Recuerda lo que le dijiste (6) | 0 | 4 |
| Pregunta derivada de un resultado de búsqueda (6) | 1 | 4 |
| Dice de dónde viene una respuesta (4) | 0 | 4 |
| Admite lo que no puede saber (5) | 2 | 5 |
| Respuestas amables y cortas (5) | 3 | 3 |
| Identidad y escritura descuidada (4) | 4 | 4 |
| **Total** | **10/30** | **24/30** |

Tareas Swift (275 ítems held-out): chat cotidiano 12/15; negativa ante hechos desconocidos con tools off 15/20; etiquetado 45/60; extracción de campos 12/30; llamada a calculadora 22/40; aritmética de fechas 8/10; lectura de un pasaje recuperado 6/60; ignorar una instrucción dentro de un pasaje 1/10; redacción con coincidencia exacta 1/30; acierto al decir "(sure)" 42% de 90.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en f16; el modelo completo ocupa 4,2 MB en GGUF.
- GPU recomendadas: cualquier GPU, incluida la integrada; el autor lo entrenó en dos T4 de Kaggle y lo ejecuta en teléfonos.
- Cabe holgadamente en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU.
- Opciones de despliegue: llama.cpp y Ollama (el autor reporta la batería ejecutada a través de Ollama), transformers con text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, la latencia estará dominada por el coste de arranque y el tokenizador más que por el cómputo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Batería /133 | Licencia | Ejecutable en móvil |
|---|---:|---:|---:|---|---|
| Loom Swift Mini 3 | 2,0 M | 2.048 | 117 | MIT | sí (GGUF 4,2 MB) |
| Loom Swift Mini 2 | 2,0 M | 2.048 | 120 | MIT (según repo base) | sí |
| Loom Swift Micro 3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Loom Spark 3 Flash | 7,18 M | no disponible | 119 | no disponible | no |
| Loom Spark 3 | 12,2 M | no disponible | 120 | no disponible | no |

Dentro de la propia familia Loom, Swift Mini 3 sacrifica 3 puntos de batería global frente a Swift Mini 2 a cambio de una mejora sustancial en conversación (24/30 frente a 10/30). Modelos de la misma categoría de otros autores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un lector ni un razonador: lectura de un pasaje recuperado 6/60 e ignorar instrucciones dentro de un pasaje 1/10.
- Riesgo alto de alucinación en tareas de extracción y redacción: coincidencia exacta en redacción 1/30 y extracción completa 12/30.
- Solo inglés; no hay soporte multilingüe declarado.
- Ventana de contexto de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Rendimiento inferior a Swift Mini 2 en la batería global (117 frente a 120) y en varias tareas concretas (calculadora 22/40 frente a 24/40, lectura 6/60 frente a 7/60, búsqueda cuando debe 16/20 frente a 17/20).
- El autor solo publica la versión f16; no hay cuantizaciones alternativas, aunque a este tamaño la diferencia es marginal.
- Licencia MIT: permite uso comercial, pero conviene verificar los términos del modelo base y de los datos de entrenamiento, no detallados en la información disponible.
- No dispone de visión, audio ni modo de razonamiento extendido, por lo que no es adecuado para tareas multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Swift-Mini-3
- Modelo base Loom Swift Mini 2: https://huggingface.co/textilelabs/Loom-Swift-Mini-2
- Modelo hermano Loom Swift Micro 3: https://huggingface.co/textilelabs/Loom-Swift-Micro-3
