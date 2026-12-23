# tahamajs/bert-adaptive-span-attention-sst2

## Resumen

`tahamajs/bert-adaptive-span-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased` (110 millones de parámetros), en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `adaptive_span_attention` de la librería NeuralOps. El objetivo es reducir la complejidad operativa de la atención de O(N²) a O(N) u O(N log N) manteniendo la precisión de la tarea SST-2 del benchmark GLUE.

Lo desarrolla Mohammad Taha Majlesi (Hoosha AI) y se publica bajo licencia MIT. El interés práctico está en que demuestra que una atención subcuadrática puede igualar a la atención estándar en una tarea de clasificación corta: el estudiante pre-destilación obtiene 91,74 % de accuracy frente al 91,63 % del profesor `bert-base-uncased`, y tras la destilación se mantiene en 91,06 % (delta de -0,69 puntos).

El repositorio no redistribuye los pesos completos de BERT (unos 450 MB), sino únicamente los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, ~55 MB). El código remoto reconstruye el modelo base congelado desde `bert-base-uncased` y aplica encima los parámetros destilados. Es un experimento de investigación reproducible, no un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atención `adaptive_span_attention` en todas las capas |
| Parametros totales | 110 millones (modelo base `bert-base-uncased`); los pesos redistribuidos en el repo son solo de atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de `bert-base-uncased`, típicamente 512 tokens) |
| Tipos de cuantizacion | No disponible; los pesos se serializan en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`), carga con `trust_remote_code=True` o vía API de NeuralOps |
| Tarea / pipeline | `text-classification` (clasificación binaria de sentimiento, SST-2) |
| Librería | `neuralops` (con shim de compatibilidad para `transformers`) |
| Dataset de evaluación | GLUE SST-2 (split de validación, 872 muestras) |
| Tamaño del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención multi-cabeza estándar por `adaptive_span_attention`, un mecanismo de atención dispersa que aprende dinámicamente el alcance (span) de cada consulta, reduciendo el coste computacional efectivo de O(N²) a O(N) u O(N log N). El resto de la arquitectura (embeddings, capas feed-forward, normalización, cabeza de clasificación) se mantiene.

El entrenamiento se realizó con el protocolo "NeuralOps Cached Representation Distillation", que evita asignar VRAM al modelo profesor mediante caché offline de representaciones. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB en dos etapas: alineación de subespacio oculto y luego KL de logits más entropía cruzada de la tarea. La duración total fue de 35,4 segundos, con 155 pasos de optimización, un throughput efectivo de 35.850 tokens/s y un pico de VRAM de 7.389 MB. No se detalla el número total de tokens de entrenamiento ni la composición del dataset más allá de SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre secuencias de texto.
- Atención subcuadrática con coste O(N) u O(N log N), adecuada para secuencias largas dentro de los límites de BERT.
- Carga modular: solo se descargan los pesos de atención y la cabeza; el backbone congelado se inicializa desde `bert-base-uncased`.
- Compatible con la API de `transformers` (`AutoModelForSequenceClassification` con `trust_remote_code=True`) y con la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es exclusivamente un clasificador.
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo clasifica cada reseña como positiva o negativa con ~91 % de accuracy en SST-2, suficiente para monitorización de opiniones a escala con coste de inferencia bajo.
- Moderación de comentarios en foros y redes: clasificación rápida de polaridad para priorizar revisiones humanas de mensajes negativos o potencialmente tóxicos.
- Enrutamiento de tickets de soporte: etiquetar automáticamente la carga emocional de un ticket (cliente satisfecho frente a frustrado) para asignar prioridad o agente.
- Análisis de encuestas NPS: procesar respuestas abiertas en inglés y agregar sentimiento por segmento de cliente o periodo.
- Investigación en atención eficiente: banco de pruebas reproducible para comparar `adaptive_span_attention` frente a atención softmax estándar en tareas GLUE, con pesos de solo 55 MB y entrenamiento en menos de un minuto en una RTX 3090.
- Integración en pipelines de destilación: servir como estudiante preentrenado para experimentos de destilación con caché de representaciones, útil en entornos con VRAM limitada.
- Clasificación en el borde (edge): al requerir solo ~55 MB de pesos de atención más el backbone congelado, puede desplegarse en GPUs de consumo o incluso CPU para tareas de sentimiento de baja latencia.

## Benchmarks y rendimiento

Evaluación en el split de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,74 % | 91,06 % | -0,69 % |
| Entropía cruzada de validación | 0,2428 | No calibrado | 0,2964 | Convergido |

Telemetría de entrenamiento (RTX 3090, 24 GB): 35,4 s, 155 pasos, 35.850 tokens/s, pico de VRAM 7.389 MB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone BERT-Base en FP32 ocupa ~440 MB de pesos; en FP16 ~220 MB. Con activaciones y batch pequeño, cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM; el entrenamiento se realizó en una RTX 3090 (24 GB) con pico de 7,4 GB, pero la inferencia es mucho más ligera.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, GTX 1660 y similares; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert` o `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo no es de generación y usa código remoto personalizado).
- Latencia y throughput: no se publican cifras de inferencia; el throughput de entrenamiento reportado es de 35.850 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-adaptive-span-attention-sst2` | 110 M (base) + atención destilada | No disponible (heredado de BERT, ~512) | 91,06 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92,7 % (referencia pública habitual) | Apache 2.0 | Hugging Face, sin código remoto |
| Modelos con atención eficiente tipo Longformer / BigBird | 110-130 M | 4096 | Variable según checkpoint | Apache 2.0 | Hugging Face |

La ventaja diferencial de este checkpoint es el tamaño de descarga (~55 MB de pesos de atención) y la atención subcuadrática; la contrapartida es que exige código remoto y no es un checkpoint autocontenido al uso.

## Limitaciones y advertencias

- Solo inglés y solo clasificación binaria de sentimiento; no sirve para otras tareas ni idiomas.
- Requiere `trust_remote_code=True` o la librería `neuralops`, lo que implica ejecutar código del autor y añade riesgo en entornos de producción.
- El checkpoint no incluye los pesos completos de BERT: depende de `bert-base-uncased` en tiempo de carga, por lo que la reproducibilidad depende de que ese repo siga disponible.
- Riesgo de alucinación no aplica (no genera texto), pero sí de clasificaciones erróneas en dominios distintos de SST-2 (reseñas de películas); el sesgo de dominio es relevante.
- Precisión ligeramente inferior al profesor (-0,69 puntos) y entropía cruzada mayor (0,2964 frente a 0,2428), lo que indica menor calibración de probabilidades.
- Licencia MIT permisiva para uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia Apache 2.0 que debe respetarse.
- Modelo de investigación con 43 descargas y 0 likes; no hay evidencia de validación en producción ni de mantenimiento continuado.
- No se documenta la longitud de contexto efectiva tras el cambio de atención ni el comportamiento en secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-adaptive-span-attention-sst2
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
