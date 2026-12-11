# plasmallan/qwen3-0.6b-corrosion-extractor-lora

## Resumen

El modelo `qwen3-0.6b-corrosion-extractor-lora` es un adaptador LoRA de rango 16 (aproximadamente el 1,7 % de los pesos) entrenado sobre el modelo base Qwen/Qwen3-0.6B. Lo desarrolla el usuario plasmallan en el contexto de un proyecto de curso (CRBDS 2026) y su funcion es convertir descripciones en lenguaje natural, en ingles o castellano, de emplazamientos de ingenieria civil en un unico objeto JSON con los campos `location`, `temperature_c`, `rh_pct`, `so2_mg_m2_d`, `cl_mg_m2_d`, `environment` y `distance_to_sea`. Ese JSON alimenta a su vez un modelo de corrosion de acero al carbono basado en random forest, tambien publicado por el mismo autor.

El problema que resuelve es acotado y muy especifico: la extraccion estructurada de parametros ambientales (SO2 depositado, cloruros depositados, humedad relativa, temperatura, distancia al mar y tipo de entorno segun ISO 9223) a partir de mensajes redactados por ingenieros. No es un modelo de proposito general, sino un adaptador de tarea con un esquema de salida fijo. Su relevancia practica esta en que demuestra que un modelo de 0,6 mil millones de parametros, afinado con 400 mensajes sinteticos, puede superar a un enfoque few-shot sobre el modelo base en esta tarea concreta.

