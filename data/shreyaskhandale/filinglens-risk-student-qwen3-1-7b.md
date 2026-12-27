# ShreyasKhandale/filinglens-risk-student-qwen3-1.7b

## Resumen

FilingLens risk student (Qwen3-1.7B, LoRA) es un adaptador LoRA de bajo rango sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por Shreyas Khandale. Su tarea es clasificar en una de 11 categorias de riesgo un parrafo extraido de la seccion de factores de riesgo (Item 1A) de un informe 10-K de una empresa estadounidense. Ademas de la categoria, devuelve un campo `rationale`, un `severity` (1 a 3), un `first_seen_year` y un indicador `unsure`, todo en JSON.

El modelo se entreno por destilacion de conocimiento: las etiquetas de entrenamiento las genero el modelo profesor Qwen3-8B sobre 7.200 parrafos, de los que un filtro predefinido conservo 6.259. El adaptador resultante ocupa unos 0,1 GB en el repositorio y se usa junto al modelo base de 1,7 mil millones de parametros, que pesa alrededor de 4 GB en precision nativa.

Es relevante porque demuestra un flujo completo de destilacion con QLoRA en una GPU de portatil de 8 GB y porque la evaluacion se publica con intervalos de confianza y con una comprobacion humana parcial de las etiquetas plateadas (Cohen's kappa 0,7173 sobre 33 parrafos), algo poco habitual en adaptadores pequenos de nicho financiero. El modelo alimenta las etiquetas del explorador open source FilingLens de informes 10-K de 300 empresas estadounidenses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA en entrenamiento) sobre transformer decoder-only Qwen/Qwen3-1.7B |
| Parametros totales | Base de 1,7 mil millones de parametros; el adaptador LoRA tiene rango 16 y alpha 32 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3-1.7B define el contexto; no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | Entrenamiento con base en 4 bits (QLoRA); no se documentan formatos de cuantizacion de inferencia en el repositorio |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT con safetensors (`adapter_model.safetensors`, `adapter_config.json`); requiere el modelo base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 sobre Qwen/Qwen3-1.7B, un transformer decoder-only denso de 1,7 mil millones de parametros. El entrenamiento se realizo con QLoRA, es decir, con el modelo base cuantizado a 4 bits, durante una epoca, 188 pasos, con una tasa de aprendizaje de 2e-4, sobre una unica GPU de portatil de 8 GB. Los datos de entrenamiento son las primeras 1.500 filas de la particion `teacher` del dataset ShreyasKhandale/filinglens-10k-risk-paragraphs, cuyas etiquetas genero Qwen3-8B sobre 7.200 parrafos y que un filtro fijado de antemano redujo a 6.259.

La innovacion principal es metodologica: destilacion de un profesor de 8 mil millones de parametros a un alumno de 1,7 mil millones con adaptadores LoRA, y una evaluacion que separa la mejora frente al modelo base sin entrenar de la diferencia frente al profesor. Con 6.259 filas el macro-F1 en desarrollo cayo de 0,7414 a 0,6411, por lo que se eligio el subconjunto de 1.500 filas. Los hiperparametros se seleccionaron en desarrollo y el conjunto de test se uso una sola vez. El modelo exige el prompt de sistema exacto contenido en `prompt.md` y el formato de mensajes de `example.py`; sin ellos el rendimiento empeora.

## Capacidades

- Clasificacion de parrafos de factores de riesgo de informes 10-K en 11 categorias: `macro_market`, `competition_demand`, `regulatory_legal`, `technology_cyber`, `operations_supply`, `financial_capital`, `people`, `health_pandemic`, `climate_environment`, `geopolitical_international` y `strategy_corporate`.
- Salida estructurada en JSON con los campos `rationale`, `category`, `severity`, `first_seen_year` y `unsure`.
- Estimacion de `first_seen_year` a partir de parrafos anteriores incluidos en el mensaje, con la advertencia de que nunca se ha verificado manualmente.
- Clasificacion de severidad en tres niveles (1 generico, 2 especifico, 3 ya ocurrido), aunque los autores desaconsejan su uso por la baja concordancia observada.
- Generacion de texto conversacional heredada del modelo base Qwen3-1.7B, con plantilla de chat (`chat_template.jinja`).
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni razonamiento multi-paso especificas del adaptador.
- Capacidad multilingue limitada al ingles: el entrenamiento y la evaluacion se hicieron solo en ingles.

## Casos de uso

- Etiquetado masivo de secciones Item 1A: procesar los parrafos de riesgo de cientos de 10-K y asignar a cada uno una de las 11 categorias para construir indices navegables, como hace el explorador FilingLens con 300 empresas estadounidenses. El coste por parrafo es bajo al ejecutar un modelo de 1,7 mil millones de parametros.
- Analisis comparativo entre empresas del mismo sector: agrupar los factores de riesgo por categoria y contar su frecuencia para detectar que riesgos son mas recurrentes en un sector y ejercicio fiscal concreto.
- Seguimiento temporal de riesgos: usar `first_seen_year` junto con el parrafo actual para identificar riesgos nuevos frente a riesgos persistentes entre ejercicios, siempre con revision humana del campo.
- Filtrado previo en pipelines de analisis financiero: clasificar y priorizar parrafos antes de pasarlos a un analista o a un modelo mayor, reduciendo el volumen de texto que llega a etapas mas caras.
- Investigacion academica sobre destilacion: reproducir el experimento de QLoRA con etiquetas de un profesor de 8 mil millones de parametros, con logs completos de hiperparametros y resultados publicados en `EXPERIMENTS.md`.
- Prototipado en hardware de consumo: desplegar un clasificador financiero en una GPU de 8 GB para demos o entornos de desarrollo, porque el entrenamiento y la inferencia caben en ese perfil de memoria.
- Extraccion de datos estructurados para cuadros de mando: obtener JSON con categoria y severidad para alimentar visualizaciones internas sobre la evolucion de riesgos declarados, con la salvedad de no usar el campo `severity` sin validacion.

## Benchmarks y rendimiento

Macro-F1 por categoria sobre 65 parrafos de test de empresas no usadas en entrenamiento, medido con vLLM, una peticion cada vez y salida forzada a JSON:

| Modelo | Concordancia con etiquetas plateadas (macro-F1) | Intervalo del 95 % |
|---|---|---|
| Qwen3-1.7B sin entrenar, mismo prompt | 0,6525 | 0,494 a 0,734 |
| Profesor: Qwen3-8B (AWQ) | 0,783 | 0,624 a 0,866 |
| Este adaptador | 0,7948 | 0,632 a 0,869 |

- Frente al modelo base sin entrenar: mejora de +0,1423 (intervalo del 95 %: 0,0276 a 0,2621).
- Frente al profesor: sin diferencia detectada (+0,0118, intervalo del 95 %: -0,0513 a 0,0876); no supera al profesor.
- Fiabilidad de las etiquetas plateadas: un voluntario etiqueto 33 de los 327 parrafos plateados sin ver las etiquetas y obtuvo Cohen's kappa 0,7173 (intervalo del 95 %: 0,5382 a 0,8894) en la categoria.
- Concordancia humana del campo `severity`: kappa 0,1422, motivo por el que los autores recomiendan no usarlo.
- El alumno nunca se comparo directamente con etiquetas humanas.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-1.7B en precision nativa ocupa alrededor de 4 GB de descarga; con cuantizacion de 4 bits cabria en menos de 2 GB, aunque el repositorio no documenta configuraciones de cuantizacion de inferencia.
- Entrenamiento validado en una GPU de portatil de 8 GB con QLoRA a 4 bits.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070 o superiores); el modelo tambien cabe en A100 o H100 sin dificultad, aunque es sobredimensionado para esa clase de acelerador.
- Cabe en GPU consumer: si, con 8 GB de VRAM es suficiente incluso para entrenar el adaptador.
- Opciones de despliegue: Transformers con PEFT (`transformers>=5`, `peft`, `torch`, `huggingface_hub`), vLLM (utilizado en las mediciones publicadas) y, al ser compatible con arquitectura Qwen3, teoricamente llama.cpp u Ollama con la version GGUF del modelo base; estas dos ultimas no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles (las mediciones se hicieron con vLLM, una peticion cada vez, sin publicar cifras de latencia o tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (etiquetas plateadas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-1.7B) | 1,7 mil millones + LoRA | No disponible | 0,7948 | Apache-2.0 | Hugging Face, 0 descargas y 0 likes en la informacion disponible |
| Qwen3-1.7B sin entrenar, mismo prompt | 1,7 mil millones | No disponible | 0,6525 | Apache-2.0 | Hugging Face (Qwen/Qwen3-1.7B) |
| Profesor Qwen3-8B (AWQ) | 8 mil millones | No disponible | 0,783 | Apache-2.0 | Hugging Face |

El adaptador iguala al profesor con menos de una cuarta parte de los parametros, segun el intervalo de confianza, y supera en 0,1423 puntos de macro-F1 al modelo base con el mismo prompt. No se dispone de otros clasificadores de factores de riesgo de 10-K en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Conjunto de test muy pequeno: 65 parrafos, por lo que diferencias de pocos puntos no son distinguibles estadisticamente.
- Las metricas miden concordancia con etiquetas plateadas generadas por IA (Granite 4.1 3B), no exactitud frente a anotadores humanos.
- El alumno nunca se ha comparado con etiquetas humanas; los propios autores indican que hereda los errores del profesor y ninguna persona corrigio las etiquetas de entrenamiento.
- El campo `severity` no debe usarse: su concordancia con el etiquetado humano es kappa 0,1422.
- El campo `first_seen_year` nunca se ha verificado manualmente y depende de que el mensaje incluya los parrafos anteriores.
- El modelo casi nunca indica que un texto no es un riesgo: al entrenarse solo con riesgos, asigna una categoria de riesgo a introducciones y avisos legales.
- Alcance restringido a grandes empresas estadounidenses de seis sectores, ejercicios fiscales de 2018 a 2025 y texto en ingles; no se han probado otros paises, idiomas ni tipos de informe.
- Requiere el prompt de sistema exacto de `prompt.md` y el formato de mensajes de `example.py`; sin ellos el rendimiento decae.
- Advertencia explicita: no es asesoramiento de inversion; el modelo clasifica lo que escriben las empresas y no evalua a la compania.
- Uso fuera de alcance: decisiones de inversion, credito, legales o de cumplimiento.
- Licencia Apache-2.0, heredada del modelo base, sin restricciones conocidas de uso comercial, aunque el aviso de no ser asesoramiento financiero debe mantenerse en produccion.
- El proyecto es independiente y no esta afiliado a Qwen, IBM ni la SEC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShreyasKhandale/filinglens-risk-student-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/ShreyasKhandale/filinglens-10k-risk-paragraphs
- Explorador FilingLens: https://sherurox.github.io/filinglens/
- Repositorio y mediciones: https://github.com/sherurox/filinglens
- Informe tecnico: https://sherurox.github.io/filinglens/tech-report/
- Registro de experimentos: https://github.com/sherurox/filinglens/blob/main/docs/EXPERIMENTS.md
- Model card completa: https://github.com/sherurox/filinglens/blob/main/docs/MODEL_CARD.md
- Comparativa de test: https://github.com/sherurox/filinglens/blob/main/bench/m4_test_comparison.json
- Comprobacion humana de etiquetas: https://github.com/sherurox/filinglens/blob/main/bench/relabel_agreement.json
- Proceso y autoria asistida por IA: https://github.com/sherurox/filinglens/blob/main/PROVENANCE.md
