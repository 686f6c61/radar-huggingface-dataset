# tahamajs/bert-comp-slicegpt-sst2

## Resumen

`tahamajs/bert-comp-slicegpt-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) comprimido fisicamente mediante la técnica SliceGPT, implementada en la librería NeuralOps como `PCAActivationAwareSVDCompressor`. El modelo parte de un BERT-Base afinado en GLUE SST-2 (clasificación de sentimiento binaria) y se comprime a rango `k=64`, reduciendo sus parámetros de 109,48 M a 35,17 M (un 67,88 % menos, ratio de compresión físico de 3,11x). Tras la compresión se aplica un proceso de "LoRA healing" con adaptadores de rango `r=8` para intentar recuperar precisión.

El interés de este checkpoint es fundamentalmente metodológico: sirve como ejemplo reproducible de un pipeline de compresión de modelos con evaluación Pareto multi-rango, telemetría de compresión y reconstrucción del grafo comprimido. No es un modelo pensado para producción: su precisión en SST-2 cae al 50,92 % frente al 91,63 % del profesor original, lo que supone una degradación de 40,71 puntos. El autor lo publica como muestra del "Compressed & LoRA-Healed Model Zoo" de NeuralOps, no como un clasificador de sentimiento utilizable.

La arquitectura subyacente es un transformer encoder BERT-Base de 12 capas y dimensión oculta 768, con vocabulario `bert-base-uncased`. El modelo solo soporta inglés, la licencia es MIT y el repositorio ocupa 0,1 GB, con 91 descargas y ningún "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base) con compresión PCA-ASVD (SliceGPT) y adaptadores LoRA de rango 8 |
| Parametros totales | 35.170.562 (modelo comprimido); 109.483.778 en el modelo base original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT-Base estándar admite hasta 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | No disponible (la compresión es de rango bajo, no de cuantización numérica) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), `config.json`, `compression_summary.json`, assets de tokenizer BERT |
| Rango de compresion | `k=64` (ratio físico 3,11x, reducción del 67,88 %) |
| Tarea | Clasificación de texto (sentimiento binario, SST-2) |
| Libreria | `neuralops` |

## Arquitectura y entrenamiento

El modelo base es BERT-Base uncased: 12 capas de transformer encoder, dimensión oculta 768 y 109.483.778 parámetros, afinado previamente en GLUE SST-2 (clasificación de sentimiento binaria). Sobre ese checkpoint se aplica el compresor `PCAActivationAwareSVDCompressor` de NeuralOps (registro `slicegpt`), que opera capa a capa sobre las proyecciones lineales: primero acumula online la covarianza de activaciones de entrada `C = E[X^T X]`, luego calcula una rotación ortogonal `Q` mediante eigendescomposición de `C`, rota los pesos (`W_pca = W @ Q`) y trunca a las `keep` coordenadas principales, almacenando la factorización de rango `keep` como `U = W_pca[:, :keep]` y `V = Q[:, :keep]^T`. La reducción de parámetros por capa sigue el patrón `(d_out + d_in) * keep`.

La evaluación Pareto se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). Los rangos `k=256`, `k=128` y `k=32` fallaron con `FAIL_CRASH`; solo `k=64` se serializó como checkpoint del repositorio. Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica "LoRA healing" con adaptadores de rango `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. En este caso, el healing eleva la precisión del 49,08 % (zero-shot) al 50,92 %, todavía muy lejos del 91,63 % del profesor. No se documentan en la model card el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) sobre texto en inglés, tarea SST-2.
- Generación de logits de dos clases mediante `BertForSequenceClassification` con `num_labels=2`.
- Inferencia tras reconstrucción del grafo comprimido: requiere cargar el modelo base, aplicar `compress_model` con `rank=64` y cargar el state dict con `strict=False`.
- Carga mediante la API universal de NeuralOps Hub (`load_surgeried_model`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo "thinking", visión, audio ni otras capacidades multimodales.
- Capacidad multilingüe limitada al inglés (vocabulario `bert-base-uncased`).

## Casos de uso

- Reproducción de experimentos de compresión: sirve como referencia para validar el pipeline `slicegpt` de NeuralOps con un checkpoint ya serializado y telemetría (`compression_summary.json`) de los rangos evaluados.
- Estudio de la degradación por compresión: permite medir empíricamente la caída de precisión (de 91,63 % a 50,92 %) y analizar el efecto del LoRA healing con `r=8` y 50 pasos.
- Docencia sobre compresión de modelos: ejemplo didáctico de PCA-ASVD capa a capa con covarianza de activaciones y truncamiento de rango.
- Benchmarking de infraestructura: comparar latencia y memoria de un BERT comprimido a 35 M de parámetros frente al original de 109 M en la misma GPU.
- Pruebas de integración de la librería NeuralOps: validar la reconstrucción del grafo comprimido y la carga del state dict con `strict=False` en pipelines propios.
- Investigación sobre "healing" de modelos comprimidos: punto de partida para explorar presupuestos mayores de LoRA o estrategias de recuperación distintas a las 50 iteraciones documentadas.
- No es adecuado para clasificación de sentimiento en producción dado su 50,92 % de precisión, prácticamente equivalente a una predicción aleatoria en una tarea binaria.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| GLUE SST-2 (validation) | Accuracy | 50,92 % |
| GLUE SST-2 (validation, zero-shot tras compresion) | Accuracy | 49,08 % |
| GLUE SST-2 (validation, profesor original) | Accuracy | 91,63 % |
| GLUE SST-2 (validation, delta vs profesor) | Parity delta | -40,71 % |

Evaluación Pareto multi-rango sobre 872 muestras de validación en RTX 3090:

| Rango (`k`) | Ratio fisico | Parametros comprimidos | Accuracy zero-shot | Accuracy con LoRA | Delta vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | — | — | FAIL_CRASH | — | — |
| 128 | — | — | FAIL_CRASH | — | — |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 49,08 % | 50,92 % | -40,71 % |
| 32 | — | — | FAIL_CRASH | — | — |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 67,2 MB según la model card; con overhead de activaciones y tokenizer, cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobradamente pequeño para GPUs menores.
- Cabe en GPU consumer: sí, en cualquier RTX serie 20/30/40, GTX 16xx o superior con 4 GB o más.
- Opciones de despliegue: la model card solo documenta el flujo con `neuralops` (`compress_model` + `load_state_dict`) y la API `load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al tratarse de un state dict con topología comprimida no estándar, la carga directa con `transformers` no es posible sin reconstruir el grafo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-slicegpt-sst2` | 35,17 M (comprimido) | No disponible | 50,92 % | MIT | Hugging Face (NeuralOps) |
| `google-bert/bert-base-uncased` (profesor) | 109,48 M | 512 tokens (estándar BERT) | 91,63 % (según el autor) | Apache 2.0 | Hugging Face |
| BERT-Base afinado en SST-2 (referencia estándar) | ~110 M | 512 tokens | ~92-93 % (referencia habitual de la literatura) | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a su versión sin comprimir, ya que la información disponible no incluye otros checkpoints comprimidos comparables de la misma familia. El modelo comprimido sacrifica 40,71 puntos de precisión a cambio de un ratio de compresión de 3,11x, un intercambio claramente desfavorable para uso práctico.

## Limitaciones y advertencias

- Precisión de 50,92 % en SST-2: prácticamente equivalente a una clasificación aleatoria en una tarea binaria; no es utilizable en producción.
- Los rangos `k=256`, `k=128` y `k=32` fallaron con `FAIL_CRASH` durante la evaluación; solo `k=64` se serializó, lo que indica inestabilidad del pipeline de compresión en este modelo.
- El LoRA healing solo recupera 1,84 puntos (de 49,08 % a 50,92 %), insuficiente para compensar la degradación de la compresión.
- Requiere reconstruir el grafo comprimido con `compress_model` de NeuralOps antes de cargar el state dict; no es cargable directamente con `AutoModelForSequenceClassification.from_pretrained`.
- Solo soporta inglés; el vocabulario `bert-base-uncased` no cubre otros idiomas.
- Riesgo de alucinación: no aplica en sentido generativo, pero la clasificación es poco fiable y puede producir predicciones erróneas con alta confianza.
- Sesgos: no documentados en la model card; al derivar de `bert-base-uncased` y SST-2, hereda los sesgos del corpus original, pero no se cuantifican.
- Licencia MIT: permite uso comercial, pero la calidad del modelo hace inviable ese escenario.
- Los resultados del model-index están marcados como `verified: false`; no han sido validados de forma independiente.
- El repositorio tiene 91 descargas y 0 "like", sin evidencia de uso en producción ni validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-slicegpt-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor SliceGPT: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/slicegpt.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
