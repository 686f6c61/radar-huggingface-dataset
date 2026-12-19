# ntirth005/pilot-gemma-3-1b-it-lr0.001

## Resumen

pilot-gemma-3-1b-it-lr0.001 es un adaptador LoRA sobre el modelo base google/gemma-3-1b-it, desarrollado por el usuario ntirth005, orientado a reconocimiento de entidades nombradas (NER) en hindi con salida estructurada en JSON. El adaptador se ha entrenado sobre 5.000 filas del conjunto naamapadam-hi y reconoce tres tipos de entidad: persona (PER), organizacion (ORG) y localizacion (LOC).

El modelo resuelve el problema de extraer entidades nombradas de texto en hindi devolviendo un objeto JSON con el formato `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`, lo que facilita su integracion en pipelines de procesamiento de lenguaje natural sin necesidad de post-procesado complejo. Al estar construido como adaptador PEFT sobre Gemma 3 1B, el coste de inferencia y de almacenamiento es reducido en comparacion con modelos NER de mayor tamano.

Es relevante como ejemplo de ajuste fino ligero (LoRA) para una tarea concreta y un idioma con menor cobertura que el ingles, con un entrenamiento reproducible documentado (313 pasos, batch efectivo 16, precision fp32, GPU Tesla T4, 47,3 minutos). El repositorio ocupa 1,1 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder google/gemma-3-1b-it |
| Parametros totales | No disponible (adaptador LoRA con r=16, alpha=32, dropout=0,05 sobre todas las capas lineales; el modelo base es de 1B parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a todas las capas lineales del modelo base google/gemma-3-1b-it. El entrenamiento se realizo sobre 5.000 filas del fichero `train_pilot_5k.jsonl`, derivado del conjunto naamapadam-hi procesado, con una tasa de aprendizaje de 0,001, planificador coseno, batch efectivo de 16, 313 pasos, semilla 0 y precision fp32 sobre una GPU Tesla T4. El tiempo de entrenamiento fue de 47,3 minutos (51,1 minutos de GPU total).

El checkpoint se selecciono por perdida de validacion (mejor valor 0,1386) y los datos de test no se utilizaron durante el proceso. La salida del modelo sigue el esquema JSON `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}` y el prompt de entrenamiento se define en la funcion `hindi_ner.build_messages` del repositorio del proyecto.

## Capacidades

- Reconocimiento de entidades nombradas en hindi para las categorias PER (persona), ORG (organizacion) y LOC (localizacion).
- Generacion de salida estructurada en JSON con el esquema `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`.
- Procesamiento de texto en hindi (unico idioma declarado).
- Capacidades heredadas del modelo base Gemma 3 1B instruct, no evaluadas especificamente en esta ficha.
- Soporte de tool calling, agentes, vision o modo de razonamiento: no disponible en la informacion proporcionada para este adaptador.

## Casos de uso

- Extraccion de entidades en articulos de prensa en hindi: el adaptador devuelve directamente un JSON con personas, organizaciones y localizaciones, lo que permite indexar noticias y construir bases de conocimiento sin reglas manuales.
- Anonimizacion y enmascarado de datos personales: al detectar entidades PER en textos en hindi, se pueden sustituir nombres propios antes de almacenar o compartir documentos.
- Enriquecimiento de bases de datos documentales: procesar lotes de documentos en hindi para poblar tablas de entidades y relaciones con salida JSON lista para ingesta.
- Analisis de redes de menciones en redes sociales: extraer organizaciones y localizaciones de publicaciones en hindi para estudios de opinion o seguimiento de eventos.
- Preprocesado para sistemas de recuperacion de informacion: etiquetar entidades en corpus en hindi para mejorar la busqueda facetada por persona, organizacion o lugar.
- Clasificacion de correspondencia o formularios: identificar nombres de personas y lugares en solicitudes o comunicaciones en hindi para su enrutamiento automatico.
- Evaluacion comparativa de adaptadores LoRA: servir como referencia reproducible para experimentos de ajuste fino en tareas NER con idiomas de bajos recursos.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (300 frases etiquetadas automaticamente, coincidencia exacta estricta, 0,3 % de JSON invalido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,640 | 0,685 | 0,662 |
| ORG | 0,506 | 0,555 | 0,529 |
| LOC | 0,679 | 0,764 | 0,719 |
| Global | 0,606 | 0,667 | 0,635 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 1B parametros, el consumo es reducido y cabe en GPU de consumo general.
- GPU recomendadas: el adaptador se entreno en una Tesla T4; para inferencia son suficientes GPU consumer de gama media con al menos 4-8 GB de VRAM (estimacion no confirmada en la informacion proporcionada).
- Cabe en GPU consumer: si, al estar basado en un modelo de 1B parametros (modelo concreto no especificado).
- Opciones de despliegue: la libreria declarada es PEFT, por lo que el despliegue natural es mediante transformers + PEFT; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el adaptador se apoya en google/gemma-3-1b-it (1B parametros, licencia del modelo base no detallada en esta ficha) y declara licencia Apache 2.0 para el adaptador; no hay datos de rendimiento de alternativas NER en hindi para comparar.

## Limitaciones y advertencias

- El modelo solo esta entrenado y declarado para hindi; su rendimiento en otros idiomas no esta evaluado.
- El F1 global en validacion es 0,635, con ORG como la clase mas debil (F1 0,529), lo que indica precision limitada en organizaciones.
- La validacion se realizo sobre 300 frases etiquetadas automaticamente, no por anotadores humanos, por lo que las metricas pueden estar sesgadas por el etiquetado maquina.
- Existe un 0,3 % de salidas con JSON invalido en validacion, por lo que en produccion conviene validar y reintentar el parseo.
- El adaptador depende del modelo base google/gemma-3-1b-it; las restricciones de licencia del modelo base deben revisarse antes de uso comercial, aunque el adaptador declare Apache 2.0.
- No se especifican sesgos conocidos ni limitaciones de longitud de contexto en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-gemma-3-1b-it-lr0.001
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Repositorio del proyecto (mencionado en la model card, sin URL): funcion `hindi_ner.build_messages`
