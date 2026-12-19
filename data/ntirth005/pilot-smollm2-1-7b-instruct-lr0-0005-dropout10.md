# ntirth005/pilot-smollm2-1.7b-instruct-lr0.0005-dropout10

## Resumen

`pilot-smollm2-1.7b-instruct-lr0.0005-dropout10` es un adaptador LoRA de PEFT entrenado sobre el modelo base `HuggingFaceTB/SmolLM2-1.7B-Instruct` para la tarea de reconocimiento de entidades nombradas (NER) en hindi, con salida estructurada en JSON. Lo publica el usuario `ntirth005` en Hugging Face y se apoya en el conjunto de datos `naamapadam-hi` procesado, concretamente en un subconjunto de 4997 filas (`train_pilot_5k.jsonl`).

El adaptador se ha entrenado con rango LoRA 16, alpha 32, dropout 0.1 sobre todas las capas lineales, con una tasa de aprendizaje de 0.0005, programación coseno, batch efectivo de 16 y 313 pasos en una GPU Tesla T4 durante unos 35 minutos. El checkpoint se seleccionó por pérdida de validación (mejor valor 0.0773) sin usar datos de test.

Su relevancia es acotada pero clara: demuestra un flujo de ajuste fino ligero y reproducible para extraer entidades PER, ORG y LOC de texto en hindi con un modelo de 1.7B parámetros, algo útil para desarrolladores que necesitan una línea base de NER en hindi con pocos recursos de cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (SmolLM2-1.7B-Instruct) |
| Parametros totales | 1.7B en el modelo base; adaptador LoRA r=16, alpha=32 (pesos del adaptador en fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Hindi (`hi`) para la tarea entrenada; el modelo base soporta ingles y otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `HuggingFaceTB/SmolLM2-1.7B-Instruct`, un transformer decoder-only de 1.7B parámetros. El ajuste se realiza con LoRA de rango 16, alpha 32, dropout 0.1 en todas las capas lineales. El entrenamiento usa precisión mixta fp16 con pesos LoRA en fp32, optimizador con programación coseno, tasa de aprendizaje 0.0005, batch efectivo 16 y 313 pasos, semilla 0, sobre una GPU Tesla T4 (35.3 minutos de entrenamiento, 38.5 minutos de GPU total).

Los datos proceden del conjunto `naamapadam-hi` procesado, con un subconjunto de entrenamiento de 4997 filas. La selección del checkpoint se hizo por pérdida de validación (mejor 0.0773), sin utilizar datos de test. El formato de salida esperado es `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`, y el prompt de referencia se encuentra en la función `hindi_ner.build_messages` del repositorio del proyecto.

## Capacidades

- Extracción de entidades nombradas en hindi con las categorías PER (persona), ORG (organización) y LOC (localización).
- Generación de salida estructurada en JSON con el esquema `{"entities": [{"text": ..., "type": ...}]}`.
- Razonamiento y generación de texto heredados del modelo base SmolLM2-1.7B-Instruct.
- Soporte de instrucciones conversacionales (el modelo base es instruct).
- Capacidad multilingüe limitada por el ajuste: la tarea entrenada es específicamente en hindi.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Extracción de entidades en artículos de prensa en hindi: el adaptador devuelve un JSON con personas, organizaciones y localizaciones, integrable en pipelines de indexación o búsqueda.
- Anonimización o etiquetado de datos para cumplimiento: detección de nombres de personas y organizaciones en documentos en hindi antes de almacenarlos o compartirlos.
- Enriquecimiento de bases de conocimiento: poblar grafos o tablas con entidades detectadas en corpus hindi de forma automática.
- Preprocesado para sistemas de recuperación (RAG): identificar entidades para construir índices por entidad o filtrar consultas.
- Análisis de redes de menciones: extraer PER y ORG de grandes volúmenes de texto en hindi para estudios de coocurrencia.
- Línea base de investigación en NER hindi: punto de partida reproducible (LoRA sobre SmolLM2) para comparar con modelos mayores o ajustes más extensos.
- Clasificación de contenido sensible: marcar localizaciones y organizaciones en informes para revisión humana posterior.

## Benchmarks y rendimiento

Resultados de validación reportados por el autor (300 frases etiquetadas automáticamente, coincidencia exacta estricta, 0.7 % de JSON inválido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0.578 | 0.584 | 0.581 |
| ORG | 0.436 | 0.466 | 0.450 |
| LOC | 0.575 | 0.606 | 0.590 |
| Global | 0.525 | 0.549 | 0.537 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.5-4 GB en fp16 para el modelo base de 1.7B, más el pequeño adaptador LoRA; en cuantización 4 bits puede bajar a ~1.5-2 GB (estimación orientativa, no reportada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; el entrenamiento se realizó en una Tesla T4, lo que indica que el ajuste es viable en GPUs de gama media.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8-16 GB) o RTX 4070; en 4 bits podría caber en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el modelo base); para servido, vLLM o TGI requieren fusionar el adaptador o cargarlo como LoRA; llama.cpp/Ollama son posibles si se fusiona y convierte a GGUF, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-smollm2-1.7b-instruct-lr0.0005-dropout10 | 1.7B (base) + LoRA r=16 | No disponible | NER hindi (JSON) | Apache 2.0 | Hugging Face (PEFT) |
| SmolLM2-1.7B-Instruct (base) | 1.7B | No disponible | Generación general | Apache 2.0 | Hugging Face |
| Adaptadores NER hindi sobre modelos mayores (p. ej. basados en Llama/Mistral) | 7B+ | No disponible | NER hindi | Variable | No verificado en la información disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento moderado: F1 global de 0.537 en validación; ORG es la clase más débil (F1 0.450), por lo que no es fiable para producción sin revisión humana o más entrenamiento.
- La validación se realizó con etiquetado automático (machine-labelled) en 300 frases, lo que puede sobreestimar o sesgar las métricas.
- Riesgo de alucinación: como modelo generativo, puede producir entidades inexistentes o JSON mal formado (0.7 % de JSON inválido en validación).
- Idioma limitado: entrenado solo en hindi; no se garantiza su comportamiento en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset `naamapadam-hi`.
- Al ser un adaptador LoRA, requiere cargar el modelo base `HuggingFaceTB/SmolLM2-1.7B-Instruct` además de los pesos del adaptador; el repo ocupa 1.5 GB.
- Sin datos sobre longitud de contexto efectiva tras el ajuste ni sobre latencia/throughput en producción.
- El prompt debe seguir el formato de `hindi_ner.build_messages`; desviarse de él puede degradar la calidad de la salida.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-smollm2-1.7b-instruct-lr0.0005-dropout10
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset naamapadam (referencia): no disponible en la información proporcionada
- Repositorio del proyecto (función `hindi_ner.build_messages`): no disponible en la información proporcionada
