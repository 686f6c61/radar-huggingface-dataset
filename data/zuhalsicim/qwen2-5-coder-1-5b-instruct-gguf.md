# ZuhalSicim/Qwen2.5-Coder-1.5B-Instruct-GGUF

## Resumen

Qwen2.5-Coder-1.5B-Instruct-GGUF es una recopilación de cuatro ficheros cuantizados en formato GGUF del modelo Qwen/Qwen2.5-Coder-1.5B-Instruct, publicada por el usuario ZuhalSicim. El modelo base lo desarrolla el equipo Qwen (Alibaba Cloud) y está orientado a tareas de generación de código, con un foco particular en text-to-SQL. Esta publicación no entrena ni modifica el modelo, sino que lo convierte a GGUF y lo cuantiza a distintas precisiones (F16, Q8_0, Q5_K_M y Q4_K_M) para su uso con llama.cpp y llama-cpp-python.

La relevancia de esta ficha no está en el modelo en sí, sino en la metodología de evaluación que la acompaña: el autor mide la precisión de ejecución SQL de cada cuantización sobre las 1.034 preguntas del conjunto de desarrollo de Spider, ejecutando cada consulta generada contra su base de datos SQLite. Esto permite elegir una precisión sabiendo su coste real en calidad SQL, no solo su tamaño. Los resultados muestran que Q8_0 y Q5_K_M mantienen la precisión del F16 dentro del ruido estadístico, mientras que Q4_K_M pierde unos 3 puntos porcentuales de forma significativa.

El modelo base es un transformer decoder-only de 1.543.714.304 parámetros (aproximadamente 1,5B), con contexto nativo de 32.768 tokens en el modelo original. Esta versión GGUF se distribuye bajo licencia Apache 2.0 y está etiquetada únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-1.5B-Instruct); esta publicación es una conversión GGUF |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; en la medición se usó n_ctx=4096 |
| Tipos de cuantizacion | F16 (3,09 GB), Q8_0 (1,65 GB), Q5_K_M (1,13 GB), Q4_K_M (0,99 GB) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card); el modelo base Qwen2.5 soporta más idiomas, pero esta ficha solo declara inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Esta publicación no entrena ningún modelo: parte del checkpoint bfloat16 de Qwen/Qwen2.5-Coder-1.5B-Instruct en la revisión `2e1fd397ee46e1388853d2af2c993145b0f1098a` y lo convierte con `convert_hf_to_gguf.py` de llama.cpp (release b8958) a F16, para después cuantizar con `llama_model_quantize` de llama-cpp-python 0.3.36 usando los parámetros por defecto. Los ficheros medidos se generaron dentro del propio benchmark y no se conservaron; los publicados se reconstruyeron el 29 de noviembre de 2026 con las mismas herramientas y versiones, con la única diferencia de que la cabecera GGUF nombra el modelo ("Qwen2.5 Coder 1.5B Instruct") en lugar de una carpeta temporal, lo que añade 96 bytes a cada fichero.

La arquitectura subyacente es la del Qwen2.5-Coder-1.5B-Instruct: un transformer decoder-only denso con atención por causalidad estándar, sin innovaciones tipo MoE o SSM. La model card de esta publicación no detalla la composición del dataset de entrenamiento original ni si hubo RLHF o DPO; esa información corresponde a la model card de Qwen. La innovación destacable aquí es metodológica: la evaluación de precisión de ejecución SQL por cuantización, con test de signos exacto (equivalente a McNemar para respuestas correctas o incorrectas) sobre las preguntas que cambian de resultado entre ficheros.

## Capacidades

- Generación de texto y de código en inglés, heredadas del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Generación de consultas SQL a partir de un esquema de base de datos y una pregunta en lenguaje natural (text-to-SQL), validada sobre el conjunto Spider.
- Conversación multi-turno mediante el formato de chat ChatML (etiquetas `im_start` e `im_end`).
- Ejecución local en CPU sin GPU mediante llama.cpp y llama-cpp-python.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el repositorio).
- No se documenta en esta publicación soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de SQL en local para aplicaciones de análisis de datos: el modelo recibe el `CREATE TABLE` del esquema y la pregunta, y devuelve una consulta SQLite ejecutable; con Q8_0 se obtiene un 62,5 % de precisión de ejecución en Spider dev, suficiente para asistentes con revisión humana.
- Despliegue en entornos sin GPU: los ficheros Q5_K_M (1,13 GB) y Q4_K_M (0,99 GB) caben en máquinas modestas; la medición se hizo con 2 vCPUs AMD EPYC 9V45 y 8 GB de RAM, con picos de RAM de 1,56 GB y 2,03 GB respectivamente.
- Prototipado rápido de pipelines text-to-SQL: con llama-cli y `-hf ZuhalSicim/Qwen2.5-Coder-1.5B-Instruct-GGUF:Q8_0` se puede probar el modelo en un solo comando antes de integrarlo.
- Evaluación de compromisos precisión-tamaño en producción: los datos de Spider dev permiten decidir entre Q8_0 (sin pérdida detectable), Q5_K_M (pérdida no significativa, p = 0,392) y Q4_K_M (pérdida de unos 3 puntos, p < 0,001) según las restricciones de memoria.
- Asistente de consultas sobre bases de datos SQLite embebidas en aplicaciones de escritorio o herramientas internas, donde el tamaño del binario y la ausencia de dependencias de GPU son críticos.
- Generación de código auxiliar en inglés dentro de editores o scripts, aprovechando el formato de chat ChatML y la licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

