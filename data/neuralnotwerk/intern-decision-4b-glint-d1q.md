# NeuralNotwerk/Intern-Decision-4B-Glint-d1q

## Resumen

Intern-Decision-4B-Glint-d1q es una cuantizacion en enteros de 8 bits (formato `d1q`) de `internlm/Intern-Decision-4B`, publicada por NeuralNotwerk y pensada para ejecutarse exclusivamente en Glint Decision Server (`gds`), un servidor reducido que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. El modelo base procede de InternLM y tiene 4B parametros; esta build reencoda como codigos enteros de 8 bits 200 matrices del trunk (208 lineales enteros) de sus 32 capas, y elimina la torre de vision y el proyector, de modo que solo procesa texto.

La relevancia de esta publicacion esta en el metodo de calibracion, no en el rendimiento bruto. Cada codigo entero se resuelve con GPTQ contra estadisticas de activacion de 226 peticiones reales de decision (639 preguntas, 253.769 tokens), y se ofrecen dos variantes: `w8a8` y `w8a8e`, esta ultima con ecualizacion de canales de entrada previa. El autor documenta la deriva frente al modelo original en float32 con un conjunto retenido de 87 peticiones y 264 respuestas, incluyendo que varias ejecuciones quedan fuera de los limites de `gds check` y que la tasa de decisiones cambiadas se concentra en casos con margen inferior a 0,05.

