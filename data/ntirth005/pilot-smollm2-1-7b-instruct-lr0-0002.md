# ntirth005/pilot-smollm2-1.7b-instruct-lr0.0002

## Resumen

`pilot-smollm2-1.7b-instruct-lr0.0002` es un adaptador LoRA publicado por el usuario ntirth005 sobre el modelo base `HuggingFaceTB/SmolLM2-1.7B-Instruct`. Su objetivo es realizar reconocimiento de entidades nombradas (NER) en hindi y devolver el resultado en formato JSON con las categorías PER (persona), ORG (organización) y LOC (localización). El adaptador se entrenó sobre el corpus naamapadam-hi procesado, con una partición piloto de 4.997 filas.

El modelo es relevante porque demuestra un caso de ajuste fino ligero (LoRA r=16, alpha=32, dropout=0.05 sobre todas las capas lineales) sobre un modelo de 1,7 mil millones de parámetros, ejecutable en una GPU de consumo como la Tesla T4, con un tiempo de entrenamiento de 35,3 minutos. No obstante, los resultados de validación son moderados (F1 global de 0,524 con coincidencia exacta estricta), lo que lo sitúa como un experimento piloto más que como un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-1.7B-Instruct) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA sobre modelo base de 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en fp32; entrenamiento en fp16 mixto) |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `HuggingFaceTB/SmolLM2-1.7B-Instruct`, un transformer decoder-only de 1,7 mil millones de parámetros. La configuración LoRA utilizada es r=16, alpha=32, dropout=0,05 y se aplica a todas las capas lineales. El entrenamiento se realizó sobre el archivo `train_pilot_5k.jsonl` (4.997 filas) derivado del dataset naamapadam-hi procesado.

Hiperparámetros de entrenamiento: learning rate 0,0002 con scheduler coseno, batch efectivo de 16, 313 pasos, semilla 0, precisión fp16 mixta (pesos LoRA en fp32), sobre una GPU Tesla T4. El tiempo de entrenamiento fue de 35,3 minutos (43,7 minutos de GPU total). El checkpoint se seleccionó por pérdida de validación (mejor valor 0,0831) y los datos de test no se utilizaron durante el proceso. La salida esperada sigue el esquema `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}` y el prompt se construye mediante la función `hindi_ner.build_messages` del repositorio del proyecto.

## Capacidades

- Reconocimiento de entidades nombradas en hindi con tres tipos: PER (persona), ORG (organización) y LOC (localización).
- Generación de salida estructurada en JSON con el esquema `{"entities": [...]}`.
- Ajuste ligero sobre un modelo instructivo, por lo que hereda las capacidades conversacionales del modelo base SmolLM2-1.7B-Instruct.
- No se ha documentado soporte de tool calling, function calling, agentes o razonamiento multi-paso específico para este adaptador.
- Capacidad multilingüe limitada al hindi según la model card (etiqueta `language: [hi]`).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Extracción de entidades en textos hindi para pipelines de análisis de noticias: el adaptador devuelve un JSON con personas, organizaciones y localizaciones, lo que facilita la ingesta estructurada en bases de datos o índices de búsqueda.
- Anonimización o enmascarado de datos personales en documentos hindi: detectando entidades PER se pueden sustituir nombres antes de compartir textos con terceros.
- Construcción de grafos de conocimiento en hindi: la salida JSON con tipos PER/ORG/LOC permite poblar entidades y relaciones en un grafo a partir de corpus textuales.
- Etiquetado asistido para anotadores humanos: el adaptador puede preanotar entidades en hindi y reducir el esfuerzo manual, revisando después las coincidencias exactas.
- Enriquecimiento de bases de datos de clientes o proveedores: extracción de ORG y LOC de descripciones en hindi para normalizar registros.
- Prototipado de sistemas de búsqueda semántica sobre corpus hindi: indexar entidades extraídas para filtrar y recuperar documentos por persona, organización o lugar.
- Evaluación comparativa de técnicas de ajuste fino (LoRA) en lenguas de bajos recursos: el repositorio sirve como referencia reproducible con hiperparámetros, semilla y tiempos documentados.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (300 frases etiquetadas por máquina, coincidencia exacta estricta, 1,3% de JSON inválido):

| Tipo | Precisión | Recall | F1 |
|---|---|---|---|
| PER | 0,574 | 0,553 | 0,563 |
| ORG | 0,408 | 0,413 | 0,410 |
| LOC | 0,611 | 0,606 | 0,608 |
| Global | 0,526 | 0,522 | 0,524 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base SmolLM2-1.7B-Instruct en fp16 requiere aproximadamente 3,4 GB de pesos, más overhead de activaciones y del adaptador LoRA.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4, por lo que GPUs de gama media con al menos 8-16 GB de VRAM son suficientes para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, aunque no se han publicado mediciones concretas.
- Opciones de despliegue: al ser un adaptador PEFT sobre SmolLM2, puede cargarse con la librería `peft` de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-smollm2-1.7b-instruct-lr0.0002 | 1,7B (base) + LoRA | No disponible | NER hindi en JSON | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| SmolLM2-1.7B-Instruct | 1,7B | No disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Modelos NER hindi especializados | No disponible | No disponible | NER hindi | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento moderado: F1 global de 0,524 con coincidencia exacta estricta; ORG es la clase más débil (F1 0,410).
- Validación realizada con etiquetado automático (machine-labelled) sobre 300 frases, no con anotación humana, lo que introduce incertidumbre sobre la calidad real de las métricas.
- Tasa de JSON inválido del 1,3% en validación, relevante para pipelines que dependan de parseo estricto.
- Entrenado únicamente sobre 4.997 filas (partición piloto), por lo que la cobertura de dominios y estilos es limitada.
- Idioma restringido al hindi; no se garantiza comportamiento en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el adaptador deben cumplir sus respectivas condiciones.
- Sin descargas ni likes en el momento de la consulta: proyecto experimental sin validación comunitaria.
- No se documentan sesgos específicos, pero al derivar de un modelo base entrenado con datos web, puede heredar sesgos de género, religión o región.
- Riesgo de alucinación en la generación de entidades no presentes en el texto; requiere validación posterior en producción.
- No se proporcionan instrucciones de despliegue ni cuantizaciones listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-smollm2-1.7b-instruct-lr0.0002
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset naamapadam-hi: no disponible en la información proporcionada
- Repositorio del proyecto (referenciado como `hindi_ner.build_messages`): no disponible en la información proporcionada
