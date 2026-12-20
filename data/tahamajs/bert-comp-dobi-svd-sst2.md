# tahamajs/bert-comp-dobi-svd-sst2

## Resumen

`tahamajs/bert-comp-dobi-svd-sst2` es un checkpoint de clasificacion de sentimiento en ingles derivado de `google-bert/bert-base-uncased`, comprimido fisicamente mediante la tecnica `dobi_svd` del motor `dobi_factory` de la libreria NeuralOps y ajustado posteriormente con LoRA. El modelo base original tiene 109.483.778 parametros (12 capas, dimension oculta 768); tras la compresion en rango `k=64` se reduce a 35.170.562 parametros, lo que supone una reduccion del 67,9 % y una ratio de compresion fisica de 3,11x. El repositorio ocupa aproximadamente 0,1 GB.

El objetivo del proyecto es explorar la compresion agresiva de modelos transformer manteniendo (o intentando mantener) el rendimiento en tareas downstream. En este caso, la tarea es la clasificacion binaria de sentimiento sobre la validacion de GLUE SST-2, donde el profesor original alcanza un 91,63 % de accuracy y el checkpoint comprimido y curado con LoRA obtiene un 64,22 %. La diferencia de 27,41 puntos porcentuales respecto al profesor indica una perdida sustancial de calidad, por lo que el modelo debe considerarse una pieza de investigacion sobre tecnicas de compresion mas que un clasificador listo para produccion.

