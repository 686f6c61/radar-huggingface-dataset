# ufakai/ufakzeka-2-GGUF

## Resumen

ufakzeka-2 es un modelo de lenguaje de 1.510 millones de parámetros (1,51 B) orientado al turco como idioma principal, desarrollado por ufak AI a partir de `Qwen/Qwen3.5-2B-Base` mediante ajuste fino. Esta ficha corresponde a la publicación GGUF del modelo (`ufakai/ufafzeka-2-GGUF`), preparada para su ejecución en llama.cpp en CPU, GPU y navegador, e incluye dos archivos cuantizados (Q4_K_M y Q3_K_M) con matriz de importancia (imatrix) común.

El modelo está entrenado en siete modos de respuesta (chat, voz, llamadas a herramientas, herramientas ofrecidas pero no necesarias, respuesta a partir de un texto, matemáticas y código) y está optimizado para tool calling, decodificación lingüística en turco e inglés (y árabe según los tags), y conversaciones multiturno. La relevancia de esta ficha radica en la documentación exhaustiva de su proceso de cuantización, con reglas de liberación explícitas y evaluación frente al modelo bf16 de referencia.

La publicación incluye la versión base sin ajuste fino (`ufakai/ufakakzeka-2-base`), el artículo técnico en arXiv (2612.39131) y el repositorio de código con la simulación de cuantizadores de llama.cpp y la destilación consciente de cuantización (QAD). El modelo está bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (según tags: qwen3_5); detalles específicos no disponibles |
| Parametros totales | 1.507.483.456 (≈1,51 B) |
| Parametros activos | No aplica (no es MoE; no disponible confirmación explícita) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (969,6 MB) y Q3_K_M (794,7 MB); ambos con importance matrix |
| Idiomas soportados | Turco (tr), inglés (en); árabe (ar) según tag de metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base bf16 `ufakai/ufakakzeka-2`) |

## Arquitectura y entrenamiento

La arquitectura deriva de Qwen3.5 (tag `qwen3_5`), un transformer de 1,51 B parámetros afinado por ufak AI para turco. El modelo base pre-ajuste se publica como `ufakai/ufakakzeka-2-base`. El ajuste cubrió siete modos: chat, voz, llamadas a herramientas, herramientas ofrecidas pero innecesarias, respuesta a partir de texto, matemáticas y código.

El proceso de cuantización está documentado con rigor: ambos archivos GGUF comparten una matriz de importancia calculada a partir de las respuestas del modelo bf16 en los siete modos. El archivo Q4_K_M se obtiene por cuantización simple del modelo bf16; el Q3_K_M se produce mediante destilación consciente de cuantización (QAD), donde el modelo bf16 actúa como profesor y los pesos del estudiante pasan por una simulación exacta de los cuantizadores por bloques de llama.cpp durante el entrenamiento, con divergencia KL como pérdida. La ejecución de destilación consumió 3,43 GPU-horas en una H200. La liberación sigue tres reglas explícitas: la suma de 11 métricas debe ser al menos 97 % de bf16 en Q4 y 95 % en Q3; los archivos destilados no deben caer por debajo de su contraparte simple en ninguna tarea; y no se admiten pérdidas mayores de 3 puntos frente a bf16 en matemáticas en turco y llamadas a herramientas estrictas. El archivo Q4_K_M cumple las reglas aplicables (98,75 % de la suma de métricas, mayor pérdida de 2,2 puntos en gsm8k-tr con solo la pregunta). El archivo QAD Q3_K_M cumple las reglas 1 y 3 (96,47 %, mayor pérdida de 2,4 puntos) pero falla la regla 2, ya que puntúa por debajo del archivo simple en 9 tareas, aunque se publica igualmente. El archivo simple Q3_K_M no superó las reglas de liberación.

## Capacidades

