# ufakai/ufakzeka-2-GGUF

## Resumen

ufakzeka-2-GGUF es la distribución en formato GGUF del modelo ufakzeka-2, un modelo de lenguaje de 1.507 millones de parámetros (~1,51 B) desarrollado por ufak AI y afinado a partir de Qwen/Qwen3.5-2B-Base. Está diseñado como un modelo "Turkish-first": prioriza el turco como idioma principal, con soporte de inglés como segundo idioma, y añade capacidades de tool calling orientadas a conversaciones multi-turno.

El repositorio publica dos cuantizaciones (Q4_K_M y Q3_K_M) construidas con una importance matrix común calculada sobre el modelo bf16, verificadas bloque a bloque contra una simulación exacta de los cuantizadores de llama.cpp y evaluadas con llama.cpp en el commit `467be7e230bcba3ba9464fd6b3e594b3c6ed1beb`. La relevancia de esta release radica en que el autor documenta de forma explícita las reglas de publicación, las pérdidas medidas frente a bf16 y los puntos débiles conocidos del modelo, algo poco habitual en releases de cuantizaciones.

El modelo base antes del fine-tuning se publica como ufakai/ufakzeka-2-base, y existe una demo en navegador que ejecuta estos mismos ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B-Base; tag `qwen3_5`) |
| Parametros totales | 1.507.483.456 (~1,51 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M y Q3_K_M (GGUF) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base ufakai/ufakzeka-2) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B-Base y se afina en siete modos de operación declarados por el autor: chat, voz, tool calls, herramientas ofrecidas pero no necesarias, respuesta a partir de un texto, matemáticas y código. El modelo base previo al fine-tuning se distribuye como ufakai/ufakzeka-2-base.

La cuantización se realizó con dos estrategias distintas. El fichero Q4_K_M es una cuantización directa de los pesos bf16 con una importance matrix; el fichero Q3_K_M se obtuvo mediante destilación con conciencia de cuantización (QAD), en la que el modelo bf16 actúa como profesor y los pesos del estudiante pasan por una simulación exacta de los cuantizadores por bloques de llama.cpp durante el entrenamiento, con divergencia KL sobre las respuestas del propio modelo como función de pérdida. El autor indica que el proceso de destilación consumió 3,43 horas de GPU en una H200. Todos los ficheros comparten una única importance matrix calculada sobre respuestas generadas por checkpoints del modelo en los siete modos entrenados, y se verificó que tokenizan 280 prompts de prueba (80.526 tokens) exactamente igual que el tokenizador de entrenamiento.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Tool calling y function calling, con evaluación específica de exactitud de llamada y de nombre de función.
- Tareas multi-turno con herramientas, incluyendo el caso de herramientas ofrecidas pero no necesarias.
- Razonamiento matemático (evaluado en GSM8K en inglés y en dos traducciones al turco: gsm8k-tr y BILGEM-AI GSM8K-TR).
- Generación de código (evaluado con HumanEval+).
- Seguimiento de instrucciones (IFEval e IFEval-tr en modo prompt strict).
- Respuesta fundamentada a partir de un texto proporcionado (evaluado con XQuAD-tr en F1 y con un prompt de compuerta que mide rechazos incorrectos).
- Modo de voz, según los modos de entrenamiento declarados por el autor.
- Capacidades multilingües limitadas a turco e inglés.

## Casos de uso

- Atención al cliente en turco: el modelo está afinado específicamente para turco y para conversaciones multi-turno con herramientas, lo que permite gestionar diálogos de soporte con consultas a sistemas externos mediante tool calling. La longitud de contexto no está publicada, por lo que habría que verificarla antes de desplegar conversaciones largas.
- Asistentes con function calling en producción: el autor evalúa explícitamente la exactitud de llamadas y de nombres de función, además del éxito en tareas multi-turno con herramientas, lo que lo hace adecuado para agentes que invocan APIs.
- Ejecución en navegador: los ficheros GGUF están pensados para llama.cpp en CPU, GPU y navegador, y la demo pública en sohbet.ufakzeka.com/en ejecuta estos mismos ficheros, por lo que sirve para prototipos de interfaz web sin backend de inferencia.
- Despliegue en hardware modesto: con 969,6 MB (Q4_K_M) o 794,7 MB (Q3_K_M), el modelo cabe en equipos de consumo y en entornos con VRAM limitada, útil para aplicaciones locales de escritorio.
- Resolución de problemas matemáticos en turco: el modelo se evalúa en dos traducciones distintas de GSM8K al turco, lo que lo hace candidato para tutores o asistentes educativos en ese idioma, con la advertencia de que Q3_K_M pierde puntos en esa tarea.
- Respuesta fundamentada sobre documentos: el modo de respuesta a partir de un texto está entrenado y evaluado con XQuAD-tr, por lo que puede usarse en pipelines de preguntas y respuestas sobre pasajes en turco, vigilando la tasa de rechazos incorrectos.
- Generación de código asistida: con soporte de HumanEval+ y de tool calling, puede integrarse en asistentes de programación, aunque el foco del modelo es el turco y no un modelo especializado en código.

## Benchmarks y rendimiento

El autor publica la suma de 11 medidas como porcentaje respecto a bf16, y varios resultados individuales. No se dispone de la tabla completa de las 11 medidas.

