# sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6-GGUF

## Resumen

Qwen3-4B-2507-Turkish-Legal-QA-v6-GGUF es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario sinanelms, orientado a la respuesta de preguntas de ambito juridico turco. El modelo parte de la base instruct de Qwen3 de 4.022 millones de parametros y ha sido adaptado mediante DPO (Direct Preference Optimization) para mejorar la calidad de sus respuestas en derecho turco, con especial enfasis en la reduccion de alucinaciones en contextos de recuperacion aumentada (RAG).

Se distribuye exclusivamente en formato GGUF, con cuantizaciones Q8_0, Q5_K_M y Q4_K_M, lo que lo hace desplegable en entornos de inferencia local mediante llama.cpp u Ollama. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, y el unico idioma declarado es el turco.

Su relevancia radica en ser un modelo pequeno (4B) especializado en un dominio regulado como el derecho turco, donde la precision terminologica y la trazabilidad de las respuestas son criticas. El autor publica metricas propias de evaluacion (649 preguntas OSYM fuera de dominio y un benchmark hibrido de RAG), lo que permite una evaluacion inicial del rendimiento en tareas juridicas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. Sobre esa base, el autor ha aplicado un proceso de ajuste fino con DPO (Direct Preference Optimization), una tecnica de alineacion que optimiza directamente sobre pares de respuestas preferidas y rechazadas, sin necesidad de un modelo de recompensa separado. El objetivo declarado es mejorar la fidelidad de las respuestas juridicas y reducir la tasa de halucinacion en escenarios de recuperacion de documentos.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset juridico ni si se realizo un ajuste supervisado previo (SFT) antes del DPO. Tampoco se especifican innovaciones arquitectonicas adicionales (atencion lineal, decodificacion especulativa, modos de razonamiento extendido) mas alla de las que ya incorpora el modelo base Qwen3-4B-Instruct-2507. El resultado del ajuste se ha convertido a GGUF en tres cuantizaciones, lo que sugiere un flujo de trabajo orientado a despliegue local mas que a investigacion.

## Capacidades

- Generacion de texto en turco con orientacion a dominio juridico (terminologia de derecho civil, penal, laboral y administrativo turco).
- Respuesta a preguntas legales (QA) sobre normativa y conceptos del ordenamiento turco.
- Integracion en pipelines de RAG: el modelo esta disenado para trabajar con contexto recuperado, y el autor reporta metricas especificas de recall y halucinacion en ese escenario.
- Conversacion multi-turno (tag conversational en Hugging Face).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- No se declaran capacidades de tool calling, function calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidad multilingue limitada al turco segun la model card; no se garantiza un rendimiento fiable en otros idiomas.

## Casos de uso

- Asistencia juridica en despachos turcos: el modelo puede responder consultas sobre terminologia y conceptos legales en turco, sirviendo como primera linea de soporte para abogados que necesitan una referencia rapida antes de consultar la normativa vigente.
- RAG sobre corpus legislativo turco: integrado en un sistema de recuperacion de documentos (por ejemplo, legislacion, jurisprudencia o circulares), el modelo genera respuestas fundamentadas en los fragmentos recuperados; el autor reporta un 77,66 % de halucinacion en su benchmark hibrido, lo que exige validacion humana en produccion.
- Atencion al cliente en servicios legales: un bufete o aseguradora juridica puede desplegar el modelo para responder preguntas frecuentes de clientes sobre procedimientos, plazos y documentacion requerida, con derivacion a un profesional cuando la consulta exceda el ambito cubierto.
- Formacion y divulgacion juridica: generacion de explicaciones simplificadas de conceptos legales para estudiantes de derecho o ciudadanos, siempre con supervision de un experto que verifique la exactitud normativa.
- Clasificacion y resumen de documentos legales: el modelo puede resumir contratos o escritos en turco y extraer los puntos clave, aprovechando su ajuste en terminologia juridica para mejorar la coherencia del resumen frente a un modelo generico.
- Despliegue en entornos con recursos limitados: gracias a sus cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse en estaciones de trabajo sin GPU dedicada o con GPU de consumo, lo que facilita prototipos y pruebas de concepto en despachos pequenos.
- Evaluacion comparativa de modelos juridicos: sirve como referencia para investigadores que comparan el rendimiento de modelos pequenos ajustados por dominio frente a modelos generalistas de mayor tamano en tareas de QA legal en turco.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| 649 OSYM Disi Genel Skor (Q5_K_M) | 57,28 % | Preguntas fuera del examen OSYM, segun el autor |
| LawChatAI Hybrid RAG Recall | 19,31 % | Metrica de recuperacion en el benchmark hibrido del autor |
| LawChatAI Hybrid RAG Halucinacion | 77,66 % | Tasa de halucinacion reportada por el autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB en Q8_0, 3-3,5 GB en Q5_K_M y 2,5-3 GB en Q4_K_M (estimacion orientativa para pesos mas overhead de contexto; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0 (RTX 3060, RTX 4060, RTX 2070); para Q4_K_M basta con 4 GB (GTX 1650, RTX 3050).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas graficas modernas con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Qwen3-4B-2507-Turkish-Legal-QA-v6-GGUF | 4,02 B | no disponible | Apache 2.0 | GGUF | QA juridica en turco (DPO) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | Apache 2.0 | safetensors, GGUF | Instruccion general multilingue |
| Modelos legales en turco de mayor tamano | no disponible | no disponible | variable | variable | QA juridica en turco |

La comparacion con alternativas especificas de QA juridica en turco no esta disponible en la informacion proporcionada. El modelo base Qwen3-4B-Instruct-2507 es la referencia natural: comparte arquitectura y tamano, pero carece del ajuste DPO en dominio juridico turco. No se dispone de datos publicos que permitan comparar el rendimiento de este ajuste frente a otros modelos legales turcos.

## Limitaciones y advertencias

- Tasa de halucinacion elevada segun el propio autor (77,66 % en su benchmark hibrido de RAG), lo que desaconseja su uso sin verificacion humana en contextos juridicos reales.
- El recall reportado en RAG es bajo (19,31 %), lo que sugiere dificultades para recuperar y citar correctamente la informacion relevante del contexto proporcionado.
- El modelo esta entrenado y declarado unicamente para turco; su rendimiento en castellano u otros idiomas no esta garantizado.
- No se especifica la longitud de contexto soportada, lo que impide planificar su uso en documentos legales extensos sin pruebas previas.
- Las metricas publicadas proceden del autor y no han sido verificadas de forma independiente; deben interpretarse con cautela.
- Riesgo de sesgos derivados de los datos de entrenamiento del modelo base y del corpus juridico turco utilizado en el ajuste, no documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza juridica del dominio exige advertencias legales claras y supervision profesional en cualquier despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6-GGUF
- Modelo base (safetensors): https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
