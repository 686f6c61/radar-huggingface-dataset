# ntirth005/pilot-gemma-3-1b-it-lr0.0002

## Resumen

`ntirth005/pilot-gemma-3-1b-it-lr0.0002` es un adaptador LoRA sobre el modelo base `google/gemma-3-1b-it` de Google, entrenado por el usuario ntirth005 para la tarea de reconocimiento de entidades nombradas (NER) en hindi, con salida estructurada en JSON. El adaptador se ha entrenado sobre 5.000 filas del conjunto de datos naamapadam-hi procesado, con el objetivo de extraer entidades de tipo persona (PER), organizacion (ORG) y localizacion (LOC) a partir de texto en hindi.

Se trata de un experimento piloto de ajuste fino (de ahi el prefijo "pilot") con hiperparametros concretos: LoRA de rango 16, alpha 32, dropout 0,05 aplicado a todas las capas lineales, tasa de aprendizaje 0,0002 con programacion coseno, batch efectivo de 16 y 313 pasos de entrenamiento. El checkpoint se selecciono por perdida de validacion (mejor valor 0,1370) en una GPU Tesla T4, con un tiempo total de entrenamiento de 50 minutos.

Su relevancia es limitada pero clara: sirve como referencia reproducible para adaptar un modelo pequeno (1B parametros) a una tarea de extraccion estructurada en un idioma de bajos recursos como el hindi, y demuestra que un adaptador LoRA de bajo coste computacional puede producir JSON valido en el 99,3% de los casos con un F1 global de 0,613.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 3 1B instructivo) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible de forma explicita; el modelo base tiene 1.000 millones de parametros y el adaptador LoRA anade una fraccion (repo de 1,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 1B, no confirmada aqui) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-3-1b-it`, un transformer decoder-only de 1.000 millones de parametros de la familia Gemma 3 de Google. El ajuste fino se realiza mediante LoRA (Low-Rank Adaptation) con rango r=16, alpha=32 y dropout de 0,05 aplicado a todas las capas lineales, lo que permite adaptar el modelo sin reentrenar los pesos originales y mantener un coste de almacenamiento reducido (el repositorio ocupa 1,1 GB).

El entrenamiento utilizo 5.000 filas de `train_pilot_5k.jsonl`, derivadas del conjunto de datos naamapadam-hi procesado. Los hiperparametros fueron: tasa de aprendizaje 0,0002 con programacion coseno, batch efectivo 16, 313 pasos, semilla 0 y precision fp32, ejecutado en una GPU Tesla T4 durante 50 minutos (55,5 minutos de tiempo total de GPU). El checkpoint final se eligio por perdida de validacion (mejor valor 0,1370) y no se utilizo el conjunto de test. La tarea de entrenamiento es la generacion de JSON con la estructura `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}` a partir de un prompt definido en la funcion `hindi_ner.build_messages` del repositorio del proyecto.

## Capacidades

- Extraccion de entidades nombradas en hindi con salida estructurada en JSON, restringida a los tipos PER (persona), ORG (organizacion) y LOC (localizacion).
- Generacion de JSON valido en el 99,3% de los casos segun la validacion reportada (tasa de JSON invalido del 0,7%).
- Ajuste fino ligero mediante LoRA, lo que permite cargar el adaptador sobre el modelo base sin duplicar el coste de almacenamiento completo.
- Capacidad de seguir instrucciones heredada del modelo base instructivo `gemma-3-1b-it`.
- No se reportan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo thinking en la informacion proporcionada.
- Capacidad multilingue limitada al hindi segun la etiqueta de idioma del repositorio.

## Casos de uso

- Extraccion de entidades en noticias en hindi: el modelo recibe un titular o parrafo y devuelve las entidades PER, ORG y LOC en JSON, listo para indexar en una base de datos o alimentar un sistema de busqueda. Es adecuado porque la tarea de NER es exactamente la que se ha ajustado y la salida estructurada simplifica el postprocesado.
- Enriquecimiento de corpus para investigacion en PNL de bajos recursos: procesar articulos en hindi para anotar automaticamente entidades y construir conjuntos de datos etiquetados que sirvan de punto de partida para revision humana.
- Pipeline de anonimizacion o pseudonimizacion: detectar nombres de personas (PER) y organizaciones (ORG) en documentos en hindi antes de compartirlos, usando la salida JSON para sustituir o enmascarar los textos detectados.
- Alimentacion de grafos de conocimiento: extraer entidades y sus tipos para poblar un grafo con nodos de personas, organizaciones y localizaciones a partir de fuentes en hindi.
- Preprocesado para sistemas de recuperacion de informacion: etiquetar entidades en documentos para mejorar la indexacion y las consultas por entidad en un motor de busqueda.
- Evaluacion comparativa de adaptadores LoRA: servir como linea base reproducible (con hiperparametros y semilla documentados) frente a otros adaptadores o modelos para tareas de NER en hindi.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1B parametros, puede ejecutarse en GPUs de consumo para pruebas de concepto de extraccion de entidades.

## Benchmarks y rendimiento

Resultados de validacion reportados por el autor (300 frases etiquetadas por maquina, coincidencia exacta estricta, tasa de JSON invalido del 0,7%):

| Tipo de entidad | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,641 | 0,670 | 0,655 |
| ORG | 0,465 | 0,530 | 0,495 |
| LOC | 0,679 | 0,724 | 0,701 |
| Global | 0,588 | 0,639 | 0,613 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores corresponden a la validacion interna del autor y no a un conjunto de test independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo base de 1B parametros en fp16 requiere aproximadamente 2 GB de VRAM para los pesos, mas el adaptador LoRA y la memoria de activaciones; en cuantizacion de 8 o 4 bits el requisito baja a alrededor de 1 GB o menos.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4, lo que indica que el ajuste fino cabe en GPUs de gama media con 16 GB de VRAM. Para inferencia, cualquier GPU con al menos 4 GB de VRAM es suficiente en fp16.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, y en GPUs integradas con suficiente memoria compartida para cuantizaciones agresivas (no confirmado en la informacion proporcionada).
- Opciones de despliegue: al ser un adaptador PEFT sobre Gemma 3 1B, puede cargarse con la libreria `peft` de Hugging Face sobre el modelo base; el despliegue en servidores de inferencia (vLLM, TGI, llama.cpp, Ollama) no se documenta en la informacion disponible y requeriria fusionar el adaptador con el modelo base o verificar el soporte de adaptadores LoRA en cada runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros adaptadores o modelos de NER en hindi en la informacion proporcionada. Como referencia estructural, se compara con el modelo base y con la categoria general de modelos de 1B parametros:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ntirth005/pilot-gemma-3-1b-it-lr0.0002` | Base 1B + LoRA | No disponible | NER en hindi (JSON) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `google/gemma-3-1b-it` (modelo base) | 1B | No disponible en esta ficha | Generacion de texto instructiva general | Gemma Terms (no Apache 2.0 en el base) | Hugging Face |
| Otros adaptadores NER en hindi | No disponible | No disponible | NER | No disponible | No disponible |

