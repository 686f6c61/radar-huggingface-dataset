# tahamajs/bert-comp-uniql-compressor-sst2

## Resumen

`tahamajs/bert-comp-uniql-compressor-sst2` es un checkpoint comprimido y "curado" con LoRA de `google-bert/bert-base-uncased`, ajustado para clasificación de sentimiento en GLUE SST-2 y comprimido mediante el motor `UniQLCompressor` de la librería NeuralOps. El modelo no es una arquitectura nueva: es BERT-base (12 capas, dimensión oculta 768, 109.483.778 parámetros) sobre el que se aplica una compresión física basada en SVD truncada conjunta con cuantización uniforme (UniQL), reduciendo el recuento de parámetros a 24.549.122 (un 77,58 % menos, ratio de compresión físico de 4,460x).

El interés del artefacto es metodológico más que de rendimiento: sirve como ejemplo reproducible de un pipeline de compresión de modelos con "sanación" posterior mediante LoRA (r=8, 50 pasos, lr=2e-4) cuando la compresión degrada la precisión más de un 2 % absoluto. El checkpoint serializado corresponde al rango k=256, el mejor de la evaluación Pareto multi-rango (k=256, 128, 64 y 32) realizada sobre la partición de validación de SST-2 (872 muestras) en una RTX 3090.

La relevancia actual es acotada: se trata de un modelo de clasificación binaria en inglés, con licencia MIT y un rendimiento claramente inferior al profesor original (75,80 % frente a 91,63 % de accuracy en SST-2). Es útil para estudiar técnicas de compresión low-rank y para escenarios donde el ahorro de memoria y el tamaño del artefacto (87,7 MB de pesos, repo de 0,1 GB) priman sobre la precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768), con capas lineales sustituidas por módulos UniQLinear (SVD truncada + cuantización int8 de U, S, Vt) |
| Parametros totales | 24.549.122 (checkpoint comprimido, k=256); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BERT-base admite 512 tokens) |
| Tipos de cuantizacion | int8 en los buffers U, S y Vt del módulo UniQLinear; no se documentan otros formatos |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y dimensión oculta 768, preentrenado de forma estándar y posteriormente ajustado en GLUE SST-2 (clasificación binaria de sentimiento, 2 etiquetas). Sobre ese checkpoint se aplica el compresor `UniQLCompressor` (familia `low_rank`), que combina SVD truncada conjunta con cuantización uniforme: en lugar de una sustitución ingenua con "copia de vuelta", instala módulos `UniQLinear` reales que almacenan los factores U, S y Vt en int8, de modo que el recuento de parámetros y la huella de memoria caen aproximadamente según el factor SVD (out + in) * r / (out * in).

El pipeline de NeuralOps evalúa varios rangos (k=256, 128, 64 y 32) y aplica "sanación" con LoRA dirigida cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x. La receta de sanación es r=8, 50 pasos, lr=2e-4, con un presupuesto de 45 segundos. En el rango publicado (k=256) la accuracy zero-shot fue del 60,32 % y tras LoRA del 75,80 %. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si hubo RLHF/DPO (no aplica a un encoder de clasificación de este tipo).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos de estilo SST-2.
- Inferencia de texto corto a nivel de frase, típica de tareas GLUE.
- No soporta tool calling ni function calling: es un encoder de clasificación, no un modelo generativo.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo "thinking" ni de etiquetas think; la model card no menciona capacidades de razonamiento extendido.
- No tiene capacidades de visión, audio ni multimodalidad.
- Multilingüismo: únicamente inglés (`language: en`); el tokenizador es el vocabulario estándar de `bert-base-uncased`.
- Reconstrucción mediante la API de NeuralOps (`compress_model` + `load_state_dict`) o mediante `neuralops.hub.load_surgeried_model`.

## Casos de uso

