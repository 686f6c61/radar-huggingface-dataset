# tahamajs/bert-comp-kvtc-compressor-sst2

## Resumen

`bert-comp-kvtc-compressor-sst2` es un checkpoint comprimido y "sanado" mediante LoRA de `google-bert/bert-base-uncased`, ajustado para clasificación de sentimiento en GLUE SST-2. Lo publica el autor tahamajs dentro del proyecto NeuralOps, una librería de compresión de modelos que incluye un zoo de compresores. El modelo aplica el motor `KVTCCompressor` (transform coding sobre pesos de proyecciones lineales mediante PCA estática, recorte por percentiles, cuantización entera uniforme y estimación de codificación entrópica), reduciendo el número de parámetros de 109,48 M a 24,55 M (ratio físico de 4,46x, -77,6 %).

El resultado es un BERT-Base de 12 capas y dimensión oculta 768 que conserva el 89,22 % de accuracy en la validación de SST-2 (872 muestras), frente al 91,63 % del profesor original, es decir, una pérdida de paridad de 2,41 puntos. Sin el "healing" LoRA, la accuracy en zero-shot cae al 80,73 %. La relevancia de esta ficha es doble: por un lado, documenta un artefacto de clasificación de sentimiento ligero y desplegable; por otro, sirve como caso de estudio reproducible de compresión agresiva con recuperación mediante adaptadores de bajo rango.

El repositorio ocupa 0,1 GB y se distribuye con licencia MIT. Está pensado para inglés, con pipeline de `text-classification` y pesos serializados en `pytorch_model.bin` (no en safetensors), lo que condiciona su integración en stacks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, D=768), comprimido con KVTCCompressor (PCA + cuantizacion + LoRA healing) |
| Parametros totales | 24.549.122 (checkpoint comprimido); modelo base original: 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de bert-base-uncased; no se especifica en la model card) |
| Tipos de cuantizacion | Cuantizacion entera uniforme con recorte por percentiles aplicada internamente por el compresor; no se documentan variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), `config.json`, `compression_summary.json`, assets de tokenizer BERT |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder BERT-Base estándar (12 capas, dimensión 768, 109,48 M de parámetros) preentrenado por Google y ajustado en GLUE SST-2. Sobre ese checkpoint, NeuralOps aplica el compresor `kvtc_compressor` (`KVTCCompressor`, familia `kv_cache`), que transforma los pesos de las proyecciones lineales mediante PCA estática para decorrelacionar, recorta valores por percentiles, cuantiza con enteros uniformes y estima la codificación entrópica resultante. El resultado físico es un checkpoint de 24,55 M de parámetros con un ratio de compresión de 4,46x.

El proceso de recuperación es destacable: cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un "healing" LoRA con rango r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos. En la evaluación multi-rango (k=256, 128, 64, 32) los rangos 256, 128 y 32 colapsan al mismo checkpoint de 24,55 M de parámetros, mientras que k=64 falla con `FAIL_CRASH`. No se documentan en la model card detalles sobre el dataset de preentrenamiento, número de tokens, ni si hubo RLHF/DPO (no aplica a un clasificador).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, con dos etiquetas de salida.
- Inferencia sobre entradas de hasta 512 tokens, adecuada para reseñas, tuits y comentarios de longitud media.
- Modelo comprimido y "sanado" con LoRA, orientado a entornos con restricciones de memoria o latencia.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de visión, audio, thinking mode ni capacidades multimodales.
- Capacidad multilingüe limitada al inglés, según la model card.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica opiniones de clientes en inglés con 89,22 % de accuracy en SST-2, suficiente para dashboards de satisfacción con umbrales calibrados.
- Moderación de comentarios en foros y redes: al ser un checkpoint de 24,55 M de parámetros, puede ejecutarse en CPU o GPU de gama baja con latencia reducida, permitiendo filtrar grandes volúmenes de texto en tiempo casi real.
- Enrutamiento de tickets de soporte: clasificar el tono de un mensaje entrante (positivo/negativo) para priorizar casos de insatisfacción antes de que lleguen a un agente humano.
- Investigación en compresión de modelos: sirve como referencia reproducible para comparar el impacto de KVTCCompressor y del healing LoRA frente al profesor BERT-Base en una tarea estándar de GLUE.
- Evaluación de pipelines de despliegue ligero: útil para probar integraciones con `transformers` + `neuralops` en entornos con presupuesto de VRAM muy ajustado (menos de 1 GB para pesos en fp32).
- Clasificación por lotes en pipelines de datos: procesar corpus de reseñas o encuestas en inglés para generar etiquetas de sentimiento antes de un análisis agregado, aprovechando el tamaño reducido del checkpoint.
- Docencia y demostraciones: ejemplo práctico de compresión con pérdida controlada y recuperación mediante adaptadores, con telemetría incluida en `compression_summary.json`.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Benchmark | Metrica | Resultado |
|---|---|---|
| GLUE SST-2 (validation, 872 muestras) | Accuracy | 89,22 % |
| GLUE SST-2 (zero-shot, sin LoRA) | Accuracy | 80,73 % |
| Profesor BERT-Base fine-tuned | Accuracy | 91,63 % |
| Paridad frente al profesor | Delta | -2,41 % |

