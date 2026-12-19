# ntirth005/pilot-gemma-3-1b-it-lr0.0001

## Resumen

pilot-gemma-3-1b-it-lr0.0001 es un adaptador LoRA (PEFT) desarrollado por el usuario ntirth005 sobre el modelo base google/gemma-3-1b-it, orientado al reconocimiento de entidades nombradas (NER) en hindi con salida en formato JSON. El adaptador se ha entrenado especificamente para extraer entidades de tipo PER (persona), ORG (organizacion) y LOC (localizacion) a partir de texto en hindi, devolviendo un objeto JSON con la lista de entidades detectadas.

Es un modelo de investigacion experimental (el nombre incluye "pilot") con 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido validado por la comunidad. Su interes radica en ser un ejemplo concreto de ajuste fino con LoRA sobre un modelo pequeno (Gemma 3 1B) para una tarea de extraccion de informacion estructurada en un idioma de bajos recursos como el hindi, con una tasa de JSON invalido del 0,3 % en validacion.

Al estar construido sobre Gemma 3 1B, hereda las capacidades del modelo base (generacion de texto, instrucciones, contexto amplio) y anade la capacidad especifica de NER en hindi. Su licencia Apache 2.0 y su tamano reducido lo hacen facilmente desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B) con adaptador LoRA (r=16, alpha=32, dropout=0.05) en todas las capas lineales |
| Parametros totales | No disponible (modelo base Gemma 3 1B; el adaptador LoRA anade parametros adicionales no cuantificados en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 1B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion dependera del modelo base) |
| Idiomas soportados | Hindi (hi) para la tarea NER; el modelo base soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); modelo base en safetensors |
| Tamano del repo | 1,1 GB |
| Libreria | PEFT |
| Modelo base | google/gemma-3-1b-it |
| Hiperparametros de entrenamiento | lr 0.0001, cosine, batch efectivo 16, 313 pasos, seed 0, precision fp32 |
| Hardware de entrenamiento | GPU Tesla T4, 43,2 min de entrenamiento, 46,0 min totales de GPU |
| Dataset de entrenamiento | train_pilot_5k.jsonl (5000 filas) del dataset naamapadam-hi procesado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-1b-it, un transformer decoder-only de 1B parametros de la familia Gemma 3 de Google. El ajuste fino se realiza mediante LoRA con rango 16, alpha 32 y dropout 0,05, aplicado a todas las capas lineales del modelo base. Se entrenó durante 313 pasos con tasa de aprendizaje 0,0001, programacion coseno, batch efectivo 16, semilla 0 y precision fp32 sobre una GPU Tesla T4.

El dataset de entrenamiento consta de 5000 filas del dataset naamapadam-hi procesado, orientado a NER en hindi. El checkpoint se selecciono por perdida de validacion (mejor valor 0,1461) y los datos de test nunca se utilizaron. La validacion se realizo sobre 300 frases etiquetadas automaticamente con coincidencia exacta estricta, obteniendo un 0,3 % de JSON invalido. La salida esperada del modelo es un objeto JSON con la estructura `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`, y el prompt de instrucciones se define en la funcion `hindi_ner.build_messages` del repositorio del proyecto.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en hindi para las categorias PER (persona), ORG (organizacion) y LOC (localizacion).
- Generacion de salida estructurada en JSON con la lista de entidades detectadas.
- Capacidades heredadas del modelo base Gemma 3 1B: generacion de texto, seguimiento de instrucciones y razonamiento basico.
- Soporte multilingue limitado al modelo base; la tarea especifica esta entrenada solo para hindi.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Extraccion de entidades en articulos de noticias en hindi: el modelo recibe el texto y devuelve un JSON con personas, organizaciones y localizaciones mencionadas, util para sistemas de indexacion y busqueda semantica en medios en hindi.
- Enriquecimiento de bases de datos documentales: procesar lotes de documentos en hindi para poblar campos estructurados (autores, entidades citadas, lugares) en un pipeline ETL.
- Analisis de redes sociales y opinion publica en hindi: detectar organizaciones y personas mencionadas en publicaciones para monitorizacion de marca o analisis de tendencias.
- Construccion de grafos de conocimiento: alimentar un grafo con relaciones entre entidades extraidas de corpus en hindi, usando la salida JSON como entrada directa.
- Anonimizacion y cumplimiento normativo: identificar nombres de personas y organizaciones en documentos en hindi para aplicar tecnicas de redaccion o seudonimizacion.
- Prototipado rapido de sistemas de informacion: al ser un adaptador LoRA pequeno sobre un modelo de 1B, permite iterar rapidamente en tareas de extraccion de informacion sin requerir infraestructura de gran escala.
- Investigacion academica en NLP para idiomas de bajos recursos: servir como linea base reproducible (semilla 0, hiperparametros documentados) para comparar estrategias de ajuste fino en NER hindi.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (300 frases etiquetadas automaticamente, coincidencia exacta estricta, 0,3 % de JSON invalido):

