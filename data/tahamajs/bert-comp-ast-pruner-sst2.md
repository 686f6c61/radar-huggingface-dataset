# tahamajs/bert-comp-ast-pruner-sst2

## Resumen

`tahamajs/bert-comp-ast-pruner-sst2` es un checkpoint de clasificacion de sentimiento derivado de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) y ajustado sobre GLUE SST-2. Lo publica el autor `tahamajs` dentro del proyecto NeuralOps, una libreria de compresion de modelos, y se distribuye como ejemplo del motor de poda `ast_pruner` (`ASTPruner`) del "Compressor Zoo" de dicha libreria.

El checkpoint corresponde al rango seleccionado `k=32` de una evaluacion Pareto multi-rango (`k=256, 128, 64, 32`). A pesar de la etiqueta de compresion, el autor declara una ratio de compresion fisica de `1.00x` y una reduccion de parametros del `0.0%`: el modelo conserva los 109.483.778 parametros del BERT-base original. La precision declarada en la validacion de SST-2 es del `51.38%`, frente al `91.63%` de la linea base del profesor, lo que supone una caida de `-40.25%` (equivalente a un clasificador binario aleatorio).

Su relevancia es, por tanto, metodologica y de investigacion: sirve como artefacto reproducible para estudiar el comportamiento de tecnicas de poda semi-estructurada 2:4 / N:M con calibracion jacobiana y estimador straight-through, y no como modelo listo para produccion. El repositorio ocupa 0.4 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (`google-bert/bert-base-uncased`), 12 capas, D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-base admite 512 tokens, pero no se declara explicitamente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); assets de tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |
| Libreria | neuralops |
| Pipeline | text-classification |
| Compresor | `ast_pruner` (`ASTPruner`, familia `pruning`) |
| Rango de compresion (`k`) | 32 |
| Ratio de compresion fisica | 1.00x (reduccion de parametros 0.0%) |
| LoRA healing aplicado | False |
| Tamano del repositorio | 0.4 GB |
| Dataset de evaluacion | nyu-mll/glue, configuracion sst2, split validation (872 muestras) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas y 109.483.778 parametros, y se ajusta para clasificacion binaria de sentimiento (num_labels=2) sobre GLUE SST-2. Sobre esa base se aplica el motor `ast_pruner`, descrito por el autor como una poda semi-estructurada vectorizada 2:4 / N:M con calibracion jacobiana empirica, rotacion de coordenadas mediante PCA y un Soft Straight-Through Estimator (STE).

Sin embargo, el resultado declarado para el rango `k=32` serializado en este repositorio es una compresion fisica de `1.00x` con `-0.0%` de reduccion de parametros: no se elimina ningun peso del modelo. El autor indica que, cuando la compresion zero-shot degrada la precision en mas de 2.0 puntos porcentuales junto con una reduccion superior a 1.10x, NeuralOps aplica un LoRA healing dirigido (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s); en este checkpoint el campo `LoRA Recovery Applied` figura como `False`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO (inhabituales en un encoder de clasificacion).

La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 con 872 muestras. El repositorio incluye `compression_summary.json` con la telemetria completa de los rangos `[256, 128, 64, 32]`.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre textos estilo SST-2.
- Generacion de logits y prediccion de clase mediante `BertForSequenceClassification` con `num_labels=2`.
- Reconstruccion del topologia comprimida mediante `neuralops.core.compression_pipeline.compress_model` antes de cargar el state dict.
- Carga simplificada a traves de la API de hub de NeuralOps (`load_surgeried_model`).
- Soporte multilingue: no; el modelo esta etiquetado unicamente para ingles.
- Tool calling / function calling: no disponible; es un encoder de clasificacion, no un modelo generativo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (etiquetas think), vision o audio: no disponible.

## Casos de uso

- Investigacion de tecnicas de poda: el checkpoint permite reproducir el pipeline `ast_pruner` a rango `k=32` y comparar la precision resultante (`51.38%`) con la linea base del profesor (`91.63%`) para analizar el impacto de la calibracion jacobiana y del STE en la degradacion de la tarea.
- Validacion de infraestructura NeuralOps: sirve como prueba de integracion de `compress_model`, `load_surgeried_model` y la serializacion de `compression_summary.json` en un entorno concreto (RTX 3090, 24 GB).
- Estudio de LoRA healing: al declarar `LoRA Recovery Applied: False`, el artefacto actua como punto de partida para experimentar con adaptadores de recuperacion `r=8` y medir cuanto se recupera de la caida de `-40.25%`.
- Analisis de la relacion entre ratio de compresion y precision: los cuatro rangos evaluados (`k=256, 128, 64, 32`) con ratio `1.00x` permiten estudiar casos en los que la poda no llega a materializarse fisicamente.
- Benchmark de pipelines de compresion en clasificacion de texto: util como referencia negativa o linea base en comparativas de motores de compresion sobre GLUE SST-2.
- Docencia y divulgacion: ejemplo reproducible de un checkpoint comprimido con metadatos completos (`config.json` con `compression_method` y `compression_rank`), adecuado para explicar el ciclo de vida de un modelo comprimido.

