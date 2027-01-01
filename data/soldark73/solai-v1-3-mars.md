# Soldark73/SolAI-V1.3-Mars

## Resumen
SolAI-V1.3-Mars es un modelo de lenguaje conversacional en ruso desarrollado por Soldark73, publicado el 1 de enero de 2027 como una versión revisada de la línea V1 del autor. Cuenta con 201.364.224 parámetros (aproximadamente 201 millones) y se distribuye en formato GGUF cuantizado en Q8_0, con un tamaño de repositorio de 0,2 GB, pensado para ejecutarse localmente en CPU mediante llama.cpp.

El modelo deriva de Soldark73/SolAI-V1-Saturn y su principal cambio declarado es la ampliación de la ventana de contexto: pasa de 1.024 a 4.096 tokens, es decir, cuatro veces más. Está etiquetado para generación de texto y conversación, con el ruso como único idioma soportado, y se publica bajo licencia MIT, lo que facilita su uso y redistribución.

Su relevancia radica en que ofrece un asistente conversacional de tamaño reducido, ejecutable sin GPU, con una licencia permisiva y un contexto ampliado para mantener diálogos más largos. No obstante, alcanza 27/90 puntos en una evaluación manual de 90 tareas del propio autor, por lo que su rendimiento es limitado y su uso en producción queda condicionado a tareas de baja exigencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de Soldark73/SolAI-V1-Saturn; no se detalla la arquitectura interna) |
| Parámetros totales | 201.364.224 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | Q8_0 (GGUF); no se indican otras variantes publicadas |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna (transformer, MoE, SSM u otra), más allá de que el modelo es una revisión de Soldark73/SolAI-V1-Saturn con la ventana de contexto ampliada de 1.024 a 4.096 tokens. No se especifica el número de capas, la dimensión de los embeddings, el tipo de atención ni si se empleó alguna técnica de atención lineal o decodificación especulativa.

Tampoco se documentan el número de tokens de entrenamiento, la composición exacta del dataset ni la existencia de fases de ajuste como RLHF o DPO. La model card sí enumera las fuentes utilizadas para la base Saturn: OASST2, la Wikipedia en ruso, Russian Instructions 2 y SiberianPersonaChat. Se incluye además un aviso de condiciones de uso de Saturn en el archivo SATURN-NOTICE.md. Los datos de evaluación se obtuvieron con cuantización Q8_0, temperatura 0 y sin memoria externa, con evaluación manual sobre una muestra pequeña.

## Capacidades
- Generación de texto y conversación en ruso, con soporte para diálogo multi-turno.
- Ventana de contexto de 4.096 tokens, suficiente para conversaciones de varios turnos con historial.
- Modo privado y modo con historial persistente en la interfaz de chat incluida (opciones `--private` y sin flag de privacidad).
- Ejecución local en CPU mediante llama.cpp, sin necesidad de GPU.
- No se documentan capacidades de tool calling o function calling.
- No se documentan capacidades de razonamiento multi-paso o comportamiento de agente.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento explícito.

## Casos de uso
- Asistente conversacional local en ruso: el modelo puede gestionar diálogos con historial de hasta 4.096 tokens y ejecutarse completamente en CPU, lo que lo hace adecuado para aplicaciones de escritorio o entornos sin GPU.
- Prototipado y pruebas de chatbots en ruso: con 201 millones de parámetros y licencia MIT, es viable integrarlo en pipelines de desarrollo para validar flujos conversacionales antes de pasar a modelos mayores.
- Aplicaciones de privacidad estricta: al ejecutarse localmente y ofrecer un modo privado sin persistencia de historial, sirve para entornos donde no se pueden enviar datos a servicios en la nube.
- Educación y experimentación: su tamaño reducido y distribución en GGUF facilitan su uso en ordenadores modestos para aprender sobre despliegue de modelos de lenguaje con llama-cpp-python.
- Generación de respuestas en aplicaciones embebidas: el formato GGUF y el tamaño de 219 MB en Q8_0 permiten integrarlo en dispositivos con memoria limitada.
- Evaluación comparativa de la propia línea V1 del autor: útil para reproducir el benchmark interno de 90 tareas y comparar Saturn frente a Mars en tareas de comprensión de historia y seguimiento de instrucciones.

