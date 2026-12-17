# olehmell/telegram-manipulation-qwen3.5-4b-lora

## Resumen

`olehmell/telegram-manipulation-qwen3.5-4b-lora` es un adaptador LoRA de rango 16 con una cabeza de clasificación de 8 salidas construida sobre el modelo base `Qwen/Qwen3.5-4B`. Su tarea es la clasificación multi-etiqueta de técnicas de manipulación retórica en publicaciones de Telegram en ucraniano y ruso: `emotives`, `fud`, `spin`, `cliche`, `whataboutism`, `euphoria`, `generalization` y `appeal_to_people`. Lo publica el autor `olehmell` (Melnychuk, 2026) como parte del brazo Qwen del estudio *Cross-Corpus Transfer and Source Performance Retention in Detecting Telegram Manipulation Techniques*.

El adaptador se entrenó en dos etapas: primero sobre el corpus de técnicas de UNLP 2025 (3.057 publicaciones de entrenamiento) y después sobre 1.231 publicaciones de Telegram del conjunto `X3llGA/ua-telegram-manipulation-dataset`. Es relevante porque ejemplifica el uso de modelos de lenguaje de 4B como clasificadores especializados mediante PEFT, con un protocolo reproducible y métricas de dispersión entre ejecuciones documentadas explícitamente.

Conviene señalar que este repositorio contiene una réplica reentrenada desde cero, no los pesos exactos del artículo (el adaptador original se entrenó en el clúster EuroHPC Vega y no estaba disponible en el momento de la publicación). El repositorio ocupa 0,1 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer decoder-only Qwen3.5-4B con cabeza de clasificación de 8 salidas |
| Parametros totales | No disponible (adaptador LoRA de rango 16; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado explícito en la tokenización de inferencia) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el ejemplo usa bfloat16) |
| Idiomas soportados | Ucraniano (uk) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |
| Libreria | peft |
| Pipeline | text-classification (multi-label) |
| Modelo base | Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) |
| Dependencias | transformers==5.19.0, peft==0.21.2 |
| Umbral de decision | 0.4 (fijado en datos de desarrollo) |
| SHA-256 del adaptador | `9ac81c244682b0d0d1e00e71f7e2c3e23513b4e2359db5742a7ab3fcc61fd3fa` |

## Arquitectura y entrenamiento

El componente es un adaptador LoRA de rango 16 acoplado a `Qwen/Qwen3.5-4B`, un transformer decoder-only de 4.000 millones de parámetros, configurado como `AutoModelForSequenceClassification` con `problem_type="multi_label_classification"` y 8 etiquetas. La inferencia aplica sigmoide sobre los 8 logits y marca como positivas las etiquetas que superan un umbral de 0,4. El texto se normaliza en NFC, se colapsan los espacios en blanco y se trunca a 512 tokens.

El entrenamiento consta de dos etapas. La etapa 1 aplica LoRA sobre el corpus de técnicas de UNLP 2025 (3.057 publicaciones de entrenamiento en ucraniano y ruso, cuatro técnicas compartidas con el esquema de Telegram), conservando la mejor época (2 de 5) según el conjunto de desarrollo de UNLP. La etapa 2 continúa sobre 1.231 publicaciones de Telegram del conjunto `X3llGA/ua-telegram-manipulation-dataset` (revisión `3482adbf…`, ucraniano, 2026), con etiquetas de dos anotadores humanos; las celdas disputadas de etiquetas raras entran como votos de 0,5 con pesos de clase `sqrt`. Se entrenaron 3 épocas y se conservó la época 3. El entorno de entrenamiento fue A100 de 40 GB, torch 2.14.1 cu130, transformers 5.19.0 y peft 0.21.2 con semilla 42.

El autor advierte que el entrenamiento LoRA no es determinista entre ejecuciones: una segunda ejecución de la etapa 1 produjo un adaptador distinto, por lo que estos pesos no son idénticos bit a bit a los del artículo.

## Capacidades

- Clasificación multi-etiqueta de 8 técnicas de manipulación retórica en publicaciones de Telegram en ucraniano y ruso.
- Salida de 8 logits independientes con sigmoide y umbral configurable (0,4 por defecto).
- Procesamiento de textos de hasta 512 tokens con normalización NFC y colapso de espacios.
- No es un modelo generativo: no produce texto, no hace tool calling ni soporta razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada a ucraniano y ruso según la model card.

## Casos de uso

- Medición agregada de prevalencia de técnicas de manipulación en corpus de Telegram: el modelo puntúa lotes de publicaciones y permite estimar la proporción de mensajes con cada técnica, siempre que los recuentos se corrijan con la precisión y la exhaustividad medidas.
- Investigación en comunicación política y desinformación: análisis comparativo de técnicas retóricas entre corpus (UNLP frente a Telegram) para estudiar la transferencia entre fuentes.
- Anotación asistida para revisión humana: el clasificador propone etiquetas con umbral 0,4 y los anotadores revisan solo los casos positivos, reduciendo el coste de etiquetado de grandes volúmenes.
- Filtrado previo en pipelines de análisis: reducir un corpus de decenas de miles de publicaciones a un subconjunto candidato que después se inspecciona manualmente o con un modelo mayor.
- Evaluación de la deriva de técnicas retóricas a lo largo del tiempo: aplicar el modelo a publicaciones de distintos periodos para comparar la distribución de etiquetas, con la cautela de que la precisión fuera del periodo de entrenamiento (2026) requiere validación.
- Reproducción y auditoría metodológica: el repositorio incluye hashes SHA-256, semilla, versiones de librerías y dispersión entre ejecuciones, lo que permite replicar el protocolo en otros entornos.
- Estudio de transferencia entre dominios: usar el adaptador como línea base para medir la retención de rendimiento al pasar de UNLP a Telegram.

