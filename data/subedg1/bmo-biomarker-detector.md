# subedg1/bmo-biomarker-detector

## Resumen

BMO biomarker detector es un clasificador de texto binario desarrollado por el usuario de Hugging Face subedg1 para el UNLV Clinical Trial Observatory (CTO). Su tarea es determinar si una medida de resultado (outcome measure) o una línea de criterio de elegibilidad registrada en ClinicalTrials.gov describe un biomarcador, en el contexto de ensayos clínicos de enfermedad de Alzheimer. Se utiliza como primera pasada de triaje en los informes anuales del Biomarker Observatory (BMO) del CTO, de modo que un experto solo revisa las líneas marcadas por el modelo en lugar de todas las registradas.

El modelo parte de BiomedBERT-large (Microsoft, preentrenado sobre PubMed) y se ha ajustado (fine-tuning) con 1.559 medidas de resultado y 5.987 líneas de criterios de elegibilidad anotadas por expertos del CTO, añadiendo una pequeña capa de clasificación sobre el token `[CLS]`. Con 335 millones de parámetros, se ejecuta en CPU sin GPU (aproximadamente 0,7 segundos por medida en un núcleo). Su relevancia radica en que, según la model card, en los ensayos más recientes seis de los siete modelos comerciales evaluados fallaron aproximadamente el doble de biomarcadores en medidas de resultado que este clasificador especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT large) con capa de clasificación sobre `[CLS]` |
| Parametros totales | 335.143.938 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 2,7 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `microsoft/BiomedNLP-BiomedBERT-large-uncased-abstract`, un encoder BERT large preentrenado por Microsoft sobre literatura biomédica de PubMed. Sobre la representación del token `[CLS]` se añade una capa de clasificación binaria que distingue entre "Biomarker" y "No biomarker". El texto de entrada se pasa a minúsculas y se limpia siguiendo el mismo procedimiento que los datos de entrenamiento.

Los datos de entrenamiento proceden de ClinicalTrials.gov y fueron anotados por expertos del CTO. Para medidas de resultado se usaron 1.900 medidas de 234 ensayos intervencionistas de Alzheimer (564 biomarcadores, 29,7%), divididas por ensayo: 1.559 medidas de 187 ensayos para entrenamiento y 341 de 47 ensayos reservadas para test. Para criterios de elegibilidad se usaron 5.987 líneas (373 biomarcadores, 6,2%) de 268 ensayos adicionales anotados en 2026; se excluyeron 35 líneas sobre concentraciones de fármaco o anticuerpos antidroga porque las anotaciones más recientes las definen de forma distinta. Bajo la definición del conjunto de datos, las medidas de concentración de fármaco (farmacocinéticas) y de anticuerpos antidroga cuentan como biomarcadores. Los datos anotados no se han publicado; el texto de los ensayos sí es público en ClinicalTrials.gov. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Clasificación binaria de texto: decide si una medida de resultado o una línea de criterio de elegibilidad describe un biomarcador, devolviendo etiqueta y probabilidad (umbral de 0,5).
- Procesamiento de texto biomédico en inglés procedente de registros de ensayos clínicos.
- Ejecución en CPU sin GPU, con un coste aproximado de 0,7 segundos por medida en un núcleo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No es un modelo generativo: no produce texto ni explica qué biomarcador concreto aparece en la medida.

## Casos de uso

- Triaje de medidas de resultado en el Biomarker Observatory del CTO: el modelo marca las medidas que probablemente describen un biomarcador para que un experto revise solo esas líneas, reduciendo el volumen de lectura en los informes anuales de pipeline de desarrollo de fármacos.
- Filtrado de criterios de elegibilidad en ensayos de Alzheimer: de las 5.987 líneas evaluadas, el modelo marca aproximadamente el 6,2%, lo que permite priorizar la revisión experta de los criterios que mencionan biomarcadores.
- Construcción de inventarios de biomarcadores en registros de ensayos: al procesar lotes de medidas de resultado (por ejemplo, las 2.361 líneas de los 268 ensayos más recientes), el modelo permite localizar candidatos a biomarcador antes de la anotación manual.
- Monitorización de la evolución del pipeline de Alzheimer: al ejecutarse en CPU a 0,7 segundos por medida, puede integrarse en procesos periódicos que revisen los ensayos registrados en ClinicalTrials.gov y detecten nuevas medidas de resultado relacionadas con biomarcadores.
- Preprocesamiento para pipelines de anotación: el modelo actúa como primera capa de un flujo en el que un experto confirma o descarta cada marca, de modo que las anotaciones finales mantienen la calidad mientras se reduce el tiempo de revisión.
- Comparación con modelos generalistas en tareas de clasificación biomédica: sirve como referencia especializada frente a LLM comerciales a los que se pregunta directamente si una medida describe un biomarcador, ya que, según la model card, seis de siete modelos comerciales fallaron aproximadamente el doble de biomarcadores en medidas de resultado.

## Benchmarks y rendimiento

