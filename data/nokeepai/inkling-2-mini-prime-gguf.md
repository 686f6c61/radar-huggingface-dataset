# nokeepai/Inkling-2-Mini-Prime-GGUF

## Resumen

Inkling-2-Mini-Prime-GGUF es la distribucion en formato GGUF de Inkling-2-Mini-Prime v1.1, un ajuste fino del modelo de razonamiento multimodal Inkling-2-Mini desarrollado por Thinking Machines Lab. El modelo base toma entradas de texto e imagen y emplea un modo de "pensamiento" privado antes de responder; Prime anade un paso adicional de entrenamiento (un adaptador LoRA sobre tareas no daninas) orientado a reducir el sobre-razonamiento y los bucles repetitivos en sesiones de agente. Esta version GGUF la publica nokeepai bajo licencia Apache 2.0 y esta pensada para ejecutarse en local con llama.cpp, LM Studio u Ollama.

La relevancia de esta ficha radica en que ofrece un modelo de razonamiento con vision de aproximadamente 26.000 millones de parametros totales en una arquitectura de mezcla de expertos (MoE), empaquetado en cuantizaciones que van desde 11,16 GB (IQ2_M) hasta 52,23 GB (BF16). La version v1.1 corrige parcialmente el problema de bucles reportado en v1.0: la tasa de bucles medida sobre pesos de precision completa baja del 1,6 % al 0,8 % a temperatura 0,6. El modelo sigue siendo un modelo con rechazos (no es una version sin censura) y esta orientado a agentes y trabajo multi-turno.

El repositorio ocupa 499,1 GB e incluye los ficheros de cuantizacion, el proyector de vision (mmproj) y los checksums. La fecha de publicacion indicada es el 30 de noviembre de 2026, con creacion del repo el 26 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con proyector de vision; el autor no detalla la configuracion interna de expertos |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de llama.cpp (`-c 32768`); no se especifica un maximo distinto |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ3_M, IQ2_M; proyector de vision en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |
| Tamano del repo | 499,1 GB |
| Pipeline | image-text-to-text |
| Temperatura recomendada | 0,6 (top-p 1,0) |
| Parametro de razonamiento | `reasoning_effort` (ejemplo: 0,9) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un modelo de razonamiento de pesos abiertos de Thinking Machines Lab que procesa texto e imagenes y genera un razonamiento interno antes de la respuesta final. Segun la model card, se trata de una arquitectura de mezcla de expertos: solo una parte de los parametros se activa para cada token, lo que permite que llama.cpp mantenga algunos expertos en RAM del sistema mediante `--n-cpu-moe N` cuando el modelo no cabe entero en VRAM. La lectura de imagenes se realiza mediante un proyector de vision independiente (ficheros `mmproj`), que en esta distribucion es el del modelo original, ya que el adaptador Prime no lo modifica.

Prime v1.1 se obtiene anadiendo al modelo original el denominado "Prime add-on", un conjunto pequeno de cambios de pesos (LoRA) entrenado solo sobre tareas no daninas. Para v1.1 ese adaptador se entreno 20 pasos adicionales especificamente sobre el problema de los bucles: repeticion del mismo tramo de razonamiento o llamada reiterada a la misma herramienta con los mismos argumentos en sesiones de agente largas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento privado previo a la respuesta.
- Entrada multimodal de imagen y texto (image-text-to-text) mediante proyector de vision.
- Razonamiento multi-paso y trabajo en sesiones de agente multi-turno.
- Llamada a herramientas (tool calling) en sesiones de agente, con el caveat de que v1.1 reduce pero no elimina la repeticion de llamadas identicas.
- Escritura de codigo durante la depuracion multi-paso: segun la model card, en depuracion multi-paso escribe codigo en lugar de solo hablar de el.
- Control del esfuerzo de razonamiento mediante `reasoning_effort` (0,9 en el ejemplo), que ajusta cuanto piensa antes de responder.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- El modelo mantiene el comportamiento de rechazo del original; no es una version sin censura.

## Casos de uso