- Generación de texto conversacional en turco e inglés, con soporte adicional de árabe según el tag de idioma del Hub.
- Razonamiento y matemáticas: evaluación con gsm8k-tr, BILGEM-AI GSM8K-TR, English GSM8K.
- Generación de código y evaluación con HumanEval+.
- Tool calling y function calling: exactitud en nombre y llamada de herramientas; escenario de herramientas ofrecidas pero no necesarias.
- Tareas multiturno con éxito medido en tareas de herramientas multiturno.
- Respuesta a partir de texto (grounded QA), evaluada con XQuAD-tr.
- Seguimiento de instrucciones: IFEval e IFEval-tr (formato estricto).
- Modo de voz: uno de los siete modos de entrenamiento.
- Capacidad de decodificación greedy y con muestreo; el modelo soporta ambos regímenes.
- Compatible con endpoints (`endpoints_compatible`) y con `llama-server --jinja`.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo está entrenado específicamente en turco y mantiene conversaciones multiturno; su tamaño (1,51 B) permite desplegarlo en CPU o GPU de gama media para respuestas de baja latencia en servicios de soporte.
- Ejecución de agentes con tool calling en llamadas a APIs: el entrenamiento incluye llamadas a herramientas y el escenario de herramientas ofrecidas pero no necesarias, lo que permite integrar el modelo en flujos de orquestación de agentes donde debe decidir cuándo invocar una función y cuándo responder directamente.
- Resolución de problemas matemáticos en turco: los benchmarks gsm8k-tr y BILGEM-AI GSM8K-TR muestran un desempeño específico; el modelo es adecuado para aplicaciones educativas o tutoría en turco, aunque con las limitaciones documentadas en el archivo Q3_K_M.
- Generación de código asistida: soporta HumanEval+ y tool calling, lo que permite su uso en asistentes de IDE locales o en pipelines de revisión de código para desarrolladores que trabajan en turco o inglés.
- Ejecución en navegador: la publicación GGUF está pensada para llama.cpp en navegador (la demo en `sohbet.ufakzeka.com` ejecuta estos archivos), lo que permite ofrecer un chat privado sin envío de datos a servidores externos.
- Respuesta grounded sobre documentos: el modo de respuesta a partir de texto y las métricas XQuAD-tr lo habilitan para sistemas de preguntas y respuestas sobre documentos en turco, con la caveat de que el archivo QAD tiene un F1 de grounded inferior al archivo simple.
- Despliegue en dispositivos con restricciones de recursos: el archivo Q3_K_M (794,7 MB) permite ejecución en equipos con poca VRAM o RAM, a cambio de las pérdidas documentadas en matemáticas y grounded QA.
- Investigación sobre cuantización consciente de cuantización: el repositorio de código y el paper describen la simulación de cuantizadores de llama.cpp y el método QAD, útil para investigadores en compresión de modelos.

## Benchmarks y rendimiento

| Metrica | bf16 (referencia) | Q4_K_M | Q3_K_M (QAD) | Q3_K_M (simple) |
|---|---:|---:|---:|---:|
| Suma de 11 metricas (share de bf16) | 100 % | 98,75 % | 96,47 % | 94,42 % |
| gsm8k-tr (solo pregunta) | 61,2 | mayor pérdida 2,2 pts | mayor pérdida 2,4 pts | 57,3 (pérdida 3,9) |
| BILGEM-AI GSM8K-TR | 65,8 | no disponible | 63,6 | 62,2 |
| English GSM8K | 63,0 | no disponible | 57,8 | 48,6 |
| TurkishMMLU | no disponible | no disponible | 49,0 | 47,8 |
| XQuAD-tr F1 (gate prompt) | 57,2 | no disponible | 56,6 | 62,3 |
| XQuAD-tr F1 (grounded system text) | 63,9 | no disponible | 63,1 | 65,1 |
| Tasa de respuesta incorrecta en preguntas respondibles (gate prompt) | no disponible | no disponible | 10,7 % | 6,6 % |
| Invención de valores no proporcionados (61 ítems de herramientas) | 6,6 % | no disponible | 8,2 % | 13,1 % |

Notas adicionales: el archivo QAD fue evaluado frente a un Q3_K_M de una pasada de entrenamiento anterior con lectores de IA sobre 300 conversaciones turcas cotidianas; donde ambos muestreos coincidieron, prefirieron el nuevo en 95 conversaciones frente a 72 el anterior. En muestreo, el nuevo archivo marcó menos respuestas copiadas y menos turco torpe (14,7 % y 11,0 % frente a 19,3 % y 19,0 % del anterior). En decodificación greedy, el nuevo archivo tuvo turco torpe en 9,0 % frente a 8,3 % del anterior (2 conversaciones de 300 de diferencia, por encima del umbral de 0,3 puntos permitido por su regla). El archivo Q4_K_M no tiene datos individuales por tarea publicados en esta ficha.

## Requisitos de hardware

