# ntirth005/pilot-gemma-3-1b-it-lr0.0005

## Resumen

`pilot-gemma-3-1b-it-lr0.0005` es un adaptador LoRA publicado por el usuario `ntirth005` sobre el modelo base `google/gemma-3-1b-it`. Su proposito concreto es la deteccion de entidades nombradas (NER) en hindi, con salida estructurada en JSON y tres tipos de entidad: persona (PER), organizacion (ORG) y localizacion (LOC). El adaptador se entreno sobre 5.000 filas del dataset `naamapadam-hi` procesado, con configuracion LoRA r=16, alpha=32 y dropout 0.05 aplicada a todas las capas lineales.

El modelo no es un modelo fundacional nuevo, sino un ajuste fino ligero (PEFT) pensado para una tarea muy acotada: extraer entidades de texto hindi y devolverlas como JSON valido. Su relevancia es limitada y experimental: se trata de un "pilot" con 0 descargas y 0 likes en el momento de la consulta, entrenado en una Tesla T4 durante unos 50 minutos. Sirve como referencia reproducible de un pipeline de NER en hindi con un modelo de 1.000 millones de parametros, pero no esta pensado como solucion de produccion.

El tamano del repositorio es de 1,1 GB, coherente con el peso del modelo base en safetensors mas los pesos del adaptador. La licencia declarada es Apache 2.0, aunque conviene verificar la compatibilidad con la licencia del modelo base Gemma, que tiene sus propios terminos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA (PEFT) |
| Parametros totales | 1B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Gemma 3 1B, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | hindi (`hi`) para la tarea; el modelo base soporta multilingue, pero el adaptador solo se evaluo en hindi |
| Licencia | apache-2.0 (declarada en el repo; verificar terminos de Gemma 3) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