## Benchmarks y rendimiento
La model card incluye una evaluación manual de 90 tareas en 9 categorías, realizada sobre el modelo Q8_0 con temperatura 0 y sin memoria externa, comparando Mars con Saturn:

| Test | Saturn | Mars |
|---|---:|---:|
| Comprensión de historia | 3/10 | 6/10 |
| Seguimiento de instrucciones | 2/10 | 3/10 |
| Objetivo del diálogo en tres réplicas | 4/10 | 1/10 |
| Todas las 9 categorías | 24/90 | 27/90 |

El autor advierte de que la muestra es pequeña y de que el modelo puede equivocarse y perder el hilo de la conversación. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; con cuantización Q8_0 de 201 millones de parámetros el peso en memoria ronda los 219 MB, por lo que la inferencia en CPU es viable. Para GPU, bastaría con una cantidad de VRAM muy pequeña, aunque no se indica un valor oficial.
- GPU recomendadas: no se especifican; cualquier GPU con al menos ~1 GB de VRAM libre debería ser suficiente para una cuantización Q8_0 de este tamaño, si bien no está documentado por el autor.
- Cabe en GPU de consumo: sí, en principio, dado el tamaño del modelo; no se documenta compatibilidad específica con modelos concretos como RTX 4090.
- Opciones de despliegue: llama.cpp y llama-cpp-python (método indicado en la model card, con `chat.py --private`); no se documenta soporte de vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles; no se proporcionan métricas de generación por segundo ni latencias medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolAI-V1.3-Mars | 201.364.224 | 4.096 tokens | 27/90 en benchmark interno | MIT | Hugging Face, GGUF |
| SolAI-V1-Saturn | No disponible | 1.024 tokens | 24/90 en benchmark interno | MIT (según base) | Hugging Face |
| Alternativas de ~200M en ruso | No disponible | No disponible | No disponible | No disponible | No identificadas en la información disponible |

No se dispone de datos suficientes para comparar con modelos de terceros de la misma categoría; la única comparativa documentada es con Saturn, el modelo base de la propia línea.

## Limitaciones y advertencias
- Rendimiento bajo en evaluación manual: 27/90 puntos en las 9 categorías, con retroceso en "objetivo del diálogo en tres réplicas" (1/10 frente a 4/10 de Saturn).
- Muestra de evaluación pequeña y elaborada por el propio autor, sin benchmarks estándar verificables.
- Modelo monolingüe en ruso; no se ha documentado capacidad en castellano u otros idiomas.
- Riesgo de alucinación y de perder el hilo conversacional, advertido explícitamente por el autor.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos automatizados complejos.
- La licencia es MIT, permisiva para uso comercial, pero existe un archivo SATURN-NOTICE.md con condiciones de uso de la base que conviene revisar antes de distribuirlo.
- No se proporcionan métricas de latencia, throughput ni requisitos de hardware oficiales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni validación externa.

## Enlaces
- Hugging Face: https://huggingface.co/Soldark73/SolAI-V1.3-Mars
- Descarga GGUF Q8_0: https://huggingface.co/Soldark73/SolAI-V1.3-Mars/resolve/main/SolAI-V1.3-Mars-Q8_0.gguf?download=true
- Modelo base Saturn: https://huggingface.co/Soldark73/SolAI-V1-Saturn
- Condiciones de uso de Saturn: ./SATURN-NOTICE.md
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset Wikipedia en ruso: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Russian Instructions 2: https://huggingface.co/datasets/Den4ikAI/russian_instructions_2
- Dataset SiberianPersonaChat: https://huggingface.co/datasets/SiberiaSoft/SiberianPersonaChat
- Documentación de llama-cpp-python: no disponible en la información proporcionada
