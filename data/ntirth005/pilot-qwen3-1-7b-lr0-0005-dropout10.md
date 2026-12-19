# ntirth005/pilot-qwen3-1.7b-lr0.0005-dropout10

## Resumen

`pilot-qwen3-1.7b-lr0.0005-dropout10` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `Qwen/Qwen3-1.7B` para la tarea de reconocimiento de entidades nombradas (NER) en hindi, con salida estructurada en JSON. Lo publica el usuario `ntirth005` y se distribuye bajo licencia Apache 2.0. El adaptador se ha entrenado sobre un subconjunto piloto de 4.998 filas del dataset `naamapadam-hi` procesado, con configuración LoRA de rango 16, alpha 32, dropout 0.1 y todas las capas lineales adaptadas.

El modelo resuelve un problema concreto: extraer entidades de tipo persona (PER), organización (ORG) y localización (LOC) de texto en hindi y devolverlas en un formato JSON consumible por sistemas posteriores, en lugar de texto libre. Es relevante porque demuestra un flujo de ajuste fino ligero (34,5 minutos de entrenamiento en una única GPU Tesla T4) sobre un modelo de 1.700 millones de parámetros, lo que permite reproducir la receta con recursos muy modestos. El adaptador incluye pesos en safetensors y se carga mediante la librería PEFT sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-1.7B) con adaptador LoRA (r=16, alpha=32, dropout=0.1, todas las capas lineales) |
| Parametros totales | No disponible (el modelo base Qwen3-1.7B tiene 1.700 millones; el adaptador LoRA añade un subconjunto de parámetros entrenables no detallado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó con pesos LoRA en fp32 y precisión mixta fp16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-1.7B`, un transformer decoder-only de la familia Qwen3. El ajuste fino emplea LoRA con rango 16, alpha 32, dropout 0.1 y adaptación en todas las capas lineales. El entrenamiento se realizó con learning rate 0.0005, scheduler coseno, batch efectivo de 16, 313 pasos, semilla 0 y precisión mixta fp16 (pesos LoRA en fp32), sobre una GPU Tesla T4 con un tiempo de entrenamiento de 34,5 minutos y 38,6 minutos de GPU totales.

Los datos de entrenamiento proceden de `/kaggle/working/data/train_pilot_5k.jsonl` (4.998 filas) del dataset `naamapadam-hi` procesado. El checkpoint se seleccionó por pérdida de validación (mejor valor 0.0632) y los datos de test no se utilizaron. La salida esperada del modelo es un objeto JSON con la forma `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`; el prompt de entrenamiento se define en `hindi_ner.build_messages` del repositorio del proyecto, que no se incluye en la información disponible.

## Capacidades

- Extracción de entidades nombradas en hindi con tres tipos: PER (persona), ORG (organización) y LOC (localización).
- Generación de salida estructurada en JSON con la clave `entities` y campos `text` y `type`.
- Ajuste ligero sobre un modelo de instrucciones y razonamiento (Qwen3-1.7B), por lo que hereda las capacidades generales del modelo base, aunque el adaptador está especializado en NER.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento específico del adaptador.
- Capacidad multilingüe limitada al hindi según la etiqueta de idioma declarada (`hi`).

## Casos de uso

- Extracción de entidades en textos hindi para pipelines de analítica: el modelo devuelve JSON con PER, ORG y LOC, lo que permite indexar personas, empresas y lugares en bases de datos o motores de búsqueda sin postprocesado de texto libre.
- Enriquecimiento de noticias y corpus en hindi: se puede pasar cada frase por el modelo para poblar tablas de entidades y construir grafos de conocimiento con las menciones detectadas.
- Anonimización o etiquetado previo de documentos: identificar nombres de personas y organizaciones antes de aplicar reglas de privacidad o de redacción en flujos internos.
- Prototipado rápido de sistemas NER con recursos limitados: el adaptador se entrenó en una T4 en menos de 40 minutos, por lo que sirve como plantilla reproducible para ajustar NER en otros dominios o idiomas.
- Evaluación comparativa de recetas LoRA: al estar documentados hiperparámetros, pasos, semilla y pérdida de validación, es útil como punto de referencia en experimentos de ajuste fino ligero.
- Integración en servicios de extracción de información con salida JSON: el formato de salida fijo facilita el consumo desde APIs y colas de procesamiento, con una tasa de JSON inválido del 0,7 % en validación.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (300 frases etiquetadas automáticamente, coincidencia exacta estricta, 0,7 % de JSON inválido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0.720 | 0.772 | 0.745 |
| ORG | 0.610 | 0.571 | 0.590 |
| LOC | 0.695 | 0.724 | 0.709 |
| Global | 0.675 | 0.683 | 0.679 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen3-1.7B en fp16 requiere del orden de 3,4 GB solo para pesos, más el adaptador LoRA y la caché KV, por lo que se recomienda al menos 6-8 GB de VRAM en fp16.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4; para inferencia son adecuadas GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090, así como A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en fp16; con cuantización del modelo base (no documentada para el adaptador) podría reducirse el requisito.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base en frameworks como Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NER hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-qwen3-1.7b-lr0.0005-dropout10 | Base 1.7B + LoRA | No disponible | F1 global 0.679 (validación) | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-1.7B (base sin adaptar) | 1.7B | No disponible | No disponible para NER hindi | Apache 2.0 | Hugging Face |
| Adaptadores NER hindi en naamapadam | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas específicas de NER en hindi; la información proporcionada solo documenta el modelo base y este adaptador.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en hindi; su uso en otros idiomas no está validado.
- El rendimiento en ORG es notablemente inferior (F1 0.590) frente a PER (0.745) y LOC (0.709), lo que puede generar falsos negativos y positivos en organizaciones.
- La validación se realizó con etiquetado automático (machine-labelled) sobre 300 frases, no con anotación humana, por lo que las métricas pueden no reflejar el rendimiento en producción.
- Tasa de JSON inválido del 0,7 % en validación; en producción conviene validar y reintentar la salida.
- El prompt de entrenamiento no está incluido en el repositorio del modelo y se referencia a un repositorio externo (`hindi_ner.build_messages`), lo que dificulta la reproducción exacta sin ese código.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen3-1.7B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-qwen3-1.7b-lr0.0005-dropout10
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset referenciado (naamapadam-hi): no disponible en la información proporcionada
- Repositorio del proyecto (`hindi_ner.build_messages`): no disponible en la información proporcionada