Configuracion LoRA documentada: r=16, alpha=32, dropout=0.05, aplicada a todas las capas lineales.

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-1b-it`, un transformer decoder-only de 1.000 millones de parametros. El ajuste fino es de tipo LoRA (Low-Rank Adaptation) mediante la libreria `peft`, con rango 16, alpha 32 y dropout 0.05 sobre todas las capas lineales. No se modifica la arquitectura base; se anaden matrices de bajo rango entrenables.

Datos de entrenamiento: 5.000 filas del archivo `train_pilot_5k.jsonl`, derivado del dataset `naamapadam-hi` procesado. Hiperparametros: learning rate 0.0005, scheduler coseno, batch efectivo 16, 313 pasos, semilla 0, precision fp32, GPU Tesla T4, tiempo de entrenamiento 49,9 minutos (53,2 minutos de GPU total). El checkpoint se selecciono por perdida de validacion (mejor valor 0.1292); no se uso el conjunto de test. No se documenta RLHF, DPO ni decodificacion especulativa.

Formato de salida esperado: `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`. El prompt de construccion de mensajes se referencia en `hindi_ner.build_messages` del repositorio del proyecto, no incluido en la ficha.

## Capacidades

- Extraccion de entidades nombradas en hindi con tres categorias: PER (persona), ORG (organizacion) y LOC (localizacion).
- Generacion de salida estructurada en JSON con el esquema `{"entities": [{"text": ..., "type": ...}]}`.
- Evaluacion reportada con exact match estricto sobre 300 frases etiquetadas automaticamente; tasa de JSON invalido del 0,7 %.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue: el adaptador solo se entreno y evaluo en hindi; el modelo base Gemma 3 1B es multilingue, pero el comportamiento fuera de hindi no esta verificado.

## Casos de uso

- Extraccion de entidades en articulos de prensa en hindi: el modelo devuelve personas, organizaciones y lugares en JSON, lo que permite indexar noticias y alimentar bases de datos estructuradas sin postprocesado complejo.
- Anonimizacion de documentos: detectar nombres de personas (PER) y organizaciones (ORG) para enmascararlos antes de compartir textos legales o medicos en hindi.
- Construccion de grafos de conocimiento: poblar un grafo con relaciones entre entidades extraidas de corpus hindi, usando la salida JSON como entrada directa de un pipeline de resolucion de entidades.
- Enriquecimiento de registros de atencion al cliente: extraer nombres de clientes, empresas y ubicaciones de transcripciones o correos en hindi para clasificacion y enrutamiento.
- Prototipado de pipelines de NLP en hindi: servir como linea base reproducible para comparar con modelos NER especializados (por ejemplo, modelos tipo XLM-R o IndicBERT) antes de invertir en un ajuste mayor.
- Extraccion de entidades en corpus historicos o administrativos digitalizados en hindi, donde los modelos NER genericos tienen cobertura limitada.
- Evaluacion academica de tecnicas LoRA de bajo coste: el entrenamiento completo en una T4 en menos de una hora lo convierte en una referencia para experimentos de ajuste eficiente en lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados de validacion reportados por el autor (300 frases etiquetadas automaticamente, exact match estricto, 0,7 % de JSON invalido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0.681 | 0.706 | 0.693 |
| ORG | 0.511 | 0.547 | 0.528 |
| LOC | 0.688 | 0.780 | 0.731 |
| Global | 0.624 | 0.675 | 0.649 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores son de validacion interna con etiquetado automatico, no de un conjunto de test independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 1B en fp16 requiere aproximadamente 2 GB de pesos mas overhead de activaciones y KV cache, y en cuantizacion de 4 bits puede bajar a menos de 1 GB.
- GPU recomendadas: el autor entreno en una Tesla T4; para inferencia son suficientes GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 4 GB o mas de VRAM en fp16, y GPUs integradas o CPU con cuantizacion.
- Opciones de despliegue: el repo esta en formato PEFT/safetensors, por lo que requiere cargar el modelo base `google/gemma-3-1b-it` y fusionar o aplicar el adaptador. No se documentan conversiones a GGUF ni integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ntirth005/pilot-gemma-3-1b-it-lr0.0005` | 1B (base) + LoRA | no disponible | NER hindi (PER/ORG/LOC) en JSON | apache-2.0 (declarada) | Hugging Face, 0 descargas |
| `google/gemma-3-1b-it` | 1B | no disponible | Generacion de texto multilingue | Terminos de Gemma | Hugging Face, ampliamente usado |
| Modelos NER hindi basados en XLM-R / IndicBERT | no disponible | no disponible | NER en hindi | variable | Hugging Face / repos academicos |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada. La comparativa se limita a parametros, tarea y licencia.

## Limitaciones y advertencias

- El adaptador es un piloto experimental con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion externa.
- Las metricas de validacion se obtuvieron con etiquetado automatico y exact match estricto; el F1 global de 0.649 y el F1 de ORG de 0.528 indican un rendimiento moderado, insuficiente para tareas de alta precision sin revision humana.
- Riesgo de alucinacion y de JSON mal formado: aunque la tasa reportada es del 0,7 %, no se documenta comportamiento fuera de la distribucion de entrenamiento.
- Solo se evaluo en hindi; el comportamiento en otros idiomas del modelo base no esta verificado.
- La licencia declarada es Apache 2.0, pero el modelo base Gemma 3 tiene sus propios terminos de uso que pueden imponer restricciones adicionales; conviene revisarlos antes de uso comercial.
- No se documenta longitud de contexto, cuantizaciones soportadas ni requisitos de prompt; el formato de prompt depende de `hindi_ner.build_messages`, no incluido en la ficha.
- Sesgos conocidos: no disponibles; al entrenarse sobre `naamapadam-hi`, hereda los sesgos y la cobertura limitada de ese corpus.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-gemma-3-1b-it-lr0.0005
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de referencia: `naamapadam-hi` (no se proporciona URL en la informacion disponible)
- Repositorio del proyecto (referenciado como `hindi_ner.build_messages`): no disponible
