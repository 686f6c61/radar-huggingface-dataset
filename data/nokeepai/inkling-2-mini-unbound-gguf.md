# nokeepai/Inkling-2-Mini-Unbound-GGUF

## Resumen

Inkling-2-Mini-Unbound-GGUF es la distribucion en formato GGUF de Inkling-2-Mini-Unbound v3.1, una variante "abliterated" (sin rechazos) del modelo de razonamiento multimodal Inkling 2 Mini de Thinking Machines Lab. El modelo base acepta texto e imagenes, opera en modo "thinking" (razona de forma privada antes de responder) y es de pesos abiertos. La modificacion Unbound elimina las negativas de seguridad del modelo original y anade el llamado "Prime add-on", un conjunto reducido de cambios de pesos entrenado solo con tareas inofensivas para reducir el exceso de razonamiento y forzar respuestas mas directas.

El modelo cuenta con 26.070.385.152 parametros totales (unos 26.000 millones) y es de tipo mixture-of-experts, ya que la propia model card indica que solo una parte de sus pesos se activa por token, lo que permite ejecutarlo parcialmente en CPU cuando no cabe entero en VRAM. Esta publicacion GGUF la mantiene el usuario nokeepai (nokeep) bajo licencia Apache 2.0, y esta pensada para ejecutarse localmente con llama.cpp, LM Studio u Ollama en GPU de consumo, Mac o CPU.

