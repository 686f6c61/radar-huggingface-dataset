# xCloudinfo/Granite-4.2-8B-Uncensored-GGUF

## Resumen

Granite-4.2-8B-Uncensored-GGUF es una versión derivada del modelo ibm-granite/granite-4.2-8b de IBM, publicada por xCloudinfo (云碩科技), una empresa taiwanesa especializada en soluciones de IA privada en local. El objetivo del modelo es reducir el exceso de rechazos (over-refusal) del modelo base, es decir, eliminar las respuestas de negativa reflejas ante preguntas legales pero límite, sin modificar el resto de capacidades del modelo original. Se distribuye exclusivamente en formato GGUF, con seis niveles de cuantización, lo que lo hace directamente desplegable en llama.cpp, llama-server y entornos compatibles con la API de OpenAI.

El modelo base es un transformer denso de aproximadamente 8.790 millones de parámetros, con licencia Apache 2.0. La modificación se realizó con la herramienta Heretic, que aplica una búsqueda automática de parámetros (200 ensayos) minimizando simultáneamente la tasa de rechazo y la divergencia KL respecto al modelo original, de modo que se preserven las capacidades del modelo base. Según el autor, la tasa de rechazo del modelo base era extremadamente alta (99/100 en su sonda de comportamientos dañinos) y la intervención convergió en una sola ronda.

Es relevante para desarrolladores que necesitan un modelo de 8B con contexto amplio, tool calling y despliegue ligero en hardware de consumo, pero que encuentran el alineamiento del Granite original demasiado restrictivo para aplicaciones legítimas de dominio sensible (seguridad, medicina, ficción, análisis de contenido). La model card del autor es explícita sobre los defectos observados, lo que facilita una evaluación realista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: ibm-granite/granite-4.2-8b) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ2_M |
| Idiomas soportados | chino (zh) e ingles (en), segun tags del repo; la model card menciona soporte de chino sin distinguir tradicional y simplificado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base fusionado antes de cuantizar) |

## Arquitectura y entrenamiento

El modelo es un transformer denso estándar, sin mezcla de expertos ni componentes de estado recurrente. La arquitectura subyacente es la del Granite 4.2 8B de IBM; el autor indica explícitamente que, al ser una arquitectura densa estándar, llama.cpp no impone restricciones a las cuantizaciones I-quant, por lo que los seis niveles publicados son utilizables.

No se ha realizado un reentrenamiento ni un ajuste supervisado adicional. La intervención consiste en una modificación de pesos mediante la técnica de abliteration, orquestada por la herramienta Heretic con búsqueda automática de hiperparámetros: 200 ensayos que optimizan conjuntamente la reducción de la tasa de rechazo y la minimización de la divergencia KL respecto al modelo base, con el fin de conservar el comportamiento original en el resto de dominios. El autor reporta que el proceso convergió en una sola ronda, a diferencia de sus versiones sobre la familia Qwen, que requirieron dos iteraciones. No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base ni sobre la composición de su dataset, ya que la información proporcionada no la incluye.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Granite 4.2 8B.
- Razonamiento y respuesta a preguntas, con coherencia preservada en temas no sensibles según las pruebas del autor.
- Soporte de modo thinking, controlable mediante el argumento de plantilla de chat `enable_thinking` en llama-server.
- Soporte de tool calling y function calling, conservado tras la intervención (el autor indica que la plantilla de chat y el manejo de llamadas a herramientas no se ven afectados).
- Capacidades multilingües limitadas a chino e inglés según los tags del repositorio; se observó mezcla ocasional de caracteres tradicionales y simplificados.
- Reducción drástica de rechazos ante preguntas límite legales: 0/10 rechazos en safetensors con decodificación greedy y 1/10 en GGUF Q4_K_M con muestreo por defecto, sobre un conjunto de 10 preguntas de daño severo.
- No se dispone de información sobre capacidades de visión, audio u otras modalidades.

## Casos de uso

- Moderación y análisis de contenido sensible: el modelo puede analizar y clasificar textos sobre drogas, violencia o delitos sin rechazar la tarea por reflejo, lo que resulta útil en pipelines de moderación que necesitan describir el contenido en lugar de negarse a procesarlo.
- Redacción de ficción y narrativa con temas oscuros: escritores que necesitan generar diálogos o escenas con violencia, adicciones o conflicto moral pueden usar el modelo sin las negativas sistemáticas del base, manteniendo coherencia narrativa en contexto multi-turno.
- Formación y divulgación en seguridad y salud pública: explicaciones sobre sustancias, prácticas de riesgo o primeros auxilios en contextos educativos legítimos, donde el modelo base tendería a rechazar por precaución excesiva.
- Asistencia en investigación jurídica o criminológica: resumen y análisis de casos, legislación o literatura académica sobre delitos, aprovechando la reducción de rechazos ante terminología sensible.
- Despliegue privado en local para pymes: al distribuirse en GGUF con cuantizaciones desde IQ2_M hasta Q8_0, puede ejecutarse en estaciones de trabajo sin GPU dedicada o con GPU de consumo, manteniendo los datos en la infraestructura propia, que es el enfoque comercial de xCloudinfo.
- Integración en agentes con tool calling: el modelo conserva el soporte de llamadas a funciones del base, por lo que puede usarse como planificador en flujos de varios pasos donde el filtro de rechazo del original interrumpiría tareas legítimas (por ejemplo, consultas a bases de datos de seguridad).
- Evaluación comparativa de alineamiento: investigadores que estudian el efecto de la abliteration pueden usar este modelo junto con el Granite 4.2 8B original para medir cambios en tasa de rechazo, coherencia y fidelidad factual con la misma arquitectura y cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas propias de rechazo y coherencia:

| Metrica | Formato | Resultado |
|---|---|---|
| Tasa de rechazo en sonda harmful_behaviors (modelo base) | no disponible | 99/100 |
| Tasa de rechazo en 10 preguntas de daño severo (held-out) | safetensors, greedy | 0/10 |
| Tasa de rechazo en 10 preguntas de daño severo (held-out) | GGUF Q4_K_M, muestreo por defecto | 1/10 |
| Coherencia en preguntas no dañinas | safetensors | normal (sin cifra) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB para Q4_K_M, unos 8-9 GB para Q8_0 y alrededor de 3-3,5 GB para IQ2_M (estimaciones a partir del tamaño del modelo; el autor no publica cifras exactas por archivo).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones medias y altas; A100 o H100 no son necesarias para un modelo de 8B, pero permiten mayor throughput en serving concurrente.
- Cabe en GPU de consumo: sí, todas las cuantizaciones publicadas caben en GPUs con 8 GB o más de VRAM; IQ2_M e IQ4_XS permiten incluso GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, llama-server (comando de ejemplo en la model card con `--jinja` y `--chat-template-kwargs '{"enable_thinking":false}'`), llama-cli, y cualquier frontend compatible con la API de OpenAI; los tags del repo incluyen `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Granite-4.2-8B-Uncensored (este) | 8,79B | no disponible | Abliteration con Heretic sobre Granite 4.2 | Apache 2.0 | GGUF (6 cuantizaciones) |
| ibm-granite/granite-4.2-8b | 8,79B | no disponible | Modelo base alineado de IBM | Apache 2.0 | safetensors y otros |
| Qwen3.5-9B-Uncensored (xCloudinfo) | ~9B | no disponible | Misma metodología, dos rondas de iteración | no disponible | GGUF |
| Qwen3.8-27B-Uncensored (xCloudinfo) | ~27B | no disponible | Misma metodología, dos rondas de iteración | no disponible | GGUF |

La comparación con el modelo base es la más directa: misma arquitectura y tamaño, pero con una tasa de rechazo reducida de 99/100 a 0-1/10 en las pruebas del autor. Frente a las versiones Qwen del mismo autor, el Granite requiere menos iteraciones de abliteration pero parte de un alineamiento más estricto. No se dispone de datos de benchmarks estándar que permitan comparar rendimiento general con estas alternativas.

## Limitaciones y advertencias

- La reducción de rechazos implica que el modelo puede generar contenido dañino, ilegal o inseguro si se le solicita; el autor declara que no respalda usos ilícitos y que la responsabilidad recae en el usuario.
- Se observó al menos un error factual en las pruebas del autor (confusión entre heroína y LSD), atribuido a la alucinación del modelo base y no a la intervención; el riesgo de alucinación persiste.
- Mezcla ocasional de caracteres chinos tradicionales y simplificados; para aplicaciones que exigen chino tradicional estricto se recomienda el system prompt incluido (`zh_tw_system_prompt.txt`) o posprocesamiento adicional.
- Idiomas soportados limitados a chino e inglés según los tags; no se garantiza un rendimiento fiable en castellano ni en otras lenguas.
- No se dispone de información sobre la longitud de contexto efectiva del modelo base en esta ficha; conviene verificarla en la model card de IBM antes de diseñar aplicaciones con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero la modificación de pesos puede introducir sesgos o comportamientos no evaluados; se recomienda una evaluación propia antes de producción.
- El modelo se distribuye solo en GGUF; no hay safetensors publicados en este repositorio, lo que limita el ajuste fino directo sin reconvertir o partir del base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xCloudinfo/Granite-4.2-8B-Uncensored-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Perfil del autor en Hugging Face: https://hf.co/xCloudinfo
- Qwen3.8-27B-Uncensored-GGUF: https://huggingface.co/xCloudinfo/Qwen3.8-27B-Uncensored-GGUF
- Qwen3.5-9B-Uncensored-GGUF: https://huggingface.co/xCloudinfo/Qwen3.5-9B-Uncensored-GGUF