No se recomienda su uso en atencion al cliente, moderacion de contenido ni ningun escenario de produccion: la precision declarada del `51.38%` en una tarea binaria es equivalente a una prediccion aleatoria.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, campo `verified: false`):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (nyu-mll/glue, config sst2) | validation | Accuracy | 51.38 |

Evaluacion multi-rango declarada por el autor (RTX 3090, 24 GB, 872 muestras de validacion):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision con healing | Diferencia vs profesor (91.63%) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1.00x | 109.483.778 (-0.0%) | 51.38% | 51.38% | -40.25% |
| 128 | 1.00x | 109.483.778 (-0.0%) | 51.38% | 51.38% | -40.25% |
| 64 | 1.00x | 109.483.778 (-0.0%) | 51.38% | 51.38% | -40.25% |
| 32 (serializado) | 1.00x | 109.483.778 (-0.0%) | 51.38% | 51.38% | -40.25% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 109.483.778 parametros en precision completa (fp32) el modelo ronda los 0.44 GB de pesos; el repositorio completo ocupa 0.4 GB.
- GPU empleada por el autor en la evaluacion: NVIDIA GeForce RTX 3090 (24 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente para inferencia en fp32; el modelo cabe con holgura en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: la model card documenta inferencia con `transformers` (`AutoTokenizer`, `BertForSequenceClassification`) y con la API de NeuralOps (`load_surgeried_model`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, y al tratarse de un encoder de clasificacion en `pytorch_model.bin` no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-ast-pruner-sst2` | 109.483.778 | no disponible | 51.38% (declarado, no verificado) | MIT | Hugging Face, libreria neuralops |
| `google-bert/bert-base-uncased` (modelo base) | 109.483.778 | no disponible en la informacion | no disponible | Apache 2.0 (segun el modelo base, no confirmado en la informacion) | Hugging Face, transformers |
| Linea base del profesor del autor | 109.483.778 | no disponible | 91.63% (declarado por el autor) | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de la misma categoria (por ejemplo, otros BERT-base ajustados en SST-2 o checkpoints comprimidos equivalentes). Los unicos puntos de comparacion son el modelo base y la linea base del profesor declarada por el propio autor.

## Limitaciones y advertencias

- Precision muy baja: el `51.38%` declarado en SST-2 equivale practicamente a azar en una clasificacion binaria, con una caida de `-40.25%` respecto al profesor (`91.63%`). No es apto para uso en produccion.
- Compresion nula: el checkpoint declara `1.00x` de ratio fisico y `-0.0%` de reduccion de parametros en todos los rangos evaluados (`k=256, 128, 64, 32`), por lo que no aporta ahorro de memoria ni de computo.
- Resultados no verificados: el campo `verified` del `model-index` es `false`; las metricas son declaraciones del autor.
- Sesgos conocidos: no disponibles en la informacion proporcionada. Al derivar de `bert-base-uncased` y evaluarse solo en SST-2, es esperable que herede los sesgos del corpus de ajuste, pero no se documentan.
- Riesgo de alucinacion: no aplica directamente por ser un encoder de clasificacion, si bien sus predicciones son poco fiables dado el nivel de precision.
- Limitaciones de idioma: solo ingles (`en`).
- Limitaciones de contexto: no se declara la longitud de contexto en la informacion disponible.
- Restricciones de licencia: licencia MIT segun la model card, con enlace a `https://github.com/tahamajs/NeuralOps/blob/main/LICENSE`. El modelo base `google-bert/bert-base-uncased` tiene su propia licencia, que debe verificarse por separado antes de un uso comercial.
- Dependencia de la libreria NeuralOps: la carga correcta requiere reconstruir la topologia con `compress_model` antes de aplicar el state dict (`strict=False`), lo que introduce una dependencia de codigo externo y un riesgo de desalineacion de pesos si la version de la libreria cambia.
- Carga con `strict=False`: el ejemplo de la model card usa `load_state_dict(..., strict=False)`, lo que puede ocultar claves faltantes o inesperadas.
- Advertencia sobre el ejemplo de la model card: el texto de ejemplo de inferencia afirma que el modelo "logra una fuerte compresion sin sacrificar precision", afirmacion que no se sostiene con los propios numeros declarados (`51.38%` frente a `91.63%`).

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-ast-pruner-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/ast_pruner.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
