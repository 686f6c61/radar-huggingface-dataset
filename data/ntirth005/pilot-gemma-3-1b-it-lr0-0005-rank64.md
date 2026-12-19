# ntirth005/pilot-gemma-3-1b-it-lr0.0005-rank64

## Resumen

`pilot-gemma-3-1b-it-lr0.0005-rank64` es un adaptador LoRA entrenado por el usuario ntirth005 sobre el modelo base `google/gemma-3-1b-it`, orientado a la extraccion de entidades nombradas (NER) en hindi con salida en formato JSON. El adaptador se ha afinado sobre 5000 filas del conjunto de datos procesado naamapadam-hi, con el objetivo de que el modelo genere directamente un objeto JSON con las entidades detectadas y su tipo (PER, ORG, LOC).

El modelo resuelve un problema concreto: obtener salidas estructuradas y parseables para NER en hindi sin necesidad de un pipeline clasico de etiquetado secuencial. Al estar construido como un adaptador PEFT sobre un modelo de 1B de parametros, su huella de almacenamiento y computo es reducida, lo que facilita su despliegue en entornos con recursos limitados, como una unica GPU consumer.

Su relevancia actual radica en la combinacion de un modelo base pequeno y moderno (Gemma 3 1B instruct) con un adaptador ligero especializado en una tarea y un idioma poco cubiertos por los modelos generalistas. La licencia Apache 2.0 del adaptador y el formato PEFT estandar facilitan su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only `google/gemma-3-1b-it` |
| Parametros totales | No disponible para el adaptador; modelo base de 1B de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Hindi (`hi`) para la tarea afinada; el modelo base soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT); tamano del repo 4.4 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA configurado con rango r=64, alpha=128, dropout=0.05 y aplicado a todas las capas lineales del modelo base `google/gemma-3-1b-it`. El entrenamiento se realizo sobre 5000 filas del archivo `train_pilot_5k.jsonl`, procedente del dataset procesado naamapadam-hi, con una tasa de aprendizaje de 0.0005, scheduler coseno, batch efectivo de 16, 313 pasos, semilla 0 y precision fp32 sobre una GPU Tesla T4. El tiempo de entrenamiento fue de 51.8 minutos y el tiempo total de GPU de 54.7 minutos.

La seleccion del checkpoint se hizo por perdida de validacion (mejor valor 0.1410), sin usar datos de test. La validacion se realizo sobre 300 frases etiquetadas automaticamente con coincidencia exacta estricta, obteniendo un 0.0% de JSON invalido. El formato de salida esperado es `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`, y el prompt de entrenamiento se documenta en la funcion `hindi_ner.build_messages` del repositorio del proyecto.

## Capacidades

- Extraccion de entidades nombradas en hindi con salida JSON estructurada.
- Deteccion de tres tipos de entidad: persona (PER), organizacion (ORG) y localizacion (LOC).
- Generacion de salida parseable con validacion estricta de formato JSON (0.0% de JSON invalido en validacion).
- Capacidades heredadas del modelo base Gemma 3 1B instruct, no evaluadas especificamente en esta ficha.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Extraccion de entidades en articulos de prensa en hindi: el modelo recibe una frase o parrafo y devuelve un JSON con las entidades PER, ORG y LOC, integrable directamente en un pipeline de indexacion o analisis.
- Enriquecimiento de bases de datos documentales: procesar lotes de textos en hindi para poblar campos estructurados de personas, organizaciones y lugares sin necesidad de anotacion manual.
- Analisis de redes de menciones: extraer entidades de forma consistente en corpus en hindi para construir grafos de co-ocurrencia entre personas, organizaciones y localizaciones.
- Preprocesado para sistemas de recuperacion: usar las entidades extraidas como metadatos filtrables en un motor de busqueda sobre documentos en hindi.
- Moderacion y clasificacion de contenido: identificar organizaciones y personas mencionadas en textos generados por usuarios para aplicar politicas de contenido.
- Prototipado rapido de tareas NER en hindi: al ser un adaptador PEFT sobre un modelo de 1B, permite iterar y desplegar en una GPU consumer sin infraestructura dedicada.
- Integracion en pipelines de datos con salida JSON: el formato de salida validado (0.0% de JSON invalido) reduce la necesidad de postprocesado y facilita el consumo por parte de sistemas posteriores.

## Benchmarks y rendimiento

Resultados de validacion sobre 300 frases etiquetadas automaticamente (coincidencia exacta estricta, 0.0% de JSON invalido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0.657 | 0.690 | 0.673 |
| ORG | 0.495 | 0.547 | 0.519 |
| LOC | 0.692 | 0.748 | 0.719 |
| Global | 0.610 | 0.659 | 0.634 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 1B de parametros y el adaptador LoRA anade una fraccion minima, por lo que la inferencia en fp16/bf16 deberia situarse en torno a 2-3 GB de VRAM, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4; para inferencia cabe en GPUs consumer de gama media como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque no se documenta una medicion concreta.
- Opciones de despliegue: al ser un adaptador PEFT sobre Gemma 3 1B, puede cargarse con la libreria `peft` de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-gemma-3-1b-it-lr0.0005-rank64 | Adaptador sobre 1B | No disponible | NER en hindi (JSON) | Apache 2.0 | Hugging Face (PEFT) |
| google/gemma-3-1b-it | 1B | No disponible | Modelo base instruct | Gemma Terms of Use | Hugging Face |
| Modelos NER hindi clasicos (p. ej. basados en XLM-R) | No disponible | No disponible | NER en hindi | Variable | No disponible en la informacion |

No se dispone de datos comparativos de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado unicamente en hindi y en la tarea NER; su uso fuera de ese dominio no esta validado.
- Los resultados de validacion se obtuvieron sobre datos etiquetados automaticamente, no sobre anotaciones humanas, por lo que las metricas pueden no reflejar el rendimiento real en produccion.
- El rendimiento en la entidad ORG es el mas bajo (F1 de 0.519), con precision de 0.495, lo que indica riesgo de falsos positivos en organizaciones.
- No se documenta la longitud de contexto soportada por el adaptador ni el comportamiento con textos largos.
- El modelo base Gemma 3 1B tiene sus propios terminos de uso que deben respetarse ademas de la licencia Apache 2.0 del adaptador.
- Riesgo de alucinacion inherente a los modelos generativos: el modelo podria inventar entidades o tipos no presentes en el texto, aunque el formato JSON se valide correctamente.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; no debe asumirse su disponibilidad.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-gemma-3-1b-it-lr0.0005-rank64
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
