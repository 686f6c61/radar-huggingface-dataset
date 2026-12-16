# sreenathmenon/Two-Worlds-Qwen3.5-4B

## Resumen

Two-Worlds-Qwen3.5-4B es un adaptador LoRA publicado por sreenathmenon sobre el modelo base Qwen/Qwen3.5-4B, entrenado con la plataforma Adaption AutoScientist. No es un modelo generalista: es un especialista ("Specialist C") diseñado para traducir fragmentos en inglés y afirmaciones de borrador en problemas aritméticos tipados sobre tasas, porcentajes, puntos porcentuales y solapamientos, con el objetivo de detectar si una afirmación estadística está respaldada por los datos o si solo lo está por dos tasas sin denominadores.

El problema que aborda es concreto: una tasa que sube del 20 % al 30 % puede significar que más personas volvieron (20 de 100 frente a 30 de 100) o que menos volvieron (200 de 1.000 frente a 30 de 100). El adaptador extrae los campos necesarios para que un verificador aritmético externo decida y construya poblaciones hipotéticas cuando ambas lecturas son posibles.

Es relevante ahora porque muestra un patrón de uso de modelos pequeños (4B) como extractores de estructura para verificación factual, delegando la aritmética a un checker determinista, con resultados medidos en conjuntos de evaluación propios y en tablas públicas de la BLS. El repositorio ocupa 0,3 GB y se distribuye como adaptador PEFT en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA (rango 64, alpha 128, dropout 0,05) |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 4B; el repo ocupa 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; se menciona una "version local de cuatro bits" usada en las comprobaciones aritmeticas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA con nombres de tensor originales de Adaption) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer decoder-only, mediante LoRA con rango 64, alpha 128, dropout 0,05, tres epocas, tasa de aprendizaje 0,0001, scheduler coseno y 6 % de warmup. El entrenamiento se ejecuto con AutoScientist de Adaption en una unica H100. El checkpoint conserva los nombres de clave exportados, por lo que la model card insiste en usar el loader incluido en el repositorio en lugar de cargarlo como un adaptador PEFT estandar.

Los datos de entrenamiento son 1.069 ejemplos unicos de traduccion seleccionados de la particion de entrenamiento original, con las respuestas estructuradas verificadas contra una implementacion independiente. Cada pregunta trata sobre recuentos, porcentajes, puntos porcentuales o solapamientos. Adaption Adaptive Data ejecuto verificacion con checklist sin expansion y se retuvieron ambas columnas originales. No se menciona RLHF ni DPO; el proceso descrito es supervised fine-tuning.

La innovacion tecnica no esta en la arquitectura sino en el diseno del flujo: el modelo no calcula la respuesta final, sino que rellena campos tipados que un verificador aritmetico comun consume para emitir veredictos, construir pares de contraejemplos en preguntas ambiguas y rutear lecturas inutilizables a revision humana o a una segunda interpretacion de otro modelo.

## Capacidades

