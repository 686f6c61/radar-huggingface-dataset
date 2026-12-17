# TheHuggerFacer/AranLogit

## Resumen

AranLogit es un modelo publicado por TheHuggerFacer en Hugging Face, orientado a la clasificación de opciones multiples y al pronostico en mercados de prediccion. Recibe una pregunta, el estado de la evidencia disponible en el momento del pronostico, una regla de resolucion y una lista de entre 2 y 16 resultados mutuamente excluyentes; devuelve una opcion seleccionada y una puntuacion para cada resultado en el orden original.

El modelo se distribuye con codigo de inferencia personalizado (`modeling_aranlogit.py`) y requiere `transformers==5.5.4` con `trust_remote_code=True`. Los metadatos del Hub indican 7.981.939.473 parametros y un repositorio de 16,2 GB en formato safetensors. La model card reporta un 159/320 (49,69 %) en cinco paneles de validacion con la configuracion por defecto de cinco pasos, y documenta de forma explicita una sensibilidad alta al orden de las opciones en auditorias de barajado.

Su relevancia actual reside en que aborda una tarea poco cubierta por los LLM generativos convencionales, como es el ranking calibrado de resultados discretos en mercados de prediccion, y lo hace publicando auditorias de robustez al reordenamiento de opciones, algo poco habitual en este tipo de publicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de transformers con codigo personalizado, tarea multiple-choice) |
| Parametros totales | 7.981.939.473 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo usa `dtype="auto"` y bf16 en CUDA) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | transformers (requiere `transformers==5.5.4`) |
| Pipeline | multiple-choice |
| Tamano del repositorio | 16,2 GB |
| Descargas / likes | 34 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-14 / 2026-12-14 |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones) ni sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento. La model card no detalla ninguno de estos aspectos.

La innovacion tecnica destacable que si se documenta es el procedimiento de inferencia: el metodo `predict` admite un parametro `steps` (por defecto 5), un parametro `starts` (por defecto 5), un valor de `guidance` (7) y un `readout` configurable (`mean` por defecto, o `candidate` para el modo de un paso). Las puntuaciones devueltas no estan calibradas y el indice es base cero. Tambien se menciona una "arquitectura privada" usada como comparacion interna que no esta disponible en esta publicacion.

## Capacidades

- Ranking de entre 2 y 16 resultados mutuamente excluyentes para una pregunta dada.
- Clasificacion de opcion multiple (`AutoModelForMultipleChoice`) con salida de indice y puntuaciones por opcion.
- Pronostico basado en evidencia textual: acepta un campo `state` con la informacion disponible en el momento del pronostico y una regla de resolucion.
- Soporte de modo de inferencia configurable: cinco pasos con cinco arranques (por defecto) o un paso con lectura de candidato.
- Control de semilla (`seed`) para reproducibilidad de los muestreos aleatorios.
- Procesamiento exclusivamente en ingles.
- No se documentan capacidades de generacion libre de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso en sentido generico.

## Casos de uso

- Pronostico en mercados de prediccion: el modelo recibe la pregunta, el estado de la evidencia y las opciones (por ejemplo, meses de apertura de una estacion) y devuelve la opcion mas probable junto con puntuaciones por resultado; encaja en flujos donde ya existe una lista cerrada de resultados resolubles.
- Clasificacion de opcion multiple en encuestas y evaluaciones: con 2 a 16 alternativas mutuamente excluyentes, puede usarse para asignar una respuesta unica a items de test o cuestionarios cerrados en ingles.
- Priorizacion de escenarios en analisis de riesgo: dado un conjunto de escenarios discretos y la evidencia disponible, ordena los escenarios por puntuacion, util como capa de triaje previa a revision humana.
- Auditoria de robustez de sistemas de pronostico: las utilidades de barajado documentadas en la model card permiten evaluar si un pipeline de decision cambia de respuesta al reordenar las opciones, lo que sirve para validar sistemas de ranking en produccion.
- Investigacion sobre sesgo posicional: el modelo y su codigo permiten reproducir experimentos de sensibilidad al orden de las opciones, un fenomeno relevante en modelos de clasificacion con listas.
- Evaluacion comparativa de modelos de pronostico: la model card incluye protocolos de comparacion frente a LogitCast con preguntas identicas y reasignacion de letras, reutilizables como banco de pruebas para otros modelos de la misma tarea.
- Filtrado de candidatos en pipelines de decision: al devolver una puntuacion por opcion, puede integrarse como etapa de scoring en un sistema mayor que combine varias senales antes de emitir una decision final.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (columnas regulares corresponden al modelo descargable; la arquitectura privada no esta disponible en esta publicacion):

| Panel | Regular 5 pasos (por defecto) | Regular 1 paso | Arquitectura privada |
|---|---:|---:|---:|
| Binario sin precios | 38/64 (59,38 %) | 38/64 (59,38 %) | 39/64 (60,94 %) |
| Binario con precios | 42/64 (65,62 %) | 37/64 (57,81 %) | 41/64 (64,06 %) |
| Opcion multiple sin precios | 24/64 (37,50 %) | 26/64 (40,62 %) | 24/64 (37,50 %) |
| Opcion multiple con precios | 30/64 (46,88 %) | 28/64 (43,75 %) | 29/64 (45,31 %) |
| OpenForesight | 25/64 (39,06 %) | 23/64 (35,94 %) | 28/64 (43,75 %) |
| Todos los paneles | 159/320 (49,69 %) | 152/320 (47,50 %) | 161/320 (50,31 %) |

