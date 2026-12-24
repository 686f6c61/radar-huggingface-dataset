# Tileward-Inc/Tileward-Qwen4-35B-A3B-TWX4

## Resumen

Tileward-Qwen4-35B-A3B-TWX4 es una compresion de 4 bits del modelo Qwen4-35B-A3B, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) desarrollado por el equipo Qwen. Tileward-Inc ha aplicado su metodo propietario TWX4 para reducir el peso en disco de 113,65 GB a 36,40 GB (un 68% menos, factor 3,1x), manteniendo un rendimiento en MMLU (5-shot) de 82,3 frente a los 82,4 del original.

El modelo resuelve el problema del coste de almacenamiento y despliegue de modelos MoE de gran tamano: al reducir el peso a 21,8 GiB cargados en GPU (frente a 66,3 GiB del original en una RTX PRO 6000 Blackwell), libera memoria de tarjeta para cache de contexto, permitiendo alojar hasta 6.003.611 tokens en cache frente a 1.624.264 del original. Es relevante ahora porque demuestra que una cuantizacion agresiva a 4 bits puede mantener calidad en tareas de generacion, tool calling y recuperacion de hechos en contextos de hasta 1.040.384 tokens.

La principal advertencia es que los pesos no estan publicados en Hugging Face: el modelo se distribuye bajo peticion, por lo que la ficha describe un modelo de acceso restringido pese a que la licencia declarada del modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4-35B-A3B |
| Parametros totales | 35B (segun la denominacion del modelo base) |
| Parametros activos | A3B (3B activos, segun la denominacion del modelo base) |
| Longitud de contexto | Hasta 1.040.384 tokens evaluados en recuperacion de hechos; ventana maxima nativa no disponible |
| Tipos de cuantizacion | 4 bits (formato propietario TWX4 de Tileward); activaciones de 4 bits en la variante TWFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (la del modelo base Qwen/Qwen4-35B-A3B) |
| Formato de pesos | no disponible (pesos no publicados; el modelo se entrega bajo peticion) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros totales y 3B activos por token. Tileward no reentrena el modelo: aplica su metodo de compresion TWX4 para cuantizar los pesos a 4 bits, obteniendo un artefacto de 36,40 GB en disco frente a los 113,65 GB de la publicacion original de Qwen y los 60,17 GB de la release FP8 oficial de Qwen.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, el proceso de alineamiento (RLHF/DPO) ni sobre innovaciones tecnicas del modelo base. En cuanto al metodo de compresion, la model card reporta metricas de fidelidad: coincidencia del 89,7% en prediccion de siguiente palabra respecto al original, 597 tool calls correctos de 600 con modo thinking activado (frente a 590 del original) y una tasa de hechos inventados del 3,9% frente al 5,0% del original. Tileward indica que su test de hechos inventados no distingue ninguna de sus builds del original.

## Capacidades

