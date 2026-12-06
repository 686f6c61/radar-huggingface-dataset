# Theboukadida/laura-en-qwen3-4b-GGUF

## Resumen

Laura es un ajuste fino de Qwen3-4B-Instruct-2507 orientado a la enseñanza del alemán para adultos principiantes (niveles A1-A2), desarrollado por el usuario Theboukadida. El modelo actúa como tutor conversacional: dialoga con el estudiante en inglés y presenta los ejemplos y correcciones en alemán, con el objetivo de funcionar íntegramente en un teléfono móvil sin conexión, solo con CPU. Se distribuye exclusivamente en formato GGUF cuantizado a Q4_K_M, con un peso de 2,50 GB.

Técnicamente es un ajuste mediante LoRA (rango 16, todas las capas lineales, 2 épocas) sobre aproximadamente 2.500-3.300 conversaciones cortas de tutoría en inglés, fusionado en los pesos del modelo base y posteriormente convertido y cuantizado con llama.cpp. Una segunda iteración incorporó un paso de DPO sobre 278 pares de preferencia construidos a partir de respuestas del propio modelo que fallaban las comprobaciones de la aplicación.

Su relevancia radica en el enfoque híbrido: la aplicación no delega la corrección gramatical al modelo, sino que valida la frase del estudiante con su propio diccionario y añade el veredicto, los significados y la regla del capítulo al mensaje. El modelo fue entrenado con ese formato exacto de notas y las explica; sin ellas, según el autor, es un profesor mucho más débil. El modelo base cuenta con 4.022.468.096 parámetros y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) con adaptador LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada) |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`laura-en-qwen3-4b-Q4_K_M.gguf`, 2,50 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parámetros. Sobre él se entrenó un adaptador LoRA de rango 16 aplicado a todas las capas lineales durante 2 épocas, con un conjunto de aproximadamente 2.500-3.300 conversaciones cortas de tutoría en inglés; en la evaluación de la ronda 5 se citan 3.974 conversaciones. El adaptador se fusionó en los pesos base, el resultado se convirtió a GGUF y se cuantizó a Q4_K_M con llama.cpp.

La innovación principal no está en la arquitectura, sino en el pipeline de datos y en el entrenamiento por preferencias: tras el ajuste supervisado se aplicó un paso de DPO sobre 278 pares de preferencia formados por respuestas del modelo anterior que fallaban las comprobaciones de la aplicación frente a las respuestas correctas. Además, el entrenamiento incorpora el formato de notas externas de la aplicación (veredicto de comprobación, significados de diccionario y tarjeta de regla del capítulo), de modo que el modelo aprende a explicar información gramatical que no genera por sí mismo.

## Capacidades

- Generación de texto conversacional en inglés con ejemplos y correcciones en alemán.
- Tutoría de alemán para principiantes (A1-A2): explicación de reglas, corrección de frases y aclaración de vocabulario a partir de notas externas.
- Explicación de veredictos gramaticales inyectados por la aplicación (formato de comprobación con corrección y motivo).
- Conversación multi-turno orientada a un curso estructurado por capítulos.
- Inferencia en dispositivo, solo CPU, sin conexión a red.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a inglés y alemán.
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Aplicación móvil de aprendizaje de alemán sin conexión: el modelo se ejecuta en el teléfono con CPU y un GGUF de 2,50 GB, lo que permite tutoría conversacional en contextos sin red o con conectividad limitada.
- Corrección guiada por diccionario: la aplicación valida la frase del estudiante y adjunta el veredicto y la regla del capítulo; el modelo explica esa corrección en inglés, aprovechando el formato con el que fue entrenado.
- Práctica de vocabulario contextualizada: dado un significado de diccionario inyectado en el mensaje, el modelo construye ejemplos de uso en alemán adaptados al nivel A1-A2.
- Explicación de reglas gramaticales por capítulo: la aplicación envía la tarjeta de regla correspondiente y el modelo la reformula en inglés con ejemplos en alemán, manteniendo la progresión del curso.
- Simulación de diálogos cotidianos para principiantes: conversaciones breves de dificultad controlada, adecuadas para adultos que empiezan y necesitan respuestas cortas y claras.
- Evaluación interna de calidad del tutor: el pipeline de DPO y la evaluación ciega a través de la aplicación permiten medir la tasa de respuestas con errores (18,2 % en la ronda 5) y detectar regresiones antes de publicar nuevas versiones.
- Prototipado de asistentes educativos especializados: sirve como referencia de cómo combinar un modelo pequeño cuantizado con verificaciones deterministas externas para reducir errores en dominios acotados.

## Benchmarks y rendimiento

| Metrica | Ronda 5 (2 oct 2026) | Ronda 3 (referencia) |
|---|---|---|
| Conversaciones evaluadas | 40 nuevas retenidas (154 respuestas) | mismas 40 conversaciones |
| Respuestas con algun error | 18,2 % | 22,7 % |
| Errores en el texto propio del modelo | 9 | 16 |

La evaluación se realizó mediante calificación ciega a través de la aplicación completa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario objetivo; el GGUF Q4_K_M ocupa 2,50 GB en disco y requiere un espacio de trabajo en RAM del orden de esa cifra más el contexto.
- Ejecución prevista en CPU de teléfono móvil, sin GPU.
- GPU de consumo: no documentadas por el autor; por tamaño, cabría en GPUs con 4 GB o más de VRAM, pero no hay datos de rendimiento publicados.
- GPU de centro de datos (A100, H100, RTX 4090): no disponibles ni necesarias para el caso de uso.
- Opciones de despliegue: llama.cpp es el runtime empleado en la conversión y cuantización; Ollama u otros motores compatibles con GGUF serían opciones plausibles, aunque no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Laura (este modelo) | 4.022 M | no disponible | de, en | Apache-2.0 | GGUF Q4_K_M | Tutor de alemán ajustado con LoRA + DPO; depende de notas externas |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M | no disponible | multilingüe | Apache-2.0 | safetensors y otros | Modelo base generalista; sin especialización en tutoría |
| Alternativas de tutoría en GGUF de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables documentados en la información proporcionada |

## Limitaciones y advertencias

- El modelo no juzga el alemán por sí mismo: sin las notas de comprobación, significados y regla del capítulo que inyecta la aplicación, su calidad como profesor cae de forma notable según el autor.
- Tasa de error medida del 18,2 % de respuestas con algún error en la evaluación de la ronda 5, sobre 154 respuestas; no es un modelo apto para corrección autónoma sin verificación externa.
- Entrenado con un volumen reducido de datos (del orden de 3.000-4.000 conversaciones), lo que limita la cobertura de temas y niveles fuera de A1-A2.
- Idiomas limitados a inglés y alemán; no se documenta soporte de castellano ni de otras lenguas.
- Riesgo de alucinación en explicaciones gramaticales y vocabulario cuando las notas externas no cubren el caso consultado.
- Sesgos conocidos: no documentados en la información disponible.
- Longitud de contexto no especificada; el uso previsto son conversaciones cortas de tutoría.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo deriva de Qwen3-4B-Instruct-2507 y debe conservarse la atribución correspondiente.
- Solo se publica una cuantización Q4_K_M; no hay versiones de mayor precisión para evaluar el impacto de la cuantización.
- El modelo está diseñado para un producto concreto y su comportamiento fuera de ese formato de notas no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theboukadida/laura-en-qwen3-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de llama.cpp (herramienta de conversión y cuantización): https://github.com/ggml-org/llama.cpp
