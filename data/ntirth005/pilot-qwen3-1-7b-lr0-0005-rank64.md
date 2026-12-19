# ntirth005/pilot-qwen3-1.7b-lr0.0005-rank64

## Resumen

`ntirth005/pilot-qwen3-1.7b-lr0.0005-rank64` es un adaptador LoRA entrenado sobre el modelo base `Qwen/Qwen3-1.7B` para la tarea de reconocimiento de entidades nombradas (NER) en hindi, con salida estructurada en JSON. Lo publica el usuario `ntirth005` en Hugging Face con licencia Apache 2.0 y está pensado como un experimento piloto de ajuste fino sobre el corpus `naamapadam-hi`.

El adaptador emplea rango 64, alpha 128, dropout 0.05 y se aplica a todas las capas lineales del transformer. Se entrenó sobre 4998 filas del conjunto procesado `naamapadam-hi` durante 313 pasos con una tasa de aprendizaje de 0.0005, scheduler coseno y batch efectivo de 16, en una GPU Tesla T4 con precisión mixta fp16 (pesos LoRA en fp32). El checkpoint se seleccionó por pérdida de validación (mejor valor 0.0649).

Su relevancia es acotada: no es un modelo de propósito general, sino una prueba de concepto que demuestra que un Qwen3-1.7B puede adaptarse con LoRA de bajo coste (menos de 40 minutos de GPU T4) para extraer entidades PER, ORG y LOC en hindi con salida JSON. El repo ocupa 5.9 GB por incluir los pesos del adaptador junto con artefactos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA |
| Parametros totales | No disponible (modelo base Qwen3-1.7B, aproximadamente 1.7 mil millones; adaptador LoRA r=64, alpha=128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-1.7B`, un transformer decoder-only de la familia Qwen3. La configuración LoRA es r=64, alpha=128, dropout 0.05 y se inyecta en todas las capas lineales del modelo base. Los pesos del adaptador se mantienen en fp32 mientras el modelo base se ejecuta en fp16 mixto durante el entrenamiento.

El conjunto de entrenamiento es `train_pilot_5k.jsonl` (4998 filas) derivado del dataset procesado `naamapadam-hi`. Se entrenó durante 313 pasos con tasa de aprendizaje 0.0005, scheduler coseno, batch efectivo 16 y semilla 0, en una Tesla T4 (35.3 minutos de entrenamiento, 39.7 minutos de GPU total). El checkpoint final se eligió por pérdida de validación (mejor 0.0649) sin usar datos de test. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación; el ajuste es supervisado sobre pares prompt-respuesta con salida JSON.

## Capacidades

- Extracción de entidades nombradas en hindi con las categorías PER (persona), ORG (organización) y LOC (localización).
- Generación de salida estructurada en JSON con el esquema `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`.
- Comprensión de prompts en hindi según el formato definido en `hindi_ner.build_messages` del repositorio del proyecto.
- Generación de texto subyacente heredada del modelo base Qwen3-1.7B (no evaluada en esta ficha).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento específico en el adaptador.

## Casos de uso

- Extracción de entidades en textos periodísticos en hindi: el adaptador devuelve un JSON con personas, organizaciones y localizaciones, lo que permite indexar noticias en un pipeline de búsqueda o análisis de medios.
- Anonimización de documentos: al detectar entidades PER en hindi, se pueden enmascarar nombres antes de compartir registros o conjuntos de datos.
- Enriquecimiento de bases de conocimiento: las entidades ORG y LOC extraídas se pueden enlazar con grafos de conocimiento o tablas de referencia para construir fichas de organizaciones y lugares.
- Análisis de redes sociales en hindi: procesar publicaciones y comentarios para detectar menciones a personas y organizaciones, útil en monitorización de marca o análisis de opinión.
- Preprocesado para tareas posteriores de PLN: usar la salida JSON como entrada de sistemas de clasificación de relaciones, resumen o respuesta a preguntas sobre documentos en hindi.
- Prototipado de asistentes documentales en hindi: integrar el adaptador en un flujo que reciba un texto y devuelva entidades estructuradas para resaltar información clave en interfaces de revisión.
- Evaluación comparativa de adaptadores LoRA: sirve como referencia reproducible (semilla 0, hiperparámetros documentados) para medir el efecto de cambios en rango, learning rate o datos en NER hindi.

## Benchmarks y rendimiento

Resultados de validación publicados por el autor (300 frases etiquetadas automáticamente, coincidencia exacta estricta, 0.7 % de JSON inválido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0.713 | 0.756 | 0.734 |
| ORG | 0.562 | 0.571 | 0.566 |
| LOC | 0.682 | 0.724 | 0.702 |
| Global | 0.649 | 0.678 | 0.663 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo base de 1.7B en fp16 se sitúa en torno a 4-5 GB, y en cuantización de 4 bits alrededor de 1.5-2 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el adaptador se entrenó en una Tesla T4, por lo que GPUs con 16 GB o más son suficientes para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo RTX 3060, RTX 4060, RTX 4070) usando cuantización o fp16 con margen.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador sobre Qwen3-1.7B; también es posible fusionar el adaptador y servir con vLLM, TGI u Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-qwen3-1.7b-lr0.0005-rank64 | Base 1.7B + LoRA r=64 | No disponible | NER hindi (JSON) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face |
| Adaptadores NER hindi en Naamapadam (referencia del dataset) | Variable | No disponible | NER hindi | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento frente a otros adaptadores NER en hindi en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente para hindi; su uso en otros idiomas no está validado y probablemente degrade la calidad.
- El rendimiento en ORG es bajo (F1 0.566), con precisión y recall inferiores a 0.6, lo que limita su uso en producción sin revisión humana.
- La validación se realizó sobre 300 frases etiquetadas automáticamente, no sobre anotación humana, por lo que las métricas pueden estar sesgadas.
- El 0.7 % de las salidas de validación fueron JSON inválido; en producción conviene validar y reintentar el parseo.
- La salida depende del formato de prompt definido en `hindi_ner.build_messages`; usar otro formato puede degradar los resultados.
- Es un experimento piloto con 4998 filas de entrenamiento; la cobertura de dominios (prensa, redes sociales, textos legales) no está documentada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene sus propios términos que deben respetarse.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a adversarios o entradas ruidosas.
- El repositorio ocupa 5.9 GB, lo que sugiere la inclusión de artefactos del modelo base; conviene revisar qué se descarga antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ntirth005/pilot-qwen3-1.7b-lr0.0005-rank64
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset Naamapadam (referencia del autor): no disponible como enlace directo en la información proporcionada
