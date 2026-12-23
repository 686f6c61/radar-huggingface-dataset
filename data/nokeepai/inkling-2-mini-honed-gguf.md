# nokeepai/Inkling-2-Mini-Honed-GGUF

## Resumen

Inkling-2-Mini-Honed-GGUF es la version cuantizada en formato GGUF de Inkling-2-Mini-Prime v1.1, un modelo multimodal de razonamiento desarrollado por nokeepai como adaptacion del modelo abierto Inkling 2 Mini de Thinking Machines Lab. El modelo acepta texto e imagenes (pipeline image-text-to-text) y emplea un modo de razonamiento interno antes de responder, con el objetivo de reducir el exceso de "pensamiento" y los bucles en tareas de varios pasos. Su relevancia actual radica en que permite ejecutar en hardware de consumo un modelo de aproximadamente 26.000 millones de parametros mediante cuantizacion GGUF y llama.cpp.

La arquitectura es de mezcla de expertos (MoE), segun indica la propia model card al explicar que solo parte del modelo se activa por token. El repositorio ofrece multiples niveles de cuantizacion (desde BF16 de 52,23 GB hasta IQ2_M de 11,16 GB) y un proyector de vision independiente en formato `mmproj`. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer multimodal (texto e imagen) |
| Parametros totales | 26.070.385.152 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ3_M, IQ2_M; proyector de vision en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Ollama) |

## Arquitectura y entrenamiento

Inkling-2-Mini-Prime parte de Inkling 2 Mini, un modelo de pesos abiertos de Thinking Machines Lab que procesa texto e imagenes y razona internamente antes de contestar. Sobre ese modelo base, nokeepai aplica el denominado "Prime add-on": un conjunto reducido de cambios de pesos en forma de adaptador LoRA entrenado unicamente con tareas inocuas, cuyo proposito es acortar el razonamiento y hacerlo mas decisivo. La v1.1 entrena ese adaptador 20 pasos adicionales para reducir los bucles de repeticion observados en v1.0, tanto en el razonamiento como en la llamada repetida a herramientas con los mismos argumentos.

La model card reporta que la tasa de bucles en prompts no vistos, a temperatura recomendada de 0,6 y sobre los pesos de precision completa, baja del 1,6 % [0,8, 2,9] en v1.0 al 0,8 % [0,3, 1,8] en v1.1, con una diferencia pareada de -0,8 puntos [-1,9, +0,2]. Los archivos GGUF no cambian el modelo en si: la correccion de bucles proviene del adaptador, no del nivel de cuantizacion. La lectura de imagenes se realiza mediante un proyector de vision separado (`mmproj`), que no fue modificado por el add-on y corresponde al modelo original.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento interno (etiquetas think).
- Procesamiento de imagenes junto con texto (image-text-to-text) mediante el proyector de vision.
- Generacion y depuracion de codigo; en depuracion de varios pasos escribe codigo en lugar de solo describirlo.
- Soporte de llamada a herramientas (tool calling), orientado a agentes y sesiones multiturno.
- Razonamiento de varios pasos con menor tendencia a bucles que la version v1.0.
- Capacidades multilingues: no disponible.
- Modo de vision: si, con archivos `mmproj` opcionales (solo necesarios si se envian imagenes).

## Casos de uso

