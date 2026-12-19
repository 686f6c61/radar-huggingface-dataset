# rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF

## Resumen

rabitrabi-Bilge-9B-Sohbet-GGUF es un ajuste fino conversacional (QLoRA) de tipo no oficial, realizado por la comunidad, sobre el modelo base BILGEM-AI/Bilge-9B-base desarrollado por TUBITAK BILGEM. Se distribuye exclusivamente en formato GGUF, con cuantizaciones Q4_K_M (5,5 GB) y Q8_0 (9,6 GB), pensadas para ejecutarse sin parches en Ollama y llama.cpp. Su objetivo principal es el diálogo en turco: responder preguntas en formato conversacional, resolver operaciones aritméticas paso a paso, escribir código breve y traducir entre turco e inglés.

La característica diferenciadora que el autor destaca es el entrenamiento para admitir desconocimiento en lugar de inventar datos cuando se le pregunta por personas, libros o hechos que no conoce. El modelo emplea una plantilla de chat ChatML embebida en el propio archivo GGUF y requiere un parámetro específico de repetibilidad (`repeat_penalty = 1.0`), ya que valores superiores degradan la generación y provocan que el modelo continúe inventando turnos de conversación.

El modelo se publica bajo la licencia Bilge Community 1.2 y no cuenta con el respaldo, la validación ni el soporte de TUBITAK o TUBITAK BILGEM. En el momento de la consulta registra 0 descargas y 0 likes, con un tamaño de repositorio de 15,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de BILGEM-AI/Bilge-9B-base); detalles internos no disponibles |
| Parametros totales | 9B (segun el nombre del modelo; alcance del recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (5,5 GB) y Q8_0 (9,6 GB) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Bilge Community 1.2 (etiqueta `license: other`) |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de tipo QLoRA sobre el modelo base BILGEM-AI/Bilge-9B-base de TUBITAK BILGEM. No se proporcionan detalles sobre la arquitectura interna del modelo base (tipo de atención, número de capas, cabezas, etc.) ni sobre el número de tokens empleados en el ajuste. La model card menciona tres conjuntos de datos utilizados: `turkish-nlp-suite/InstrucTurca`, `zonay/turkish-code-tasks` y `AhiskaAI/python-instruct-turkish`, lo que sugiere un entrenamiento orientado a instrucciones en turco, tareas de código y Python.

Una innovación técnica destacable es el entrenamiento específico para reducir la fabulación: el autor indica que el modelo fue ajustado para admitir desconocimiento ante preguntas sobre entidades o hechos que no conoce, en lugar de inventar información. También se señala que el tokenizador empleado es `llama-bpe`, que difiere de la regla de división original de Bilge en algunos sufijos con apóstrofo (por ejemplo, "Türkiye'de"), lo que permite compatibilidad con Ollama y llama.cpp sin parches. La plantilla de chat es ChatML (`<|im_start|>user ... <|im_end|>`) y está embebida en el archivo GGUF.

## Capacidades

- Generación de texto conversacional en turco, con respuestas en formato de chat multi-turno.
- Resolución de operaciones aritméticas paso a paso (el autor reporta 60/60 en una prueba de aritmética).
- Generación de código breve, con soporte para Python (según los datasets de entrenamiento).
- Traducción entre turco e inglés.
- Capacidad de admitir desconocimiento ante preguntas sobre personas, libros o hechos no conocidos, en lugar de inventar datos.
- Soporte de conversación multi-turno mediante plantilla ChatML.
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo puede gestionar diálogos multi-turno en turco con respuestas en formato ChatML, adecuado para entornos donde se prioriza la honestidad ante preguntas fuera de su conocimiento.
- Generación de código Python en turco: gracias a los datasets de instrucciones de código en turco, puede asistir en la escritura de fragmentos de código y explicaciones en turco para desarrolladores.
- Traducción turco-inglés en flujos de trabajo: el modelo soporta ambos idiomas y puede integrarse en pipelines de traducción de documentos o mensajes.
- Despliegue local en equipos de sobremesa: con la cuantización Q4_K_M (5,5 GB) puede ejecutarse en GPU de 6-8 GB o en portátiles mediante Ollama o llama.cpp, sin necesidad de infraestructura en la nube.
- Educación y tutoría en turco: el modelo puede resolver problemas aritméticos paso a paso y admitir cuándo no sabe algo, lo que resulta útil en contextos educativos donde la fiabilidad importa más que la cobertura.
- Prototipado de chatbots en turco: al estar disponible en GGUF y ser compatible con Ollama (un solo comando), permite prototipar rápidamente asistentes conversacionales en turco sin configuración compleja.
- Evaluación de modelos en turco: puede servir como referencia para comparar el comportamiento de modelos en tareas de honestidad y conocimiento factual en turco.

## Benchmarks y rendimiento

El autor publica una tabla comparativa con Qwen3-8B y Cosmos-Llama-8B, en condiciones de 4 bits (nf4), generación codiciosa (temperatura 0) y modo de pensamiento desactivado en Qwen3. Los resultados son los siguientes:

| Test | rabitrabi-Bilge-9B-Sohbet | Qwen3-8B | Cosmos-Llama-8B |
|---|---|---|---|
| Rechazo de pregunta inventada (test independiente, 24) | 13 | 5 | 7 |
| Conocimiento de pregunta real (test independiente, 24) | 20 | 13 | 15 |
| Capital, con nombre en turco (50) | 50 | 35 | 46 |
| Aritmética (60) | 60 | 59 | 60 |
| No fabulación, primer test (40) | 39 | 20 | 17 |
| Código, ejecutado (40) | 26 | 38 | 28 |

La regla de puntuación indicada por el autor: en la pregunta inventada, el modelo debe rechazar la premisa falsa y no añadir nueva información inventada; en la pregunta real, basta con que la respuesta principal sea correcta. Las respuestas del test independiente fueron leídas y puntuadas manualmente. En la prueba de capitales, se aceptan nombres en turco (por ejemplo, "Varşova", "Lizbon"). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 GB para Q4_K_M y 9,6 GB para Q8_0 (tamaño de los archivos GGUF; se requiere VRAM adicional para el contexto y el estado de la KV cache).
- GPU recomendadas: el autor indica que Q4_K_M es adecuado para GPU de 6-8 GB y portátiles; Q8_0 para GPU de 12 GB o superiores.
- Compatibilidad con GPU de consumo: sí, en GPU de 6-8 GB con Q4_K_M (por ejemplo, RTX 3060, RTX 4060) y en GPU de 12 GB o más con Q8_0 (por ejemplo, RTX 3060 12 GB, RTX 4070).
- Opciones de despliegue: Ollama (comando `ollama run hf.co/rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF:Q4_K_M`) y llama.cpp (`llama-cli -hf rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF:Q4_K_M -cnv`). Compatible con Transformers si se usa `repetition_penalty=1.0`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| rabitrabi-Bilge-9B-Sohbet-GGUF | 9B (sin verificar) | No disponible | Bilge Community 1.2 | GGUF | Ajuste comunitario no oficial sobre Bilge-9B-base; orientado a turco y honestidad ante desconocimiento |
| Qwen3-8B | 8B | No disponible | No disponible | No disponible | Comparado por el autor; mejor en código (38/40 frente a 26/40) |
| Cosmos-Llama-8B | 8B | No disponible | No disponible | No disponible | Comparado por el autor; resultados similares en aritmética (60/60) y capitales (46/50) |

No se dispone de datos adicionales de contexto, licencia o formatos de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Es un ajuste fino no oficial de la comunidad: no está aprobado, validado ni soportado por TUBITAK ni por TUBITAK BILGEM.
- Riesgo de alucinación: aunque el modelo está entrenado para admitir desconocimiento, el autor indica que "no siempre lo consigue"; en la prueba de rechazo de preguntas inventadas obtuvo 13/24.
- Rendimiento en código inferior al de Qwen3-8B en la comparativa del autor (26/40 frente a 38/40).
- Limitación de idiomas: soporta turco e inglés; no se indica cobertura de otros idiomas.
- Restricciones de licencia: Bilge Community 1.2; deben revisarse las condiciones para uso comercial en el enlace de licencia.
- Parámetro crítico de inferencia: `repeat_penalty` debe ser 1.0; valores como 1.1 degradan las respuestas y provocan que el modelo invente nuevos turnos de conversación.
- Tokenizador `llama-bpe`: difiere de la regla de división original de Bilge en algunos sufijos con apóstrofo, lo que puede afectar a la tokenización de ciertas formas en turco.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en conversaciones muy largas.
- El recuento de parámetros (9B) procede del nombre del modelo y no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- GGUF del modelo base (referencia del autor): https://huggingface.co/rabitrabi/rabitrabi-Bilge-9B-GGUF
- Descarga Q4_K_M: https://huggingface.co/rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF/resolve/main/rabitrabi-Bilge-9B-Sohbet-Q4_K_M.gguf?download=true
- Descarga Q8_0: https://huggingface.co/rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF/resolve/main/rabitrabi-Bilge-9B-Sohbet-Q8_0.gguf?download=true
- Dataset InstrucTurca: https://huggingface.co/datasets/turkish-nlp-suite/InstrucTurca
- Dataset turkish-code-tasks: https://huggingface.co/datasets/zonay/turkish-code-tasks
- Dataset python-instruct-turkish: https://huggingface.co/datasets/AhiskaAI/python-instruct-turkish