## Benchmarks y rendimiento

Evaluación sobre 410 publicaciones de Telegram reservadas, con umbral 0,4. Es la puntuación tras la adaptación a publicaciones de Telegram, no transferencia cero desde UNLP.

| Tecnica | Positivos | F1 (este adaptador) |
|---|---:|---:|
| emotives | 20 | 0.47 |
| fud | 28 | 0.50 |
| spin | 16 | 0.30 |
| cliche | 11 | 0.52 |
| appeal_to_people | 14 | 0.67 |
| whataboutism | 1 | no estimable |
| euphoria | 4 | no estimable |
| generalization | 2 | no estimable |

Macro-F1 sobre las cinco técnicas con al menos diez positivos: 0,49. Macro-F1 sobre las ocho: 0,36.

Dispersión entre ejecuciones: siete ejecuciones del mismo protocolo (seis semillas de etapa 2 sobre este adaptador de etapa 1 y una repetición de la etapa 1) dieron, sobre las mismas 410 publicaciones, macro-F1 sobre cinco técnicas de 0,474 ± 0,035 (rango 0,402–0,513) y sobre ocho de 0,359 ± 0,044 (rango 0,314–0,452). El rango amplio de la puntuación de ocho técnicas proviene de `whataboutism`, con un solo positivo en el conjunto de test: una semilla lo detectó (F1 0,50) y las demás no. La ejecución del artículo obtuvo 0,442 sobre las ocho, dentro de ese rango. El autor recomienda no comparar puntuaciones de ocho técnicas entre ejecuciones.

Retención en la fuente: sobre el conjunto de test privado de UNLP de 3.824 publicaciones (cuatro técnicas compartidas) el macro-F1 es 0,340; la ejecución del artículo obtuvo 0,342.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. El modelo base es de 4B parámetros; en bfloat16 ocupa aproximadamente 8 GB de pesos, más el adaptador LoRA y las activaciones para secuencias de hasta 512 tokens.
- El adaptador se entrenó en una A100 de 40 GB; no se indica la GPU mínima para inferencia.
- El ejemplo de la model card ejecuta la inferencia en CPU con bfloat16, lo que sugiere que es viable sin GPU aunque con mayor latencia.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del modelo base (4B), cabría esperar viabilidad en GPU de consumo con suficiente VRAM, pero el autor no lo confirma.
- Opciones de despliegue: vía `transformers` (5.19.0) y `peft` (0.21.2) con `AutoModelForSequenceClassification` y `PeftModel.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el adaptador es PEFT sobre safetensors y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles. El autor indica que reprodujo las puntuaciones archivadas con una diferencia de aproximadamente 0,01 entre CPU bf16 y GPU.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El estudio de referencia compara el brazo Qwen con otros brazos del mismo trabajo, pero no se detallan en la información suministrada.

| Modelo | Parametros | Contexto | Macro-F1 (8 etiquetas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-4B LoRA) | Base 4B + LoRA r16 | 512 tokens | 0,36 (rango 0,314–0,452 entre ejecuciones) | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación, principalmente para medición agregada sobre muchos mensajes. No debe usarse para juzgar una publicación o un autor individual ni para moderación automática.
- Entrenado con publicaciones de Telegram en ucraniano de 2026 y publicaciones de UNLP anteriores a 2025. En publicaciones en ruso y en el periodo 2021–2025 la precisión depende de la técnica y requiere validación; el estudio lo comprueba frente a una referencia de modelo de lenguaje y una pequeña auditoría humana.
- La precisión es baja en la mayoría de técnicas; los recuentos de publicaciones marcadas sobreestiman la prevalencia salvo que se corrijan con la precisión y la exhaustividad medidas.
- Las etiquetas son juicios de anotadores sobre técnica retórica, no veredictos factuales.
- `whataboutism`, `euphoria` y `generalization` tienen tan pocos positivos que su F1 no es estimable; el macro-F1 de ocho etiquetas es inestable entre ejecuciones.
- El adaptador publicado es una réplica reentrenada desde cero y no coincide bit a bit con el del artículo; el entrenamiento LoRA no es determinista.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el uso previsto declarado por el autor es de investigación.
- Dependencias fijas y estrictas: `transformers==5.19.0` y `peft==0.21.2`; versiones distintas pueden alterar los resultados.
- El contexto de inferencia está limitado a 512 tokens, por lo que publicaciones más largas se truncan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olehmell/telegram-manipulation-qwen3.5-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de datos de Telegram: https://huggingface.co/datasets/X3llGA/ua-telegram-manipulation-dataset
- Artículo de referencia: *Cross-Corpus Transfer and Source Performance Retention in Detecting Telegram Manipulation Techniques* (Melnychuk, 2026); no se proporciona URL en la información disponible.
- Corpus UNLP 2025 de técnicas: no se proporciona URL en la información disponible.
