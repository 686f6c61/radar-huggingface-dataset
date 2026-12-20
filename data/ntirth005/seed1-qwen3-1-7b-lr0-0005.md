# ntirth005/seed1-qwen3-1.7b-lr0.0005

## Resumen

`seed1-qwen3-1.7b-lr0.0005` es un adaptador LoRA publicado por el usuario ntirth005 sobre el modelo base Qwen/Qwen3-1.7B, orientado a reconocimiento de entidades nombradas (NER) en hindi con salida en formato JSON. El adaptador se ha entrenado para extraer entidades de tipo PER (persona), ORG (organización) y LOC (localización) a partir de texto en hindi, devolviendo un objeto JSON con la estructura `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`.

El modelo se entrenó sobre 30.000 filas derivadas del corpus naamapadam-hi, con LoRA de rango 16, alpha 32, dropout 0,05 aplicado a todas las capas lineales. El checkpoint se seleccionó por pérdida de validación (mejor valor 0,0534) sin utilizar datos de test. Es relevante como ejemplo reproducible de ajuste fino ligero de un LLM pequeño para una tarea estructurada de extracción de información en un idioma de bajos recursos como el hindi, con una F1 global de 0,710 en validación.

El repositorio ocupa 2,1 GB e incluye los pesos del adaptador en formato safetensors, gestionados mediante la librería PEFT. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen3-1.7B); r=16, alpha=32, dropout=0,05 en todas las capas lineales |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-1.7B tiene 1,7 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder de 1,7 mil millones de parámetros. La configuración LoRA emplea rango 16, alpha 32 y dropout 0,05 sobre todas las capas lineales, con pesos LoRA en fp32 y entrenamiento en precisión mixta fp16. El entrenamiento se realizó en una GPU Tesla T4 durante 178,3 minutos (183,0 minutos de tiempo total de GPU).

Los datos de entrenamiento son 30.000 filas de `train_rules_30k.jsonl`, derivadas del dataset naamapadam-hi procesado. Se usó una tasa de aprendizaje de 0,0005 con planificador coseno, tamaño de lote efectivo de 16, 1.875 pasos y semilla 1. La selección del checkpoint se hizo por pérdida de validación (0,0534), sin emplear datos de test. La validación se realizó sobre 300 frases etiquetadas automáticamente con coincidencia exacta estricta.

## Capacidades

- Extracción de entidades nombradas en hindi con salida JSON estructurada.
- Clasificación de entidades en tres tipos: PER (persona), ORG (organización) y LOC (localización).
- Generación de JSON válido en el 99,7 % de los casos de validación (0,3 % de JSON inválido).
- Procesamiento de prompts específicos definidos por la función `hindi_ner.build_messages` del repositorio del proyecto.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Extracción de entidades en artículos de prensa en hindi: el modelo devuelve directamente un JSON con personas, organizaciones y localizaciones, lo que permite alimentar bases de datos o índices de búsqueda sin postprocesado complejo.
- Enriquecimiento de corpus documentales: aplicar el adaptador sobre grandes volúmenes de texto en hindi para anotar automáticamente entidades y construir conjuntos de datos etiquetados de forma semiautomática.
- Sistemas de búsqueda y recuperación de información: indexar entidades extraídas para habilitar búsquedas facetadas por persona, organización o lugar en repositorios de documentos en hindi.
- Análisis de redes de relaciones: procesar noticias o informes para construir grafos de coocurrencia entre personas, organizaciones y localizaciones.
- Monitorización de medios: detectar menciones de organizaciones o localizaciones concretas en flujos de noticias en hindi para alertas o seguimiento.
- Pipeline de anonimización o redacción: identificar nombres de personas y organizaciones antes de publicar o compartir documentos, usando la salida JSON como paso previo a la sustitución.
- Prototipado de asistentes de extracción estructurada: servir como componente de un sistema mayor que consulte el modelo con prompts definidos y valide el JSON resultante.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (300 frases etiquetadas automáticamente, coincidencia exacta estricta):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,737 | 0,812 | 0,773 |
| ORG | 0,646 | 0,599 | 0,622 |
| LOC | 0,766 | 0,720 | 0,742 |
| Global | 0,716 | 0,703 | 0,710 |

Tasa de JSON inválido en validación: 0,3 %. Pérdida de validación del mejor checkpoint: 0,0534. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base Qwen3-1.7B en fp16 requiere aproximadamente 3,4 GB de pesos, más el adaptador LoRA (de tamaño reducido) y el overhead de activaciones y KV cache.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4; para inferencia son suficientes GPUs con al menos 6-8 GB de VRAM en fp16, o menos con cuantización del modelo base.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, siempre que se cargue el modelo base en fp16 o cuantizado junto con el adaptador.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador sobre el modelo base; vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el adaptador se apoya en Qwen/Qwen3-1.7B, pero no se dispone de métricas de otros adaptadores NER en hindi para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para hindi; su rendimiento en otros idiomas no está documentado.
- La evaluación se realizó sobre etiquetas generadas automáticamente (machine-labelled), lo que puede introducir sesgos respecto a anotación humana.
- El F1 global de 0,710 indica un margen de error apreciable, especialmente en ORG (F1 0,622), por lo que en producción conviene validar la salida y considerar umbrales o revisión humana.
- El 0,3 % de JSON inválido en validación implica que el pipeline debe incluir validación y manejo de errores de parseo.
- El prompt debe seguir el formato definido en `hindi_ner.build_messages`; desviaciones del formato pueden degradar la calidad de la salida.
- No se documentan sesgos específicos, pero al derivar de un corpus concreto (naamapadam-hi) puede heredar los sesgos de su composición.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen3-1.7B.
- No hay información sobre cuantización, latencia ni despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntirth005/seed1-qwen3-1.7b-lr0.0005
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios del proyecto o demos.
