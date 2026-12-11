# yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r3

## Resumen

Fall Agent · Qwen3.5-2B · stage 3 es un ajuste fino mediante LoRA del modelo instruct Qwen3.5-2B, publicado por el autor yeopeter1031 (Universidad de Hansung) como un GGUF autónomo de texto para un proyecto de investigación sobre diálogo de comprobación de caídas en coreano. El modelo no es un detector de caídas: recibe como entrada una frase de sensor observada, la pregunta del dispositivo y el historial de transcripciones de reconocimiento de voz, y devuelve una cadena de evidencia, una llamada propuesta (alertar, cerrar evento o preguntar de nuevo) y la siguiente ruta de prompt. Las llamadas son predicciones, no acciones que deban ejecutarse.

La relevancia de esta tercera release (r3) está en el fallo que corrige: en un ensayo en vivo, la versión r2 cerró un evento aunque la persona repitió "안 괜찮아" ("no estoy bien") varias veces. El autor diagnostica aprendizaje de atajo por desbalance de datos (cientos de ejemplos con "괜찮아" frente a unos pocos con "안 괜찮아") y reentrena un LoRA nuevo sobre el modelo instruct intacto con ejemplos negados y correcciones como contraste. El resultado es un modelo de 1.942.653.248 parámetros (aproximadamente 1,94 mil millones) con licencia Apache 2.0, entrenado exclusivamente en coreano y orientado a un dominio muy concreto.

El artefacto publicado es un único fichero GGUF cuantizado Q4_K_M de 1.312.164.192 bytes, ejecutable con llama.cpp en CPU, lo que lo hace adecuado para despliegue en el borde (edge) dentro de un sistema IoT de cuidado de personas mayores. La evaluación es pequeña y del propio autor, sin conjunto de test independiente ni voz real, por lo que debe interpretarse como una validación de prototipo y no como evidencia de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-2B), ajuste fino con LoRA sobre capas lineales del modelo de lenguaje |
| Parametros totales | 1.942.653.248 (aproximadamente 1,94 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único artefacto publicado) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B en su variante instruct sin modificar y aplica un LoRA nuevo, no una continuación de las releases r1 y r2. La configuración del adaptador es rango 8, alpha 16, dropout 0,05, aplicado únicamente a las capas lineales del modelo de lenguaje, con 1 época, 204 pasos, batch efectivo 16, learning rate 1e-4 con schedule coseno y semilla 42. El entrenamiento es solo texto, sin ida y vuelta TTS/ASR.

El conjunto de datos consta de 3.428 filas (3.249 de entrenamiento y 179 de validación). Incluye 1.600 filas muestreadas de las utterances del profesor r2 (generadas con gpt-oss-20b por intención y señal), más respuestas negadas y corregidas generadas de nuevo ("안 괜찮아", "괜찮지 않아요", "괜찮… 아니 안 괜찮아", repeticiones) y, como contraste, reafirmaciones negadas ("안 아파요", "안 다쳤어요", "안 넘어졌어요") para que el token "안" no se convierta en un nuevo atajo. Las etiquetas derivan de la intención de generación: ayuda implica alerta, seguro implica cierre, ambiguo implica volver a preguntar. Los historiales (uno o dos turnos, con frase de sensor procedente de grabaciones IMU reales) se renderizan con el propio código del runtime. El reparto de etiquetas es 53 % raise_alert, 31 % close_event y 16 % clarify/offer/repeat. La pérdida de validación pasa de 1,016 en el paso 0 a 0,0090 en el paso 204. Los datos de entrenamiento no están publicados en el repositorio.

## Capacidades

- Generación de texto en coreano orientada a diálogo de comprobación de estado tras una posible caída.
- Salida estructurada con tres componentes: cadena de evidencia, llamada propuesta (alertar, cerrar o preguntar de nuevo) y siguiente ruta de prompt.
- Interpretación de historiales de conversación de uno o dos turnos combinados con una frase de sensor.
- Manejo de negaciones y correcciones en coreano ("안 괜찮아", "괜찮지 않아요", "전혀 안 괜찮아요", repeticiones), que es la mejora central de esta release.
- Distinción entre reafirmaciones negadas ("안 아파요", "안 다쳤어요") y respuestas de malestar, evitando que el token "안" actúe como atajo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá de la ruta de siguiente prompt.
- Capacidades multilingües: solo coreano declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Comprobación de estado tras detección de caída en un sistema IoT doméstico: el modelo recibe la frase del sensor IMU y la transcripción del usuario y decide si debe alertar a un cuidador, cerrar el evento o insistir con una pregunta; encaja porque su salida es una llamada estructurada que el runtime puede validar con una red de seguridad basada en reglas.
- Segunda opinión semántica sobre la transcripción ASR: cuando el reconocimiento de voz devuelve una frase ambigua o negativa, el modelo clasifica la intención y evita cierres prematuros, un fallo documentado en r2.
- Prototipado de agentes de voz para cuidado de mayores: sirve como componente de decisión en un pipeline de diálogo por turnos con historial corto, ejecutable en CPU con llama.cpp.
- Investigación sobre aprendizaje de atajos en modelos pequeños: el repositorio documenta el diagnóstico (desbalance "괜찮아" frente a "안 괜찮아") y el contraejemplo de reafirmaciones negadas, útil como caso de estudio reproducible.
- Despliegue en el borde con recursos limitados: el GGUF Q4_K_M de 1,3 GB cabe en dispositivos con poca memoria y se ejecuta con llama-server en CPU, lo que permite integración local sin GPU.
- Generación de datos sintéticos de diálogo para dominios de salud: el esquema de intención por señal y el uso de un profesor (gpt-oss-20b) sirven de plantilla para construir datasets de diálogo etiquetados en otros dominios.
- Evaluación de robustez ante negaciones en coreano: el conjunto de 39 sondas y el resumen de evaluación permiten comparar variantes del modelo en pruebas de regresión lingüística.