- Clasificación de sentimiento en reseñas y comentarios en inglés: el modelo devuelve directamente una etiqueta binaria por frase, adecuado para pipelines de moderación o análisis de opinión donde no se requiere generación.
- Filtrado previo en sistemas de atención al cliente: al ser un encoder pequeño (24,5 M de parámetros, pesos de 87,7 MB), puede desplegarse en CPU o GPU de gama baja para etiquetar tickets entrantes antes de derivarlos a un modelo mayor.
- Análisis de opinión en redes sociales: clasificación por lotes de tuits o comentarios cortos en inglés, con throughput alto gracias al reducido tamaño del checkpoint.
- Docencia y experimentación en compresión de modelos: sirve como caso reproducible de compresión low-rank + cuantización int8 y de recuperación mediante LoRA, con telemetría en `compression_summary.json`.
- Benchmark de pipelines de despliegue: útil para medir el coste de reconstruir la topología comprimida y cargar el state dict en comparación con un BERT-base estándar.
- Prototipado de clasificadores con requisitos estrictos de memoria: en entornos con menos de 1 GB de VRAM, el checkpoint comprimido permite ejecutar inferencia donde el BERT-base original no cabría con holgura.
- Evaluación comparativa de compresores: al existir variantes de rango (k=128, 64, 32) documentadas en la model card, permite estudiar el compromiso precisión/compresión.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| GLUE SST-2 (validación) | Accuracy | 75,80 % |

Comparativa interna de rangos publicada por el autor (RTX 3090, 872 muestras de validación):

| Rango (k) | Ratio fisico | Parametros comprimidos | Accuracy zero-shot | Accuracy con LoRA | Delta vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 4,46x | 24.549.122 (-77,6 %) | 60,32 % | 75,80 % | -15,83 |
| 128 | 4,46x | 24.549.122 (-77,6 %) | 55,05 % | 52,87 % | -38,76 |
| 64 | 4,46x | 24.549.122 (-77,6 %) | 49,89 % | 51,61 % | -40,02 |
| 32 | 4,46x | 24.549.122 (-77,6 %) | 53,10 % | 47,59 % | -44,04 |

El profesor original (`bert-base-uncased` ajustado en SST-2) alcanza un 91,63 % de accuracy según la model card. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint comprimido pesa 87,7 MB y tiene 24,5 M de parámetros; en fp32 la inferencia requiere aproximadamente 0,1 GB de VRAM, y en int8 menos de 0,1 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; la evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobredimensionado para ese hardware. Funciona en RTX 4090, RTX 3060, T4, e incluso en CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en iGPU.
- Opciones de despliegue: la model card documenta la reconstrucción mediante la librería NeuralOps (`compress_model` + `load_state_dict`) y la API `neuralops.hub.load_surgeried_model`. Al ser un state dict de PyTorch con topología modificada, no es directamente compatible con llama.cpp, Ollama ni vLLM sin reconstruir la arquitectura. TGI no está documentado para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona un presupuesto de 45 segundos para la sanación LoRA, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-uniql-compressor-sst2` (k=256) | 24,5 M (comprimido) | no disponible | 75,80 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor, ajustado SST-2) | 109,5 M | 512 tokens | 91,63 % (según la model card) | Apache 2.0 | Hugging Face |
| DistilBERT-base ajustado SST-2 | 66 M | 512 tokens | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| RoBERTa-base ajustado SST-2 | 125 M | 512 tokens | no disponible en la información proporcionada | MIT | Hugging Face |

La comparativa con DistilBERT y RoBERTa no puede completarse con datos de la información proporcionada; se indican como alternativas de la misma categoría (encoders de clasificación en inglés) pero sin cifras verificadas.

## Limitaciones y advertencias

- Degradación significativa de precisión: 75,80 % frente al 91,63 % del profesor, una pérdida de 15,83 puntos absolutos en SST-2. No es apto para producción donde se requiera precisión cercana al estado del arte.
- El resultado del benchmark está marcado como `verified: false` en el model-index: no ha sido validado de forma independiente.
- La accuracy del rango k=128 con LoRA (52,87 %) es inferior a la zero-shot (55,05 %), lo que sugiere que la receta de sanación no es estable en todos los rangos.
- Solo inglés: no cubre castellano ni otros idiomas.
- Sesgos: no documentados en la información proporcionada; al derivar de `bert-base-uncased`, hereda los sesgos del corpus original (no especificados).
- Riesgo de alucinación: no aplica en sentido estricto (es un clasificador, no un generador), pero puede producir etiquetas erróneas en dominios distintos de SST-2.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) y del dataset GLUE/SST-2 para cumplimiento completo.
- Requiere reconstruir la topología comprimida con la librería NeuralOps antes de cargar el state dict (`strict=False`); no es un checkpoint estándar de `transformers` cargable directamente.
- La model card está truncada en la información proporcionada; pueden faltar detalles de la API de carga universal.
- Fecha de creación futura (2026-11-10) en los metadatos: conviene verificar la procedencia y vigencia del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-uniql-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/uniql_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo en la búsqueda proporcionada (los resultados tratan sobre exchanges descentralizados y no guardan relación).