| Metrica | bf16 | Q4_K_M | Q3_K_M (QAD) | Q3_K_M (plain) |
|---|---|---|---|---|
| Suma de 11 medidas (% de bf16) | 100% | 98,75% | 96,47% | 94,42% |
| gsm8k-tr (solo pregunta) | 61,2 | pérdida máx. de 2,2 puntos | no disponible | 57,3 |
| BILGEM-AI GSM8K-TR | 65,8 | no disponible | no disponible | 62,2 |
| XQuAD-tr F1 (gate prompt) | 57,2 | no disponible | 56,6 | 62,3 |
| XQuAD-tr F1 (system text fundamentado) | 63,9 | no disponible | 63,1 | 65,1 |
| Rechazos incorrectos (% de preguntas respondibles) | no disponible | no disponible | 10,7% | 6,6% |
| English GSM8K | 63,0 | no disponible | 57,8 | 48,6 |
| TurkishMMLU | no disponible | no disponible | 49,0 | 47,8 |
| Valores inventados en 61 ítems de tool test no puntuables exactamente | 6,6% | no disponible | 8,2% | 13,1% |

Evaluación cualitativa: en 300 conversaciones cotidianas en turco leídas por evaluadores de IA a ciegas, donde las dos lecturas con muestreo coincidieron, se prefirió el fichero Q3_K_M QAD nuevo frente a una versión anterior en 95 conversaciones y la anterior en 72. El turco torpe apareció en el 14,7% y el 11,0% de las conversaciones en las lecturas con muestreo (frente al 19,3% y 19,0% de la versión anterior) y en el 9,0% en lectura greedy (frente al 8,3% anterior, 2 conversaciones de 300 más, por encima del margen de 0,3 puntos que el autor se había fijado).

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada por el autor. Como referencia por tamaño de fichero, Q4_K_M ocupa 969,6 MB y Q3_K_M 794,7 MB en disco, a lo que hay que sumar la caché KV y el overhead del runtime.
- GPU recomendadas: no disponibles en la información proporcionada. El autor menciona ejecución en CPU, GPU y navegador mediante llama.cpp.
- Cabe en GPU de consumo: sí, por el tamaño de los ficheros (por debajo de 1 GB), aunque el autor no publica mediciones en tarjetas concretas.
- Opciones de despliegue: llama.cpp, incluido `llama-server --jinja` (el autor verificó el renderizado de plantillas con este comando en seis prompts de control); también ejecutable en navegador. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato de cómputo publicado es que la destilación QAD consumió 3,43 horas de GPU en una H200.
- Requisito de versión: hace falta una build de llama.cpp lo bastante reciente como para conocer la arquitectura Qwen3.5; las evaluaciones se hicieron con el commit `467be7e230bcba3ba9464fd6b3e594b3c6ed1beb`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ufakzeka-2-GGUF (Q4_K_M / Q3_K_M) | 1,51 B | no disponible | tr, en | Apache 2.0 | Afinado desde Qwen3.5-2B-Base, Turkish-first, tool calling |
| ufakai/ufakzeka-2 (bf16) | 1,51 B | no disponible | tr, en | Apache 2.0 | Modelo de referencia sin cuantizar |
| ufakai/ufakzeka-2-base | no disponible | no disponible | no disponible | no disponible | Base antes del fine-tuning |
| Qwen/Qwen3.5-2B-Base | no disponible | no disponible | no disponible | no disponible | Modelo origen del fine-tuning |

No se han publicado en la información disponible comparaciones numéricas con otros modelos abiertos de tamaño similar; el autor menciona que la model card de ufakai/ufakzeka-2 incluye una comparación con otros modelos abiertos, pero los datos no están en el material proporcionado.

## Limitaciones y advertencias

- El fichero Q3_K_M (QAD) no cumple la regla de publicación número 2 del autor: puntúa por debajo del fichero plano en 9 tareas, con diferencia superior al ruido en respuesta a partir de un texto. El autor lo publica aun así y lo advierte explícitamente.
- El fichero Q3_K_M (QAD) pierde calidad en respuesta fundamentada: F1 de 56,6 frente a 62,3 del fichero plano en XQuAD-tr con gate prompt, y 10,7% de rechazos incorrectos frente a 6,6%, porque responde con frases más largas.
- El fichero Q3_K_M plano no cumple las reglas de publicación: se queda en 94,42% (mínimo exigido 95%) y pierde 3,9 puntos en gsm8k-tr y 3,6 en BILGEM-AI GSM8K-TR, por encima de los 3 puntos permitidos.
- En 61 ítems de prueba de herramientas no puntuables exactamente, el fichero plano inventó un valor en el 13,1% de los casos, el QAD en el 8,2% y bf16 en el 6,6%: riesgo de alucinación en argumentos de tool calls.
- El fichero Q3_K_M (QAD) incumple la línea de control de turco torpe en lectura greedy: 9,0% frente a 8,3% de la versión anterior, 2 conversaciones de 300 por encima del margen permitido de 0,3 puntos.
- Cobertura lingüística limitada a turco e inglés; no se declaran otros idiomas.
- La longitud de contexto no está publicada, lo que impide planificar despliegues con ventanas largas.
- Dependencia de versión de llama.cpp: se requiere una build que soporte la arquitectura Qwen3.5; versiones antiguas no cargarán el modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-2B-Base, cuya licencia no se detalla en la información proporcionada.
- Las evaluaciones se hicieron con decodificación greedy y con prompts concretos (gate prompts, system text); el rendimiento en otros formatos de prompt no está medido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ufakai/ufakzeka-2-GGUF
- Modelo base (bf16): https://huggingface.co/ufakai/ufakzeka-2
- Modelo base antes del fine-tuning: https://huggingface.co/ufakai/ufakzeka-2-base
- Modelo origen: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Página del modelo: https://ufakzeka.com/en/ufakzeka-2
- Demo en navegador: https://sohbet.ufakzeka.com/en
- Código, simulación de cuantizadores y reglas de publicación: https://github.com/ufakai/ufakzeka-2
- Sumas de verificación: fichero `SHA256SUMS` en el repositorio GGUF
- Commit de llama.cpp usado en la evaluación: `467be7e230bcba3ba9464fd6b3e594b3c6ed1beb`