No se identifican modelos comparables especificos de NER en hindi con datos publicos en la informacion disponible.

## Limitaciones y advertencias

- El adaptador se ha entrenado con solo 5.000 filas y 313 pasos, por lo que el rendimiento en dominios distintos al de entrenamiento puede degradarse notablemente.
- El F1 global de 0,613 en validacion es moderado; la clase ORG es la mas debil (F1 0,495), con precision de 0,465, lo que indica una tasa alta de falsos positivos en organizaciones.
- La validacion se realizo con etiquetado automatico por maquina y coincidencia exacta estricta, no con anotacion humana ni con un conjunto de test independiente; los numeros pueden no reflejar el rendimiento real en produccion.
- El modelo esta especializado exclusivamente en hindi y en la tarea de NER con tres tipos de entidad; no debe esperarse un comportamiento generalista fuera de ese ambito.
- Riesgo de alucinacion: aunque la salida es JSON estructurado, el modelo puede generar entidades inexistentes o mal tipificadas, especialmente en textos con estructuras poco frecuentes en el conjunto de entrenamiento.
- La licencia Apache 2.0 del adaptador no exime de las condiciones de uso del modelo base `google/gemma-3-1b-it`, que se rige por los terminos de Gemma; es necesario revisar ambas antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado informacion sobre cuantizaciones, contexto maximo efectivo ni pruebas en produccion; el soporte de la comunidad es inexistente.
- La dependencia de la funcion `hindi_ner.build_messages` del repositorio del proyecto para construir el prompt implica que el formato de entrada debe replicarse exactamente para obtener el comportamiento esperado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ntirth005/pilot-gemma-3-1b-it-lr0.0002
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Conjunto de datos naamapadam-hi: no disponible en la informacion proporcionada
- Repositorio del proyecto con `hindi_ner.build_messages`: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