| Test | Líneas de biomarcador | Perdidas | Falsos positivos | Líneas marcadas |
|---|---|---|---|---|
| Medidas de resultado reservadas (341 medidas, 47 ensayos), test directo | 109 | 0 | 1 de 232 | 110 (32%) |
| Criterios de elegibilidad de 268 ensayos nuevos (5.987 líneas), validación cruzada | 373 | 33 (8,8%) | 33 de 5.614 (0,6%) | 6,2% |
| Medidas de resultado de los mismos 268 ensayos (2.361 líneas), validación cruzada | 780 | 45 (5,8%) | 74 de 1.581 (4,7%) | 34% |

La primera fila es un test directo, ya que las medidas reservadas nunca se usaron en entrenamiento. Las filas segunda y tercera proceden de validación cruzada de cinco pliegues agrupada por ensayo: los ensayos se dividieron en cinco grupos, se entrenó un modelo con los mismos ajustes sobre cuatro grupos (más las 1.559 medidas de entrenamiento) y se evaluó el quinto, de modo que cada línea fue puntuada por un modelo que no había visto su ensayo. Las líneas de concentración de fármaco y anticuerpos antidroga se excluyeron en ambas filas.

La versión anterior del modelo, entrenada solo con medidas de resultado, fallaba 60 biomarcadores de elegibilidad (16,1%) con 257 falsos positivos, y 43 biomarcadores de resultado con 95 falsos positivos; añadir criterios de elegibilidad al entrenamiento redujo aproximadamente a la mitad los fallos en elegibilidad sin coste en medidas de resultado. En el artículo asociado, ese modelo anterior se comparó con 49 sistemas sobre los mismos datos de resultado, incluidos modelos de lenguaje ajustados y LLM grandes interrogados directamente; en los ensayos más nuevos, seis de los siete modelos comerciales fallaron aproximadamente el doble de biomarcadores en medidas de resultado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 335 millones de parámetros en safetensors (2,7 GB de repo), la inferencia en fp32 requiere del orden de 1,3 GB de pesos más activaciones, y en CPU no se necesita VRAM.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU sin tarjeta gráfica.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos unos pocos GB de VRAM puede cargar los pesos; el autor indica que funciona en un ordenador corriente sin GPU.
- Opciones de despliegue: el autor proporciona un script `predict.py` descargable desde el Hub que usa `torch`, `transformers` y `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,7 segundos por medida en un núcleo de CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BMO biomarker detector (subedg1) | 335 M | No disponible | 0 biomarcadores perdidos de 109 en medidas de resultado reservadas; 8,8% de pérdidas en elegibilidad (validación cruzada) | MIT | Hugging Face |
| Modelo anterior del mismo autor (solo medidas de resultado) | No disponible | No disponible | 60 biomarcadores de elegibilidad perdidos (16,1%) con 257 falsos positivos; 43 de resultado con 95 falsos positivos | MIT (según el repo) | Historial del repositorio en Hugging Face |
| 49 sistemas comparados en el artículo asociado (modelos de lenguaje ajustados y LLM grandes) | No disponible | No disponible | En los ensayos más nuevos, seis de siete modelos comerciales fallaron aproximadamente el doble de biomarcadores en medidas de resultado | No disponible | No disponible |
| BiomedBERT-large base (microsoft) | 335 M | No disponible | No es un clasificador de biomarcadores; es el modelo preentrenado de partida | No disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- Las pruebas cognitivas digitales e informatizadas (por ejemplo Cogstate, CANTAB, NIH Toolbox, medidas de habla o de wearables) son la principal debilidad en medidas de resultado y deben ser revisadas siempre por un experto, independientemente de lo que diga el modelo.
- Los criterios de elegibilidad que describen hallazgos de resonancia magnética sin nombrar la prueba (infartos, microhemorragias, ictus) concentran aproximadamente la mitad de los fallos restantes en elegibilidad.
- La estimación de rendimiento en elegibilidad procede de validación cruzada dentro de ensayos anotados por un solo grupo en un solo periodo y no se ha confirmado todavía en ensayos posteriores.
- Una sola enfermedad (Alzheimer), un solo registro (ClinicalTrials.gov) y un solo grupo de anotación: el rendimiento en otras enfermedades o registros no se ha probado.
- En medidas de resultado el modelo sigue la definición de biomarcador de los datos de entrenamiento, que incluye concentraciones de fármaco y anticuerpos antidroga; esta definición difiere de la usada en las anotaciones más recientes de elegibilidad.
- Es una herramienta de triaje, no de anotación: no indica qué biomarcador concreto aparece ni en qué contexto de uso, y un biomarcador no detectado nunca llega al experto, por lo que debe combinarse con revisión experta de todo lo marcado.
- Riesgo de alucinación: no aplica en el sentido generativo, al ser un clasificador binario; el riesgo equivalente son los falsos negativos y falsos positivos documentados.
- La licencia MIT permite uso comercial, pero el modelo está entrenado con datos anotados no publicados de un grupo concreto, lo que limita su generalización fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/subedg1/bmo-biomarker-detector
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-large-uncased-abstract
- Registro de ensayos clínicos citado: https://clinicaltrials.gov
- Script de inferencia incluido en el repo: https://huggingface.co/subedg1/bmo-biomarker-detector/blob/main/predict.py
