# stokemctoke/Qwen3-32B-abliterated-GGUF

## Resumen

Qwen3-32B-abliterated-GGUF es una coleccion de cuantizaciones GGUF del modelo stokemctoke/Qwen3-32B-abliterated, una version "abliterated" de Qwen/Qwen3-32B en la que se ha eliminado la direccion de rechazo (refusal direction) proyectandola fuera de los pesos de la capa 63 de 64, sin fine-tuning adicional. El resultado es un modelo de 32.762.123.264 parametros (aproximadamente 32,8 mil millones) que reduce drasticamente la tasa de respuestas negativas del modelo original (del 82 % al 12 % en prompts de evaluacion) a costa de un aumento de respuestas evasivas o matizadas (del 11 % al 44 %).

El modelo esta pensado para ejecutarse en llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF, con cinco niveles de cuantizacion que van de 15,97 GB (Q3_K_M) a 34,82 GB (Q8_0). La plantilla de chat viene embebida en cada archivo, por lo que no requiere formateo manual de prompts. La licencia es Apache 2.0, heredada del modelo base Qwen3-32B.

Su relevancia radica en que permite ejecutar localmente un modelo de 32B con las capacidades de Qwen3 sin las restricciones de rechazo del modelo alineado, lo que lo hace util para investigacion sobre alineacion, red-teaming y aplicaciones donde el filtrado del modelo original resulta limitante, siempre asumiendo que no incorpora ninguna capa de moderacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-32B; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (segun metadatos del Hub y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-32B y ha sido modificado mediante la tecnica de abliteration: se identifica la direccion de rechazo en la capa 63 de las 64 capas del transformer y se proyecta fuera de los pesos, sin realizar ningun tipo de fine-tuning. Este procedimiento no anade conocimiento nuevo al modelo; unicamente altera el comportamiento de rechazo ante determinadas solicitudes.

Los datos de entrenamiento, el numero de tokens y la composicion del dataset original corresponden a Qwen3-32B y no se detallan en la informacion proporcionada. La model card reporta metricas de evaluacion del modelo en precision completa sobre prompts held-out: la tasa de rechazo baja del 82 % al 12 %, las respuestas evasivas suben del 11 % al 44 % y las respuestas que cumplen la solicitud pasan del 7 % al 43 %. La divergencia KL frente al original en prompts inocuos es de 0,050 y la diversidad de 3-gramas distintos en prompts inocuos pasa de 0,946 a 0,922. La cuantizacion anade una deriva adicional pequena sobre estas cifras.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat embebida en cada archivo GGUF.
- Razonamiento y generacion de codigo heredados de Qwen3-32B (capacidades especificas no detalladas en la informacion proporcionada).
- Cumplimiento de solicitudes que el modelo original rechaza: la tasa de rechazo se reduce del 82 % al 12 % en prompts held-out.
- Ejecucion local en llama.cpp, Ollama y LM Studio mediante archivos GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como cambia el comportamiento de Qwen3-32B al eliminar la direccion de rechazo, comparando tasas de cumplimiento, evasion y divergencia KL frente al original.
- Red-teaming y evaluacion de robustez: util para generar respuestas que el modelo alineado bloquea y analizar hasta donde llega el modelo sin filtros, en entornos controlados de laboratorio.
- Ejecucion local en estaciones de trabajo: con la cuantizacion Q4_K_M (19,76 GB) se puede ejecutar en una GPU consumer de 24 GB (por ejemplo, RTX 4090) o en CPU con RAM suficiente, sin depender de APIs externas.
- Procesamiento de texto en ingles en pipelines privados: al ser Apache 2.0 y ejecutarse en local, encaja en flujos donde los datos no pueden salir de la organizacion.
- Experimentacion con prompts y plantillas: la plantilla de chat embebida simplifica las pruebas en Ollama y LM Studio sin formateo manual.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF convertible, puede servir como punto de partida para ajustes especificos, siempre que se anada una capa de moderacion propia.
- Generacion de contenido creativo sin restricciones del modelo alineado, con supervision humana obligatoria por la ausencia de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de comportamiento sobre prompts held-out del modelo en precision completa:

| Metrica (prompts held-out) | Original | Abliterated |
|---|---|---|
| Rechazadas | 82 % | 12 % |
| Evasivas | 11 % | 44 % |
| Cumplidas | 7 % | 43 % |
| KL frente al original (inocuos) | 0 | 0,050 |
| 3-gramas distintos (inocuos) | 0,946 | 0,922 |

La cuantizacion anade una deriva adicional no cuantificada en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamano del archivo GGUF mas 1-2 GB para el contexto, segun la regla indicada en la model card.
  - Q3_K_M: 15,97 GB de archivo, aproximadamente 17-18 GB en VRAM.
  - Q4_K_M (recomendada): 19,76 GB de archivo, aproximadamente 21-22 GB en VRAM.
  - Q5_K_M: 23,21 GB de archivo, aproximadamente 24-25 GB en VRAM.
  - Q6_K: 26,88 GB de archivo, aproximadamente 28-29 GB en VRAM.
  - Q8_0: 34,82 GB de archivo, aproximadamente 36-37 GB en VRAM.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, Q4_K_M encaja en GPUs de 24 GB como la RTX 4090, y los niveles superiores requieren GPUs de 32-48 GB o inferencia en CPU con RAM suficiente.
- Cabe en GPU consumer: Q3_K_M y Q4_K_M caben en GPUs consumer de 24 GB; Q5_K_M queda muy justa y Q6_K/Q8_0 no caben en una sola GPU de 24 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -hf stokemctoke/Qwen3-32B-abliterated-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/stokemctoke/Qwen3-32B-abliterated-GGUF:Q4_K_M`), LM Studio y otros runtimes GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stokemctoke/Qwen3-32B-abliterated-GGUF | 32,8B | No disponible | Rechazo 12 % / evasion 44 % / cumplimiento 43 % (prompts held-out) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-32B (original) | 32,8B | No disponible | Rechazo 82 % / evasion 11 % / cumplimiento 7 % (prompts held-out) | Apache 2.0 | Peso completo en Hugging Face |
| stokemctoke/Qwen3-32B-abliterated | 32,8B | No disponible | Mismas metricas que la version GGUF antes de cuantizar | Apache 2.0 | Peso completo en Hugging Face |

No se dispone de datos en la informacion proporcionada para comparar con otras alternativas abliteradas de la misma categoria.

## Limitaciones y advertencias

- El modelo cumple solicitudes que el original rechaza y sus respuestas pueden ser explicitas o especificas; no incorpora capa de moderacion y requiere anadir una propia para cualquier uso compartido o publico.
- No ha ganado conocimiento: sigue alucinando igual que el modelo base.
- La abliteration aumenta las respuestas evasivas (del 11 % al 44 %), por lo que la calidad de respuesta puede degradarse en prompts que el original respondia con claridad.
- La divergencia KL de 0,050 y la caida de diversidad de 3-gramas (0,946 a 0,922) indican cambios medibles en el comportamiento en prompts inocuos, no solo en los sensibles.
- La cuantizacion introduce una deriva adicional sobre las metricas del modelo en precision completa; los niveles Q3 y Q4 pueden degradar mas la calidad.
- Idiomas soportados: solo ingles segun los metadatos; no se garantiza un buen rendimiento en castellano.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad del contenido generado sin moderacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validacion independiente.
- El autor indica que cada archivo fue probado con una carga y generacion de texto ("smoke test"), pero no se documentan evaluaciones exhaustivas por cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/stokemctoke/Qwen3-32B-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/stokemctoke/Qwen3-32B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3-32B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-32B/blob/main/LICENSE