Su relevancia actual reside en que forma parte de un zoo de checkpoints comprimidos con evaluacion multi-rango (`k=256, 128, 64, 32`) y telemetria reproducible, lo que permite estudiar el compromiso entre ratio de compresion y accuracy en arquitecturas BERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768), comprimido con `dobi_svd` |
| Parametros totales | 35.170.562 (reduccion del 67,88 % respecto a los 109.483.778 del base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el base BERT-base-uncased soporta 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | no disponible (compresion por SVD de bajo rango, no cuantizacion) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); el repo incluye tambien `config.json`, `compression_summary.json` y assets del tokenizer `bert-base-uncased` |
| Rango de compresion | `k=64` (showcase), con evaluacion en `k=256, 128, 64, 32` |
| Libreria | `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimension oculta 768, y se somete a una compresion fisica mediante SVD de bajo rango (`dobi_svd`, familia `svd` de `dobi_factory`). La compresion reduce el numero de parametros de 109,5 M a 35,2 M en el rango `k=64`, con una ratio de compresion fisica de 3,11x. Segun la model card, cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos porcentuales con una reduccion superior a 1,10x, NeuralOps aplica un "LoRA healing" dirigido con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. En el rango `k=64` la accuracy zero-shot fue del 51,38 % y tras el LoRA healing subio al 64,22 %.

La evaluacion se realizo fisicamente sobre una NVIDIA GeForce RTX 3090 (24 GB) usando el split de validacion de GLUE SST-2 (872 muestras). El profesor original obtiene un 91,63 % de accuracy en SST-2. El checkpoint serializado en el repositorio corresponde al rango `k=64`; los demas rangos se reportan solo como telemetria en `compression_summary.json`. No se detallan en la informacion disponible la composicion exacta del dataset de entrenamiento, el numero de tokens vistos ni si hubo tecnicas de RLHF o DPO (no aplicables a un clasificador BERT).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre textos de tipo SST-2.
- Inferencia sobre frases cortas o medianas en ingles; el tokenizer es el `bert-base-uncased` estandar.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (`en`).
- No dispone de modo "thinking" ni capacidades de audio.

## Casos de uso

- Investigacion sobre compresion de modelos: el checkpoint sirve como punto de comparacion reproducible para estudiar el compromiso entre ratio de compresion (`3,11x`) y accuracy en SST-2 frente al profesor original (`91,63 %`).
- Analisis de sentimiento en prototipos academicos: puede usarse para clasificar resenas o tuits en ingles cuando el objetivo es validar un pipeline de compresion y no la calidad final del clasificador, dado su 64,22 % de accuracy.
- Evaluacion de tecnicas de LoRA healing: el repo incluye telemetria multi-rango (`k=256, 128, 64, 32`) que permite reproducir experimentos sobre recuperacion de accuracy tras compresion SVD.
- Benchmarking de infraestructura de inferencia: al ocupar ~0,1 GB y tener 35,2 M de parametros, es util para medir latencia y throughput en GPUs consumer (por ejemplo, RTX 3090) en pipelines de clasificacion.
- Filtrado preliminar de texto en ingles en entornos de bajo recurso: puede emplearse como clasificador rapido cuando no se requiere alta precision y se prioriza el tamano reducido del modelo.
- Docencia y formacion: sirve como ejemplo practico de flujo completo de compresion SVD + LoRA healing + serializacion en Hugging Face con la libreria NeuralOps.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint `k=64`) | 64,22 % |
| Teacher Baseline SST-2 Accuracy | 91,63 % |
| Zero-Shot Accuracy (`k=64`, sin LoRA) | 51,38 % |
| Parity Delta vs Teacher | -27,41 % |

Evaluacion multi-rango reportada en la model card (RTX 3090, 872 muestras de validacion):

| Rank (`k`) | Ratio fisico | Parametros comprimidos | Zero-Shot Acc | Healed Acc | Parity vs Teacher |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 50,92 % (LoRA) | -40,71 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 50,92 % (LoRA) | -40,71 % |
| 64 (showcase) | 3,11x | 35.170.562 (-67,9 %) | 51,38 % | 64,22 % (LoRA) | -27,41 % |
| 32 | 3,67x | 29.859.842 (-72,7 %) | 49,77 % | 65,83 % (LoRA) | -25,80 % |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.), que no aplican a un clasificador BERT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 35,2 M de parametros en fp32 el modelo ocupa aproximadamente 140 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: la model card indica que la evaluacion se realizo en una NVIDIA GeForce RTX 3090 (24 GB); cualquier GPU con al menos 1-2 GB de VRAM es suficiente para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: la model card muestra carga mediante `transformers` (`BertForSequenceClassification`) combinada con `neuralops.core.compression_pipeline.compress_model` para reconstruir la topologia comprimida antes de cargar el state dict, y tambien mediante `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-dobi-svd-sst2` (este) | 35,2 M (comprimido) | no disponible | 64,22 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 tokens (estandar BERT) | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face |
| Otros checkpoints del zoo NeuralOps (`k=256, 128, 32`) | 29,9 M - 45,8 M | no disponible | 50,92 % - 65,83 % | MIT | Hugging Face / repo NeuralOps |

No se dispone en la informacion proporcionada de comparativas con otros modelos comprimidos de terceros (por ejemplo, variantes destiladas de BERT como DistilBERT o TinyBERT).

## Limitaciones y advertencias

- Perdida significativa de accuracy: 64,22 % frente al 91,63 % del profesor, una diferencia de 27,41 puntos porcentuales; no es adecuado para produccion sin validacion adicional.
- El resultado de accuracy declarado en el `model-index` esta marcado como `verified: false`.
- La carga del modelo requiere reconstruir la topologia comprimida con `neuralops` antes de aplicar el state dict; no es un checkpoint estandar de `transformers` cargable directamente con `from_pretrained`.
- Solo soporta ingles; no hay capacidades multilingues.
- No se documentan sesgos conocidos ni riesgos especificos de alucinacion (es un clasificador, no un generador), pero al derivar de `bert-base-uncased` hereda los sesgos del corpus original.
- La licencia MIT permite uso comercial, pero la calidad del modelo hace recomendable no emplearlo en aplicaciones comerciales sensibles sin reentrenamiento o validacion.
- Los resultados de la evaluacion multi-rango muestran comportamientos no monotonos (por ejemplo, `k=256` y `k=128` comparten parametros y accuracy), lo que sugiere que la telemetria debe interpretarse con cautela.
- La longitud de contexto no esta declarada en la model card; se asume la del BERT-base original (512 tokens) pero no esta confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-dobi-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion `dobi_svd`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/dobi_svd.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
