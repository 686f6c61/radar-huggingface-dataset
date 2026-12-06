# tahamajs/bert-comp-adaptive-ranks-sst2

## Resumen

`bert-comp-adaptive-ranks-sst2` es un checkpoint de BERT-base comprimido físicamente y "sanado" mediante LoRA, publicado por el usuario tahamajs dentro del ecosistema NeuralOps (Compressed & LoRA-Healed Model Zoo). Parte de `google-bert/bert-base-uncased` afinado en GLUE SST-2 y aplica el compresor `AdaptiveRanksCompressor`, que realiza una descomposición SVD con selección dinámica de rango por capa según el espectro de energía de los valores singulares.

El checkpoint empaquetado corresponde al rango de compromiso `k=256`, que reduce los parámetros de 109.483.778 a 67.034.882 (un 38,77 % menos, ratio de compresión físico de 1,633x). Tras la compresión en frío (zero-shot), la precisión en SST-2 cae al 59,52 %, por lo que se aplica un "healing" con LoRA (r=8, 50 pasos, lr=2e-4) que la recupera hasta el 75,80 % en el split de validación.

Es relevante como ejemplo práctico de pipeline de compresión de modelos con evaluación tipo Pareto multi-rango (k=256, 128, 64, 32) sobre hardware de consumo (RTX 3090), y como artefacto reproducible para investigar el equilibrio entre ratio de compresión y degradación de precisión en tareas de clasificación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimensión oculta D=768), comprimido con SVD de rangos adaptativos |
| Parámetros totales | 67.034.882 (checkpoint comprimido, k=256); modelo base original: 109.483.778 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base-uncased admite 512 tokens, pero la model card no lo declara) |
| Tipos de cuantización | No disponible (el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y adaptadores LoRA integrados; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); tokenizer en formato BERT estándar (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un transformer encoder de 12 capas con D=768, preentrenado por Google y afinado para clasificación de sentimiento binaria (2 etiquetas) sobre GLUE SST-2. Sobre ese modelo, NeuralOps aplica `AdaptiveRanksCompressor`, un operador de compresión basado en SVD que selecciona el rango de truncamiento de forma dinámica por capa en función de la energía acumulada de los valores singulares, en lugar de usar un rango uniforme.

El proceso de recuperación ("LoRA healing") se activa cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x: se entrena un adaptador LoRA de rango r=8 durante 50 pasos con lr=2e-4 y un presupuesto de 45 segundos, cuyos pesos quedan integrados en el state dict final. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) en inglés, tarea para la que fue específicamente comprimido y sanado.
- Clasificación de texto genérica en el dominio de reseñas y opiniones, dado el origen del ajuste fino (SST-2).
- Extracción de representaciones contextuales del encoder BERT subyacente (aunque el checkpoint se distribuye como `BertForSequenceClassification`).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no (solo inglés, según la etiqueta de idioma).
- No se declaran modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto: el modelo puede etiquetar reseñas en inglés como positivas o negativas en pipelines de procesamiento por lotes, con un coste de inferencia reducido gracias al 38,8 % menos de parámetros.
- Moderación de comentarios en foros angloparlantes: filtrado rápido de toxicidad o tono negativo aproximado mediante clasificación binaria, desplegable en CPU o GPU de gama baja por el tamaño reducido del checkpoint (128 MB de pesos).
- Enrutamiento de tickets de soporte: clasificación de la polaridad de mensajes entrantes para priorizar casos negativos hacia atención humana.
- Análisis de opiniones a escala en investigación: experimentos de ablación sobre compresión de modelos usando este checkpoint como referencia de un punto del frente de Pareto (k=256).
- Docencia y reproducción de pipelines de compresión: ejemplo ejecutable de SVD con rangos adaptativos más LoRA healing, con telemetría en `compression_summary.json` para comparar los rangos k=256, 128, 64 y 32.
- Prototipado en entornos con recursos limitados: inferencia en portátiles o instancias pequeñas al caber holgadamente en memoria, útil para demos y validación de concepto antes de escalar a un modelo mayor.
- Benchmarking interno de técnicas de compresión: comparación de la curva precisión/compresión frente a otros compresores de NeuralOps sobre el mismo split de SST-2.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente; `verified: false`):

| Rank (k) | Ratio físico | Parámetros comprimidos (reducción) | Precisión zero-shot | Precisión con LoRA | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (checkpoint publicado) | 1,63x | 67.034.882 (-38,8 %) | 59,52 % | 75,80 % | -15,83 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 61,47 % | -30,16 % |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 51,38 % | 50,92 % | -40,71 % |
| 32 | 3,67x | 29.859.842 (-72,7 %) | 50,00 % | 68,12 % | -23,51 % |

Profesor (`google-bert/bert-base-uncased` afinado en SST-2): 91,63 % de precisión en validación. Evaluación sobre 872 muestras del split de validación de GLUE SST-2 en una RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el checkpoint comprimido de 67 M de parámetros (unos 268 MB de pesos en fp32); el repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; la evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso series 20xx/30xx/40xx de gama baja) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el flujo documentado requiere la librería NeuralOps (`neuralops`) para reconstruir la topología comprimida y cargar el state dict; también se ofrece la API `load_surgeried_model` de `neuralops.hub`. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SST-2 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/bert-comp-adaptive-ranks-sst2` (k=256) | 67,0 M | No disponible | 75,80 % | MIT | Hugging Face (requiere NeuralOps) |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109,5 M | 512 tokens (modelo base) | 91,63 % | Apache 2.0 (modelo base) | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | No disponible en esta información | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 tokens | No disponible en esta información | No disponible en esta información | Hugging Face |

La comparación directa con DistilBERT es la más pertinente por tamaño: ambos rondan los 67 M de parámetros, pero el checkpoint de NeuralOps parte de BERT-base comprimido y requiere la librería propietaria del ecosistema para cargarse, mientras que DistilBERT es un transformer estándar cargable con `transformers`.

## Limitaciones y advertencias

- Degradación notable de precisión: 75,80 % frente al 91,63 % del profesor, una pérdida de 15,83 puntos en SST-2. No es apto para producción donde se requiera alta exactitud.
- El checkpoint no es cargable directamente con `transformers`: requiere reconstruir la topología con `neuralops` y cargar el state dict con `strict=False`, lo que añade una dependencia externa y riesgo de incompatibilidad entre versiones.
- Solo inglés: no se declara soporte multilingüe.
- Riesgo de alucinación y sesgos: al ser un clasificador binario, los errores se manifiestan como falsos positivos/negativos; hereda los sesgos del corpus SST-2 (reseñas de películas) y del preentrenamiento de BERT-base.
- Dominio limitado: afinado exclusivamente en SST-2, por lo que su generalización a otros dominios de clasificación no está validada en la información disponible.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); conviene reproducirlos antes de usarlos como referencia.
- Licencia MIT para el checkpoint, pero el modelo base BERT-base-uncased tiene su propia licencia (Apache 2.0) que debe respetarse en la redistribución.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia de alto rendimiento, lo que limita su uso en despliegues de baja latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-adaptive-ranks-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/adaptive_ranks.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
