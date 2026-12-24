# tommytracx/ThoxEvidence-Run4-Research-Preview

## Resumen

ThoxEvidence-Run4-Research-Preview es un registro de investigacion publico, no un modelo distribuible: el repositorio de Hugging Face (ID `tommytracx/ThoxEvidence-Run4-Research-Preview`, autor `tommytracx`) contiene unicamente documentacion y mediciones agregadas, y marca explicitamente `no-weights`. El artefacto subyacente es un adaptador LoRA de rango 16 entrenado por THOX.ai LLC sobre el modelo base multimodal `google/medgemma-2-E4B-it` (MedGemma 2 E4B instruct), orientado a la extraccion de informacion estructurada en formato PICO (poblacion, intervencion, comparador, desenlace) a partir de extractos de estudios.

El objetivo es asistir en la redaccion de registros PICO revisables por un humano, no sustituir la revision clinica. La adaptacion se realizo sobre 2.598 registros sinteticos con 1.300 pasos de actualizacion en NVIDIA L40S, tasa de aprendizaje 0,0001 y semilla 3491, con 34.881.536 parametros entrenables en el adaptador BF16. Existe ademas una conversion mixta a LiteRT-LM para ejecucion en CPU, que es la variante evaluada como candidata.

La relevancia de la ficha es doble: por un lado documenta un pipeline de adaptacion eficiente (LoRA) sobre un modelo medico; por otro, es un caso poco habitual de publicacion de resultados negativos. La compuerta independiente C1 (validez minima del 98 %) fallo con 154/160 registros validos (96,25 %), de modo que el Run 4 queda marcado como FAIL y no se autoriza el uso clinico ni la distribucion del modelo. Las demas compuertas (C2-C6) pasaron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 16 sobre transformer multimodal `google/medgemma-2-E4B-it` (arquitectura del base: no detallada en la informacion disponible) |
| Parametros totales | No disponible en el repositorio (los pesos no se publican); el adaptador contiene 34.881.536 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Conversion mixed-precision a LiteRT-LM; adaptador BF16; bundle de 8 bits en la version Run 3 |
| Idiomas soportados | Ingles (en) |
| Licencia | `health-ai-developer-foundations` (HAI-DEF), terminos en developers.google.com/health-ai-developer-foundations/terms |
| Formato de pesos | Sin pesos publicados (`no-weights`); el adaptador BF16 y el bundle LiteRT-LM son artefactos privados |

Otros metadatos del repositorio: pipeline `text-generation`, libreria `litert-lm`, tags `thox`, `thoxmd`, `research`, `information-extraction`, `pico`, `engineering-preview`, `no-weights`, `arxiv:2106.09685`, `base_model_relation: adapter`, revision `main` con 0 descargas y 0 likes en el momento de la consulta. Creado y actualizado el 24 de diciembre de 2026.

## Arquitectura y entrenamiento

La aproximacion es una adaptacion parametro-eficiente: un adaptador LoRA de rango 16 (metodo descrito en Hu et al., arXiv:2106.09685) aplicado sobre `google/medgemma-2-E4B-it`. El repositorio no documenta la arquitectura interna del modelo base (dimensiones, numero de capas, mecanismo de atencion o componente multimodal), por lo que no se puede detallar aqui. La relacion entre artefactos es `base_model_relation: adapter`: el adaptador se carga sobre el base y no es un modelo autonomo.

El entrenamiento uso 2.598 registros sinteticos, 1.300 pasos de optimizacion, tasa de aprendizaje 0,0001 y semilla 3491, ejecutado en NVIDIA L40S. El adaptador resultante tiene 34.881.536 parametros entrenables en precision BF16. La conversion a LiteRT-LM es un artefacto independiente con precision mixta destinada a CPU; la documentacion indica que la importacion en Ollama y el rendimiento en hardware objetivo siguen sin verificar. No se menciona RLHF ni DPO, ni composicion detallada del dataset mas alla de que los registros son sinteticos.

La innovacion practica respecto al base es el formato de salida: el modelo redacta un registro estructurado con cuatro campos PICO y se evalua con compuertas especificas de validez de formato, coincidencia exacta de campo, rellenos falsos y omisiones.

## Capacidades