- Generacion de texto en modo base (`text-generation`), con soporte de `text-generation-inference`.
- Razonamiento con modo thinking (se reporta tool calling con thinking activado).
- Tool calling / function calling: 597 de 600 llamadas correctas en la evaluacion del autor, frente a 590 del original.
- Recuperacion de hechos ocultos en pasajes largos: 80 de 80 encontrados hasta 1.040.384 tokens.
- Escritura de documentos con control de hechos inventados (3,9% de hechos inventados segun el autor).
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Capacidades de vision, audio o agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con historial extenso: el modelo permite mantener conversaciones multi-turno con hasta 1.040.384 tokens de pasajes evaluados y una cache de 6.003.611 tokens en una sola RTX PRO 6000 Blackwell (90% de la tarjeta), util para agentes de soporte con historial largo y documentos adjuntos.
- Agentes con tool calling en produccion: los 597/600 tool calls correctos con thinking activado lo hacen adecuado para orquestacion de funciones en pipelines automatizados donde la precision de la llamada a herramienta es critica.
- Analisis de documentos largos y extraccion de hechos: el rendimiento de 80/80 hechos ocultos recuperados hasta 1.040.384 tokens permite usarlo en revision de contratos, informes o bases de conocimiento extensas.
- Despliegue en hardware de gama profesional con VRAM limitada: al cargar en 21,8 GiB frente a 66,3 GiB del original, cabe en una sola GPU de 48 GB o incluso en configuraciones de 24 GB con margen para cache, lo que facilita servir el modelo en infraestructura propia.
- Generacion de codigo asistida: el modelo hereda las capacidades de generacion de Qwen4-35B-A3B; no hay benchmarks de codigo en la informacion disponible, por lo que la idoneidad debe validarse en el caso concreto.
- Servicio de inferencia con TGI: la etiqueta `text-generation-inference` indica compatibilidad con el servidor de Hugging Face TGI, facilitando su integracion en despliegues estandarizados con batching y cache de KV gestionada.
- Evaluacion comparativa de tecnicas de cuantizacion: util para equipos de investigacion que quieran medir el impacto de la cuantizacion a 4 bits en tareas de fidelidad y tool calling frente al modelo original.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false` en el model-index):

| Modelo | Tamano en disco | MMLU (5-shot) |
|---|---|---|
| Qwen4-35B-A3B (publicacion original de Qwen) | 113,65 GB | 82,4 |
| Release FP8 de Qwen | 60,17 GB | 82,6 |
| Tileward Qwen4-35B-A3B TWX4 | 36,40 GB | 82,3 |
| Tileward Qwen4-35B-A3B TWHX4 | 45,36 GB | 82,2 |
| Tileward Qwen4-35B-A3B TWFP4 (activaciones 4 bits) | 45,60 GB | 82,0 |

Metricas adicionales frente al original, en una sesion sobre una RTX PRO 6000 Blackwell:

| Metrica | Qwen4-35B-A3B | TWX4 |
|---|---|---|
| Hechos inventados al redactar hechos de un documento (menor es mejor) | 5,0% | 3,9% |
| Tool calls correctos de 600, con thinking activado | 590 | 597 |
| Coincidencia de siguiente palabra con el original | – | 89,7% |
| Hechos ocultos encontrados hasta 1.040.384 tokens | 80 de 80 | 80 de 80 |
| Memoria cargada en la tarjeta | 66,3 GiB | 21,8 GiB |
| Tokens en cache al 90% de la tarjeta | 1.624.264 | 6.003.611 |
| Memoria del servidor | 70,2 GiB | 23,5 GiB |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, tareas de codigo) en la informacion disponible. No hay numeros verificados por terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,8 GiB cargados en GPU segun el autor (frente a 66,3 GiB del original), medido en una RTX PRO 6000 Blackwell.
- Memoria del servidor: 23,5 GiB segun el autor.
- GPU recomendadas: RTX PRO 6000 Blackwell (medicion oficial); por el tamano de carga (21,8 GiB) cabria en GPUs de 24 GB consumer/prosumer como RTX 3090, RTX 4090 o RTX 5090, siempre que se reserve VRAM para cache de contexto; tambien en A100 40 GB, H100 y L40S.
- Cache de contexto: 6.003.611 tokens al 90% de la tarjeta en la RTX PRO 6000 Blackwell, lo que amplia las opciones de contexto largo en comparacion con el original (1.624.264 tokens).
- Opciones de despliegue: `text-generation-inference` (TGI) esta etiquetado en el modelo; no se mencionan vLLM, llama.cpp, Ollama ni otros runners en la informacion disponible. El formato de pesos no esta declarado, por lo que la compatibilidad con cuantizacion GGUF no puede confirmarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Dentro de la familia de builds de Tileward sobre el mismo modelo base:

| Modelo | Tamano en disco | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 113,65 GB | 82,4 | Apache-2.0 | Publicado en Hugging Face |
| Qwen4-35B-A3B FP8 | 60,17 GB | 82,6 | Apache-2.0 | Publicado por Qwen |
| Tileward TWX4 | 36,40 GB | 82,3 | Apache-2.0 (base) | Bajo peticion |
| Tileward TWHX4 | 45,36 GB | 82,2 | Apache-2.0 (base) | Bajo peticion |
| Tileward TWFP4 | 45,60 GB | 82,0 | Apache-2.0 (base) | Bajo peticion |

No se han proporcionado comparativas con modelos de otros proveedores (Llama, Mistral, DeepSeek) en la informacion disponible.

## Limitaciones y advertencias

- Los pesos no estan publicados en Hugging Face: el modelo se distribuye solo bajo peticion mediante una reserva de 30 minutos con un ingeniero de Tileward. No es descargable ni desplegable autonomamente sin acuerdo previo.
- Formato de pesos no disponible: al no publicarse los pesos, no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama ni GGUF.
- Los unicos benchmarks provienen del autor (MMLU 5-shot, 82,3) y estan marcados como no verificados en el model-index. Las metricas de tool calling, hechos ocultos y fidelidad de siguiente palabra tambien son autoinformadas.
- No hay datos sobre idiomas soportados ni sesgos conocidos.
- La licencia declarada es Apache-2.0, heredada del modelo base; no obstante, el metodo de compresion y las condiciones de acceso pueden estar sujetas a los terminos de servicio de Tileward, no detallados.
- La cuantizacion a 4 bits introduce una desviacion del 10,3% en coincidencia de siguiente palabra respecto al original, que puede afectar a tareas no evaluadas.
- Riesgo de alucinacion: el autor reporta un 3,9% de hechos inventados al redactar hechos de un documento; sigue siendo un modelo generativo sujeto a alucinaciones en contextos no cubiertos por su conjunto de evaluacion.
- La ventana de contexto evaluada (1.040.384 tokens) se refiere a una prueba de recuperacion de hechos ocultos, no a una garantia de calidad de razonamiento en ventanas maximas.
- Propietario del metodo TWX4: la reproducibilidad de los resultados depende de que el autor facilite pesos y configuracion.

## Enlaces

- [Tileward-Inc/Tileward-Qwen4-35B-A3B-TWX4 en Hugging Face](https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWX4)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Licencia del modelo base (Apache-2.0)](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE)
- [Research: We shrank Qwen4-35B-A3B by 68%, level with the original on MMLU](https://tileward.com/research/a-smaller-qwen4-35b-a3b/)
- [Tileward Qwen4-35B-A3B TWX4 en la model library](https://tileward.com/model-library/#model-qwen435ba3btwx4)
- [Todos los estudios de Tileward](https://tileward.com/research/)
- [Tileward Qwen4-35B-A3B TWHX4](https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWHX4)
- [Tileward Qwen4-35B-A3B TWFP4](https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWFP4)
- [Solicitud de acceso: reservar 30 minutos con un ingeniero](https://calendar.app.google/hg2DzFTxKJgwFWm19)
