# ntirth005/pilot-qwen3-1.7b-lr0.0002

## Resumen

pilot-qwen3-1.7b-lr0.0002 es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-1.7B para la tarea de reconocimiento de entidades nombradas (NER) en hindi, con salida en formato JSON estructurado. Lo publica el usuario ntirth005 en Hugging Face y se distribuye bajo licencia Apache 2.0. El adaptador se ha entrenado con 4.998 filas del conjunto naamapadam-hi procesado y está pensado para extraer entidades de tipo PER (persona), ORG (organización) y LOC (localización) a partir de texto en hindi.

El modelo es relevante como ejemplo de ajuste fino ligero y económico: con LoRA de rango 16 sobre todas las capas lineales de un modelo de 1.700 millones de parámetros, se completó el entrenamiento en 34,5 minutos sobre una única GPU Tesla T4. El resultado es un adaptador de 1,5 GB en el repositorio que produce JSON válido en el 99,3 % de las oraciones de validación, con un F1 global de 0,653 en coincidencia exacta estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r=16, alpha=32, dropout=0,05, todas las capas lineales) |
| Parametros totales | 1.700 millones en el modelo base; los parametros del adaptador LoRA no se detallan |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el adaptador se entrena en fp16 mixto con pesos LoRA en fp32 |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros. El ajuste fino emplea LoRA con rango 16, alpha 32 y dropout 0,05 sobre todas las capas lineales del modelo base. El conjunto de entrenamiento es `train_pilot_5k.jsonl`, con 4.998 filas extraídas del dataset naamapadam-hi procesado.

El entrenamiento usó una tasa de aprendizaje de 0,0002 con planificador cosine, tamaño de batch efectivo 16 y 313 pasos, con semilla 0 y precisión fp16 mixta (pesos LoRA en fp32). Se ejecutó en una GPU Tesla T4 durante 34,5 minutos (42,1 minutos de tiempo total de GPU). El checkpoint se seleccionó por pérdida de validación (mejor valor 0,0645) sin usar datos de test. La tarea se formula como generación de JSON con la estructura `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`, y el prompt de referencia está en la función `hindi_ner.build_messages` del repositorio del proyecto.

## Capacidades

- Extracción de entidades nombradas en hindi con tres tipos: PER (persona), ORG (organización) y LOC (localización).
- Generación de salida estructurada en JSON válido (99,3 % de oraciones válidas en validación, 0,7 % de JSON inválido).
- Clasificación y etiquetado de menciones textuales dentro de oraciones en hindi.
- Capacidad multilingüe limitada al hindi según la model card (el modelo base Qwen3-1.7B es multilingüe, pero el adaptador se ha entrenado solo para hindi).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio en el adaptador.

## Casos de uso

- Extracción de entidades en noticias en hindi: el adaptador procesa oraciones y devuelve un JSON con personas, organizaciones y localizaciones, útil para indexar y enriquecer corpus periodísticos en hindi.
- Construcción de grafos de conocimiento: las entidades extraídas en formato JSON se pueden volcar directamente a una base de datos o a un grafo para enlazar personas, organizaciones y lugares mencionados en documentos.
- Anonimización y moderación de contenido: detectar menciones a personas y organizaciones en textos en hindi para sustituirlas o marcarlas antes de publicar o compartir datos.
- Enriquecimiento de pipelines de búsqueda y recuperación: etiquetar fragmentos de texto en hindi con entidades para mejorar la recuperación por entidad en un sistema RAG o de búsqueda documental.
- Análisis de documentos administrativos o legales en hindi: extraer nombres de personas y organismos citados en contratos, resoluciones o expedientes para su revisión posterior.
- Prototipado y evaluación de NER en hindi: servir como línea base ligera y reproducible (entrenamiento en T4 en menos de 35 minutos) para comparar con modelos mayores o con otros esquemas de etiquetado.
- Procesamiento por lotes en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1,7B, puede desplegarse en GPU de consumo o incluso en CPU con cuantización del modelo base para tareas de extracción no críticas.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (300 oraciones etiquetadas automáticamente, coincidencia exacta estricta, 0,7 % de JSON inválido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,707 | 0,772 | 0,738 |
| ORG | 0,584 | 0,522 | 0,551 |
| LOC | 0,671 | 0,687 | 0,679 |
| Global | 0,654 | 0,652 | 0,653 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en fp16 requiere aproximadamente 3,4 GB solo para pesos, más memoria para el adaptador y el contexto; en cuantización de 4 bits se reduce a alrededor de 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; el entrenamiento se realizó en una Tesla T4, por lo que GPUs de gama media como RTX 3060, RTX 4060 o superiores son suficientes para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y similares; en cuantización 4 bits también en GPUs de 4 GB.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador sobre el modelo base; vLLM y TGI si se fusiona el adaptador con el modelo base; llama.cpp u Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-qwen3-1.7b-lr0.0002 | 1,7B (base) + LoRA | No disponible | NER en hindi (JSON) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible | Generacion general multilingue | Apache 2.0 | Hugging Face |
| Adaptadores NER en hindi sobre modelos multilingues (p. ej. XLM-R) | Variable | No disponible | NER en hindi | Variable | No disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para hindi; su rendimiento en otros idiomas no está garantizado.
- El F1 global de 0,653 en coincidencia exacta estricta es moderado; el tipo ORG es el más débil (F1 0,551).
- La validación se realizó con etiquetas generadas automáticamente (machine-labelled) sobre 300 oraciones, no con anotación humana, lo que puede introducir sesgo en las métricas.
- El 0,7 % de las salidas en validación fueron JSON inválido, por lo que en producción conviene validar y reparar la salida.
- Riesgo de alucinación de entidades o de tipos incorrectos, inherente a los modelos generativos usados para NER.
- El prompt debe seguir el formato de `hindi_ner.build_messages`; desviarse de él puede degradar la calidad de la salida.
- No se documentan sesgos específicos ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado pipeline ni ficha de evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-qwen3-1.7b-lr0.0002
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset naamapadam-hi: no disponible en la información proporcionada
- Repositorio del proyecto (referenciado en la model card como `hindi_ner.build_messages`): no disponible en la información proporcionada
