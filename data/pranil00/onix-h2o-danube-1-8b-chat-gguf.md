# pranil00/ONIX-h2o-danube-1.8b-chat-GGUF

## Resumen

ONIX-h2o-danube-1.8b-chat-GGUF es una cuantización en formato GGUF (Q5_K_M) del modelo conversacional h2o-danube-1.8b-chat, desarrollado originalmente por H2O.ai. El repositorio lo publica el usuario pranil00 bajo la etiqueta "ONIX Community" y no introduce ningún cambio en los pesos más allá de la conversión a 5 bits K-quant, verificada según la model card mediante llama.cpp. Su interés práctico es que empaqueta un modelo de 1.830 millones de parámetros en un fichero de 1,21 GB, lo que permite ejecutarlo en hardware de consumo modesto con Ollama o llama.cpp.

El modelo subyacente es un transformer decoder-only de 1,8B parámetros entrenado por H2O.ai, pensado para generación de texto y diálogo. Esta versión cuantizada conserva la licencia Apache 2.0 del original y está orientada a despliegues locales ligeros, prototipado rápido y entornos con poca VRAM. No se dispone de información sobre idiomas soportados ni sobre el proceso de entrenamiento en la información proporcionada.

La relevancia de esta ficha radica en que documenta una cuantización concreta de un modelo pequeño y abierto, útil para quienes necesitan inferencia en CPU o GPU de gama baja sin renunciar a un formato estándar compatible con el ecosistema llama.cpp. Al no haber descargas ni likes, debe considerarse un artefacto de nicho sin validación comunitaria amplia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base h2o-danube-1.8b-chat) |
| Parámetros totales | 1.831.201.280 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q5_K_M (5 bits, K-quant) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamaño del fichero | 1,21 GB (Q5_K_M) |
| Modelo base | h2oai/h2o-danube-1.8b-chat |
| Librería | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 1,8B parámetros. La información disponible no detalla el número de capas, dimensiones ocultas, cabezas de atención ni la composición del dataset de entrenamiento. Tampoco se especifica si hubo fases de RLHF, DPO o ajuste supervisado para la variante chat, ni el número de tokens utilizados.

La contribución de este repositorio es exclusivamente la cuantización: conversión de los pesos originales a formato GGUF con cuantización Q5_K_M mediante llama.cpp, verificada según la model card en Apple Silicon Metal. No se documentan innovaciones arquitectónicas adicionales, técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base chat.
- Razonamiento básico y respuesta a instrucciones en formato diálogo.
- Generación de código y matemáticas a nivel de modelo pequeño (sin datos de benchmark disponibles que lo confirmen).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints y con el ecosistema llama.cpp/Ollama.

## Casos de uso

- Prototipado local de chatbots: el fichero de 1,21 GB permite levantar un asistente conversacional en un portátil con Ollama mediante `ollama run pranil00/ONIX-h2o-danube-1.8b-chat-GGUF`, sin necesidad de GPU dedicada.
- Inferencia en CPU para entornos sin acelerador: al ser una cuantización Q5_K_M de 1,8B, puede ejecutarse con llama.cpp en CPU con consumo de RAM moderado, adecuado para demos y pruebas de integración.
- Generación de texto en aplicaciones de escritorio: integrable en herramientas locales que necesiten resúmenes o respuestas cortas sin depender de la nube.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la pérdida de calidad de Q5_K_M frente a los pesos originales en tareas de diálogo.
- Filtrado y clasificación de texto sencilla: tareas de etiquetado o reformulación donde un modelo de 1,8B es suficiente y la latencia importa.
- Educación y experimentación: modelo ligero para aprender a desplegar GGUF con llama.cpp y Ollama en talleres o cursos.
- Backend de bajo coste para pruebas A/B: permite validar pipelines de generación antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con Q5_K_M (fichero de 1,21 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM; tarjetas de consumo como GTX 1650, RTX 3050, RTX 4060 o superiores son suficientes. En GPU de datacenter (A100, H100) funcionaría pero está infrautilizado.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU discretas modernas con 4 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, y cualquier runtime compatible con GGUF (por ejemplo, servidores con endpoints compatibles según los tags).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-h2o-danube-1.8b-chat-GGUF (esta ficha) | 1,83B | no disponible | GGUF Q5_K_M | Apache 2.0 | Hugging Face, 0 descargas |
| h2oai/h2o-danube-1.8b-chat (original) | 1,83B | no disponible | safetensors | Apache 2.0 | Hugging Face, oficial |
| Otras cuantizaciones GGUF del mismo base | 1,83B | no disponible | GGUF (varios) | Apache 2.0 | no disponible en la búsqueda |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos de 1-2B de otras familias) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 1,8B parámetros: capacidad de razonamiento y conocimiento factual limitados frente a modelos de mayor tamaño; riesgo elevado de alucinación en preguntas abiertas.
- Cuantización Q5_K_M: introduce una pérdida de precisión respecto a los pesos originales que puede afectar a tareas sensibles; no se han publicado evaluaciones de degradación.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés sin validación previa.
- Longitud de contexto no disponible: no se debe asumir una ventana amplia; conviene verificar el límite del modelo base antes de usarlo con documentos largos.
- Repositorio sin descargas ni likes: no hay validación comunitaria de la integridad o calidad de la cuantización más allá de la verificación declarada por el autor.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de atribución del modelo base y revisar las condiciones de H2O.ai.
- Sin datos de tool calling ni de agentes: no apto para pipelines que requieran function calling fiable sin pruebas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-h2o-danube-1.8b-chat-GGUF
- Modelo base: https://huggingface.co/h2oai/h2o-danube-1.8b-chat
- llama.cpp (runtime de referencia): no disponible en la información proporcionada
- Ollama (runtime de referencia): no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
