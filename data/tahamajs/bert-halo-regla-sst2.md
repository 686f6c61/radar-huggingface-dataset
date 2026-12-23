# tahamajs/bert-halo-regla-sst2

## Resumen

`bert-halo-regla-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `halo_regla` de la librería NeuralOps. El modelo lo publica el usuario `tahamajs` (Mohammad Taha Majlesi, vinculado a Hoosha AI) y se distribuye bajo licencia MIT con la librería `neuralops` y código remoto personalizado.

El problema que aborda es la reducción de la complejidad computacional de la atención: `halo_regla` se presenta como un mecanismo subcuadrático con coste efectivo O(N) u O(N log N) frente al O(N²) de la atención multi-cabeza estándar, manteniendo un rendimiento cercano al del modelo profesor en la tarea SST-2 del benchmark GLUE (91,17 % de exactitud frente al 91,63 % del profesor, una caída de 0,57 puntos).

Su relevancia práctica es acotada pero concreta: demuestra un flujo de destilación con caché offline de representaciones (sin asignar VRAM al profesor durante el entrenamiento) ejecutado en una única RTX 3090 de 24 GB en 49,6 segundos y 178 pasos de optimización, y publica únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB) en lugar de los ~450 MB del BERT base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención subcuadrática `halo_regla` en las 12 capas |
| Parametros totales | 117.861.778 (metadatos del Hub); el repo solo serializa los pesos de atención y la cabeza de clasificación |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, ~55 MB en FP16) |
| Modelo base | `google-bert/bert-base-uncased` |
| Libreria | `neuralops` (requiere `trust_remote_code=True`) |
| Tarea (pipeline) | `text-classification` (clasificación binaria de sentimiento) |
| Tamano del repo | 0,5 GB |
| Descargas / likes | 41 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (110 M de parámetros, 12 capas, encoder bidireccional) y reemplaza en todas las capas el bloque de atención softmax cuadrática por `halo_regla`, un mecanismo de la Attention Zoo de NeuralOps con escalado subcuadrático declarado O(N) u O(N log N). El resto de la pila (embeddings, capas feed-forward, normalización) se mantiene congelado y se inicializa desde el checkpoint original de BERT en tiempo de carga mediante el shim de código remoto `modeling_neuralops_bert.py`.

El entrenamiento se realizó con el NeuralOps Cached Representation Distillation Protocol, que almacena en disco las representaciones del profesor para evitar reservar VRAM del modelo docente durante el ajuste. El proceso tuvo dos etapas: alineación de subespacios ocultos (Stage 1) y destilación por divergencia KL sobre logits más entropía cruzada de la tarea (Stage 2). Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB (clúster HPC Sharif), con 178 pasos de optimización, 49,6 segundos de duración, 29.393,1 tokens/s de throughput efectivo y un pico de VRAM de 10.736 MB. El conjunto de evaluación es la partición de validación de SST-2 (872 muestras de clasificación binaria).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre textos cortos, salida de 2 logits.
- Modelo encoder bidireccional: no genera texto, solo produce representaciones y logits de clasificación.
- Atención subcuadrática `halo_regla` con coste efectivo O(N) u O(N log N), orientada a secuencias largas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: solo inglés.
- No se documenta modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve directamente una etiqueta binaria con dos logits, por lo que puede integrarse como componente de un pipeline de moderación o de análisis de opinión sin capa generativa adicional.
- Filtrado previo de quejas en sistemas de soporte: al ser un clasificador de 110 M de parámetros, se puede desplegar en CPU o GPU de gama baja para preetiquetar tickets antes de enrutarlos a un modelo mayor.
- Monitorización de redes sociales en tiempo casi real: el bajo coste de inferencia y el formato safetensors de 55 MB permiten empaquetarlo en contenedores pequeños y escalar horizontalmente.
- Evaluación de mecanismos de atención subcuadrática en investigación: sirve como referencia reproducible de cómo sustituir la atención de BERT por `halo_regla` manteniendo una exactitud cercana al profesor (91,17 % frente a 91,63 %).
- Destilación con presupuesto de VRAM reducido: el protocolo de caché offline de representaciones permite reproducir el ajuste en una única GPU de 24 GB, útil como plantilla para experimentos de destilación de bajo coste.
- Clasificación de secuencias largas donde la atención cuadrática sería limitante: el escalado O(N) u O(N log N) de `halo_regla` es el argumento principal para usar este checkpoint frente al BERT base en documentos extensos, siempre que se valide empíricamente el rendimiento en esa longitud.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`halo_regla`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Exactitud GLUE SST-2 | 91,63 % | 91,74 % | 91,17 % | -0,57 % |
| Entropía cruzada de validación | 0,2428 | No calibrado | 0,3172 | Convergido |

Telemetría de entrenamiento: 178 pasos de optimización, 49,6 s de duración total, 29.393,1 tokens/s, pico de VRAM de 10.736 MB en una RTX 3090 de 24 GB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El entrenamiento alcanzó un pico de 10.736 MB en una RTX 3090 de 24 GB; en inferencia, un BERT-base de 110 M de parámetros en FP16 ocupa del orden de unos pocos cientos de MB de pesos, más las activaciones según la longitud de secuencia.
- GPU recomendadas: cualquier GPU con soporte de Tensor Cores para FP16; el autor reporta ejecución en NVIDIA GeForce RTX 3090 (Ampere, 24 GB). No se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna con varios GB de VRAM, dado el tamaño del modelo base; no hay mediciones publicadas específicas.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`; API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia. En entrenamiento se reportan 29.393,1 tokens/s y 49,6 s para 178 pasos en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-halo-regla-sst2` | 117,9 M (solo atención y cabeza en el repo) | No disponible | 91,17 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens (estándar de BERT) | 91,63 % como profesor en esta evaluación | Apache 2.0 | Hugging Face, `transformers` estándar |
| Alternativas de clasificación SST-2 de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han proporcionado datos de otros clasificadores SST-2 comparables en la información disponible, por lo que la comparativa se limita al modelo profesor declarado por el autor.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado exclusivamente en inglés (`en`).
- Tarea única: es un clasificador binario de sentimiento ajustado en SST-2; no es un modelo de propósito general ni genera texto.
- Requiere código remoto: la carga exige `trust_remote_code=True` y la librería `neuralops`, lo que implica ejecutar código de terceros en el entorno de producción.
- Pesos modulares incompletos: el repositorio solo contiene `attention_weights.safetensors` (~55 MB); los pesos congelados del BERT base se descargan de `bert-base-uncased` en tiempo de carga, por lo que la reproducibilidad depende de la disponibilidad de ese checkpoint.
- Longitud de contexto no documentada: aunque el mecanismo se presenta como subcuadrático, no se especifica la ventana máxima soportada ni se aportan mediciones de rendimiento en secuencias largas.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí hay riesgo de clasificación errónea en dominios distintos de reseñas (SST-2 procede de críticas cinematográficas).
- Sesgos: no se documenta ningún análisis de sesgos; el modelo hereda los sesgos del corpus de entrenamiento de BERT y de SST-2.
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` se distribuye bajo Apache 2.0, por lo que conviene revisar ambas condiciones.
- Adopción muy baja: 41 descargas y 0 likes en el Hub; no hay evidencia de validación independiente del checkpoint.
- La model card incluye dos bloques de citación con URLs distintas (una apunta a `Hooshaai/bert-halo-regla-sst2`), lo que puede generar ambigüedad sobre el repositorio canónico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-halo-regla-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Repositorio citado en la model card: https://huggingface.co/Hooshaai/bert-halo-regla-sst2