Se trata de un artefacto muy especializado y de publicacion reciente (28 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta, y cuyo uso solo tiene sentido dentro de Glint. No es un modelo generalista para generacion de texto: es un clasificador de decision cuantizado para hardware entero de Intel, AMD y NVIDIA o CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion y gated-delta-net (32 capas), segun la model card del artefacto cuantizado |
| Parametros totales | 4B (denominacion del modelo base `internlm/Intern-Decision-4B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Enteros de 8 bits en pesos y activaciones (W8A8), formato `d1q`; dos ficheros: `w8a8` y `w8a8e` (ecualizado). Matrices enteras: proyecciones de gated-delta-net, atencion y feed-forward de las 32 capas. En float: embedding (tambien matriz de salida), normas, convolucion, puertas, recurrencia y norma de salida de gated-delta-net, y productos de atencion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `d1q.safetensors` (dos ficheros de 4,9 GB cada uno); incluye `release/tokenizer.json` y `release/config.json` del original; repo de 9,7 GB |

## Arquitectura y entrenamiento

El artefacto es una conversion, no un entrenamiento. El trunk de 32 capas del Intern-Decision-4B original conserva en float las partes sensibles (embedding y salida, normas, convolucion, puertas, recurrencia y norma de salida de la gated-delta-net, y los productos de atencion), mientras que las proyecciones de atencion, gated-delta-net y las matrices feed-forward se reencodan como codigos enteros de 8 bits. La torre de vision y el proyector se excluyen: el modelo es solo texto.

La innovacion tecnica esta en la calibracion. Cada codigo entero se obtiene mediante GPTQ contra estadisticas de activacion procedentes de 226 peticiones reales de decision (639 preguntas, 253.769 tokens); la model card afirma que ningun peso se redondea. La variante `w8a8e` aplica ademas una ecualizacion previa de canales de entrada (`eq.py`) que escala cada canal frente a sus pesos para que los canales pequenos pierdan menos en el paso a 8 bits, calculando la misma funcion. La revision fuente es `internlm/Intern-Decision-4B@38c9dafbbef52dd04bae943c0c6ac918419adfd5`. No se indica informacion sobre datos de entrenamiento del modelo base, RLHF/DPO ni sobre el contexto maximo.

## Capacidades

- Clasificacion y decision sobre estado mediante preguntas tipadas: `noul`, `choice` y `score`.
- Pipeline declarado: `text-classification`.
- Respuestas con margen comparativo entre las dos mejores opciones, util para detectar empates.
- Inferencia entera sobre matrices de Intel, AMD y NVIDIA, o en CPU, con sumas enteras identicas bit a bit a la simulacion en Python (208 de 208 productos en una peticion dorada, en backend CPU).
- Ejecucion exclusiva en Glint Decision Server; la model card indica que solo funciona en Glint.
- Sin soporte de vision (torre y proyector eliminados), tool calling, agentes ni generacion de texto libre segun la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Enrutamiento de peticiones en un servidor de decision: el modelo responde `choice` sobre un estado y permite decidir entre opciones preseleccionadas; es adecuado porque el artefacto esta calibrado con trafico real de ese tipo y el autor reporta una concordancia del 100,0% en `choice` con la build `w8a8e` (59 respuestas) frente al original en float32.
- Control de calidad en produccion con hardware modesto: al ejecutarse en CPU (EPYC 7532, 20 hilos, no ocioso) o en tarjetas de consumo y profesionales mediante HIP o Vulkan, permite desplegar clasificacion de estado sin GPU de datacenter.
- Deteccion de casos ambiguos: el autor recomienda tratar como indecisa toda respuesta a menos de 0,05 de un empate, lo que sirve para derivar a revision humana o a un modelo mayor.
- Sustituccion de un backend float32 por uno entero con metricas de aceptacion: `gds check` compara contra el modelo float32 con limites (media 0,01; percentil 99 de 0,06; maximo 0,15; 1,5% de decisiones cambiadas), de modo que el artefacto encaja en un flujo de validacion automatizada.
- Clasificacion de texto corta dentro de un pipeline de Glint: el `noul` responde a preguntas booleanas sobre el estado con una concordancia del 98,5% (205 respuestas) en la build `w8a8e`.
- Evaluacion comparativa de tecnicas de cuantizacion entera: los dos ficheros (`w8a8` y `w8a8e`) permiten medir el efecto de la ecualizacion de canales en la misma tarea, con deriva media de 0,0138 frente a 0,0104 en HIP.

## Benchmarks y rendimiento

La model card no aporta benchmarks de generacion, sino pruebas de deriva frente al original en float32 sobre un conjunto retenido de 87 peticiones reales (264 respuestas: 205 `noul` y 59 `choice`; 219.943 tokens). Limites de `gds check` para backend float32: media 0,01; percentil 99 de 0,06; mayor 0,15; 1,5% de decisiones cambiadas.

| Ejecucion | Media | Percentil 99 | Mayor | Decisiones cambiadas | Estado |
|---|---|---|---|---|---|
| CPU (EPYC 7532, 20 hilos), `w8a8` | 0,0143 | 0,061 | 0,085 | 8 (3,0%) | Fuera de limites |
| HIP (Radeon AI PRO R9700), `w8a8` | 0,0138 | 0,067 | 0,078 | 7 (2,7%) | Fuera de limites |
| Vulkan (R9700), `w8a8` | 0,0128 | 0,057 | 0,073 | 6 (2,3%) | Fuera de limites |
| Simulacion entera exacta (38 peticiones, 135 respuestas), `w8a8` | 0,0113 | 0,051 | 0,080 | 0 (0,0%) | Fuera de limites |
| CPU (EPYC 7532, 20 hilos), `w8a8e` | 0,0104 | 0,047 | 0,062 | 3 (1,1%) | Fuera de limites |
| HIP (R9700), `w8a8e` | 0,0104 | 0,040 | 0,050 | 3 (1,1%) | Fuera de limites |
| Vulkan (R9700), `w8a8e` | 0,0102 | 0,044 | 0,045 | 4 (1,5%) | Fuera de limites |
| Simulacion entera exacta (38 peticiones, 135 respuestas), `w8a8e` | 0,0089 | 0,033 | 0,034 | 1 (0,7%) | Dentro de limites |

Concentracion de los cambios segun el margen del original entre sus dos mejores opciones (ejecucion HIP):

| Margen | Respuestas | Cambiadas en `w8a8` | Cambiadas en `w8a8e` |
|---|---|---|---|
| Menor que 0,03 | 12 | 5 | 2 |
| 0,03 a 0,05 | 11 | 1 | 1 |
| 0,05 a 0,10 | 23 | 1 | 0 |
| 0,10 o mas | 218 | 0 | 0 |

Otros datos reportados: concordancia con el original en `noul` del 97,6% (`w8a8`) y del 98,5% (`w8a8e`), y en `choice` del 96,6% y del 100,0% respectivamente. Para `score`, sin trafico real, sobre 40 peticiones inventadas (120 respuestas): media 0,0165 y maximo 0,058 con 4 cambios en `w8a8`; media 0,0130 y maximo 0,047 con 3 cambios en `w8a8e`. El propio autor senala que, en HIP, dos ejecuciones correctas del mismo fichero difieren entre si con media 0,014 (`w8a8`) y 0,009 (`w8a8e`). Ese ruido de una unidad porcentual ya es comparable a la tasa de cambios observada al comparar el modelo original con esta build cuantizada. Conclusion practica: la eleccion de backend (HIP, Vulkan o CPU) introduce una variabilidad del mismo orden que la cuantizacion, y en ninguno de los dos ficheros se garantiza una concordancia perfecta con el modelo original. Cada punto porcentual adicional de concordancia requiere revisar manualmente decenas de respuestas reales. Sobre MMLU, el autor informa de 285 aciertos del original en float32 y 284 de esta build en HIP (400 preguntas). No se publican MMLU, HumanEval ni GSM8K completos en la informacion disponible.

## Requisitos de hardware

- Cada fichero de pesos ocupa 4,9 GB (repo total de 9,7 GB con ambos ficheros y los ficheros de release).
- Ejecucion probada en CPU (AMD EPYC 7532 con 20 hilos, entorno no ocioso), en GPU AMD Radeon AI PRO R9700 mediante HIP y mediante Vulkan, y en simulacion entera exacta.
- El autor indica compatibilidad con matrices enteras de tarjetas Intel, AMD y NVIDIA, o CPU; no se detallan modelos concretos de NVIDIA ni de Intel.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| NeuralNotwerk/Intern-Decision-4B-Glint-d1q | 4B | no disponible | W8A8 entero (`d1q`), GPTQ calibrado | Apache 2.0 | Publicado 2026-12-28, 0 descargas |
| internlm/Intern-Decision-4B (original) | 4B | no disponible | float32 de referencia | no disponible en esta ficha | Revision `38c9daf` citada como fuente |
| Alternativas de clasificacion generalista | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante en la informacion proporcionada es frente al propio original en float32: el artefacto cuantizado ocupa 4,9 GB por fichero y reproduce el modelo con una deriva media de 0,0089 a 0,0143 segun backend y variante, con 0,7% a 3,0% de decisiones cambiadas. No hay datos publicados para compararlo con otros clasificadores de la misma categoria.

## Limitaciones y advertencias

- La model card advierte explicitamente de que ambas builds quedan fuera de los limites de `gds check` en varias ejecuciones (media, percentil 99 o decisiones cambiadas); no debe asumirse equivalencia con el modelo float32.
- Recomendacion del autor: preferir `w8a8e` sobre `w8a8` y tratar como indecisa toda respuesta situada a menos de 0,05 de un empate.
- Los cambios de decision se concentran en margenes bajos: 5 de 12 respuestas con margen inferior a 0,03 cambian en `w8a8` en HIP; con margen de 0,10 o mas no cambia ninguna.
- Solo texto: la torre de vision y el proyector estan eliminados, por lo que no hay capacidad multimodal.
- Ejecucion restringida a Glint Decision Server; el modelo no funciona en otros runtimes.
- La precision de `score` no esta validada con trafico real, solo con 40 peticiones inventadas.
- La variabilidad entre dos ejecuciones correctas del mismo fichero (media 0,014 en `w8a8` y 0,009 en `w8a8e`) anade incertidumbre al comparar versiones.
- Sin datos de idiomas soportados, longitud de contexto ni sesgos conocidos; no se puede garantizar el comportamiento multilingue.
- Estado de adopcion nulo en el momento de la consulta (0 descargas, 0 likes), sin historial de uso en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero la licencia del modelo base figura como no disponible en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/Intern-Decision-4B-Glint-d1q
- Modelo base: https://huggingface.co/internlm/Intern-Decision-4B
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Revision fuente del modelo base: `internlm/Intern-Decision-4B@38c9dafbbef52dd04bae943c0c6ac918419adfd5`
- Fichero de receta incluido en el repo: `RECIPE.md` (no se proporciona URL directa)
- Ficheros de pesos: `intern-decision-4b-w8a8.d1q.safetensors` e `intern-decision-4b-w8a8e.d1q.safetensors` (4,9 GB cada uno)