- Extraccion de informacion estructurada: genera registros PICO con poblacion, intervencion, comparador y desenlace principal a partir de extractos de estudios, en formato Markdown.
- Clasificacion de campos nulos: puede dejar campos vacios cuando la fuente no los contiene; la tasa de relleno en nulos esperados medida es 5/126 (3,97 %).
- Generacion de texto en ingles con salida formateada tipo Markdown, verificable por parseo.
- Razonamiento de extraccion de evidencia sobre texto cientifico/medico en ingles.
- Capacidades multimodales del modelo base: no confirmadas en esta adaptacion; la informacion disponible solo describe la tarea de texto PICO.
- Tool calling / function calling: no soportado de forma documentada.
- Comportamiento de agente o razonamiento multi-paso: no documentado.
- Multilingue: solo ingles declarado.
- Modo thinking o capacidades de audio: no documentadas.

## Casos de uso

- Revision sistematica asistida: un revisor introduce el extracto de un estudio y obtiene un borrador PICO que comprueba campo a campo contra la fuente. El diseno de la tarea esta pensado para esta revision humana obligatoria, no para publicacion automatica.
- Cribado preliminar de literatura: procesar en lote abstracts y resumenes para prellenar una tabla de evidencia y priorizar que estudios requieren lectura completa, reduciendo el trabajo manual de extraccion.
- Formacion de revisores: el ejercicio publico en el navegador de thox.ai usa un estudio sintetico fijo y su clave de respuestas para practicar el flujo de revision sin datos de pacientes.
- Investigacion sobre extraccion de informacion medica: banco de pruebas con compuertas reproducibles (validez de formato, coincidencia exacta, rellenos falsos, omisiones) y una particion congelada de 160 registros doblemente etiquetada.
- Validacion de pipelines de adaptacion eficiente: comparar BF16 frente a conversion de precision mixta en LiteRT-LM sobre las mismas metricas; en la informacion disponible, la conversion pierde 1 registro exacto (124 frente a 125 de 160).
- Despliegue en CPU como referencia de evaluacion: el bundle LiteRT-LM sirve para medir degradacion de precision en inferencia sin GPU, aunque la validez de formato queda en 96,25 % y no cumple el umbral predeclarado.
- Integracion en herramientas de revision de fundaciones sanitarias: su licencia HAI-DEF y su enfoque humano-en-el-bucle encajan con flujos internos de calidad, siempre que se acepten las limitaciones de rendimiento documentadas.

## Benchmarks y rendimiento

Evaluacion independiente sobre un conjunto congelado de 160 registros sinteticos, etiquetado doblemente por anotadores independientes:

| Build | Registros validos | Registros exactos | Campos poblados exactos | Campos exactos totales |
|---|---:|---:|---:|---:|
| Run 4 LiteRT-LM CPU | 154/160 | 124/160 | 461/514 | 580/640 |
| Run 4 adaptador BF16 | 154/160 | 125/160 | 462/514 | 580/640 |
| Referencia publica, estricta | 0/160 | 0/160 | 0/514 | 0/640 |
| Run 3 bundle de 8 bits | 153/160 | 72/160 | 402/514 | 513/640 |

Compuertas predeclaradas (las seis eran obligatorias):

| Compuerta | Requisito | Resultado |
|---|---|---|
| C1 Validez | Al menos 98 % validos | FAIL · 154/160 (96,25 %) |
| C2 Conversion | Como maximo 3 puntos por debajo de BF16 en ambas metricas | PASS · 124/160 frente a 125/160 y 461/514 frente a 462/514 |
| C3 Referencia | Superar la referencia tras quitar una cerca Markdown solo a la referencia | PASS · 124/160 frente a 27/160 y 461/514 frente a 369/514 |
| C4 Rellenos falsos | Como maximo 5 % de nulos esperados | PASS · 5/126 (3,97 %) |
| C5 Omisiones | Como maximo 3 % de campos poblados | PASS · 6/514 (1,17 %) |
| C6 Build anterior | Igualar o superar Run 3 en ambas metricas | PASS · 124/160 frente a 72/160 y 461/514 frente a 402/514 |

Holdout separado, medido:

| Evaluacion | Validos | Registros exactos | Campos poblados exactos | Rellenos falsos |
|---|---:|---:|---:|---:|
| Holdout adaptador BF16 | 320/320 | 285/320 | 1110/1146 | 3/134 |
| Subconjunto BF16 | 60/60 | 53/60 | 200/207 | 0/33 |
| Subconjunto emparejado LiteRT-LM CPU | 60/60 | 53/60 | 200/207 | 0/33 |