- Extraccion estructurada de campos numericos (recuentos, tasas, porcentajes, puntos porcentuales, solapamientos) a partir de texto en ingles.
- Traduccion de una afirmacion de borrador y un extracto en un problema aritmetico tipado.
- Generacion de programas completos que un checker externo puede ejecutar para validar o refutar una afirmacion.
- Deteccion de ambiguedad cuando solo se dispone de dos tasas sin denominadores, habilitando la construccion de poblaciones hipoteticas.
- Rechazo de aprobaciones no probadas: en el test de 2023-24 no aprobo falsamente ninguna de las 34 afirmaciones no probadas o contradichas, frente a 8 y 9 de los controles.
- Integracion con tool calling mediante el checker aritmetico suministrado (el modelo aporta los campos, el checker aporta la aritmetica).
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificacion de notas de prensa y borradores editoriales: el adaptador convierte una frase como "la tasa de retorno subio del 20 % al 30 %" en un problema tipado; el checker comprueba si el texto aporta dos recuentos o solo dos tasas y avisa al editor de que falta el denominador.
- Revision de informes estadisticos internos: en un pipeline de publicacion, el modelo se ejecuta sobre cada afirmacion cuantitativa y las que no superan la verificacion se marcan para revision, reduciendo el riesgo de publicar comparaciones enganosas.
- Auditoria de tablas publicas: en las pruebas con BLS Table 5 (2021-22 y 2023-24) el sistema respondio 51 de 51 decisiones correctas con reintento y revision de campos, lo que lo hace adecuado para comprobar afirmaciones construidas a partir de tasas publicadas.
- Control de calidad en fact-checking automatizado: con 0 falsas aprobaciones sobre 34 afirmaciones no probadas o contradichas en el conjunto 2023-24, sirve como primera capa antes de la revision humana.
- Generacion de contraejemplos para formacion: el checker construyo 60 pares validos de contraejemplos en preguntas ambiguas, utiles para entrenar o evaluar a otros verificadores.
- Extraccion de campos para analitica de datos: sobre 36 preguntas construidas a partir de tasas publicadas, el especialista extrajo todos los campos en 26 y respondio correctamente 32, frente a 21 y 11 de los controles, lo que lo hace util como extractor previo a un motor de calculo.
- Evaluacion de robustez ante cambios de denominador: en 12 historias nuevas donde solo se cambiaban los denominadores, resolvio las nueve historias completas; util para test de regresion de sistemas de reporting.

## Benchmarks y rendimiento

Los datos provienen de evaluaciones propias del autor, no de benchmarks estandar. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

| Evaluacion | Two-Worlds (Specialist C) | Base con prompt | Base sin prompt | Notas |
|---|---|---|---|---|
| Holdout sintetico de 204 preguntas (4 bits) | 200 programas completos; 200 veredictos correctos; 0 falsas aprobaciones; 60/60 triples completos | No disponible | No disponible | 4 controles de tasa cero devolvieron numero en el campo count, contados como error |
| 120 comparaciones con signo | 50 veredictos correctos y 48 programas invalidos antes de cambiar el operador; 71 tras una comprobacion de lenguaje separada | No disponible | No disponible | Requiere ruteo a revision |
| 100 preguntas de recuento basadas en tasas publicadas | 96 programas exactos | No disponible | No disponible | Subconjunto distinto |
| 48 afirmaciones de tabla (misma base MLX) | 48 programas exactos y 48 decisiones correctas | 45 correctas | 17 correctas | El base con prompt logro 48/48 en una ejecucion previa en otro acelerador |
| 36 preguntas de tasas publicadas | 32 correctas; campos extraidos en 26/36 | 21 correctas | 11 correctas | |
| 12 historias nuevas con cambio de denominadores | 9 historias completas; 8/10 excluyendo dos con pares numericos vistos en entrenamiento | 0 completas | 0 completas | |
| BLS Table 5 2021-22 (51 casos) | 38/51 con checker comun; 50 propuestas con prueba valida tras revision retrospectiva | 14 | 0 | Prompts sin totales |
| BLS 2023-24 (51 casos, 17 por veredicto) | 42/51 correctas en primera pasada; 9 fallos de validacion; 40/42 coinciden en todos los campos; 0 falsas aprobaciones de 34 no probadas | 24 correctas; 8 falsas aprobaciones | 14 correctas; 9 falsas aprobaciones | 4 soportadas inutilizables |
| Diagnostico con reintento y revision de campos (51 casos BLS) | 51 decisiones correctas y 51 interpretaciones exactas; 9 reintentos | 28 decisiones y 14 interpretaciones exactas | 24 decisiones y 17 interpretaciones exactas | 9 comprobaciones de comparacion cambiaron una lectura |

La model card indica que el grafico de plataforma muestra 77 % adaptado frente a 23 % base, pero advierte explicitamente de que es una medida de preferencia head-to-head y no una tasa de acierto ni un ranking.

