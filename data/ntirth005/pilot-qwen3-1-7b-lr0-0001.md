# ntirth005/pilot-qwen3-1.7b-lr0.0001

## Resumen

`pilot-qwen3-1.7b-lr0.0001` es un adaptador LoRA entrenado sobre el modelo base `Qwen/Qwen3-1.7B` para la tarea de reconocimiento de entidades nombradas (NER) en hindi, con salida estructurada en JSON. Lo publica el usuario `ntirth005` en Hugging Face bajo licencia Apache 2.0 y con la librería PEFT. El adaptador se ha entrenado sobre 4.998 filas del conjunto `naamapadam-hi` procesado, con el objetivo de extraer entidades de tipo PER (persona), ORG (organización) y LOC (localización) en texto hindi.

El modelo resuelve un problema concreto: convertir texto hindi no estructurado en un JSON con entidades etiquetadas, algo útil en pipelines de extracción de información, indexación documental o procesamiento de noticias en hindi. Al ser un adaptador LoRA de rango 16 sobre un modelo de 1,7 mil millones de parámetros, el coste de entrenamiento e inferencia es bajo (entrenado en una Tesla T4 en unos 42 minutos), lo que lo hace accesible para prototipos y despliegues modestos.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de ajuste fino ligero (PEFT) sobre un modelo multilingüe pequeño para una tarea de NLP de bajo recurso como el hindi, con métricas de validación publicadas y sin usar datos de test. No obstante, el adaptador tiene pocas descargas y likes (0 en ambos casos), por lo que debe considerarse un experimento piloto más que un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r=16, alpha=32, dropout=0.05) en todas las capas lineales |
| Parámetros totales | No disponible (el adaptador LoRA se aplica sobre Qwen3-1.7B; el repo ocupa 1,5 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantización | No disponible (pesos en safetensors; el adaptador se distribuye en fp32 según la model card) |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen3-1.7B`, un transformer decoder-only de la familia Qwen3. El ajuste se realiza con LoRA de rango 16, alpha 32 y dropout 0.05, aplicado a todas las capas lineales del modelo base. El entrenamiento usa precisión mixta fp16 con pesos LoRA en fp32, optimizador con learning rate 0.0001 y scheduler coseno, batch efectivo de 16, 313 pasos y semilla 0. Se ejecutó en una GPU Tesla T4 con un tiempo de entrenamiento de 38,4 minutos (42,4 minutos de GPU total).

Los datos de entrenamiento son 4.998 filas de `/kaggle/working/data/train_pilot_5k.jsonl`, derivadas del dataset `naamapadam-hi` procesado. El checkpoint se seleccionó por pérdida de validación (mejor valor 0.0683) y no se usaron datos de test. La salida esperada del modelo es un JSON con la forma `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`, y el prompt de entrenamiento se define en la función `hindi_ner.build_messages` del repositorio del proyecto (no enlazado en la información disponible).

## Capacidades

- Extracción de entidades nombradas en hindi con etiquetas PER, ORG y LOC.
- Generación de salida estructurada en JSON, con una tasa de JSON inválido del 0,7 % en validación.
- Ajuste ligero mediante LoRA, lo que permite cargar el adaptador sobre el modelo base sin duplicar los pesos completos.
- Capacidad multilingüe limitada al hindi según la model card (el modelo base Qwen3-1.7B es multilingüe, pero el adaptador está entrenado solo para hindi).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento específicas para este adaptador.

## Casos de uso

- Extracción de entidades en noticias hindi: el modelo recibe un titular o párrafo en hindi y devuelve un JSON con personas, organizaciones y localizaciones, lo que permite alimentar un índice de búsqueda o un grafo de conocimiento.
- Enriquecimiento de bases de datos documentales: procesar lotes de documentos hindi para poblar campos estructurados (autor, entidad, lugar) antes de almacenarlos en un sistema de gestión documental.
- Preprocesamiento para análisis de sentimiento o resumen: extraer entidades primero para condicionar modelos posteriores o para generar metadatos que filtren documentos relevantes.
- Prototipado de asistentes de atención al cliente en hindi: detectar nombres de personas, empresas y ubicaciones en las consultas para enrutarlas al departamento o base de conocimiento adecuados.
- Anotación asistida de corpus: usar el adaptador como preanotador en un flujo de etiquetado humano, reduciendo el tiempo de anotación de NER en hindi.
- Monitorización de medios: extraer menciones de organizaciones y localizaciones en flujos de noticias hindi para alertas o paneles de seguimiento.
- Investigación en NLP de bajo recurso: servir como línea base reproducible para comparar técnicas de PEFT en NER hindi, dado que se publican hiperparámetros, datos y métricas de validación.

## Benchmarks y rendimiento

Métricas de validación publicadas en la model card (300 frases etiquetadas automáticamente, coincidencia exacta estricta; JSON inválido 0,7 %):

| Tipo | Precisión | Recall | F1 |
|---|---|---|---|
| PER | 0,706 | 0,756 | 0,730 |
| ORG | 0,555 | 0,514 | 0,534 |
| LOC | 0,672 | 0,659 | 0,665 |
| Global | 0,643 | 0,635 | 0,639 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores corresponden a la tarea específica de NER en hindi y a un conjunto de validación etiquetado por máquina, no a un test independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen3-1.7B en fp16 requiere aproximadamente 3,4 GB de pesos, más el adaptador LoRA (r=16, alpha=32), que añade una cantidad pequeña de memoria. En cuantización de 4 bits podría caber en GPUs consumer de 8 GB, aunque no se documenta soporte de cuantización en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4; para inferencia son suficientes GPUs con al menos 4-8 GB de VRAM (T4, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) con el modelo base en fp16; en GPUs de 8 GB requeriría cuantización, no documentada.
- Opciones de despliegue: PEFT con la librería `transformers` (carga del adaptador sobre Qwen3-1.7B); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia estructural, el adaptador se apoya en `Qwen/Qwen3-1.7B` (1,7 mil millones de parámetros, licencia Apache 2.0, multilingüe), pero no hay datos de rendimiento de alternativas específicas de NER en hindi en la información disponible.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-qwen3-1.7b-lr0.0001 | Adaptador LoRA sobre Qwen3-1.7B | No disponible | NER hindi (PER/ORG/LOC) | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas de NER hindi | No disponible | No disponible | NER hindi | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador está entrenado únicamente para hindi; no se garantiza su comportamiento en otros idiomas.
- Las métricas de validación provienen de un conjunto etiquetado por máquina (300 frases), no de anotación humana ni de un test independiente, por lo que pueden sobreestimar o infraestimar el rendimiento real.
- El rendimiento en ORG es notablemente inferior (F1 0,534) frente a PER (0,730) y LOC (0,665), lo que limita su uso en tareas centradas en organizaciones.
- Tasa de JSON inválido del 0,7 % en validación: en producción conviene validar y reparar la salida antes de consumirla.
- Riesgo de alucinación inherente a los modelos generativos: el modelo puede inventar entidades o etiquetas incorrectas, especialmente en textos fuera de la distribución de entrenamiento.
- El adaptador se distribuye como pesos PEFT/LoRA, no como modelo completo; requiere cargar `Qwen/Qwen3-1.7B` y aplicar el adaptador, lo que añade complejidad de despliegue.
- No se documentan cuantizaciones ni soporte en motores de inferencia optimizados (vLLM, llama.cpp), por lo que el rendimiento en producción no está caracterizado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe verificarse antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes, y la model card no enlaza el repositorio del proyecto ni el prompt exacto (`hindi_ner.build_messages`), lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-qwen3-1.7b-lr0.0001
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset mencionado (naamapadam): no se proporciona enlace en la información disponible
- Repositorio del proyecto (referenciado como `hindi_ner.build_messages`): no se proporciona enlace en la información disponible