Resultados de precisión de ejecución SQL sobre las 1.034 preguntas del conjunto de desarrollo de Spider, con decodificación greedy, temperatura 0, máximo 256 tokens nuevos y contexto de 4.096:

| Fichero | Tamano | Correctas de 1.034 (IC 95 %) | Frente a F16 | Tokens/s | RAM pico |
|---|---|---|---|---|---|
| F16 | 3,09 GB | 647 = 62,6 % (59,6-65,5) | línea base | 7,9 | 3,53 GB |
| Q8_0 | 1,65 GB | 646 = 62,5 % (59,5-65,4) | pierde 6, gana 5, p = 1,000 | 12,6 | 2,08 GB |
| Q5_K_M | 1,13 GB | 653 = 63,2 % (60,2-66,0) | pierde 14, gana 20, p = 0,392 | 12,1 | 1,56 GB |
| Q4_K_M | 0,99 GB | 614 = 59,4 % (56,4-62,3) | pierde 59, gana 26, p < 0,001 | 20,4 | 2,03 GB |

Las velocidades y la RAM se midieron en una sola pasada de 200 preguntas, con los cuatro ficheros en la misma máquina (2 vCPUs AMD EPYC 9V45, 8 GB de RAM, sin GPU), por lo que no son extrapolables a otro hardware. En una primera pasada de 200 preguntas, Q4_K_M no mostró pérdida significativa (114 frente a 118 correctas, p = 0,424), pero con solo 14 preguntas diferentes el test solo habría detectado pérdidas de 5 puntos o más. La verificación de reconstrucción sobre las primeras 30 preguntas en un portátil Windows (AMD Ryzen 7 5800HS, 2 hilos) dio texto idéntico en 30 de 30 casos para F16, 29 de 30 para Q8_0 y 28 de 30 para Q5_K_M, con acierto idéntico en los tres casos.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia en CPU: 3,53 GB de pico para F16, 2,08 GB para Q8_0, 1,56 GB para Q5_K_M y 2,03 GB para Q4_K_M (este último consume más RAM que Q5_K_M porque llama.cpp mantiene una copia reorganizada de aproximadamente dos tercios de sus pesos, `CPU_REPACK model buffer size = 596.53 MiB`).
- GPU recomendadas: no se especifican en la información disponible; el modelo es lo bastante pequeño para caber en cualquier GPU consumer con al menos 4 GB de VRAM en Q4_K_M o Q5_K_M, aunque no hay mediciones publicadas en GPU.
- Cabe en GPU consumer: sí, por tamaño; sin datos de rendimiento en GPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ...`), llama-cpp-python y cualquier runtime compatible con GGUF; la model card menciona compatibilidad con endpoints.
- Latencia y throughput: 7,9 tokens/s (F16), 12,6 tokens/s (Q8_0), 12,1 tokens/s (Q5_K_M) y 20,4 tokens/s (Q4_K_M) en la máquina de referencia sin GPU; otras máquinas darán otras cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión SQL (Spider dev) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (F16, este repo) | 1,5B | 32.768 (base) | 62,6 % | Apache 2.0 | GGUF |
| Qwen2.5-Coder-1.5B-Instruct (Q4_K_M, este repo) | 1,5B | 32.768 (base) | 59,4 % | Apache 2.0 | GGUF |
| Qwen2.5-Coder-1.5B-Instruct original (bfloat16) | 1,5B | 32.768 | no disponible en esta ficha | Apache 2.0 | safetensors |

No se dispone en la información proporcionada de datos de benchmarks de otros modelos comparables (por ejemplo, variantes de 1-2B orientadas a código o SQL) que permitan una comparación rigurosa. Indíquese "no disponible" para esas alternativas.

## Limitaciones y advertencias

- La precisión SQL en Spider dev es del 62,6 % en F16: aproximadamente una de cada tres consultas generadas no devuelve el resultado correcto, por lo que no es apto para ejecución automática sin validación.
- Q4_K_M pierde unos 3 puntos porcentuales de precisión SQL de forma estadísticamente significativa (p < 0,001) y, en CPU, consume más RAM que Q5_K_M por la copia reorganizada de pesos.
- La evaluación se limita a SQLite y al conjunto Spider dev; no hay datos sobre otros dialectos SQL, esquemas grandes ni consultas complejas.
- El modelo está etiquetado únicamente para inglés; el rendimiento en castellano no está documentado.
- No se documentan sesgos, riesgo de alucinación ni comportamientos de seguridad en esta publicación; el modelo base Qwen2.5-Coder puede generar código incorrecto o inseguro.
- Los ficheros publicados se reconstruyeron tras la medición; la verificación solo cubre las primeras 30 preguntas, no las 1.034.
- Las cifras de velocidad y RAM provienen de una única máquina sin GPU y no son extrapolables.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen para confirmar condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZuhalSicim/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/blob/main/LICENSE
- Dataset con todas las respuestas: https://huggingface.co/datasets/ZuhalSicim/sql-under-compression
- Código, workflow y límites: https://github.com/zuhalsicim/sql-under-compression
- Ejecución del benchmark: https://github.com/zuhalsicim/sql-under-compression/actions/runs/45529640714
- Space para comparar ejecuciones: https://huggingface.co/spaces/ZuhalSicim/release-gate
