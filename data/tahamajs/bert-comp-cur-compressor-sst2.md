# tahamajs/bert-comp-cur-compressor-sst2

## Resumen

`tahamajs/bert-comp-cur-compressor-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased` y ajustado sobre GLUE SST-2, que ha sido comprimido físicamente mediante el operador `CURCompressor` de la librería NeuralOps. El checkpoint serializado corresponde al rango `k=128` de una evaluación multi-rango (k=256, 128, 64 y 32), con una ratio de compresión física de 2,33x y una reducción del 57,1 % de parámetros respecto al modelo base (de 109,48 M a 46,96 M). El autor es `tahamajs` y el modelo se publica bajo licencia MIT.

El objetivo del modelo no es tanto ofrecer un clasificador de sentimiento de máxima precisión, sino servir como artefacto de referencia reproducible para estudiar compresión de modelos BERT mediante descomposición CUR y recuperación posterior con LoRA. Tras aplicar LoRA healing (r=8, 50 pasos, lr=2e-4), el modelo alcanza un 72,48 % de exactitud en la partición de validación de SST-2, frente al 91,63 % del modelo docente original, lo que supone una pérdida de 19,15 puntos porcentuales.

La relevancia actual del artefacto reside en su utilidad como ejemplo práctico de compresión agresiva de transformers con evaluación Pareto multi-rango, y no en su rendimiento absoluto en la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, dimensión oculta D=768, comprimido con descomposición CUR en capas Linear y Conv1D |
| Parametros totales | 46.962.434 (checkpoint comprimido, k=128); base original 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BERT-base admite hasta 512 tokens, pero la model card no lo declara explícitamente) |
| Tipos de cuantizacion | no disponible (se mencionan buffers de cuantización en el state dict, sin detalle de esquemas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); assets de tokenizador estándar BERT (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones de ocultación, y lo somete a una compresión estructural mediante `CURCompressor`, un operador de bajo rango que sustituye capas `Linear` y `Conv1D` por una descomposición CUR. La selección de filas y columnas se realiza mediante muestreo por leverage score o por energía, y el compresor está registrado en `COMPRESSOR_REGISTRY` con las claves `cur` y `cur_compressor`. El checkpoint publicado corresponde al rango `k=128`, seleccionado como punto Pareto tras evaluar los rangos 256, 128, 64 y 32.

Tras la compresión se aplica una fase de recuperación con LoRA (r=8, 50 pasos, learning rate 2e-4, presupuesto de 45 segundos) que se activa cuando la compresión zero-shot degrada la exactitud en más de 2,0 puntos con una reducción superior a 1,10x. Los adaptadores LoRA y los factores de bajo rango quedan integrados en el `pytorch_model.bin`. La evaluación se realizó sobre la partición de validación de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. No se detalla en la información disponible el número de tokens de preentrenamiento ni la composición del dataset de ajuste más allá de GLUE SST-2.

## Capacidades

- Clasificación de sentimiento binaria (0 = negativo, 1 = positivo) sobre texto en inglés, orientada a la tarea GLUE SST-2.
- Generación de logits de clasificación mediante `BertForSequenceClassification` con `num_labels=2`, tras reconstruir la topología comprimida con `compress_model` y cargar el state dict con `strict=False`.
- Integración con la API de Hugging Face Hub a través de `hf_hub_download` y con la API universal de NeuralOps (`load_surgeried_model`).
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni capacidades de agente; es exclusivamente un clasificador.
- Capacidad multilingüe: no; el modelo está etiquetado únicamente como inglés y hereda el vocabulario `bert-base-uncased`.

## Casos de uso

- Análisis de opiniones en inglés a escala: el modelo puede clasificar reseñas o comentarios en lotes con un coste de inferencia reducido gracias a sus 46,96 M de parámetros, adecuado para pipelines donde el ahorro de memoria y cómputo prima sobre la precisión máxima.
- Prototipado de pipelines de compresión: sirve como referencia reproducible para validar implementaciones de `CURCompressor` y LoRA healing en entornos de investigación, comparando la exactitud obtenida con la reportada (72,48 % en SST-2).
- Evaluación comparativa de métodos de compresión: al publicar telemetría multi-rango (`compression_summary.json` con k=256, 128, 64 y 32), permite reproducir curvas Pareto de exactitud frente a ratio de compresión en una RTX 3090.
- Filtrado preliminar de contenido en inglés: puede emplearse como primera etapa de cribado de sentimiento en volúmenes grandes donde un modelo de 47 M de parámetros cabe en GPU de gama media y ofrece latencia baja.
- Docencia y experimentación en eficiencia de modelos: útil para ilustrar el compromiso entre reducción de parámetros (57,1 %) y degradación de exactitud (-19,15 puntos frente al docente) en un transformer estándar.
- Integración en servicios de clasificación con requisitos de licencia permisiva: la licencia MIT facilita su incorporación en productos comerciales, siempre que se asuma la pérdida de precisión respecto a BERT-base ajustado.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint k=128 con LoRA) | 72,48 % |
| Teacher Baseline SST-2 Accuracy (BERT-base ajustado) | 91,63 % |
| Zero-Shot Accuracy (k=128 sin LoRA) | 50,92 % |
| Parity Delta vs Teacher | -19,15 % |