Distribucion de errores de campo en el holdout BF16: poblacion 6, intervencion 14, comparador 13, desenlace 6. En el Pilot previo (12 registros, conjunto distinto), tanto BF16 como LiteRT coincidieron en 3 de 12 registros, y la documentacion advierte que no sirve para medir mejora sobre el test independiente. Con la compuerta C1 fallida, tres registros validos mas habrian hecho cumplir el umbral, pero la documentacion senala que no se autoriza mas puntuacion del conjunto congelado. No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada: no disponible. Los pesos del adaptador no se publican y MedGemma 2 E4B tiene un numero de parametros totales no detallado en el repositorio; existe una variante cuantizada de 8 bits (Run 3) ejecutable y una conversion LiteRT-LM para CPU.
- GPU de entrenamiento: NVIDIA L40S, segun la documentacion (1.300 pasos sobre 2.598 registros sinteticos).
- Ejecucion en consumer GPU: no confirmada en la informacion disponible.
- Ejecucion en CPU: documentada via LiteRT-LM; es la build candidata de la evaluacion Run 4 (154/160 validos).
- Otros frameworks de despliegue (vLLM, llama.cpp, TGI, Ollama): la importacion en Ollama y el rendimiento en hardware objetivo figuran como no verificados.
- Latencia y throughput: no disponibles. Tampoco se publica tiempo por registro en el lote evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxEvidence Run 4 (adaptador sobre MedGemma 2 E4B) | Adaptador LoRA r16 con 34.881.536 parametros entrenables; totales del base no disponibles | No disponible | Extraccion PICO en ingles | HAI-DEF | Preview de investigacion; sin pesos publicados |
| `google/medgemma-2-E4B-it` | No disponible | No disponible | Modelo base MedGemma 2 E4B instruct | Terminos MedGemma / HAI-DEF | Publico en Hugging Face |
| Referencia publica estricta evaluada en Run 4 | No aplica | No aplica | Referencia de comparacion para PICO | No disponible | 0/160 validos; 27/160 exactos tras ajustar formato |
| Run 3 bundle de 8 bits | No disponible | No disponible | Version cuantizada previa de ThoxEvidence | HAI-DEF | No publicada; 153/160 validos, 72/160 exactos |

No se dispone en la informacion proporcionada de otros modelos comparables de extraccion PICO con datos publicados, ni de cifras para MedGemma 2 E4B que permitan comparar rendimiento en la misma tarea.

## Limitaciones y advertencias

- Resultado FAIL en la compuerta principal de validez: 154/160 registros validos (96,25 %) frente al minimo predeclarado del 98 % (157/160). No hay autorizacion para mas puntuacion del conjunto congelado, para uso clinico ni para distribucion del modelo.
- No hay pesos publicados (`no-weights`): el repositorio es un registro de investigacion; el modelo no se puede ejecutar a partir de Hugging Face.
- Licencia HAI-DEF (Health AI Developer Foundations): restringe y condiciona el uso; es necesario revisar los terminos antes de cualquier aplicacion sanitaria o comercial.
- Rendimiento medido solo sobre datos sinteticos: el conjunto de 160 registros y el holdout de 320 son sinteticos; el Pilot de 12 registros uso ejemplos distintos y no valida generalizacion.
- Tasa de coincidencia exacta modesta: 124/160 en el test independiente y 285/320 en holdout BF16; el campo con mas errores es la intervencion (14 errores en holdout).
- Rellenos falsos y omisiones no nulos: 5/126 (3,97 %) y 6/514 (1,17 %) respectivamente en el test; en holdout 3/134. Cualquier uso exige revision humana de cada campo.
- Idioma: solo ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion propio de los modelos de generacion: el diseno mitiga con revision humana, no lo elimina.
- Restriccion de dependencia: la importacion en Ollama y el rendimiento en hardware objetivo estan sin verificar; la conversion a LiteRT-LM pierde un registro exacto frente a BF16 (124 frente a 125 de 160).
- La Web de thox.ai es una demo de ingenieria con estudio sintetico fijo; no ejecuta ThoxEvidence ni valida rendimiento.
- Google no respalda el proyecto, segun la propia documentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tommytracx/ThoxEvidence-Run4-Research-Preview
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Preview publica de ingenieria: https://www.thox.ai/thoxmd#evidence-review
- Paper de LoRA (Hu et al.): https://arxiv.org/abs/2106.09685
- Paper de anotacion PICO (Nye et al.): https://aclanthology.org/P18-1019/
- Anuncio de version (RELEASE.md), resultados agregados (assets/aggregate-results.csv) y notas de preparacion para Ollama (OLLAMA-PREVIEW.md): referenciados en el repositorio de Hugging Face.
