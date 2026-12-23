# tahamajs/bert-lora-attention-sst2

## Resumen
`tahamajs/bert-lora-attention-sst2` es un checkpoint de clasificación binaria de sentimiento en inglés derivado de `bert-base-uncased` (110 M de parámetros), publicado por Taha Majlesi dentro de la librería NeuralOps. Su particularidad es que sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por un mecanismo denominado `lora_attention`, con complejidad efectiva subcuadrática (O(N) u O(N log N) según el autor), y se distribuye en formato modular: solo los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB), mientras que el backbone congelado se reconstruye desde `bert-base-uncased`.

El modelo se ha destilado sobre la tarea SST-2 de GLUE mediante un protocolo de destilación con caché offline de representaciones del profesor (sin asignar VRAM al teacher durante el entrenamiento). Según la model card, alcanza 92,78 % de accuracy en la partición de validación de SST-2 (872 muestras), frente al 91,63 % del profesor `bert-base-uncased`, con 237 pasos de optimización y 49,4 s de entrenamiento en una RTX 3090. Es relevante como ejemplo reproducible de sustitución de atención cuadrática por atención subcuadrática en un modelo estándar de NLP, con licencia MIT y código remoto personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atención sustituida por `lora_attention` (subcuadrática) |
| Parametros totales | 110 M (base BERT-Base); el repo almacena solo los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de `bert-base-uncased`, típicamente 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | FP16 (único formato publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) con código remoto `modeling_neuralops_bert.py` |
| Libreria | neuralops (con compatibilidad declarada con `transformers` vía `trust_remote_code=True`) |
| Tarea | text-classification (clasificación binaria de sentimiento, SST-2) |
| Tamano del repo | 0,5 GB |
| Descargas / likes | 40 descargas, 0 likes |

## Arquitectura y entrenamiento
El modelo parte de `bert-base-uncased` (12 capas, 110 M de parámetros, encoder bidireccional) y reemplaza los bloques de multi-head attention softmax por `lora_attention`, un mecanismo de atención de bajo rango con escalado subcuadrático declarado O(N) u O(N log N). Los pesos del backbone permanecen congelados y se cargan dinámicamente desde el checkpoint original de BERT; el repositorio solo serializa los parámetros de atención entrenados y la cabeza de clasificación en FP16.

El entrenamiento sigue el protocolo de destilación de NeuralOps con caché offline de representaciones del teacher (sin VRAM adicional para el profesor). Se ejecutaron 237 pasos en dos fases: alineación de subespacio de estados ocultos (Stage 1) y ajuste con KL logit + entropía cruzada de tarea (Stage 2). El entrenamiento físico se realizó en una NVIDIA GeForce RTX 3090 de 24 GB, con 49,4 s de duración, 39 339,6 tokens/s de throughput efectivo y un pico de VRAM de 7 873 MB. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de GLUE SST-2.

## Capacidades
- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre textos cortos y de longitud media.
- Encoder BERT-Base completo, por lo que puede utilizarse como extractor de características o fine-tuning posterior si se reemplaza la cabeza.
- Atención subcuadrática que, según el autor, reduce el coste computacional frente a la atención cuadrática estándar en secuencias largas.
- Compatible con el ecosistema `transformers` mediante `AutoModelForSequenceClassification` y `trust_remote_code=True`.
- Carga modular vía API `neuralops.hub.bert_zoo.load_pretrained_bert` y `load_surgeried_model`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think): es un modelo exclusivamente discriminativo.
- Multilingüe: no; solo inglés.