## Requisitos de hardware

- El adaptador ocupa 0,3 GB; el modelo base Qwen3.5-4B debe cargarse aparte.
- VRAM estimada: no disponible de forma explicita. Para un modelo de 4B, la cuantizacion de 4 bits mencionada en la model card apunta a un rango de 3-4 GB de pesos, mas overhead de contexto y del adaptador.
- GPU recomendadas: el entrenamiento se realizo en una H100. Para inferencia, un modelo de 4B en 4 bits cabe en GPU de consumo con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4070, RTX 4090), aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: la model card exige usar el loader incluido en el repositorio y ejecutar los comandos dentro del directorio descargado con `hf download sreenathmenon/Two-Worlds-Qwen3.5-4B --local-dir two-worlds-model`. Se menciona una ejecucion con base MLX, lo que sugiere soporte en Apple Silicon. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros adaptadores especializados en verificacion numerica. Los unicos controles documentados son el propio modelo base Qwen3.5-4B con y sin prompt, y un adaptador Colab entrenado de forma independiente que la model card menciona pero cuyos resultados no se detallan.

| Modelo | Parametros | Contexto | Rendimiento en tareas del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Two-Worlds-Qwen3.5-4B | Adaptador LoRA sobre base 4B | No disponible | 51/51 decisiones correctas en el diagnostico BLS con reintento | Apache-2.0 | Hugging Face, repo de 0,3 GB |
| Qwen3.5-4B con prompt de tres ejemplos | 4B | No disponible | 28/51 decisiones y 14/51 interpretaciones exactas | No disponible en esta ficha | Modelo base |
| Qwen3.5-4B sin prompt | 4B | No disponible | 24/51 decisiones y 17/51 interpretaciones exactas | No disponible en esta ficha | Modelo base |

## Limitaciones y advertencias

- Es un adaptador especializado: no debe esperarse rendimiento generalista en generacion de texto, codigo o conversacion.
- Solo soporta ingles.
- El checkpoint conserva los nombres de tensor originales de Adaption; cargarlo como adaptador PEFT estandar puede fallar. La model card exige el loader incluido.
- Las cifras de la model card provienen de evaluaciones internas sobre un unico tipo de afirmacion y reutilizan entradas de evaluacion anteriores en algunos conjuntos; no equivalen a benchmarks independientes.
- El 77 % frente a 23 % de la plataforma es una preferencia head-to-head, no una precision, y no debe combinarse con puntuaciones del auditor original ni del adaptador Colab.
- En el holdout de 204 preguntas, los cuatro controles de tasa cero devolvieron un numero en el campo count que debia ser null y se contaron como errores.
- En las comparaciones con signo, antes de corregir el operador solo 50 de 120 veredictos fueron correctos y 48 programas invalidos; el sistema necesita ruteo a revision y una segunda interpretacion.
- En el conjunto BLS 2023-24, 9 de 51 salidas fallaron la validacion y 4 afirmaciones soportadas resultaron inutilizables.
- Las pruebas asumen que las tasas mostradas son exactas; la incertidumbre de muestreo y la exactitud de la fuente son cuestiones separadas que el modelo no evalua.
- Licencia Apache-2.0: permite uso comercial, pero la licencia del modelo base Qwen3.5-4B debe verificarse por separado antes de produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/sreenathmenon/Two-Worlds-Qwen3.5-4B
- Investigacion interactiva: https://sreenathmmenon.github.io/two-worlds/
- Codigo fuente, puntuaciones y respuestas crudas: https://github.com/sreenathmmenon/two-worlds
- Ejemplos de entrenamiento: https://github.com/sreenathmmenon/two-worlds/blob/main/newsroom/Two-Worlds-Translator.csv
- BLS Table 5, 2021-22: https://www.bls.gov/news.release/archives/union2_01192023.htm
- BLS Table 5, 2023-24: https://www.bls.gov/news.release/archives/union2_01282025.htm