Auditoria de barajado con 192 preguntas de 188 eventos (dos ordenes barajados por pregunta):

| Modelo | Orden original | Barajado 1 | Barajado 2 | Media barajada | Cambio de eleccion |
|---|---:|---:|---:|---:|---:|
| Regular 5 pasos | 15,62 % | 14,58 % | 14,06 % | 14,32 % | 79,69 % |
| Regular 1 paso | 13,54 % | 20,31 % | 22,92 % | 21,61 % | 68,23 % |
| Arquitectura privada | 17,71 % | 14,06 % | 14,06 % | 14,06 % | 79,95 % |
| LogitCast | 26,04 % | 21,35 % | 20,31 % | 20,83 % | 62,76 % |

Muestras ampliadas de validacion (tres barajados por pregunta, 256 preguntas por muestra):

| Muestra | Modelo | Orden original | Media barajada | Cambio de eleccion |
|---|---|---:|---:|---:|
| Mezcla amplia (61 preguntas de temperatura) | Regular 5 pasos | 30,86 % | 27,73 % | 57,55 % |
| Mezcla amplia | Regular 1 paso | 33,20 % | 34,64 % | 38,67 % |
| Mezcla amplia | Arquitectura privada | 31,25 % | 29,17 % | 56,38 % |
| Mezcla amplia | LogitCast | 39,45 % | 35,81 % | 33,98 % |
| Mezcla con muchas preguntas de temperatura (183) | Regular 5 pasos | 17,19 % | 13,67 % | 82,55 % |
| Mezcla con muchas preguntas de temperatura | Regular 1 paso | 17,58 % | 20,83 % | 65,10 % |
| Mezcla con muchas preguntas de temperatura | Arquitectura privada | 17,97 % | 14,32 % | 81,38 % |
| Mezcla con muchas preguntas de temperatura | LogitCast | 28,52 % | 19,27 % | 60,68 % |

La model card indica que un checkpoint anterior alcanzo 166/320 (51,88 %) con la configuracion de un paso. Los intervalos bootstrap del 95 % pareados para las diferencias frente a LogitCast en opciones reordenadas incluyen cero (−5,47 a +3,26 y −2,34 a +5,47 puntos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 7,98 mil millones de parametros, en bf16 los pesos ocupan aproximadamente 16 GB, lo que exige GPU de gama alta o cuantizacion; no se documentan recetas de cuantizacion.
- GPU recomendadas: no se especifican. El ejemplo de la model card usa `torch.cuda.is_available()` y bf16 cuando esta soportado, lo que apunta a GPU con soporte bf16 (A100, H100, RTX 4090 o similares).
- Encaje en GPU de consumo: no confirmado; por tamano de pesos, en bf16 no cabe en GPU de consumo de 16 GB o menos sin cuantizacion, y no se publican pesos cuantizados.
- Opciones de despliegue: la model card solo documenta `transformers==5.5.4` con `trust_remote_code=True` y `AutoModelForMultipleChoice`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AranLogit (regular, 5 pasos) | 7.981.939.473 | No disponible | 159/320 (49,69 %) en validacion; 15,62 % en auditoria de 192 preguntas | No disponible | Hugging Face, con codigo personalizado |
| AranLogit (regular, 1 paso) | 7.981.939.473 | No disponible | 152/320 (47,50 %) en validacion; 13,54 % en auditoria de 192 preguntas | No disponible | Hugging Face, con codigo personalizado |
| LogitCast (kutaytire01) | No disponible | No disponible | 26,04 % en auditoria de 192 preguntas; 39,45 % en mezcla amplia | No disponible | Hugging Face (revision 7cef5303) |
| Arquitectura privada de AranLogit | No disponible | No disponible | 161/320 (50,31 %) en validacion; 17,71 % en auditoria de 192 preguntas | No disponible | No disponible en esta publicacion |

## Limitaciones y advertencias

- Sensibilidad al orden de las opciones: en la auditoria de 192 preguntas, cambiar el orden modifico la respuesta por defecto en 306 de 384 comparaciones (79,69 % en la configuracion de cinco pasos). La propia model card advierte de que el ranking puede cambiar con el orden.
- Puntuaciones sin calibrar: la model card indica explicitamente que las puntuaciones no estan calibradas, por lo que no deben interpretarse como probabilidades.
- Paneles de validacion pequenos (64 preguntas por panel) que ademas informaron la seleccion del modelo, con riesgo de sobreajuste a la seleccion.
- El rendimiento en opcion multiple sin precios es bajo (37,50 % en la configuracion por defecto).
- Solo ingles: el modelo esta limitado a `en` y no se documenta soporte multilingue.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Requiere `trust_remote_code=True` y codigo de inferencia personalizado (`modeling_aranlogit.py`); la model card recomienda revisar el codigo y fijar el mismo commit como `revision` en ambos loaders en produccion.
- Dependencia de una version concreta de la libreria (`transformers==5.5.4`), lo que puede complicar la integracion en entornos con otras versiones.
- No se documentan riesgos de alucinacion, sesgos conocidos ni limitaciones de contexto mas alla de lo indicado; no hay informacion disponible al respecto.
- La arquitectura privada mencionada en las comparativas no esta disponible, por lo que sus cifras no son reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/TheHuggerFacer/AranLogit
- Codigo de inferencia personalizado: https://huggingface.co/TheHuggerFacer/AranLogit/blob/main/modeling_aranlogit.py
- Modelo comparado LogitCast: https://huggingface.co/kutaytire01/LogitCast/tree/7cef53034fef731d5224798aa357a84334be15e7
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