## Casos de uso
- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo clasifica cada texto en positivo o negativo con una accuracy reportada del 92,78 % en SST-2, adecuado para pipelines de monitorización de opinión a escala.
- Moderación de contenido basada en polaridad: como paso previo de filtrado para detectar mensajes negativos o quejas en foros, tickets o redes sociales, combinado con reglas posteriores.
- Enrutamiento de tickets de soporte: clasificar automáticamente la polaridad de una incidencia entrante para priorizar casos con sentimiento negativo y escalarlos antes.
- Investigación en atención subcuadrática: servir como checkpoint de referencia para reproducir y comparar mecanismos `lora_attention` frente a atención softmax estándar en tareas GLUE.
- Destilación y eficiencia en producción: al almacenar solo ~55 MB de pesos de atención, es útil en entornos con espacio de disco o ancho de banda limitados donde el backbone BERT ya está cacheado.
- Componente en pipelines de clasificación de texto: integrarlo como clasificador de secuencia dentro de un sistema mayor (por ejemplo, extracción de entidades seguida de análisis de sentimiento) usando la API de `transformers`.
- Benchmark educativo de sustitución de atención: demostrar cómo se puede modificar la atención de un transformer preentrenado sin reentrenar el backbone completo.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Teacher `bert-base-uncased` | Student pre-KD (`lora_attention`) | Student post-KD | Delta |
|---|---:|---:|---:|---:|
| GLUE SST-2 Accuracy | 91,63 % | 91,63 % | 92,78 % | +1,15 % |
| Validation Cross-Entropy | 0,2428 | no calibrado | 0,2796 | — |

Telemetría de entrenamiento reportada por el autor: 237 pasos, 49,4 s, 39 339,6 tokens/s, pico de VRAM 7 873 MB en RTX 3090.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint descargable ocupa ~55 MB en FP16, pero el backbone `bert-base-uncased` (110 M de parámetros) se carga desde el Hub al instanciar el modelo; el total en memoria ronda los 400-500 MB en FP16, más overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; el autor entrenó en una RTX 3090 (24 GB) con un pico de 7 873 MB.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; API `neuralops.hub`; no se documentan exportaciones a GGUF, vLLM, TGI ni Ollama (el código remoto personalizado limita el soporte directo en algunos servidores).
- Latencia y throughput: no se han publicado cifras de inferencia; solo el throughput de entrenamiento (39 339,6 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-lora-attention-sst2` | 110 M (BERT-Base) | no disponible (heredado de BERT-Base) | 92,78 % (validación, según autor) | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | 110 M | 512 tokens | ~91,6 % (referencia del teacher en la ficha) | Apache 2.0 | Hugging Face, ampliamente soportado |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91,3 % (referencia pública) | Apache 2.0 | Hugging Face, soporte nativo en `transformers` |
| `roberta-base` fine-tuned SST-2 | 125 M | 512 tokens | ~94-95 % (referencia pública) | MIT | Hugging Face |

Nota: las cifras de los modelos comparables son referencias públicas aproximadas y no proceden de la información de la ficha del modelo; se incluyen solo como contexto orientativo.

## Limitaciones y advertencias
- Solo clasificación binaria de sentimiento en inglés: no es un modelo generativo ni multilingüe; su uso fuera de SST-2 requiere reentrenamiento de la cabeza.
- Requiere `trust_remote_code=True` y la librería `neuralops` para cargar el código remoto `modeling_neuralops_bert.py`; esto implica ejecutar código de terceros y puede no funcionar en entornos con sandboxing estricto o en servidores de inferencia que no soporten código personalizado.
- El checkpoint no incluye los pesos completos del backbone: depende de que `bert-base-uncased` esté accesible en el Hub o en caché local; sin esa dependencia el modelo no carga.
- El resultado de 92,78 % en SST-2 proviene de una única evaluación sobre la partición de validación (872 muestras) reportada por el autor; no hay validación cruzada ni evaluación en test público en la información disponible.
- La entropía cruzada de validación post-destilación (0,2796) es peor que la del teacher (0,2428) pese a la mejora en accuracy, lo que sugiere posible sobreajuste o calibración subóptima de probabilidades.
- El mecanismo `lora_attention` y su escalado subcuadrático son una contribución del autor sin revisión por pares documentada en la ficha; conviene validar empíricamente el rendimiento en secuencias largas antes de adoptarlo en producción.
- Licencia MIT: permite uso comercial, pero el código remoto y la dependencia de `bert-base-uncased` (Apache 2.0) deben cumplirse por separado.
- Sesgos conocidos: no se documentan análisis de sesgo; al heredar el backbone de `bert-base-uncased`, arrastra los sesgos del corpus original de BERT.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de dominio.

## Enlaces
- Hugging Face: https://huggingface.co/tahamajs/bert-lora-attention-sst2
- Repositorio NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Checkpoint relacionado citado en la model card: https://huggingface.co/Hooshaai/bert-lora-attention-sst2