| Tipo de entidad | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,645 | 0,655 | 0,650 |
| ORG | 0,455 | 0,510 | 0,481 |
| LOC | 0,658 | 0,687 | 0,672 |
| Global | 0,578 | 0,614 | 0,596 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 1B parametros, la inferencia en fp16 requiere aproximadamente 2-3 GB de VRAM para el modelo base mas el adaptador, y menos de 1 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; el entrenamiento se realizo en una Tesla T4, lo que indica que el ajuste fino es viable en GPUs de gama media.
- Cabe en GPU de consumo: si, en GPUs como RTX 3060, RTX 4060, RTX 4090 o similares con 8 GB o mas; en cuantizacion podria caber en GPUs con 4 GB.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con la libreria transformers y PEFT; es compatible con vLLM, TGI y llama.cpp si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-gemma-3-1b-it-lr0.0001 | Base 1B + LoRA | No disponible | NER hindi (JSON) | Apache 2.0 | Hugging Face (0 descargas) |
| google/gemma-3-1b-it | 1B | No disponible | Generacion de texto e instrucciones | Gemma Terms of Use | Hugging Face (oficial) |
| Modelos NER hindi especializados (p. ej. basados en MuRIL o IndicBERT) | No disponible | No disponible | NER hindi | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento con alternativas en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El modelo es un piloto experimental con 0 descargas y 0 likes; no ha sido validado por la comunidad ni por evaluaciones independientes.
- El F1 global en validacion es 0,596, con un rendimiento especialmente bajo en la categoria ORG (F1 0,481), lo que limita su uso en produccion sin ajuste adicional.
- La validacion se realizo sobre datos etiquetados automaticamente (machine-labelled), no sobre anotaciones humanas, lo que puede sobreestimar o sesgar las metricas.
- El modelo esta entrenado exclusivamente para hindi; su rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: al ser un modelo generativo que produce JSON, puede inventar entidades o producir estructuras invalidas (0,3 % de JSON invalido en validacion), por lo que se recomienda validacion posterior de la salida.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el modelo base google/gemma-3-1b-it esta sujeto a los Gemma Terms of Use, que deben respetarse en uso comercial.
- No se documentan sesgos especificos, pero al entrenarse sobre un dataset limitado (5000 filas) es probable que presente sesgos de dominio y cobertura limitada de entidades.
- El prompt de inferencia debe seguir el formato de `hindi_ner.build_messages` del repositorio del proyecto; no se documenta el prompt exacto en la model card.
- La longitud de contexto efectiva para la tarea NER no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntirth005/pilot-gemma-3-1b-it-lr0.0001
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset naamapadam-hi: no disponible como enlace directo en la informacion proporcionada
- Repositorio del proyecto (mencionado como "project repo" para `hindi_ner.build_messages`): no disponible como enlace en la informacion proporcionada
- Paper o blog: no disponible
