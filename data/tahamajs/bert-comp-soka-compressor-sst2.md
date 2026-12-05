# tahamajs/bert-comp-soka-compressor-sst2

## Resumen

`bert-comp-soka-compressor-sst2` es un checkpoint de BERT-Base comprimido físicamente y posteriormente "curado" mediante LoRA, publicado por el usuario tahamajs dentro del ecosistema NeuralOps (Compressed & LoRA-Healed Model Zoo). Parte de `google-bert/bert-base-uncased` afinado sobre GLUE SST-2 y aplica el compresor de bajo rango `soka_compressor` (clase `LowRankCompressor`, familia `low_rank`) en un rango Pareto-seleccionado de `k=64`, reduciendo el número de parámetros de 109,48 M a 35,17 M (un 67,88 % menos, ratio de compresión físico de 3,11x).

El modelo resuelve un problema muy concreto de ingeniería: permitir desplegar un clasificador de sentimiento BERT en entornos con restricciones de memoria o latencia, sacrificando parte de la precisión. La model card reporta una precisión del 73,05 % en la validación de GLUE SST-2 (872 muestras), frente al 91,63 % del profesor original, es decir, una pérdida de paridad de 18,58 puntos. El checkpoint serializado ocupa unos 67,2 MB y el repositorio completo 0,1 GB.

Es relevante ahora porque ejemplifica una técnica de compresión estructural (descomposición de bajo rango con "healing" LoRA) aplicada a un transformer encoder clásico, con telemetría completa de múltiples rangos (`k=256, 128, 64, 32`) y artefactos reproducibles. No es un modelo de propósito general ni un LLM: es una pieza de investigación sobre compresión de modelos y un clasificador binario de sentimiento en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), comprimido con descomposición de bajo rango (`soka_compressor` / `LowRankCompressor`) y LoRA healing |
| Parametros totales | 35.165.954 (comprimido); modelo base original 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT-Base; no se explicita en la model card) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), más `config.json`, `compression_summary.json` y assets del tokenizer de `bert-base-uncased` |

## Arquitectura y entrenamiento

La arquitectura de partida es BERT-Base uncased: 12 capas, dimensión oculta D=768 y 109,48 M de parámetros, afinado para clasificación binaria de sentimiento (2 etiquetas) sobre GLUE SST-2. Sobre ese modelo se aplica el compresor `soka_compressor`, descrito en la model card como "Second-Order Knowledge-Aware Low-Rank Linear Compressor", registrado en `COMPRESSOR_REGISTRY` como `'soka'`. La compresión sustituye capas lineales por factores de bajo rango con rango `k=64`, lo que produce el checkpoint físico de 35,17 M de parámetros.

El proceso incluye una fase de "healing" con LoRA: cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica LoRA dirigido con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. En el rango `k=64` el resultado zero-shot fue del 51,38 % de precisión y tras el healing ascendió al 73,05 %. La evaluación multi-rango se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). No se detalla en la información disponible la composición exacta del dataset de entrenamiento ni si hubo RLHF/DPO (no aplica a un clasificador).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, sobre texto de hasta 512 tokens.
- Inferencia de texto corto a moderado orientada a tareas de análisis de opinión.
- Ejecución ligera: 35,17 M de parámetros permiten inferencia en CPU y GPU de gama baja.
- Integración con el ecosistema NeuralOps mediante `compress_model` y `load_surgeried_model`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (solo inglés).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: clasificar reseñas cortas en inglés como positivas o negativas en pipelines de procesamiento por lotes, aprovechando el bajo coste de cómputo del checkpoint comprimido.
- Moderación de comentarios en foros: filtrar automáticamente comentarios negativos en inglés para revisión humana, con un modelo de 67,2 MB que cabe en cualquier servidor.
- Monitorización de opinión en redes sociales: procesar grandes volúmenes de tuits o mensajes en inglés con throughput alto gracias a los 35 M de parámetros.
- Clasificación en dispositivos edge: desplegar el modelo en entornos con poca memoria (Raspberry Pi, contenedores ligeros) donde BERT-Base completo no cabría con holgura.
- Investigación en compresión de modelos: usar el checkpoint como referencia reproducible para comparar técnicas de bajo rango y LoRA healing sobre un baseline conocido (SST-2, 91,63 % del profesor).
- Prototipado rápido de clasificadores: servir como punto de partida para afinar sobre dominios específicos en inglés con recursos limitados, dado su tamaño reducido y licencia MIT.
- Docencia y experimentación: ilustrar el trade-off entre compresión y precisión con telemetría completa en `compression_summary.json`.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo / variante | Rango (k) | Ratio fisico | Parametros | SST-2 zero-shot | SST-2 tras healing |
|---|---|---|---|---|---|
| Profesor (BERT-Base SST-2) | — | 1x | 109.483.778 | — | 91,63 % |
| Este checkpoint (k=64) | 64 | 3,11x | 35.165.954 | 51,38 % | 73,05 % |
| Variante k=256 | 256 | 1,63x | 67.016.450 | 59,52 % | 50,92 % |
| Variante k=128 | 128 | 2,39x | 45.782.786 | 52,41 % | 50,92 % |
| Variante k=32 | 32 | 3,67x | 29.857.538 | 50,00 % | 50,92 % |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (35,17 M de parámetros, ~140 MB de pesos más activaciones); en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la evaluación del autor se hizo en una RTX 3090 (24 GB), pero es sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con `transformers`, el pipeline NeuralOps (`load_surgeried_model`), o exportación manual a ONNX/TorchScript. No se publican variantes GGUF, por lo que llama.cpp/Ollama requerirían conversión propia.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (k=64) | 35,17 M | 512 | 73,05 % | MIT | Hugging Face |
| BERT-Base uncased (profesor) | 109,48 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased | 66 M | 512 | ~91 % (referencia pública) | Apache 2.0 | Hugging Face |
| Variante k=256 del mismo zoo | 67,02 M | 512 | 50,92 % (tras healing) | MIT | Hugging Face |

La comparativa con DistilBERT se incluye como referencia de categoría (encoder comprimido para clasificación), pero los datos de DistilBERT no provienen de la información proporcionada y deben contrastarse con su model card oficial. El checkpoint k=256 del mismo zoo presenta un rendimiento tras healing inferior al de k=64, lo que sugiere inestabilidad en el proceso de healing según el autor.

## Limitaciones y advertencias

- Pérdida de precisión notable: 73,05 % frente al 91,63 % del profesor, una caída de 18,58 puntos que lo hace inadecuado para producción de alta exigencia.
- Solo clasificación binaria de sentimiento en inglés; no es un modelo generativo ni de propósito general.
- Riesgo de sesgos heredados de BERT-Base uncased y del dataset SST-2 (reseñas de películas), con posible degradación en otros dominios.
- Riesgo de alucinación no aplica directamente (clasificador), pero sí de clasificaciones erróneas en textos ambiguos o de dominio distinto.
- Limitación de contexto a 512 tokens, típica de BERT.
- Licencia MIT permite uso comercial, pero el modelo base (BERT-Base) está bajo Apache 2.0; conviene revisar la compatibilidad en despliegues comerciales.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) por el autor.
- Requiere el paquete `neuralops` y reconstruir la topología comprimida antes de cargar el `state_dict`; no es un checkpoint estándar cargable directamente con `from_pretrained` sin ese paso.
- El proceso de healing muestra resultados inconsistentes entre rangos (k=256 y k=128 caen al 50,92 %), lo que indica fragilidad del método.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-soka-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/soka_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
