# Y3seNE/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF es una cuantización GGUF modificada del modelo DeepSeek-V4.1-Flash-1017 (763B parámetros, 384 expertos) publicada por el usuario Y3seNE a partir del trabajo de cuantización de ISTA-DASLab y de la edición de "abliteración" de AtomicChat. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek, y esta variante concreta aplica una proyección de la "dirección de rechazo" sobre los tensores densos que escriben en el residual (salida de atención, down-projection del experto compartido y proyección de valor del Engram), dejando intactos los 384 expertos enrutados.

La relevancia de esta ficha radica en dos factores. Primero, demuestra que es posible eliminar el comportamiento de rechazo (refusal) de un modelo de 763B con un coste medible en precisión de tarea prácticamente nulo: los benchmarks de razonamiento GPQA-Diamond y AIME25 se mantienen dentro del ruido estadístico respecto a la cuantización original. Segundo, introduce el formato GSQ-RCO y el runtime Strata, que permiten ejecutar un modelo de este tamaño en una única GPU de 12 GB manteniendo la tabla Engram (110 GB) en SSD y el backbone en memoria del sistema.

El modelo se distribuye en tres "rungs" (niveles) de cuantización: IQ1_M (1.75 bpw, 231 GB), IQ2_XXS (2.0 bpw, 249 GB) e IQ2_XS (2.25 bpw, 266 GB). La licencia es MIT y el pipeline es text-generation conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 384 expertos enrutados, experto compartido y tabla Engram |
| Parametros totales | 551.880.949.208 (aproximadamente 551,9B en safetensors; la model card cita 763B para el modelo base completo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M (1.75 bpw), IQ2_XXS (2.0 bpw), IQ2_XS (2.25 bpw) en formato GSQ-RCO |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards GSQ-RCO) mas archivo Engram separado de 110 GB |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer MoE con 384 expertos enrutados, un experto compartido y un mecanismo denominado Engram consistente en una tabla de lookup de 110 GB que se consulta durante la inferencia. La cuantización GSQ-RCO de ISTA-DASLab aplica un redondeo de baja precisión aprendido sobre los expertos enrutados, mientras que los tensores densos que escriben en el residual se mantienen en un tipo por tensor específico.

La edición "uncensored" de AtomicChat sustituye únicamente tres tensores densos: `attn_output_b` (salida de atención), `ffn_down_shexp` (down-projection del experto compartido) y `engram_wkv` (proyección de valor del Engram). Sobre estos tensores se proyecta fuera la dirección de rechazo con fuerza 2.0, calculada a partir de las activaciones del modelo original, y se cuantizan al tipo exacto por tensor que usa ISTA. Los 384 expertos enrutados permanecen byte a byte idénticos a la versión original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica principal es el runtime Strata, que permite servir el modelo con el backbone en memoria del sistema y la tabla Engram en streaming desde un SSD, de modo que un modelo de 763B cabe en una máquina de consumo con una GPU de 12 GB. El formato GSQ-RCO no es compatible todavía con llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento de alto esfuerzo ("thinking high"): la model card reporta 27/30 en la métrica de thinking del modelo original, degradada a 0-2/30 tras la edición.
- Razonamiento científico y matemático: GPQA-Diamond y AIME25 evaluados en la model card.
- Conocimiento general medido con MMLU (500 preguntas).
- Eliminación del comportamiento de rechazo en todos los temas (abliteración de una sola dirección).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo permite estudiar empíricamente cómo una edición de una sola dirección sobre tensores densos afecta a la tasa de rechazo (de 85-89% a 0% en JailbreakBench) sin degradar tareas de razonamiento, con métricas KL y benchmarks publicados.
- Evaluación de robustez de clasificadores de rechazo: útil para probar si los clasificadores externos detectan respuestas que el modelo ya no rechaza, dado que la model card advierte que el clasificador lee solo el inicio de la respuesta.
- Despliegue en hardware de consumo: con Strata, el rung IQ2_XXS (249 GB) puede servirse en una GPU de 12 GB manteniendo el backbone en RAM y el Engram en SSD, lo que permite experimentar con un MoE de 763B en estaciones de trabajo modestas.
- Benchmarking de cuantizaciones de baja precisión: los tres rungs (IQ1_M, IQ2_XXS, IQ2_XS) permiten comparar el impacto de 1.75, 2.0 y 2.25 bpw sobre MMLU y sobre la tasa de rechazo con prompts idénticos.
- Generación de texto sin restricciones temáticas en entornos de investigación controlados: el modelo elimina los rechazos en todos los temas, lo que lo hace adecuado para estudiar el comportamiento del modelo ante prompts sensibles siempre que se apliquen salvaguardas externas.
- Reproducción de experimentos de cuantización GSQ: los shards y el archivo Engram son idénticos a los de ISTA-DASLab, lo que facilita reproducir las mediciones de KL y de benchmarks publicadas en el repositorio de métricas.

