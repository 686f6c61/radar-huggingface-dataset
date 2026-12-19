# ntirth005/pilot-qwen3-1.7b-lr0.0005

## Resumen

pilot-qwen3-1.7b-lr0.0005 es un adaptador LoRA para reconocimiento de entidades nombradas (NER) en hindi, construido sobre el modelo base Qwen/Qwen3-1.7B. Lo desarrolla el usuario ntirth005 y se publica en Hugging Face bajo licencia Apache 2.0. El adaptador se entrenó sobre el conjunto naamapadam-hi procesado y produce como salida entidades en formato JSON con los tipos PER, ORG y LOC.

El modelo resuelve una tarea concreta: extraer entidades nombradas de texto en hindi y devolverlas como JSON estructurado, lo que facilita su integración en pipelines de extracción de información. El adaptador tiene rango 16 y se aplica a todas las capas lineales del modelo base, con un tamaño de repositorio de 1.5 GB. Su relevancia radica en que demuestra un flujo de ajuste fino ligero (LoRA) sobre un modelo Qwen3 pequeño para una tarea de PNL de bajo recurso como el hindi, con métricas de validación publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32, dropout=0.05) sobre modelo base Qwen/Qwen3-1.7B; se aplica a todas las capas lineales |
| Parametros totales | No disponible (el adaptador se publica como PEFT/LoRA; el modelo base Qwen3-1.7B tiene 1.7B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el adaptador se entrenó en fp16 mixto con pesos LoRA en fp32) |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El adaptador se basa en Qwen/Qwen3-1.7B, un transformer pequeño de la familia Qwen3. El ajuste fino se realizó con LoRA de rango 16 y alpha 32, dropout 0.05, aplicado a todas las capas lineales del modelo base. El entrenamiento usó 4998 filas de un conjunto de entrenamiento piloto (train_pilot_5k.jsonl) derivado del dataset naamapadam-hi procesado.

Los hiperparámetros publicados son: tasa de aprendizaje 0.0005 con planificador coseno, batch efectivo 16, 313 pasos, semilla 0, precisión fp16 mixta con pesos LoRA en fp32, sobre una GPU Tesla T4. El tiempo de entrenamiento fue de 34.5 minutos (39.0 minutos de GPU total). El checkpoint se seleccionó por pérdida de validación (mejor valor 0.0632) y no se usó datos de test. La salida del modelo sigue el formato JSON `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`, y el prompt de entrenamiento se documenta en la función `hindi_ner.build_messages` del repositorio del proyecto.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en hindi para las categorías PER (persona), ORG (organización) y LOC (ubicación).
- Generación de salida estructurada en JSON con la lista de entidades detectadas.
- Extracción de entidades a partir de texto en hindi, orientada a pipelines de información.
- Capacidad de ajuste ligero: el adaptador se puede cargar sobre el modelo base Qwen3-1.7B mediante PEFT.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.
- Capacidades multilingües: solo hindi según la model card.

## Casos de uso

- Extracción de entidades en documentos en hindi: el modelo devuelve JSON con entidades PER, ORG y LOC, adecuado para indexar nombres de personas, organizaciones y lugares en corpus hindi.
- Enriquecimiento de bases de datos de noticias en hindi: se puede procesar texto y poblar campos estructurados de entidades para búsqueda y análisis.
- Preprocesamiento para sistemas de recuperación de información: las entidades extraídas pueden alimentar índices o grafos de conocimiento.
- Anonimización o etiquetado de datos: la detección de personas y organizaciones permite marcar o enmascarar entidades en conjuntos de datos en hindi.
- Análisis de redes de relaciones: al extraer ORG y PER de forma estructurada se pueden construir relaciones entre actores en textos hindi.
- Integración en pipelines de PNL con modelos pequeños: al ser un adaptador LoRA sobre Qwen3-1.7B, se puede desplegar con requisitos de hardware moderados para tareas de extracción en producción.
- Evaluación comparativa de NER en hindi: sirve como referencia reproducible (semilla 0, hiperparámetros publicados) para experimentos de ajuste fino en hindi.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (300 frases etiquetadas automáticamente, coincidencia exacta estricta, 1.0% de JSON inválido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0.714 | 0.787 | 0.749 |
| ORG | 0.607 | 0.551 | 0.577 |
| LOC | 0.710 | 0.707 | 0.709 |
| Overall | 0.678 | 0.674 | 0.676 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen3-1.7B en fp16 requiere aproximadamente 3.4 GB de pesos, más el adaptador LoRA y el overhead de inferencia.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4; para inferencia son suficientes GPUs consumer con al menos 4-6 GB de VRAM.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, siempre que se disponga de VRAM suficiente para el modelo base en fp16 o cuantizado.
- Opciones de despliegue: carga mediante PEFT sobre Qwen3-1.7B; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros adaptadores NER en hindi en la información proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3-1.7B es un transformer de 1.7B parámetros con licencia Apache 2.0; no se han encontrado en la información disponible alternativas comparables con métricas publicadas para NER en hindi.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente para hindi; su rendimiento en otros idiomas no está documentado.
- Las métricas de validación se obtuvieron sobre datos etiquetados automáticamente (300 frases), por lo que pueden no reflejar el rendimiento en datos anotados manualmente.
- El F1 para ORG es el más bajo (0.577), lo que indica menor fiabilidad en la detección de organizaciones.
- Se reporta un 1.0% de salidas JSON inválidas en validación, por lo que en producción conviene validar y reparar la salida.
- El modelo se entrenó con un conjunto piloto de 4998 filas; el rendimiento puede mejorar con más datos y ajuste de hiperparámetros.
- No se documentan sesgos específicos ni riesgos de alucinación más allá de los propios de un modelo de 1.7B.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3-1.7B y del dataset naamapadam-hi.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un experimento piloto sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-qwen3-1.7b-lr0.0005
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset naamapadam-hi: no disponible en la información proporcionada
- Repositorio del proyecto (referenciado en la model card): no disponible en la información proporcionada