- Agentes de depuracion de codigo: el modelo escribe codigo durante la depuracion multi-paso en lugar de limitarse a describir el problema, lo que encaja en flujos donde el agente debe proponer parches y verificar pasos intermedios.
- Automatizacion de tareas multi-turno en local: con 32.768 tokens de contexto y soporte de tool calling, puede mantener conversaciones largas con llamadas a herramientas en un servidor llama.cpp propio, sin depender de APIs externas.
- Analisis de capturas e imagenes tecnicas: gracias al pipeline image-text-to-text y al proyector `mmproj`, se le pueden enviar diagramas, capturas de error o interfaces para que razone sobre ellos junto con el texto.
- Asistentes de razonamiento con latencia controlada: el ajuste Prime reduce el sobre-razonamiento y los bucles, y `reasoning_effort` permite bajar el numero de tokens de pensamiento en tareas rutinarias donde no se necesita razonamiento profundo.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion Q4_K_M (17,78 GB) esta pensada para 16-24 GB de VRAM, lo que permite ejecutar el modelo en equipos con una RTX 4090 o similar.
- Procesamiento por lotes de tareas de razonamiento y vision en infraestructura propia: al ser Apache 2.0 y ejecutable con llama.cpp, se puede integrar en pipelines internos sin restricciones de licencia comercial.
- Generacion de cuantizaciones propias: el fichero BF16 (52,23 GB) permite producir cuantizaciones a medida para hardware especifico.

## Benchmarks y rendimiento

La informacion disponible solo incluye la medicion de bucles del autor, sobre pesos de precision completa y a temperatura 0,6, con prompts no vistos en entrenamiento:

| Metrica | Prime v1.0 | Prime v1.1 | Diferencia pareada |
|---|---|---|---|
| Tasa de bucles (IC 95 %) | 1,6 % [0,8; 2,9] | 0,8 % [0,3; 1,8] | -0,8 pts [-1,9; +0,2] |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamano del fichero mas unos pocos GB para la conversacion, segun la model card.
- BF16 (52,23 GB): demasiado grande para la mayoria de equipos; pensado para generar cuantizaciones propias.
- Q8_0 (27,82 GB): 32 GB o mas de VRAM, o bastante RAM de sistema; casi sin perdida.
- Q6_K (23,64 GB) y Q5_K_M (20,14 GB): 24-32 GB de VRAM.
- Q4_K_M (17,78 GB): opcion recomendada para la mayoria; 16-24 GB de VRAM (por ejemplo, RTX 4090).
- IQ3_M (13,26 GB): 12-16 GB de VRAM, con perdida notable.
- IQ2_M (11,16 GB): menos de 12 GB de VRAM, con perdida.
- Si el modelo no cabe: al ser MoE, llama.cpp puede mantener parte de los expertos en RAM del sistema con `--n-cpu-moe N`, a costa de velocidad.
- Despliegue: llama.cpp (se requiere una build con soporte de Inkling 2 que incluya el arreglo de bucles del PR #32704; el autor uso el commit `19bc41dbb`, y las releases etiquetadas hasta b12608 no lo incluyen). Tambien se mencionan LM Studio y Ollama como ejecutores del formato GGUF.
- Vision: requiere ademas el fichero `mmproj-Inkling-2-Mini-Q8_0.gguf` (o el BF16) si se envian imagenes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Prime v1.1 (esta ficha) | 26,07 mil millones (MoE) | 32.768 tokens (ejemplo) | GGUF | Apache 2.0 | Razonamiento multimodal con Prime add-on; tasa de bucles 0,8 % |
| Inkling-2-Mini (Thinking Machines Lab) | no disponible | no disponible | no disponible | no disponible | Modelo base original; Prime es un reemplazo directo con menos sobre-razonamiento |
| Inkling-2-Mini-Unbound (nokeepai) | no disponible | no disponible | no disponible | no disponible | Misma base con el add-on Prime pero sin censura; rechaza menos |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada para una comparativa numerica.

## Limitaciones y advertencias

- Los bucles se reducen pero no desaparecen: la tasa medida es del 0,8 % en pesos de precision completa a temperatura 0,6, con un intervalo de confianza que incluye el cero en la diferencia pareada.
- El modelo no es una version sin censura: rechaza con una frecuencia similar al original, y v1.1 es ligeramente mas cauteloso que v1.0 en peticiones sensibles.
- Los bucles provienen del modelo, no de los ficheros GGUF; cambiar de tamano de cuantizacion no los corrige.
- Las cuantizaciones IQ3_M e IQ2_M son notablemente lossy; la calidad se degrada respecto a Q4_K_M y superiores.
- Requiere una build de llama.cpp con soporte de Inkling 2 y el arreglo del PR #32704; las releases etiquetadas hasta b12608 no lo incluyen, lo que puede provocar fallos o el comportamiento de bucle antiguo.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Thinking Machines Lab y del proyector de vision, que se distribuyen aqui como ficheros del modelo original.
- El repositorio ocupa 499,1 GB; descargar el conjunto completo no es practico, conviene bajar solo la cuantizacion y el mmproj necesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF
- Modelo base Prime: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version sin censura: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Ficheros v1.0 (tag): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF/tree/v1.0
- Sitio del autor: https://nokeep.ai/?ref=huggingface
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