- VRAM estimada: Q4_K_M (969,6 MB) requiere aproximadamente 1,2-1,5 GB de VRAM o RAM para inferencia; Q3_K_M (794,7 MB) requiere aproximadamente 1,0-1,2 GB.
- GPU recomendadas: no se especifican en la información; por el tamaño, cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 y series similares, así como en Apple Silicon.
- Cabe en GPU consumer: sí, ambos archivos caben en cualquier GPU con al menos 2 GB de VRAM.
- CPU: ejecutable en CPU mediante llama.cpp; también en navegador.
- Opciones de despliegue: llama.cpp (versión reciente con soporte para la arquitectura Qwen3.5; se mencionan los commits `467be7e230bcba3ba9464fd6b3e594b3c6ed1beb` y una versión precompilada más nueva), `llama-server --jinja`, y por ser GGUF es compatible con Ollama y otros runners GGUF. No se mencionan vLLM ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles. La destilación QAD consumió 3,43 GPU-horas en una H200, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ufakzeka-2 (este) | 1,51 B | no disponible | Apache 2.0 | Hugging Face (GGUF, bf16), demo navegador | Ajustado para turco; tool calling; dos cuantizaciones GGUF |
| Qwen/Qwen3.5-2B-Base | ≈2 B (base) | no disponible | no disponible | Hugging Face | Modelo base del que deriva ufakzeka-2; sin ajuste específico para turco |
| ufakzeka-2-base | 1,51 B | no disponible | Apache 2.0 | Hugging Face | Versión pre-ajuste fino publicada por el autor |
| Otros modelo turco de ~1-2 B | no disponible | no disponible | no disponible | no disponible | No se identifican comparables en la información proporcionada |

No se dispone de datos de comparación directa con otros modelos turcos del mismo tamaño en la información suministrada.

## Limitaciones y advertencias

- Alucinación en tool calling: en 61 ítems de prueba de herramientas no puntuables exactamente (por falta de argumentos en la referencia), el archivo QAD inventó valores en el 8,2 % de los casos, el simple en el 13,1 % y bf16 en el 6,6 %.
- Turco torpe: en la evaluación con lectores de IA, el archivo QAD mostró turco torpe en el 14,7 % y 11,0 % de las conversaciones muestreadas; en greedy, 9,0 % frente al 8,3 % del archivo anterior (2 conversaciones de 300, por encima del umbral permitido por su regla).
- El archivo Q3_K_M (QAD) falla la regla de liberación número 2 (puntúa por debajo del archivo simple en 9 tareas), aunque se publica. No debe asumirse que sea equivalente al archivo simple.
- El archivo Q3_K_M (QAD) pierde calidad en grounded QA: XQuAD-tr F1 de 56,6 frente a 62,3 del archivo simple, con mayor tasa de rechazo incorrecto (10,7 % frente a 6,6 %).
- El archivo Q4_K_M presenta su mayor pérdida (2,2 puntos) en gsm8k-tr con solo la pregunta; el bf16 de referencia obtiene 61,2.
- El modelo está orientado al turco; el inglés tiene métricas inferiores en matemáticas (English GSM8K: 57,8 en QAD frente a 63,0 en bf16). El árabe figura en los tags, pero no hay resultados de evaluación en la información.
- Limitaciones de contexto: la longitud de contexto no está documentada en la información proporcionada; debe verificarse antes de desplegar en aplicaciones que requieran ventanas largas.
- Requisito de versión: los archivos requieren una versión de llama.cpp lo suficientemente reciente para reconocer la arquitectura Qwen3.5.
- Licencia Apache 2.0: permite uso comercial; no obstante, deben revisarse las obligaciones de atribución.
- El archivo Q3_K_M simple no superó las reglas de liberación (suma de métricas 94,42 % frente al mínimo de 95 %; pérdida de 3,9 puntos en gsm8k-tr y 3,6 en BILGEM-AI GSM8K-TR, por encima del límite de 3).

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/ufakai/ufakzeka-2-GGUF
- Modelo base en Hugging Face: https://huggingface.co/ufakai/ufakzeka-2
- Versión pre-ajuste: https://huggingface.co/ufakai/ufakzeka-2-base
- Artículo técnico (arXiv): https://arxiv.org/abs/2612.39131
- Repositorio de código: https://github.com/ufakai/ufakzeka-2
- Demo en navegador (inglés): https://sohbet.ufakzeka.com/en
- Página del modelo: https://ufakzeka.com/en/ufakzeka-2