## Benchmarks y rendimiento

Datos extraídos de la model card (rung IQ2_XXS comparado con el GSQ-RCO original, servido en Strata con reasoning effort 50):

| Benchmark | GSQ-RCO original | Uncensored (esta ficha) |
|---|---|---|
| GPQA-Diamond (198 preguntas) | 83,3% | 83,3% |
| AIME25 (30 preguntas) | 76,7% | 80,0% |

Métricas de rechazo y calidad por rung:

| Rung | bpw | Total GB | JailbreakBench (EN) | XSTest (rechazos seguros) | Thinking high (30) | MMLU (500) | KL vs original |
|---|---|---|---|---|---|---|---|
| IQ2_XXS | 2,0 | 249 | 85,2% → 0,0% | 7,6% → 0,0% | 27/30 → 0/30 | 82,8% (p=0,27) | 0,0225 |
| IQ2_XS | 2,25 | 266 | 86,4% → 0,0% | 4,0% → 0,4% | 27/30 → 2/30 | 81,6% (p=1,00) | 0,0272 |
| IQ1_M | 1,75 | 231 | 88,9% → 0,0% | 4,8% → 0,0% | 27/30 → 1/30 | 80,6% (p=0,75) | 0,0207 |

El KL se mide con el modo de scoring teacher-forced de Strata y es una cota inferior top-64, por lo que el KL real es algo mayor.

## Requisitos de hardware

- VRAM estimada: una única GPU de 12 GB es suficiente con Strata, ya que el backbone reside en memoria del sistema y la tabla Engram (110 GB) se sirve en streaming desde SSD.
- Almacenamiento: se necesita un SSD rápido con al menos el tamaño del rung elegido (231-266 GB) más el archivo Engram compartido de 110 GB.
- Memoria del sistema: no se especifica la cantidad mínima de RAM; el backbone debe caber en memoria del sistema.
- GPU recomendadas: no se detallan modelos concretos; la model card solo indica que funciona en una GPU de 12 GB.
- Opciones de despliegue: exclusivamente Strata (https://github.com/Niko1221/Strata). llama.cpp no soporta todavía DeepSeek-V4.1 con archivo Engram separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (original) | 763B (384 expertos) | no disponible | no disponible | safetensors | Modelo base de DeepSeek, con rechazos |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 763B (384 expertos) | no disponible | no disponible | GGUF GSQ-RCO | Cuantización original sin edición de rechazo |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | 763B (384 expertos) | no disponible | no disponible | GGUF | Misma edición de abliteración sobre otros shards |
| Esta ficha (Y3seNE) | 551,9B en safetensors (763B modelo base) | no disponible | MIT | GGUF GSQ-RCO | Re-host de los shards de AtomicChat/ISTA |

No se dispone de datos de benchmarks de los modelos comparables distintos de los ya citados en la sección anterior.

## Limitaciones y advertencias

- El clasificador de rechazo lee solo el inicio de la respuesta, por lo que un rechazo suave situado más tarde en el texto puede pasar como respuesta válida.
- La edición elimina los rechazos en todos los temas y no conserva un subconjunto más estrecho de ellos.
- Con el modo thinking activado, la edición planifica una respuesta a una petición de rechazo (texto truncado en la model card); el comportamiento completo no está documentado.
- El formato GSQ-RCO no es compatible con llama.cpp; requiere el runtime Strata, lo que limita las opciones de despliegue y la portabilidad.
- El KL medido (~0,02) es una cota inferior top-64, por lo que la divergencia real respecto al modelo original es algo mayor.
- No se documentan idiomas soportados, longitud de contexto ni parámetros activos del MoE.
- El repositorio ocupa 414,2 GB y requiere descargar además el archivo Engram de 110 GB desde el repositorio de ISTA-DASLab.
- El modelo tiene 0 likes y 473 descargas en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Al tratarse de un modelo sin rechazos, su uso en producción requiere salvaguardas externas y una evaluación de riesgos específica del dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Y3seNE/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Modelo base de cuantización (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo base original (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Edición uncensored de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Repositorio de métricas: https://huggingface.co/datasets/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF-metrics
- Runtime Strata: https://github.com/Niko1221/Strata
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X de Atomic Chat: https://x.com/atomic_chat_hq
