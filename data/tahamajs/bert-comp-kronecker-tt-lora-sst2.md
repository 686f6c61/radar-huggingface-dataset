# tahamajs/bert-comp-kronecker-tt-lora-sst2

## Resumen

`bert-comp-kronecker-tt-lora-sst2` es un checkpoint de BERT-Base comprimido y posteriormente "curado" mediante LoRA, publicado por el usuario tahamajs dentro del ecosistema NeuralOps (una libreria de compresion de modelos). Parte de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado sobre GLUE SST-2 y lo reduce fisicamente a 38.741.762 parametros mediante el compresor `kronecker_tt_lora` (descomposicion tensorial de tipo Kronecker + Tensor Train combinada con adaptadores LoRA). El resultado es un ratio de compresion de 2,83x con una reduccion del 64,6% de parametros.

El modelo no pretende competir en calidad con BERT-Base: su interes es demostrar la viabilidad tecnica del pipeline de compresion NeuralOps y servir como artefacto de referencia del "Compressed & LoRA-Healed Model Zoo". La precision declarada en la validacion de SST-2 es del 62,73% (frente al 91,63% del modelo profesor), lo que supone una perdida de paridad de 28,90 puntos porcentuales.

Es relevante ahora porque ejemplifica una linea de trabajo activa: reducir el coste de despliegue de modelos transformer mediante descomposicion tensorial y recuperacion con adaptadores de bajo rango, en lugar de cuantizacion clasica. Su utilidad practica en produccion es limitada por la caida de precision, pero es un caso de estudio util para quienes investigan compresion extrema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base) con compresion Kronecker-TT-LoRA |
| Parametros totales | 38.741.762 (tras compresion; original 109.483.778) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de bert-base-uncased, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin`, no en formatos cuantizados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (PyTorch state dict serializado) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y dimension oculta 768, ya afinado sobre GLUE SST-2. Sobre esa base se aplica el compresor `kronecker_tt_lora` de la libreria NeuralOps, que combina una factorizacion de Kronecker con una descomposicion Tensor Train (TT) para reducir el numero de parametros de las matrices de pesos, y anade adaptadores LoRA de rango `r=8` para recuperar parte de la capacidad perdida. El rank de compresion seleccionado es `k=256`, que produce un ratio fisico de 2,83x.

El proceso de "curacion" (healing) se activa cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x. En ese caso se aplican 50 pasos de LoRA con `lr=2e-4` y un presupuesto de 45 segundos. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de GLUE SST-2. No se menciona RLHF ni DPO (no aplica a una tarea de clasificacion).

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) sobre texto en ingles, entrenada especificamente para GLUE SST-2.
- Generacion de logits de clasificacion a partir de secuencias tokenizadas con el vocabulario estandar de `bert-base-uncased`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue: no, solo ingles.
- No dispone de modo thinking, vision ni audio.
- Inferencia estandar via `BertForSequenceClassification` tras reconstruir la topologia comprimida con `compress_model`.

## Casos de uso

- Investigacion en compresion de modelos: sirve como artefacto de referencia para reproducir y comparar el pipeline `kronecker_tt_lora` frente a otras tecnicas de compresion (poda, cuantizacion, destilacion).
- Analisis de Pareto precision/compresion: el repositorio incluye `compression_summary.json` con telemetria de los ranks evaluados (256, 128, 64, 32), util para estudiar el trade-off entre ratio de compresion y precision downstream.
- Clasificacion de sentimiento de bajo coste en entornos con restricciones de memoria: con 38,7 M de parametros y un checkpoint de aproximadamente 74,1 MB, cabe en dispositivos con poca VRAM, aunque con precision limitada (62,73%).
- Docencia y formacion: ejemplo didactico de como se aplica una descomposicion tensorial a un transformer y como se recupera parcialmente con LoRA.
- Pruebas de integracion de la libreria NeuralOps: validacion del flujo `load_surgeried_model` y de la API de compresion en pipelines de CI.
- Benchmarking de infraestructura: al ser un modelo pequeno, permite medir latencia y throughput de frameworks de inferencia sin necesidad de GPU de gama alta.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (`verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (modelo comprimido, k=256) | 62,73% |
| GLUE SST-2 Accuracy zero-shot (sin LoRA) | 50,11% |
| Teacher baseline (BERT-Base SST-2) | 91,63% |
| Paridad vs teacher | -28,90% |

Evaluacion multi-rank declarada por el autor:

| Rank (k) | Ratio fisico | Parametros comprimidos | Zero-shot | Con LoRA | Paridad vs teacher |
|---|---|---|---|---|---|
| 256 | 2,83x | 38.741.762 (-64,6%) | 50,11% | 62,73% | -28,90% |
| 128 | No disponible | No disponible | FAIL_CRASH | No disponible | No disponible |
| 64 | No disponible | No disponible | FAIL_CRASH | No disponible | No disponible |
| 32 | 2,83x | 38.741.762 (-64,6%) | 50,11% | 50,92% | -40,71% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 38,7 M de parametros del checkpoint comprimido (mas overhead de activaciones).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluo en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es muy inferior a esa capacidad.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: la carga requiere reconstruir la topologia con `compress_model` de NeuralOps antes de aplicar el state dict; no hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI documentado. La via oficial es `load_surgeried_model` de `neuralops.hub`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-kronecker-tt-lora-sst2` | 38,7 M (comprimido) | No disponible | 62,73% | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (teacher) | 109,5 M | 512 | 91,63% (segun el autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa con DistilBERT se incluye por tamano y tarea, pero no se dispone de su resultado SST-2 en la informacion proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Caida de precision severa: 62,73% frente al 91,63% del teacher, una perdida de 28,90 puntos. No es apto para produccion en clasificacion de sentimiento real.
- Los ranks 128 y 64 fallaron con `FAIL_CRASH` durante la evaluacion, lo que indica inestabilidad del pipeline de compresion en ciertos regimenes.
- El resultado del benchmark esta marcado como `verified: false`; no ha sido validado de forma independiente.
- Solo soporta ingles; no hay capacidades multilingues.
- La carga no es directa con `transformers`: requiere la libreria NeuralOps y reconstruir la topologia comprimida antes de aplicar el state dict (`strict=False`), lo que puede ocultar discrepancias de pesos.
- Riesgo de alucinacion no aplica directamente (es un clasificador), pero la calibracion de probabilidades puede estar degradada tras la compresion.
- Sesgos heredados de `bert-base-uncased` y de GLUE SST-2 (dominio de resenas de cine, registro formal).
- Licencia MIT permite uso comercial, pero la calidad del modelo hace desaconsejable ese uso.
- El repositorio tiene 121 descargas y 0 likes; no hay evidencia de adopcion ni de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-kronecker-tt-lora-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/tensor_decomp/kronecker_tt_lora.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
