# ntirth005/pilot-smollm2-1.7b-instruct-lr0.0001

## Resumen

`pilot-smollm2-1.7b-instruct-lr0.0001` es un adaptador LoRA publicado por el usuario ntirth005 sobre el modelo base `HuggingFaceTB/SmolLM2-1.7B-Instruct`. Su proposito es la extraccion de entidades nombradas (NER) en hindi y la devolucion del resultado como JSON estructurado con las categorias PER, ORG y LOC. Se trata de un experimento piloto de ajuste fino, no de un modelo publicado por un laboratorio.

El adaptador se entrena sobre 4.997 filas derivadas del dataset `naamapadam-hi` (hindi) y se distribuye como pesos PEFT en formato safetensors, con un tamano de repositorio de 1,5 GB (los pesos del adaptador mas los del modelo base referenciados). La licencia declarada es Apache 2.0 y el unico idioma indicado es hindi (`hi`).

Su relevancia es acotada: sirve como referencia reproducible de un pipeline de ajuste fino de bajo coste (GPU Tesla T4, 40,2 minutos de entrenamiento) para una tarea de extraccion estructurada, con metricas de validacion publicadas por el autor. No hay descargas ni likes registrados, y no se ha publicado informacion sobre el pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only SmolLM2-1.7B-Instruct; LoRA r=16, alpha=32, dropout=0.05, aplicado a todas las capas lineales |
| Parametros totales | No disponible (modelo base: 1.700 millones; el adaptador anade parametros no cuantificados en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base SmolLM2-1.7B-Instruct) |
| Tipos de cuantizacion | No disponible; el entrenamiento uso precision fp16 mixta con pesos LoRA en fp32 |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout de 0,05, aplicado a todas las capas lineales del modelo base `SmolLM2-1.7B-Instruct`. El adaptador se entrena sobre un fichero `train_pilot_5k.jsonl` de 4.997 filas procedente del dataset procesado `naamapadam-hi`. La configuracion de entrenamiento es: tasa de aprendizaje 0,0001 con planificador coseno, batch efectivo de 16, 313 pasos, semilla 0 y precision fp16 mixta con pesos LoRA en fp32. El entrenamiento se ejecuto en una GPU Tesla T4 con un tiempo de 40,2 minutos (43,7 minutos de tiempo total de GPU).

El checkpoint se selecciona por perdida de validacion (mejor valor 0,0910) y el autor indica que los datos de test no se usaron. La salida esperada del modelo es un objeto JSON con la forma `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`, y el prompt de inferencia se define en la funcion `hindi_ner.build_messages` del repositorio del proyecto. No se documenta en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Extraccion de entidades nombradas en hindi con las categorias PER (persona), ORG (organizacion) y LOC (localizacion).
- Generacion de salida estructurada en JSON con el esquema `{"entities": [{"text": ..., "type": ...}]}`.
- Ajuste fino mediante LoRA sobre un modelo instructivo, por lo que hereda las capacidades conversacionales basicas del modelo base, aunque no estan verificadas en la informacion disponible.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: no disponible; el modelo declara unicamente hindi.

## Casos de uso

- Extraccion de entidades en textos hindi para pipelines de analisis de noticias: el adaptador devuelve JSON con personas, organizaciones y localizaciones, lo que permite indexar articulos en una base de datos estructurada sin postprocesado complejo.
- Enriquecimiento de registros en sistemas de gestion documental en hindi: se procesan documentos y se extraen entidades para poblar campos de un CRM o de un sistema de archivo.
- Anonimizacion o etiquetado previo de documentos: las entidades PER detectadas pueden enmascararse en flujos de cumplimiento de privacidad antes de almacenar o compartir textos.
- Construccion de grafos de conocimiento: las entidades ORG y LOC extraidas permiten enlazar documentos con entidades de una ontologia o base de datos relacional.
- Prototipado rapido de tareas NER con presupuesto minimo: el entrenamiento en una Tesla T4 en 40 minutos y la distribucion como adaptador PEFT facilitan reproducir el experimento y adaptarlo a otros dominios.
- Evaluacion comparativa de enfoques de ajuste fino: sirve como linea base reproducible (lr 0,0001, LoRA r=16) frente a otros hiperparametros o arquitecturas en tareas de extraccion estructurada en hindi.
- Filtrado de menciones en corpus de investigacion: permite localizar rapidamente entidades de interes en colecciones de texto hindi para estudios linguisticos o de ciencias sociales.

## Benchmarks y rendimiento

El autor publica metricas de validacion sobre 300 frases etiquetadas automaticamente, con coincidencia exacta estricta. El 1,3% de las salidas fueron JSON invalido.

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,517 | 0,528 | 0,523 |
| ORG | 0,342 | 0,372 | 0,357 |
| LOC | 0,574 | 0,581 | 0,578 |
| Global | 0,471 | 0,491 | 0,481 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base SmolLM2-1.7B-Instruct en fp16 requiere del orden de 3,4 GB solo para pesos, mas memoria para el contexto y el adaptador LoRA.
- GPU recomendadas: el autor entreno en una Tesla T4; para inferencia, cualquier GPU con al menos 4-6 GB de VRAM deberia ser suficiente en fp16, aunque este dato no esta confirmado en la informacion.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 6 GB o mas (por ejemplo RTX 3060, RTX 4060), aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base `SmolLM2-1.7B-Instruct` y aplicar el adaptador mediante la libreria `peft`. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `SmolLM2-1.7B-Instruct` (1.700 millones de parametros, licencia Apache 2.0) es el unico punto de comparacion documentado, pero no se han publicado metricas comparativas frente a otros adaptadores NER en hindi.

## Limitaciones y advertencias

- Rendimiento modesto: F1 global de 0,481 en validacion, con ORG especialmente debil (F1 0,357), lo que limita su uso en produccion sin revision humana.
- Las metricas de validacion proceden de etiquetado automatico (machine-labelled) sobre 300 frases, no de anotacion humana, por lo que pueden no reflejar el rendimiento real.
- Un 1,3% de las salidas en validacion fueron JSON invalido, lo que exige validacion y reintentos en cualquier pipeline automatizado.
- Solo cubre hindi y tres tipos de entidad (PER, ORG, LOC); no hay soporte documentado para otros idiomas ni para categorias adicionales como MISC, fechas o cantidades.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un modelo generativo ajustado para salida JSON, puede inventar entidades o textos no presentes en la entrada.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial depende tambien de la licencia del modelo base; no se detallan restricciones adicionales.
- El repositorio no registra descargas ni likes, y no hay informacion sobre el pipeline de inferencia ni sobre pruebas fuera del conjunto de validacion.
- El prompt de inferencia depende de una funcion externa (`hindi_ner.build_messages`) no incluida en la model card, lo que anade una dependencia para reproducir el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-smollm2-1.7b-instruct-lr0.0001
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
