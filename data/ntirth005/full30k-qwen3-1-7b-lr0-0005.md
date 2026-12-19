# ntirth005/full30k-qwen3-1.7b-lr0.0005

## Resumen

`ntirth005/full30k-qwen3-1.7b-lr0.0005` es un adaptador LoRA de PEFT publicado por el usuario ntirth005 sobre el modelo base `Qwen/Qwen3-1.7B`, especializado en reconocimiento de entidades nombradas (NER) en hindi con salida en formato JSON. El adaptador se ha entrenado sobre 30 000 filas del conjunto procesado naamapadam-hi y devuelve entidades tipificadas como PER (persona), ORG (organización) y LOC (localización).

El interés del modelo radica en su enfoque: en lugar de un clasificador token a token, se emplea un LLM generativo de 1,7 B parámetros con un adaptador LoRA de rango 16 para emitir directamente un objeto JSON con el listado de entidades detectadas. Esto simplifica la integración en pipelines que ya consumen JSON y permite reutilizar el modelo base para otras tareas. La licencia Apache 2.0 facilita su uso comercial, aunque la calidad medida en validación es moderada (F1 global 0,701).

El adaptador tiene un tamaño de repositorio de 1,9 GB y está etiquetado para la librería `peft`, con el modelo base `Qwen/Qwen3-1.7B` como referencia de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-1.7B (transformer decoder-only) |
| Parametros totales | No disponible (el adaptador LoRA se describe con r=16, alpha=32, dropout=0,05 sobre todas las capas lineales; el modelo base es de 1,7 B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B, no declarada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre `Qwen/Qwen3-1.7B`, un transformer decoder-only. El adaptador usa rango r=16, alpha=32, dropout de 0,05 y se aplica en todas las capas lineales. El entrenamiento se realizó sobre el fichero `/kaggle/working/data/train_rules_30k.jsonl` (30 000 filas) derivado del conjunto procesado naamapadam-hi, con precisión fp16 mixta (pesos LoRA en fp32), learning rate 0,0005, scheduler coseno, batch efectivo de 16, 1875 pasos, semilla 0 y una GPU Tesla T4. El tiempo de entrenamiento registrado es de 183,7 minutos (191,9 minutos de GPU totales).

El checkpoint se seleccionó por pérdida de validación (mejor valor 0,0526) sin usar los datos de test. La salida esperada es un objeto JSON con el formato `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`. El prompt exacto se define en la función `hindi_ner.build_messages` del repositorio del proyecto, no incluido en la model card.

## Capacidades

- Reconocimiento de entidades nombradas en hindi limitado a tres tipos: PER (persona), ORG (organización) y LOC (localización).
- Generación de salida estructurada en JSON con la lista de entidades detectadas.
- Ejecución como adaptador PEFT sobre Qwen3-1.7B, por lo que hereda las capacidades generativas del modelo base cuando se combina con él.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multimodales: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card declara únicamente hindi.

## Casos de uso

- Extracción de entidades en textos noticiosos en hindi: el adaptador devuelve directamente un JSON con personas, organizaciones y localizaciones, lo que permite indexar noticias en un buscador o en un sistema de analítica sin postprocesado complejo.
- Anonimización previa a publicación: al detectar nombres de personas (PER) en documentos en hindi, se pueden enmascarar antes de compartir textos con terceros.
- Construcción de grafos de conocimiento: las entidades ORG y LOC extraídas pueden alimentar un grafo de relaciones entre organizaciones y ubicaciones a partir de corpus en hindi.
- Enriquecimiento de bases de datos documentales: procesar lotes de documentos en hindi para poblar campos estructurados de entidades con el JSON generado.
- Filtrado y clasificación de menciones: en un pipeline de moderación o de monitorización de medios, usar las entidades detectadas para agrupar noticias por persona u organización.
- Prototipado de asistentes de extracción de información: integrar el adaptador en una demo que reciba texto en hindi y devuelva entidades en JSON, aprovechando la licencia Apache 2.0 para uso interno y comercial.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (300 frases etiquetadas automáticamente, coincidencia exacta estricta; 1,0 % de JSON inválido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,728 | 0,787 | 0,756 |
| ORG | 0,645 | 0,567 | 0,603 |
| LOC | 0,750 | 0,744 | 0,747 |
| Global | 0,709 | 0,693 | 0,701 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA añade una carga mínima sobre el modelo base Qwen3-1.7B (1,9 GB de repositorio para el adaptador).
- GPU recomendadas: no disponible; el entrenamiento se realizó en una Tesla T4.
- Cabe en GPU de consumo: no disponible de forma explícita, pero el modelo base de 1,7 B parámetros es compatible con GPUs de consumo de gama media-alta.
- Opciones de despliegue: la librería declarada es `peft`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (NER en hindi con salida JSON sobre un LLM pequeño).

## Limitaciones y advertencias

- Los datos de validación están etiquetados automáticamente (machine-labelled), por lo que las métricas pueden no reflejar el rendimiento frente a anotaciones humanas.
- El F1 global de 0,701 es moderado; la clase ORG presenta el peor rendimiento (F1 0,603), con recall de 0,567.
- El 1,0 % de las salidas en validación no son JSON válido, lo que obliga a incluir validación y reintentos en producción.
- El modelo está entrenado y declarado únicamente para hindi; no hay evidencia de funcionamiento en otros idiomas.
- Solo reconoce tres tipos de entidad (PER, ORG, LOC); no cubre otras categorías habituales de NER.
- El prompt de inferencia exacto no está incluido en la model card, sino en un repositorio externo (`hindi_ner.build_messages`), lo que puede dificultar la reproducción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del conjunto naamapadam-hi y del modelo base Qwen3-1.7B.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/full30k-qwen3-1.7b-lr0.0005
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del proyecto (referenciado en la model card, URL no disponible): función `hindi_ner.build_messages`