Evaluación multi-rango reportada por el autor (RTX 3090, 872 muestras de validación SST-2):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-Shot Acc | Healed Acc | Parity vs Teacher |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,53x | 71.735.042 (-34,5 %) | 56,54 % | 49,08 % (LoRA) | -42,55 % |
| 128 (publicado) | 2,33x | 46.962.434 (-57,1 %) | 50,92 % | 72,48 % (LoRA) | -19,15 % |
| 64 | 3,09x | 35.460.866 (-67,6 %) | 49,31 % | 49,08 % (LoRA) | -42,55 % |
| 32 | 3,66x | 29.931.266 (-72,7 %) | 49,08 % | 50,92 % (LoRA) | -40,71 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 89,7 MB en disco (repo de 0,1 GB); en FP32 el modelo comprimido ocupa del orden de 188 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; el autor evaluó la compresión en una NVIDIA GeForce RTX 3090 de 24 GB, pero solo para el proceso de evaluación multi-rango, no por requisito de inferencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 2 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: la model card documenta carga vía `transformers` (`BertForSequenceClassification`) combinada con `neuralops.core.compression_pipeline.compress_model` para reconstruir la topología comprimida antes de cargar el state dict; también se menciona `neuralops.hub.load_surgeried_model`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato `pytorch_model.bin` no es directamente compatible con GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-cur-compressor-sst2` (k=128) | 46,96 M (comprimido) | no disponible | 72,48 % (validacion, declarado por el autor) | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (teacher ajustado a SST-2) | 109,48 M | 512 tokens (estandar BERT-base) | 91,63 % (baseline declarado por el autor) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` (referencia comun de la comunidad) | 109,48 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` (referencia comun) | 66,96 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos disponibles; no se dispone de resultados verificados de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Degradación significativa de exactitud: 72,48 % frente al 91,63 % del docente, una pérdida de 19,15 puntos porcentuales; no es adecuado para producción que requiera alta precisión en análisis de sentimiento.
- El resultado de 72,48 % está marcado como `verified: false` en el `model-index`; procede del autor y no ha sido verificado de forma independiente.
- El checkpoint k=256 con LoRA healing reporta 49,08 %, inferior al k=128; la curva multi-rango no es monótona, lo que sugiere inestabilidad en el proceso de recuperación LoRA.
- Solo inglés: el vocabulario `bert-base-uncased` y el ajuste en SST-2 limitan su uso a texto en inglés.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de clasificaciones erróneas en dominios distintos de reseñas de películas (SST-2), por posible sobreajuste al dominio.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` está bajo Apache 2.0; conviene revisar obligaciones de atribución.
- Requiere reconstruir la topología comprimida con `neuralops` antes de cargar los pesos; no es un checkpoint estándar de `transformers` cargable directamente con `from_pretrained` sin el pipeline de compresión.
- No se documentan sesgos específicos más allá de los heredados del corpus inglés de BERT-base.
- El formato `pytorch_model.bin` no es compatible con herramientas de inferencia basadas en GGUF u ONNX sin conversión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-cur-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de CURCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/cur_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