- Depuracion de codigo en agentes: el modelo puede inspeccionar un error, escribir codigo correctivo y ejecutar llamadas a herramientas en varios pasos, con menos bucles repetitivos que v1.0, lo que reduce el consumo de contexto en sesiones largas.
- Asistentes de programacion locales: al ejecutarse con llama.cpp o LM Studio en una GPU de 16 a 24 GB (Q4_K_M, 17,78 GB), permite autocompletado y generacion de codigo sin enviar datos a la nube.
- Analisis de capturas y diagramas: con el proyector `mmproj-Inkling-2-Mini-Q8_0.gguf` puede interpretar imagenes junto a texto, por ejemplo para explicar errores mostrados en pantallas o revisar diagramas de arquitectura.
- Automatizacion de atencion al cliente: gestiona conversaciones multiturno con llamada a herramientas para consultar sistemas internos, aunque la longitud de contexto no esta documentada y debe verificarse antes de desplegar.
- Revision de documentos con imagenes: extraccion y resumen de informacion de PDF escaneados o capturas combinando entrada visual y textual.
- Prototipado de agentes en estaciones de trabajo: el reparto de expertos en RAM del sistema mediante `--n-cpu-moe N` permite ejecutar el modelo en equipos sin VRAM suficiente, a costa de mayor latencia.
- Investigacion sobre razonamiento eficiente: la comparativa v1.0 frente a v1.1 con intervalos de confianza publicada por el autor sirve para estudiar la reduccion de bucles en modelos de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la tasa de bucles: 1,6 % [0,8, 2,9] en v1.0 frente a 0,8 % [0,3, 1,8] en v1.1, a temperatura 0,6 y sobre pesos de precision completa.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamano del archivo mas unos pocos GB para la conversacion.
- BF16 (52,23 GB): solo para crear cuantizaciones propias; demasiado grande para la mayoria de equipos.
- Q8_0 (27,82 GB): 32 GB o mas de VRAM o abundante RAM del sistema; casi sin perdida.
- Q6_K (23,64 GB) y Q5_K_M (20,14 GB): 24 a 32 GB de VRAM.
- Q4_K_M (17,78 GB): opcion recomendada para 16 a 24 GB de VRAM.
- IQ3_M (13,26 GB): 12 a 16 GB de VRAM, con perdida notable.
- IQ2_M (11,16 GB): menos de 12 GB de VRAM, con perdida.
- Proyector de vision: `mmproj-Inkling-2-Mini-Q8_0.gguf` (recomendado) o `mmproj-Inkling-2-Mini-BF16.gguf`; innecesario si solo se usa texto.
- Si no cabe en VRAM: llama.cpp puede mantener parte de los expertos en RAM del sistema con `--n-cpu-moe N`, con mayor latencia.
- Despliegue: llama.cpp (build con soporte de Inkling 2 que incluya la correccion de bucles del PR #32704; el autor uso el commit `19bc41dbb`, y las releases etiquetadas hasta b12608 no la incluyen), LM Studio y Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Honed-GGUF (este) | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF en Hugging Face | Version cuantizada del Prime v1.1, con vision y razonamiento |
| nokeepai/Inkling-2-Mini-Prime | no disponible | no disponible | Apache 2.0 | Pesos completos en Hugging Face | Modelo base del que derivan estos GGUF |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | no disponible | Hugging Face | Variante sin censura con el mismo add-on Prime |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Pesos abiertos en Hugging Face | Modelo original de Thinking Machines Lab |

## Limitaciones y advertencias

- El modelo no esta descensurado: rechaza peticiones con una frecuencia similar a la del original, y la v1.1 es ligeramente mas cauta que la v1.0 en solicitudes sensibles.
- Los bucles se reducen pero no desaparecen: la tasa pasa de 1,6 % a 0,8 % en prompts no vistos, por lo que en produccion conviene limitar el numero de pasos y de llamadas a herramientas.
- Las cuantizaciones IQ3_M e IQ2_M introducen perdida de calidad apreciable; para uso serio se recomienda Q4_K_M o superior.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o benchmarks que lo cuantifiquen.
- Longitud de contexto e idiomas soportados no documentados en la informacion disponible.
- Requiere una build de llama.cpp con soporte de Inkling 2 y la correccion del PR #32704; las releases etiquetadas hasta b12608 no la incluyen.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Thinking Machines Lab.
- El repositorio ocupa 499,1 GB por incluir todas las cuantizaciones; descargar solo los archivos necesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Honed-GGUF
- Modelo base Prime: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Variante sin censura: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Archivos v1.0 (tag): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF/tree/v1.0
- API de nokeep: https://nokeep.ai/api?ref=hf-prime
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