Evaluación multi-rango declarada por el autor:

| Rank (k) | Ratio fisico | Parametros comprimidos | Zero-shot | Healed | Paridad |
|---|---|---|---|---|---|
| 256 | 4,46x | 24.549.122 (-77,6 %) | 80,73 % | 89,22 % (LoRA) | -2,41 % |
| 128 | 4,46x | 24.549.122 (-77,6 %) | 80,73 % | 89,22 % (LoRA) | -2,41 % |
| 64 | — | — | FAIL_CRASH | — | — |
| 32 | 4,46x | 24.549.122 (-77,6 %) | 80,73 % | 89,22 % (LoRA) | -2,41 % |

## Requisitos de hardware

- VRAM estimada: el checkpoint comprimido en fp32 ocupa aproximadamente 98 MB (24,55 M parámetros x 4 bytes); en fp16, unos 49 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor reporta evaluación en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobredimensionado para esa tarjeta.
- Cabe en GPU consumer: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` + `neuralops` (reconstrucción del topology comprimido y carga del state dict con `strict=False`), o `neuralops.hub.load_surgeried_model` para carga en una línea. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato no es GGUF ni safetensors estándar.
- Latencia y throughput: no disponibles en la información proporcionada. El presupuesto de healing LoRA es de 45 segundos en RTX 3090, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Formato |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-kvtc-compressor-sst2` | 24,55 M (comprimido) | 512 | 89,22 % | MIT | `pytorch_model.bin` |
| `google-bert/bert-base-uncased` (fine-tuned SST-2, profesor) | 109,48 M | 512 | 91,63 % | Apache 2.0 | safetensors / bin |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 | ~91 % (referencia pública) | Apache 2.0 | safetensors |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 | ~92 % (referencia pública) | Apache 2.0 | safetensors |

La comparativa con DistilBERT y textattack se ofrece como referencia de categoría; los valores exactos no están en la información proporcionada y deben verificarse en sus respectivas model cards. La ventaja del checkpoint de NeuralOps es el tamaño físico (24,55 M) y la licencia MIT, a costa de 2,41 puntos de accuracy y de un formato de pesos no estándar.

## Limitaciones y advertencias

- El checkpoint requiere reconstruir la topología comprimida con `neuralops.compress_model` antes de cargar el state dict; no es un modelo `transformers` plug-and-play.
- Los pesos están en `pytorch_model.bin`, no en safetensors, lo que implica riesgos de seguridad al cargar pickles y limita la compatibilidad con herramientas modernas.
- La accuracy reportada (89,22 %) no está verificada (`verified: false`) y procede del propio autor; la evaluación se hizo sobre 872 muestras de validación de SST-2, un conjunto pequeño.
- El rango k=64 falla con `FAIL_CRASH`, lo que indica inestabilidad del compresor en ciertos rangos intermedios.
- Solo soporta inglés y una tarea binaria de sentimiento; no es un modelo generativo ni multilingüe.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios distintos de SST-2 (por ejemplo, sarcasmo, dominios técnicos o jerga).
- Sesgos heredados de `bert-base-uncased` y de SST-2 (reseñas de películas), que pueden no generalizar a otros dominios.
- La licencia MIT permite uso comercial, pero el modelo base BERT está bajo Apache 2.0; conviene revisar la compatibilidad de ambas licencias en producción.
- No se documentan métricas de latencia, throughput ni consumo energético, lo que dificulta estimar costes operativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-kvtc-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/kvtc_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
