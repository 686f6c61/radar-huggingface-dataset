# strangelab/Laya-Multilingual-Q8-mixed-GGUF

## Resumen

Laya-Multilingual-Q8-mixed-GGUF es una cuantizacion en formato GGUF del modelo base convaiinnovations/laya-multilingual, publicada por strangelab y orientada a clasificacion de intenciones y enrutamiento multilingue. El modelo resuelve un problema acotado: decidir entre un conjunto reducido de intenciones predefinidas, con puntuaciones de probabilidad que permiten enrutar peticiones hacia distintos componentes de un sistema (etiquetado en la model card como decision-model y multilingual-routing dentro del sistema SystemOne).

La variante cuantizada combina capas en Q8_0 y Q5_K en un unico archivo de 283.138.496 bytes, frente a los 356.866.496 bytes de la version integra en Q8_0 y los 658.414.048 bytes en F16. El modelo base tiene 321.710.593 parametros de pesos y el repositorio ocupa aproximadamente 0,3 GB. La evaluacion del autor se ejecuta sobre AmazonScience/massive con nueve intenciones de programacion y locales en ingles, espanol, aleman, japones, arabe, hindi, frances, portugues y turco.

Es relevante para desarrolladores que despliegan clasificadores de intenciones en entornos con memoria limitada: el formato GGUF permite ejecutarlo con llama.cpp y Ollama en hardware de consumo, y la model card reporta latencias medianas de unos 23-35 ms por pregunta en un Apple M4 con llama.cpp b13171, manteniendo un 96,7 % de coincidencia de decisiones con la version Q8_0 (783 de 810) y un 96,1 % con F16 (778 de 810).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia Laya de convaiinnovations; transformer de clasificacion de texto) |
| Parametros totales | 321.710.593 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixta Q8_0 / Q5_K en un unico archivo (283.138.496 bytes); el autor compara tambien contra Q8_0 integra y F16 |
| Idiomas soportados | Multilingue: en, es, de, ja, ar, hi, fr, pt, tr |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio publica una ficha de cuantizacion, no un modelo entrenado: los pesos derivan de convaiinnovations/laya-multilingual (relacion `quantized`). Los metadatos del Hub indican una arquitectura de transformer dedicada a clasificacion de texto con 321.710.593 parametros, etiquetada con las tareas text-classification y feature-extraction. No se especifica la longitud de contexto nativa, la composicion del recorrido de atencion ni el vocabulario.

La innovacion principal de esta publicacion no esta en el entrenamiento, sino en la mezcla de precisiones: las capas sensibles se mantienen en Q8_0 y el resto se comprime a Q5_K, de forma que el archivo final ocupa un 20,7 % menos que la version Q8_0 integra (283 MB frente a 357 MB) casi sin perdida de exactitud. La model card no documenta el dataset de preentrenamiento, el uso de RLHF/DPO ni el procedimiento de cuantizacion detallado; si documenta la evaluacion en llama.cpp b13171 sobre un Apple M4, con y sin Ollama 0.40.22.

## Capacidades

- Clasificacion de texto con distribucion de probabilidad por clase: el autor reporta Brier score medio del error de probabilidad suma para la tarea de nueve clases.
- Clasificacion de intenciones multilingue en en, es, de, ja, ar, hi, fr, pt y tr sobre intenciones de programacion del dataset AmazonScience/massive.
- Decisiones compuestas de dos pasos ("single choice" y "pair"), con evaluacion separada de la exactitud de pregunta y de la exactitud conjunta.
- Extraccion de propiedades estructuradas: en el entorno evaluado el modelo responde correctamente la caracteristica (objeto) y la accion implicada en la peticion.
- Salidas probabilistas reutilizables como componente de un enrutador multilingue hacia otros modelos o servicios.
- Compatibilidad con llama.cpp y Ollama; el autor incluye ejecucion verificada en Ollama 0.40.22.
- No se documentan capacidades de generacion abierta, razonamiento, codigo, matematicas, vision, audio, tool calling ni comportamiento agentico.

## Casos de uso

- Enrutamiento de conversaciones multilingues: clasificar la intencion del usuario entre un conjunto fijo de destinos (por ejemplo, agendar, consultar, cancelar) con unas decimas de latencia, decision impulsada por la distribucion de probabilidad del modelo.
- Atencion al cliente automatizada: un pre-clasificador que asigna el turno al flujo correcto antes de invocar un modelo generativo, reduciendo coste y latencia en un pipeline con varias ramas.
- Desambiguacion de comandos en asistentes de voz: el modelo evalua dos decisiones encadenadas (objeto y accion) en unos 34-35 ms medianos por par, lo que encaja en un pipeline de deteccion de intenciones en tiempo real.
- Clasificacion en el perimetro (edge): ejecucion en Apple M4 dentro de Ollama 0.40.22 con un archivo GGUF de 283 MB, sin GPU dedicada, para desplegar enrutamiento en portatiles o equipos de campo.
- Pre-filtro de contenido y etiquetado operativo: clasificar peticiones de usuarios en entornos de back-office con credenciales limitadas, aprovechando la licencia Apache-2.0 para uso comercial.
- Gestion de solicitudes en varios idiomas: un mismo modelo sirve a los nueve locales declarados sin entrenar un clasificador por idioma, simplificando el mantenimiento en organizaciones con mercados regionales.
- Investigacion sobre cuantizacion: usar los resultados publicados (Q8_0 frente a Q8_0/Q5_K frente a F16) como referencia para elegir precision en modelos de clasificacion de 320 millones de parametros.

## Benchmarks y rendimiento

