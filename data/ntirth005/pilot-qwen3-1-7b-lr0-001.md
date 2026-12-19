# ntirth005/pilot-qwen3-1.7b-lr0.001

## Resumen

`pilot-qwen3-1.7b-lr0.001` es un adaptador LoRA de PEFT construido sobre el modelo base `Qwen/Qwen3-1.7B` de Alibaba Qwen, publicado por el usuario `ntirth005` en Hugging Face. Su proposito concreto es la extraccion de entidades nombradas (NER) en hindi, devolviendo el resultado como un objeto JSON con entidades de tipo PER (persona), ORG (organizacion) y LOC (localizacion). El adaptador se entreno sobre un subconjunto de 4.998 filas del dataset `naamapadam-hi` procesado.

El modelo no es un LLM generalista, sino un adaptador especializado de ~1,7 mil millones de parametros base mas pesos LoRA (r=16, alpha=32) aplicados a todas las capas lineales. Su relevancia es practica: demuestra un flujo de trabajo de ajuste fino de bajo coste (34,5 minutos en una Tesla T4) para una tarea estructurada concreta, con un formato de salida JSON estricto que facilita su integracion en pipelines de extraccion de informacion.

El checkpoint se selecciono por perdida de validacion (mejor 0,0634) sobre 300 frases etiquetadas automaticamente, sin usar datos de test. El repo ocupa 1,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | ~1,7B (modelo base) + adaptador LoRA r=16, alpha=32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos LoRA en fp32, entrenamiento fp16 mixto) |
| Idiomas soportados | Hindi (hi); el modelo base Qwen3 es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-1.7B`, un transformer decoder-only de la familia Qwen3. La configuracion LoRA usa rango 16, alpha 32, dropout 0,05 y se aplica a todas las capas lineales del modelo base. El entrenamiento se realizo sobre 4.998 filas del dataset `naamapadam-hi` procesado (archivo `train_pilot_5k.jsonl`), con tasa de aprendizaje 0,001, scheduler coseno, batch efectivo de 16, 313 pasos, semilla 0 y precision fp16 mixta (pesos LoRA en fp32). El entrenamiento completo duro 34,5 minutos en una GPU Tesla T4, con un tiempo total de GPU de 39,2 minutos.

La innovacion principal es el formato de salida estructurado: el modelo genera `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`, lo que permite consumir la salida directamente como JSON sin postprocesado complejo. El prompt utilizado se define en `hindi_ner.build_messages` del repositorio del proyecto. La seleccion del checkpoint se hizo por perdida de validacion (mejor 0,0634) y los datos de test nunca se utilizaron.

## Capacidades

- Extraccion de entidades nombradas (NER) en hindi con tres tipos: PER, ORG y LOC.
- Generacion de salida en formato JSON estricto con la estructura `{"entities": [...]}`.
- Capacidad de seguir instrucciones mediante prompt (definido en `hindi_ner.build_messages`).
- El modelo base Qwen3-1.7B aporta generacion de texto, razonamiento y generacion de codigo, aunque el adaptador esta especializado en NER.
- Soporte multilingue heredado del modelo base (Qwen3), aunque el adaptador solo se entreno en hindi.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento (etiquetas think) especifico para este adaptador.

## Casos de uso

- Extraccion de entidades en documentos hindi: el adaptador convierte texto en hindi en un JSON de entidades PER/ORG/LOC, adecuado para pipelines de extraccion de informacion en noticias, contratos o registros administrativos.
- Enriquecimiento de bases de datos: procesar lotes de frases en hindi y poblar tablas de personas, organizaciones y localizaciones de forma automatizada.
- Indexacion semantica y busqueda: extraer entidades antes de indexar documentos para mejorar la recuperacion por entidad.
- Analisis de redes de relaciones: identificar personas y organizaciones co-ocurrentes en textos hindi para construir grafos de relaciones.
- Anonimizacion y privacidad: detectar nombres de personas y localizaciones en hindi para enmascararlos antes de compartir documentos.
- Validacion de calidad de datos: comprobar la consistencia de etiquetado NER en corpus hindi comparando la salida del modelo con anotaciones existentes.
- Prototipado rapido de NER: servir como linea base de bajo coste (adaptador pequeno sobre modelo de 1,7B) antes de invertir en un modelo mayor o en anotacion manual.

## Benchmarks y rendimiento

Resultados de validacion sobre 300 frases etiquetadas automaticamente (coincidencia exacta estricta, 1,0% de JSON invalido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,710 | 0,756 | 0,732 |
| ORG | 0,590 | 0,559 | 0,574 |
| LOC | 0,716 | 0,728 | 0,722 |
| Global | 0,671 | 0,675 | 0,673 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en fp16 requiere aproximadamente 3,4-4 GB de VRAM; con cuantizacion de 4 bits puede bajar a ~1,5-2 GB. El adaptador LoRA anade una cantidad despreciable de memoria.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; una RTX 3060, RTX 4090 o Tesla T4 son suficientes. El entrenamiento se realizo en una Tesla T4.
- Cabe en GPU de consumo: si, en GPUs consumer con 6 GB o mas en fp16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3-1.7B, puede servirse con vLLM, TGI, llama.cpp (tras conversion a GGUF) u Ollama, cargando el modelo base y aplicando el adaptador LoRA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-qwen3-1.7b-lr0.001 | ~1,7B + LoRA | No disponible | NER hindi (JSON) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible | LLM generalista multilingue | Apache 2.0 | Hugging Face |
| Modelos NER hindi especializados | No disponible | No disponible | NER hindi | Variable | No disponible |

El modelo base Qwen3-1.7B es la referencia directa: un LLM generalista multilingue con capacidades de razonamiento y codigo, mientras que este adaptador lo especializa en NER hindi con salida JSON. No se dispone de datos de benchmarks de modelos NER hindi comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo se entreno en hindi; su rendimiento en otros idiomas no esta garantizado aunque el modelo base sea multilingue.
- El rendimiento en ORG es notablemente inferior (F1 0,574) frente a PER (0,732) y LOC (0,722), lo que limita su uso en tareas donde las organizaciones sean criticas.
- La validacion se realizo sobre 300 frases etiquetadas automaticamente, no por anotadores humanos, por lo que las metricas pueden no reflejar el rendimiento real en datos de produccion.
- Existe un 1,0% de salidas con JSON invalido, lo que requiere manejo de errores en el pipeline.
- Riesgo de alucinacion inherente a los LLM: el modelo puede inventar entidades o textos que no aparecen en la entrada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene sus propios terminos que deben verificarse.
- No se documenta la longitud de contexto soportada ni el comportamiento con textos largos.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntirth005/pilot-qwen3-1.7b-lr0.001
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- README del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/README.md
- Qwen3-1.7B en Qualcomm AI Hub: https://aihub.qualcomm.com/models/qwen3_1_7b
- Qwen3-1.7B en Together AI: https://www.together.ai/models/qwen3-1-7b
- Qwen3-1.7B en Hailo-10H: https://hailo.ai/products/hailo-software/model-explorer/generative-ai/qwen3-1-7b-instruct/