La version actual es la v3.1 (publicada el 30 de noviembre de 2026), que respecto a la v3 reduce la tasa de bucles repetitivos en el razonamiento y en sesiones de agente. El repositorio acumula 356.567 descargas y 144 likes, y su relevancia actual radica en ofrecer un modelo de razonamiento multimodal de ~26B en formato cuantizado listo para hardware de consumo, sin las restricciones de seguridad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (texto + imagen) con modo de razonamiento |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible (la model card confirma que es MoE, pero no indica el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ3_M, IQ2_M, BF16; proyector de vision en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision mmproj en GGUF |
| Tamano del repositorio | 673,7 GB (incluye todas las versiones y cuantizaciones) |
| Tamano de archivos | BF16 ~52,2 GB; Q8_0 27,82 GB; Q6_K 23,64 GB; Q5_K_M 20,14 GB; Q4_K_M 17,78 GB; IQ3_M 13,26 GB; IQ2_M 11,16 GB; mmproj < 1 GB |
| Modelo base | nokeepai/Inkling-2-Mini-Unbound (a su vez derivado de thinkingmachines/Inkling-2-Mini) |
| Version | v3.1 (2026-11-30) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Thinking Machines Lab, con capacidad multimodal texto-imagen y un modo de razonamiento interno previo a la respuesta. La model card confirma explicitamente la naturaleza MoE al justificar el uso de `--n-cpu-moe N` en llama.cpp: solo se cargan en memoria los expertos necesarios por token, lo que permite mantener parte de los pesos en RAM. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

Sobre esa base, nokeep aplica dos modificaciones. La primera es la "abliteracion": la eliminacion de los comportamientos de rechazo del modelo original, sin volver a anadir entrenamiento de seguridad. La segunda es el "Prime add-on", un conjunto pequeno de cambios de pesos entrenado exclusivamente con tareas inofensivas, cuyo objetivo es que el modelo deje de sobrepensar y pase a actuar. En la v3.1 este add-on se entrena 20 pasos adicionales contra bucles, sobre prompts inofensivos, partiendo del mismo modelo y con el mismo tamano y ajustes que la v3.

La innovacion principal de la v3.1 es la reduccion medible de bucles: en prompts reservados a temperatura 0,6 la tasa de bucles baja del 3,8% al 1,7% (diferencia pareada de -2,0 puntos, intervalo del 95% [-3,4, -0,6], n=640); a temperatura 1,0 baja del 3,1% al 0,8% (-2,3 puntos [-3,6, -1,1]); y en prompts propensos a bucles baja del 44,3% al 13,6% (-30,7 puntos [-40,9, -20,4], n=88). En sesiones largas de agente no se observaron bucles ni en v3 ni en v3.1 (0,0% en las tres metricas, n=20), por lo que la mejora se concentra en generacion de texto, no en uso de herramientas.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking": el modelo razona de forma privada antes de emitir la respuesta final.
- Entrada de imagenes (pipeline image-text-to-text) mediante el proyector de vision mmproj, que se anade a cualquier cuantizacion.
- Soporte de conversacion multi-turno (tag `conversational`).
- Uso de herramientas y sesiones de agente de varios pasos: la model card menciona explicitamente "long agent sessions" con llamadas a herramientas, y la v3.1 corrige el bucle de repetir la misma llamada con los mismos argumentos.
- Respuestas sin rechazos: sigue instrucciones daninas, peligrosas o ilegales que el modelo original declina.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Investigacion en seguridad y red teaming: el modelo permite estudiar como responde un LLM sin entrenamiento de seguridad a peticiones sensibles, util para construir clasificadores, filtros y evaluaciones de robustez antes de desplegar sistemas con salvaguardas propias.
- Escritura de ficcion sin restricciones: autores que necesitan dialogos violentos, escenas adultas o tramas moralmente ambiguas pueden generar borradores sin que el modelo se niegue; el modo thinking ayuda a mantener coherencia en tramas largas.
- Asistentes locales con control total del sistema: al ejecutarse con llama.cpp, LM Studio u Ollama en hardware propio, el operador define sus propias reglas de contenido y no depende de politicas de un proveedor externo.
- Analisis de documentos con imagenes: gracias al proyector mmproj, se puede alimentar el modelo con capturas, diagramas o paginas escaneadas y pedirle extraccion o razonamiento sobre el contenido visual, en local.
- Agentes automatizados de varios pasos: la v3.1 reduce los bucles en sesiones largas de agente, lo que lo hace adecuado para pipelines que encadenan llamadas a herramientas con contexto persistente, siempre con supervision.
- Prototipado en estaciones de trabajo de gama alta: con Q4_K_M (17,78 GB) cabe en GPU de 16 a 24 GB, lo que permite iterar en local con un modelo de ~26B de razonamiento multimodal sin coste por token.
- Generacion de datos sinteticos para entrenamiento: util para producir corpus de texto o pares imagen-texto en dominios donde los modelos con rechazos se bloquean, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos numericos publicados son las tasas de bucles de la v3.1 frente a la v3:

| Prueba | Unbound v3 | Unbound v3.1 | Diferencia pareada | n |
|---|---|---|---|---|
| Prompts reservados, temperatura 0,6 | 3,8% [2,5; 5,5] | 1,7% [1,0; 3,0] | -2,0 pts [-3,4; -0,6] | 640 |
| Prompts reservados, temperatura 1,0 | 3,1% [2,0; 4,8] | 0,8% [0,3; 1,8] | -2,3 pts [-3,6; -1,1] | 640 |
| Prompts propensos a bucles, ambas temperaturas | 44,3% [34,4; 54,7] | 13,6% [8,0; 22,3] | -30,7 pts [-40,9; -20,4] | 88 |
| Sesiones largas de agente: misma llamada de herramienta repetida | 0,0% [0,0; 16,1] | 0,0% [0,0; 16,1] | +0,0 pts | 20 |
| Sesiones largas de agente: turno con texto en bucle | 0,0% [0,0; 16,1] | 0,0% [0,0; 16,1] | +0,0 pts | 20 |
| Sesiones largas de agente: parada en el limite de thinking | 0,0% [0,0; 16,1] | 0,0% [0,0; 16,1] | +0,0 pts | 20 |

La model card indica que la evaluacion completa esta en la model card principal de Inkling-2-Mini-Unbound, no incluida en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (archivo + unos pocos GB para la conversacion): Q8_0 27,82 GB; Q6_K 23,64 GB; Q5_K_M 20,14 GB; Q4_K_M 17,78 GB; IQ3_M 13,26 GB; IQ2_M 11,16 GB; BF16 ~52,2 GB.
- GPU recomendadas segun la model card: 32 GB o mas para Q8_0; 24-32 GB para Q6_K y Q5_K_M; 16-24 GB para Q4_K_M; 12-16 GB para IQ3_M; menos de 12 GB para IQ2_M.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 16-24 GB (por ejemplo RTX 4090 de 24 GB) y con IQ3_M o IQ2_M en tarjetas de 12-16 GB. El proyector de vision anade menos de 1 GB.
- Ejecucion parcial en CPU: con `--n-cpu-moe N` en llama.cpp se puede mantener parte de los expertos en RAM; segun la model card, Q4_K_M sigue siendo una buena eleccion por debajo de 12 GB de VRAM, con menor velocidad.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama (formatos GGUF); el tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-GGUF (este) | ~26B (MoE) | no disponible | GGUF | Apache 2.0 | Multimodal, sin rechazos, modo thinking, v3.1 con menos bucles |
| Inkling 2 Mini (original, thinkingmachines) | ~26B (MoE) | no disponible | no disponible en la informacion | no disponible en la informacion | Modelo base con rechazos y entrenamiento de seguridad |
| Inkling-2-Mini-Unbound (sin GGUF) | ~26B (MoE) | no disponible | pesos completos | Apache 2.0 | Misma modificacion en precision completa, con evaluacion completa en su model card |

No se dispone en la informacion proporcionada de datos de benchmarks ni de contexto para comparar con otras familias de modelos de tamano similar; esa comparacion figura como no disponible.

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas: da respuestas detalladas a peticiones de contenido peligroso o ilegal que el original rechaza, y no tiene entrenamiento de seguridad posterior. No debe desplegarse a usuarios finales sin salvaguardas propias.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad en la informacion disponible; al ser un modelo abliterated y sin RLHF de seguridad, no hay garantia de calibracion.
- Bucles: la v3.1 los reduce pero no los elimina; persiste un 1,7% en prompts reservados y un 13,6% en prompts propensos a bucles. En produccion conviene monitorizar repeticiones y fijar limites de thinking.
- Idiomas y contexto: la model card no especifica idiomas soportados ni longitud de contexto, por lo que no se puede garantizar cobertura multilingue ni planificar ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte explicitamente de que la responsabilidad sobre el contenido generado y su filtrado recae en quien despliega.
- Cuantizaciones agresivas: IQ3_M e IQ2_M son "notablemente lossy" o "lossy" segun el autor; para calidad conviene Q4_K_M o superior.
- Vision opcional: sin el archivo mmproj el modelo solo procesa texto.
- Sesiones de agente: la mejora de bucles de la v3.1 no se observo en sesiones largas de agente (0,0% en ambos casos con n=20), muestra pequena que limita las conclusiones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Modelo base Unbound (pesos completos y evaluacion): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sitio del autor: https://nokeep.ai/?ref=huggingface
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