El adaptador se distribuye con licencia Apache 2.0, soporta unicamente ingles y castellano, y esta pensado para ejecutarse en CPU: el propio autor reporta 12,7 segundos por mensaje en 3 nucleos de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer decoder-only Qwen3-0.6B |
| Parametros totales | aproximadamente 0,6 mil millones (modelo base); adaptador LoRA de rango 16, cerca del 1,7 % de los pesos |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B, no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), castellano (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3-0.6B |
| Tamano del repositorio | 0,0 GB (adaptador de pesos ligeros) |
| Esquema de salida | JSON con 7 claves fijas |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El ajuste fino se realizo con LoRA de rango 16, lo que supone actualizar aproximadamente el 1,7 % de los pesos del modelo base. El entrenamiento consistio en 2 epocas (200 pasos) sobre 3 nucleos de CPU en el cluster TACC Cyclone, con un tiempo total de 79 minutos, usando gradient checkpointing, el optimizador AdamW, tasa de aprendizaje 2e-4, lotes de 4 y calculo de la perdida unicamente sobre los tokens de la respuesta. La perdida de validacion fue de 0,0027 tras la primera epoca y de 0,0009 tras la segunda.

Los datos de entrenamiento son 400 mensajes sinteticos generados a partir de plantillas (mitad en ingles, mitad en castellano), cada uno con su JSON esperado exacto, mas 60 mensajes de validacion. Los mensajes incluyen deliberadamente numeros que no pertenecen a ningun campo (alturas, anos, numeros de planta) y valores desconocidos expresados en lenguaje natural (por ejemplo, "no se el SO2"). Los emplazamientos de entrenamiento son distintos de los de prueba para evitar fuga de informacion geografica. El prompt de entrenamiento es una instruccion de sistema corta, sin ejemplos resueltos, usando la plantilla de chat de Qwen3 con el modo de razonamiento desactivado (etiquetas think desactivadas).

## Capacidades

- Extraccion de informacion estructurada: convierte texto libre en un objeto JSON con siete claves fijas (`location`, `temperature_c`, `rh_pct`, `so2_mg_m2_d`, `cl_mg_m2_d`, `environment`, `distance_to_sea`).
- Normalizacion de valores: mapea el tipo de entorno a una de cuatro categorias (rural, urban, industrial o marine) y conserva la distancia al mar tal como se escribe (por ejemplo, "200 m").
- Manejo de valores ausentes: devuelve `null` para los campos que el mensaje no menciona, en lugar de inventar un valor.
- Descarte de numeros irrelevantes: ignora cifras que no corresponden a ningun campo del esquema (alturas, anos, plantas de un edificio).
- Bilinguismo limitado: procesa mensajes en ingles y en castellano.
- Generacion determinista recomendada: el autor usa decodificacion greedy (`do_sample=False`) con un maximo de 160 tokens nuevos.
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento extendido; es un adaptador de tarea unica.

## Casos de uso

- Extraccion de parametros de corrosion en pipelines de ingenieria civil: el adaptador recibe el mensaje de un inspector y devuelve el JSON que alimenta el modelo de random forest de corrosion de acero al carbono, automatizando el paso de lenguaje natural a datos tabulares.
- Clasificacion de ambientes segun ISO 9223: a partir de la descripcion de un emplazamiento, el modelo asigna la categoria de entorno (rural, urban, industrial o marine), lo que permite agrupar activos por agresividad ambiental.
- Preprocesado de informes de campo: integrado en un flujo que recibe notas de inspeccion en texto libre y genera registros estructurados listos para una base de datos o una hoja de calculo.
- Estimacion de vida util de estructuras: los campos de SO2, cloruros, humedad y temperatura extraidos sirven como entrada directa a modelos de degradacion, reduciendo el trabajo manual de transcripcion.
- Procesamiento por lotes en CPU: al ejecutarse en 3 nucleos de CPU a unos 12,7 segundos por mensaje, es viable para lotes moderados de mensajes sin necesidad de GPU.
- Prototipado de asistentes de ingenieria bilingues: sirve como ejemplo reproducible de como un modelo de 0,6 mil millones de parametros, afinado con LoRA, puede resolver una tarea de extraccion con esquema fijo en ingles y castellano.
- Filtro previo con guarda basada en reglas: combinado con la comprobacion del proyecto (un valor solo se conserva si el mensaje lo respalda), puede usarse en produccion para reducir el riesgo de valores inventados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 20 mensajes de prueba escritos a mano (140 slots de campo):

| Configuracion | Correctos en solitario | Inventados en solitario | Correctos con guarda | Inventados con guarda |
|---|---|---|---|---|
| Base + few-shot (3 ejemplos) | 90,7 % | 9 | 97,1 % | 0 |
| Base + prompt corto | 70,7 % | 21 | 85,0 % | 1 |
| Adaptador + prompt corto | 98,6 % | 0 | 98,6 % | 0 |

Tiempos por mensaje en 3 nucleos de CPU: 11,7 segundos con few-shot y 12,7 segundos con el adaptador. Sobre los 60 mensajes sinteticos de validacion (mismas plantillas que el entrenamiento, otros emplazamientos), el adaptador acerto el 99,8 % de los 420 slots por si solo. La "guarda" es la comprobacion basada en reglas del proyecto: un valor solo se conserva si el mensaje lo respalda.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 0,6 mil millones de parametros en precision completa ocupa del orden de 1,2 GB en FP16, mas el adaptador LoRA, que es ligero.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia ser suficiente para el modelo base en FP16.
- Cabe en GPU consumer: si, por el tamano del modelo base (0,6 mil millones de parametros); el autor no publica pruebas en GPU.
- Despliegue: el autor documenta el uso con `transformers` y `peft` en CPU; no menciona vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: 12,7 segundos por mensaje en 3 nucleos de CPU (TACC Cyclone) con decodificacion greedy y hasta 160 tokens nuevos; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-0.6b-corrosion-extractor-lora | 0,6 mil millones (adaptador LoRA rango 16) | no disponible | Extraccion JSON de dominio especifico (corrosion, ISO 9223) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6 mil millones | no disponible | Modelo de proposito general | Apache 2.0 | Hugging Face |
| Base + few-shot (3 ejemplos) | 0,6 mil millones | no disponible | Extraccion JSON mediante prompt | Apache 2.0 | Uso directo |
| Base + prompt corto | 0,6 mil millones | no disponible | Extraccion JSON mediante prompt | Apache 2.0 | Uso directo |

La comparativa se limita al propio modelo base y a sus variantes de prompting, que son las alternativas evaluadas por el autor. No se dispone de datos de otros adaptadores o modelos especializados equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de prueba no es ciego: los mensajes de prueba y las plantillas de entrenamiento fueron escritos por la misma persona y comparten vocabulario, lo que puede inflar los resultados.
- El conjunto de prueba es muy pequeno: solo 20 mensajes (140 slots), por lo que la incertidumbre estadistica es alta.
- El adaptador ha aprendido el estilo de las plantillas; formulaciones inusuales pueden fallar, por lo que el autor recomienda mantener la guarda basada en reglas en produccion.
- Riesgo de alucinacion: aunque en la prueba el adaptador no invento ningun valor, el autor advierte de que conviene conservar la comprobacion de que el mensaje respalda cada valor.
- Cobertura linguistica limitada a ingles y castellano; no hay soporte declarado para otras lenguas.
- Esquema de salida fijo: no es un modelo de extraccion generico, solo reconoce las siete claves definidas.
- Sin datos publicados sobre sesgos demograficos o culturales.
- Sin datos sobre cuantizacion, longitud de contexto efectiva ni rendimiento en GPU.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento fuera del dominio de corrosion y del estilo de mensajes de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plasmallan/qwen3-0.6b-corrosion-extractor-lora
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo de corrosion de acero al carbono (random forest): https://huggingface.co/plasmallan/carbon-steel-corrosion-rf
- Repositorio del proyecto (notebooks, generador de datos, script de entrenamiento): https://gitlab.com/plasmallan/carbon-steel-corrosion-assistant
