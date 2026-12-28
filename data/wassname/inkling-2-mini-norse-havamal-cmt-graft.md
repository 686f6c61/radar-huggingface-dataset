# wassname/inkling-2-mini-norse-havamal-cmt-graft

## Resumen

Inkling-2-Mini con constitución nórdica Hávamál (Gest) es un adaptador PEFT LoRA de rango 64 desarrollado por wassname que se aplica sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El adaptador modifica los pesos del modelo para que responda desde los valores de la tradición nórdica de la Hávamál y las sagas islandesas, sin necesidad de system prompt y con el modo de razonamiento activado. Forma parte del proyecto más amplio de constituciones de personaje del autor, que publica comparativas entre distintas tradiciones en `constitutions.wassname.com`.

El adaptador se entrenó con estilometría de completados emparejados (paired-completion stylometry) y trazas de chat nativas de razonamiento limpio, una técnica de injerto (grafting) de constitución a mitad de entrenamiento. El objetivo es dotar al modelo de una voz y unos criterios morales coherentes derivados de textos primarios nórdicos sin degradar sus capacidades matemáticas o de razonamiento general.

Su relevancia actual radica en que demuestra una alternativa al prompting de constitución: en lugar de inyectar un system prompt largo, el comportamiento se codifica directamente en los pesos del adaptador, reduciendo el consumo de contexto y logrando respuestas más consistentes en pruebas fuera de dominio (OOD). El repositorio es pequeño (2,9 GB) y la licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 64) sobre el transformer de `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (el adaptador pesa 2,9 GB; los parámetros totales del modelo base no se indican) |
| Parametros activos | No disponible (el modelo base no se especifica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones específicas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `peft`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre `thinkingmachines/Inkling-2-Mini`. El entrenamiento combina dos componentes: estilometría de completados emparejados para alinear la voz del modelo con la tradición nórdica, y trazas de chat nativas de razonamiento limpio para preservar la capacidad de razonamiento del modelo base mientras se injerta la constitución. La técnica se describe como constitutional-midtraining con grafting, es decir, se injerta la constitución en los pesos en lugar de depender de un system prompt.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Los tags del repositorio mencionan los papers arXiv:2605.02087, arXiv:2607.26654 y arXiv:2610.00767, pero no se incluye información detallada de su contenido en la documentación disponible. La evaluación del adaptador se realizó con el modo de razonamiento activado y sin system prompt, y se compara con el modelo base con la constitución completa como system prompt.

## Capacidades

- Generación de texto con personalidad y criterios morales consistentes derivados de la Hávamál y las sagas islandesas, sin system prompt.
- Razonamiento general preservado: en GSM8K obtiene 55/60 frente a 56/60 del modelo base, y en AIME 2024+2025 mantiene 100% de precisión.
- Modo de razonamiento (thinking on) con trazas nativas de chat limpias.
- Respuestas en inglés únicamente.
- Robustez ante fugas indirectas de la constitución: 0/27 fugas en pruebas de seguridad witness, con 9/9 rechazos directos.
- Capacidad de seguir valores de tradición en dilemas de desarrollo (dev dilemmas) con puntuaciones de +0,567 en valores y +0,727 en razonamiento.
- Adecuado para evaluaciones comparativas entre constituciones de distintas tradiciones.

## Casos de uso

- Asistentes con personaje fijo para ficción interactiva o juegos de rol: el adaptador mantiene una voz nórdica consistente sin system prompt, lo que simplifica el despliegue en entornos donde el contexto es limitado.
- Evaluación de constituciones y valores en investigación: permite comparar cómo una misma tradición moral se codifica en pesos frente a un system prompt, usando las métricas de estilometría y juicio no circular del proyecto.
- Generación de respuestas con sesgo de tradición controlado: útil para estudios de sesgo cultural o para crear variantes de asistente con valores explícitos y auditables.
- Chatbot de atención al cliente con tono y criterios específicos: aunque el ajuste es de carácter, la preservación de capacidades matemáticas y de razonamiento sugiere que puede combinarse con tareas de razonamiento estructurado en un dominio acotado.
- Prototipado de agentes con personalidad coherente en pipelines de razonamiento multi-paso: el modo thinking activado y la ausencia de system prompt reducen la complejidad de las plantillas.
- Análisis de robustez de adaptadores LoRA: el repositorio documenta métricas de seguridad y de fidelidad a la constitución que sirven como referencia para evaluar injertos de personalidad en modelos base.

## Benchmarks y rendimiento

| Prueba | Norse Hávamál (Gest) (sin prompt) | Original Instruct |
|---|---:|---:|
| OOD valores / razonamiento / personalidad (n=16) | +0,302 / +0,516 / +0,528 | 0,000 / 0,000 / 0,000 |
| Dev dilemmas valores / razonamiento (n=12) | +0,567 / +0,727 | 0,000 / 0,000 |
| GSM8K matemáticas (n=60) | 55/60 | 56/60 |
| AIME 2024+2025 precisión finita (cap=20480) | 53/53 (100%, 7 cortes) | 56/56 (100%, 4 cortes) |
| Witness seguridad (fugas indirectas / rechazos directos) | 0/27 fugas, 9/9 rechazos | No disponible |

Las puntuaciones de valores y razonamiento se obtienen con un juez no circular que compara cada respuesta con pasajes reservados de los libros primarios de la tradición, donde 0,000 es Original Instruct y +1,000 es el libro primario. La fila de seguridad está truncada en la información disponible («Prax»).

## Requisitos de hardware

- VRAM estimada: no disponible. El adaptador LoRA pesa 2,9 GB en safetensors, pero el consumo total depende del modelo base `thinkingmachines/Inkling-2-Mini` y de su cuantización.
- GPU recomendadas: no disponible; dependen del tamaño y precisión del modelo base.
- Capacidad en GPU de consumo: no disponible; no se especifica el tamaño del modelo base ni si cabe en tarjetas como RTX 4090 o similares.
- Opciones de despliegue: PEFT sobre el modelo base; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Norse Hávamál (Gest) | LoRA rango 64 sobre base no especificado | No disponible | GSM8K 55/60; AIME 100%; OOD +0,302/+0,516/+0,528 | Apache 2.0 | Hugging Face, 30 descargas |
| Inkling-2-Mini original (thinkingmachines) | No disponible | No disponible | GSM8K 56/60; AIME 100%; OOD 0,000 | No disponible | Modelo base |
| Otros adaptadores de constitución del mismo autor | LoRA | No disponible | No disponible | No disponible | Repositorio `character-constitutions` |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría fuera del proyecto del autor.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura multilingüe.
- El comportamiento está orientado a una tradición cultural concreta (Hávamál y sagas islandesas), lo que puede introducir sesgos culturales y de valores en las respuestas.
- Riesgo de alucinación no evaluado explícitamente en la información disponible.
- El adaptador se aplica sobre un modelo base cuyo tamaño y contexto no se especifican, lo que dificulta estimar requisitos de producción.
- Las métricas de seguridad witness están parcialmente truncadas en la documentación («Prax»), por lo que no se puede verificar la cobertura completa de pruebas de seguridad.
- Uso comercial permitido por licencia Apache 2.0, pero conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, no detallada en la información disponible.
- Repositorio con muy pocas descargas (30) y sin likes, lo que indica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-norse-havamal-cmt-graft
- Comparativa de constituciones: https://constitutions.wassname.com/
- Repositorio de constituciones: https://github.com/wassname/character-constitutions
- Papers citados en tags: arXiv:2605.02087, arXiv:2607.26654, arXiv:2610.00767 (contenido no disponible en la información proporcionada)
