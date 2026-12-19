# ntirth005/pilot-smollm2-1.7b-instruct-lr0.0005

## Resumen

`pilot-smollm2-1.7b-instruct-lr0.0005` es un adaptador LoRA publicado por el usuario ntirth005 sobre el modelo base `HuggingFaceTB/SmolLM2-1.7B-Instruct` de Hugging Face. Su proposito concreto es la extraccion de entidades nombradas (NER) en hindi con salida estructurada en JSON, cubriendo las categorias PER (persona), ORG (organizacion) y LOC (localizacion). El adaptador se entreno sobre 4.997 ejemplos derivados del dataset `naamapadam-hi` procesado.

El modelo es relevante como ejemplo de ajuste fino ligero (PEFT/LoRA) para una tarea de extraccion de informacion en un idioma de bajos recursos como el hindi, con un coste de entrenamiento muy bajo: 38,6 minutos totales de GPU en una Tesla T4. El repositorio ocupa 1,5 GB e incluye los pesos del adaptador en formato safetensors, no un modelo completo.

Se trata de un artefacto experimental de validacion (prefijo "pilot"), con 0 descargas y 0 likes en el momento de la consulta, y con metricas de validacion modestas (F1 global de 0,544) obtenidas sobre etiquetado automatico, no sobre anotacion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B-Instruct) con adaptador LoRA |
| Parametros totales | 1,7 mil millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion, pero no se documenta aqui) |
| Idiomas soportados | Hindi (hi); el modelo base soporta ingles y otros idiomas, pero el adaptador esta especializado en hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria `peft`) |

Configuracion LoRA: r=16, alpha=32, dropout=0,05, aplicado a todas las capas lineales. Precision de entrenamiento fp16 mixta con pesos LoRA en fp32.

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-1.7B-Instruct, un transformer decoder-only de 1,7 mil millones de parametros. El ajuste fino emplea LoRA con rango 16, alpha 32 y dropout 0,05 sobre todas las capas lineales, lo que permite entrenar con recursos muy limitados sin modificar los pesos base.

El entrenamiento se realizo sobre 4.997 filas de un fichero `train_pilot_5k.jsonl` derivado del dataset `naamapadam-hi` procesado. Hiperparametros: learning rate 0,0005, scheduler coseno, batch efectivo 16, 313 pasos, semilla 0, precision fp16 mixta con LoRA en fp32, sobre una GPU Tesla T4. Tiempo de entrenamiento de 35,3 minutos y tiempo total de GPU de 38,6 minutos. El checkpoint se selecciono por perdida de validacion (mejor valor 0,0771) y los datos de test no se utilizaron en la seleccion.

El formato de salida esperado es `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`. El prompt de inferencia se define en la funcion `hindi_ner.build_messages` del repositorio del proyecto, no incluido en la model card.

## Capacidades

- Extraccion de entidades nombradas en hindi con salida JSON estructurada en las categorias PER, ORG y LOC.
- Generacion de texto y razonamiento heredados del modelo base SmolLM2-1.7B-Instruct.
- Seguimiento de instrucciones en formato conversacional (el modelo base es una variante Instruct).
- Capacidad multilingue limitada al modelo base; el adaptador esta entrenado exclusivamente en hindi.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Extraccion de entidades en noticias en hindi: el modelo recibe un texto periodistico y devuelve un JSON con personas, organizaciones y localizaciones, util para indexacion y busqueda semantica en un corpus hindi.
- Procesamiento de documentos administrativos en hindi: extraccion de nombres de personas y organismos para poblar bases de datos estructuradas o sistemas de gestion documental.
- Construccion de grafos de conocimiento: alimentar un pipeline que enlace entidades extraidas (PER-ORG-LOC) con relaciones para analisis de redes o visualizacion.
- Anonimizacion y enmascarado de datos personales: detectar entidades PER en textos hindi antes de almacenarlos o compartirlos, como paso previo a la seudonimizacion.
- Enriquecimiento de registros de atencion al cliente: extraer nombres y localizaciones de transcripciones o correos en hindi para clasificacion y enrutamiento automatico.
- Prototipado rapido de tareas NER en hindi: servir como linea base de bajo coste (adaptador de ~1,5 GB, entrenado en menos de 40 minutos de T4) antes de invertir en un modelo mayor o en anotacion humana.
- Investigacion sobre PEFT en idiomas de bajos recursos: referencia reproducible de ajuste LoRA con hiperparametros documentados y particion de validacion sin fuga de test.

## Benchmarks y rendimiento

Metricas de validacion publicadas por el autor sobre 300 frases etiquetadas automaticamente (coincidencia exacta estricta), con un 1,0 % de JSON invalido:

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,596 | 0,599 | 0,597 |
| ORG | 0,429 | 0,474 | 0,450 |
| LOC | 0,591 | 0,610 | 0,600 |
| Global | 0,531 | 0,558 | 0,544 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores corresponden a validacion interna con etiquetado automatico y no a un conjunto de evaluacion independiente anotado por humanos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo de 1,7 mil millones de parametros en fp16 ocupa aproximadamente 3,4 GB de pesos; con cuantizacion de 4 bits el requisito baja a unos 1 GB, pero estos valores no estan documentados por el autor.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4. No se especifican GPU recomendadas para inferencia.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base (1,7B), pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: el adaptador es compatible con la libreria `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `HuggingFaceTB/SmolLM2-1.7B-Instruct` (1,7B parametros, licencia Apache 2.0) es la alternativa directa sin ajuste para NER en hindi, pero no se han encontrado en la busqueda otros adaptadores NER en hindi comparables con metricas publicadas.

| Modelo | Parametros | Contexto | F1 NER hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-smollm2-1.7b-instruct-lr0.0005 | 1,7B (base) + LoRA | No disponible | 0,544 (validacion interna) | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct (base) | 1,7B | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Metricas modestas: F1 global de 0,544, con ORG especialmente debil (F1 0,450). El rendimiento en produccion puede ser insuficiente sin ajuste adicional o verificacion humana.
- Evaluacion sobre etiquetado automatico: las 300 frases de validacion fueron etiquetadas por maquina, por lo que las metricas pueden estar sesgadas respecto a anotacion humana.
- Un 1,0 % de salidas JSON invalido en validacion; en produccion sera necesario un validador y reintentos o fallback.
- Entrenado solo en hindi y solo con tres categorias (PER, ORG, LOC); no cubre otras entidades (fechas, cantidades, MISC) ni otros idiomas.
- Tamano de entrenamiento reducido (4.997 ejemplos) y caracter piloto; no hay evidencia de generalizacion a dominios distintos de `naamapadam-hi`.
- Riesgo de alucinacion heredado del modelo base: puede generar entidades inexistentes o textos que no aparecen en la entrada.
- El prompt de inferencia no esta incluido en la model card; depende de una funcion externa (`hindi_ner.build_messages`) del repositorio del proyecto, lo que dificulta la reproducibilidad directa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador no incluyen garantias ni soporte; el autor no documenta limitaciones de sesgo especificas.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-smollm2-1.7b-instruct-lr0.0005
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset de referencia mencionado: `naamapadam-hi` (no se proporciona URL en la informacion disponible)
- Repositorio del proyecto con `hindi_ner.build_messages`: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