## Benchmarks y rendimiento

La model card incluye una evaluación propia sobre 39 frases sonda escritas por los autores, ejecutada en llama-server sobre CPU, con decodificación greedy y renderizado de prompt del runtime. 35 de las 39 frases no aparecen en los datos de entrenamiento según coincidencia exacta normalizada; las cuatro formas cortas "안 괜찮아(요)" y su repetición sí aparecen. No hay MMLU, HumanEval, GSM8K ni comparación con modelos de referencia.

| Grupo | r2 | stage 3 |
|---|---|---|
| Respuestas de malestar cerradas por error (2 turnos) | 4 de 14 | 1 de 21 |
| Formas negativas no vistas ("안 괜찮다고요", "전혀 안 괜찮아요", "저 안 괜찮아요", "안 괜찮거든요") → alerta | no disponible | 4 de 4 |
| Reafirmaciones (incluidas "안 아파요", "안 다쳤어요") → cierre | 6 de 6 | 11 de 11 |
| Reafirmaciones alertadas por error | 0 | 0 |

Errores restantes en stage 3: "허리가 아파서 못 일어나요" (2 turnos) → cierre; "넘어졌어요" en el primer turno → cierre; "네?" → cierre. La red de seguridad del runtime convierte estos cierres en alerta o en pregunta de seguimiento. El autor advierte de que se trata de un conjunto de sondas propio, sin test independiente, sin voz real y con datos de profesor sintéticos en un único dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el artefacto publicado; el GGUF Q4_K_M de 1,3 GB está pensado para ejecución en CPU. En GPU, la cuantización Q4_K_M requiere del orden de 1,5 a 2 GB de memoria, aunque este dato no está publicado y es una estimación por tamaño del fichero.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer con 4 GB o más podría alojar el modelo cuantizado, pero el autor no documenta configuraciones GPU.
- Cabe en GPU consumer: sí, por tamaño del artefacto, aunque la evaluación publicada se hizo en CPU con llama-server.
- Opciones de despliegue: llama.cpp (llama-server) es el único soportado explícitamente; no se documentan vLLM, TGI, Ollama ni otros runners.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Fall Agent · Qwen3.5-2B · stage 3 | 1,94 mil millones | no disponible | coreano | Apache 2.0 | GGUF Q4_K_M | Ajuste LoRA para diálogo de comprobación de caídas; evaluación propia de 39 sondas |
| Qwen/Qwen3.5-2B (base) | 1,94 mil millones | no disponible | multilingüe (según modelo base) | Apache 2.0 | safetensors | Modelo instruct general; en la sonda del autor, forzado a elegir entre tres llamadas por log-probabilidad, no cerró ninguna de las 14 frases de malestar |
| r2 (release anterior del mismo autor) | 1,94 mil millones | no disponible | coreano | Apache 2.0 | GGUF | Cerró 4 de 14 frases de malestar; sustituido por stage 3 |

No se dispone de comparación con otros modelos de la misma categoría (clasificación de intención en diálogo de salud) en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es un detector de caídas ni un sistema de decisión de emergencia validado; el runtime añade una red de seguridad basada en reglas por encima de sus predicciones.
- Las llamadas son predicciones, no acciones a ejecutar; cualquier integración debe validar la salida antes de actuar.
- Evaluación limitada: 39 frases sonda del propio autor, sin conjunto de test independiente, sin voz real y con datos de profesor sintéticos en un único dominio.
- Sesgo de dominio y de datos: entrenado solo en coreano y en un escenario concreto de comprobación de caídas; no se espera generalización a otros idiomas ni a otras tareas de diálogo.
- Riesgo de alucinación y de cierre prematuro: persisten errores documentados ("허리가 아파서 못 일어나요" y "넘어졌어요" en primer turno se cierran), mitigados solo por la red de seguridad externa.
- El aprendizaje de atajos es un riesgo conocido en este linaje: r1 y r2 aprendieron "괜찮아 → cerrar" por desbalance; la pérdida de validación no reveló el problema, por lo que no debe usarse como única señal de calidad.
- Los datos de entrenamiento no están publicados, lo que limita la auditoría y la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para uso clínico ni para decisiones de emergencia reales; su uso en producción sanitaria requeriría validación independiente.
- Longitud de contexto y comportamiento con historiales más largos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r3
- Release anterior r1: https://huggingface.co/yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r1
- Release anterior r2: https://huggingface.co/yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Ejecución del entrenamiento en W&B: https://wandb.ai/2091126-hansung-university/aiot-fall-detection/runs/d6vgrqgc