Los resultados a continuacion son los declarados por el autor en la model card; estan marcados como no verificados (`verified: false`) y se ejecutaron en llama.cpp b13171 sobre Apple M4. Todas las tareas son de clasificacion entre nueve intenciones de programacion sobre AmazonScience/massive.

### Seis locales iniciales (810 ejemplos, eleccion de nueve clases)

| Metrica | Q8_0 / Q5_K mixto | Q8_0 integro | F16 integro |
|---|---|---|---|
| Aciertos sobre 810 | 412 | 405 | 407 |
| Error Brier medio (probabilidad suma) | 0,641787 | 0,642681 | 0,640865 |
| Tamano del archivo (bytes) | 283.138.496 | 356.866.496 | 658.414.048 |
| Coincidencia con el mixto | — | 783/810 | 778/810 |

### Tres locales de confirmacion (405 ejemplos, eleccion de nueve clases)

| Metrica | Q8_0 / Q5_K mixto | Q8_0 integro | F16 integro |
|---|---|---|---|
| Aciertos sobre 405 | 224 | 223 | 226 |
| Error Brier medio | 0,584504 | 0,582428 | 0,576497 |
| Coincidencia con el mixto | — | 391/405 | 388/405 |

### Primeros 135 IDs compartidos en nueve locales (1215 ejemplos)

| Metrica | Q8_0 / Q5_K mixto | Q8_0 integro |
|---|---|---|
| Eleccion simple correcta | 636/1215 | 628/1215 |
| Ambos pasos correctos | 773/1215 | 776/1215 |
| Caracteristica (objeto) correcta | 1030/1215 | 1034/1215 |
| Accion correcta | 911/1215 | 909/1215 |
| Mediana por pregunta (ms) | 23,79 | 23,66 |
| Mediana por par de preguntas (ms) | 33,64 | 35,12 |

### 54 IDs adicionales compartidos en nueve locales (486 ejemplos)

| Metrica | Q8_0 / Q5_K mixto | Q8_0 integro |
|---|---|---|
| Eleccion simple correcta | 235/486 | 236/486 |
| Ambos pasos correctos | 284/486 | 284/486 |
| Caracteristica (objeto) correcta | 416/486 | 413/486 |
| Accion correcta | 328/486 | 331/486 |
| Mediana por pregunta (ms) | 25,3 | 25,2 |
| Mediana por par de preguntas (ms) | 34,39 | 34,13 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas de generacion o razonamiento.

## Requisitos de hardware

- Tamano en disco y en memoria: 283.138.496 bytes (unos 283 MB) para el archivo GGUF mixto Q8_0/Q5_K; el repositorio completo ocupa aproximadamente 0,3 GB.
- VRAM estimada para inferencia: unos 0,3-0,4 GB solo para los pesos en cuantizacion mixta, mas el overhead de contexto y buffers de llama.cpp; no se detalla KV cache ni longitud de contexto maxima.
- GPU recomendadas: no se especifican por el autor. Dado el tamano es viable en cualquier GPU de consumo reciente (RTX 3060 o superior), en Apple Silicon (M4 es la plataforma de la evaluacion) y en CPU.
- Cabe en GPU de consumo: si, con holgura, al tratarse de un modelo de 321 millones de parametros cuantizado a menos de 300 MB.
- Opciones de despliegue: llama.cpp (version de referencia b13171) y Ollama (probado en 0.40.22). No se documenta compatibilidad con vLLM ni TGI.
- Latencia medida: mediana de 23,79-25,3 ms por pregunta simple y 33,64-34,39 ms por par de preguntas en Apple M4 con llama.cpp, en las muestras evaluadas.
- Throughput: no disponible.

## Comparativa con modelos similares

Comparativa interna entre las variantes del mismo modelo base, con los datos de la model card:

| Variante | Tamano (bytes) | Aciertos en 810 (9 clases) | Error Brier | Coincidencia con el mixto |
|---|---|---|---|---|
| Q8_0 / Q5_K mixto (esta publicacion) | 283.138.496 | 412 | 0,641787 | — |
| Q8_0 integro | 356.866.496 | 405 | 0,642681 | 783/810 |
| F16 integro | 658.414.048 | 407 | 0,640865 | 778/810 |

No se dispone de datos de modelos comparables de terceros (mismo tamano o misma tarea de clasificacion de intenciones multilingue) en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); el modelo index no incluye MMLU, HumanEval ni otras pruebas estandar.
- Las cifras de exactitud son bajas en terminos absolutos: 412/810 (50,9 %) en la primera tarea y 224/405 (55,3 %) en la de confirmacion sobre nueve clases, por lo que el modelo no debe usarse como clasificador de alta precision sin una capa de validacion.
- La evaluacion se limita a una plataforma (Apple M4) y una version concreta de llama.cpp (b13171); el rendimiento en otras configuraciones no esta documentado.
- La longitud de contexto no se declara, lo que impide garantizar el tratamiento de entradas largas.
- No hay documentacion sobre sesgos sociales o culturales por idioma; el idioma de evaluacion se reduce a nueve locales y a las intenciones de programacion de AmazonScience/massive, por lo que la generalizacion fuera de ese dominio no esta acreditada.
- Riesgo de alucinacion limitado en sentido generativo (es un clasificador), pero las decisiones de enrutamiento erroneas son silenciosas y pueden propagarse a componentes posteriores.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base procede de convaiinnovations/laya-multilingual; conviene verificar las condiciones del repositorio original antes de producir.
- El pipeline declarado en el Hub es `text-classification`, aunque los tags incluyen `feature-extraction`; la interfaz esperada es la de clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Laya-Multilingual-Q8-mixed-GGUF
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset de evaluacion: https://huggingface.co/datasets/AmazonScience/massive
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado otros enlaces (papers, blogs, repos de codigo o demos) en la informacion disponible.
