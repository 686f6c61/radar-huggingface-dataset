# tahamajs/bert-comp-admm-pruner-sst2

## Resumen

`tahamajs/bert-comp-admm-pruner-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768) ajustado a la tarea de clasificación de sentimiento GLUE SST-2 y procesado con el motor de compresión `admm_pruner` (`ADMMPruner`) de la librería NeuralOps. El checkpoint serializado corresponde al rango de Pareto seleccionado `k=32`, con un ratio de compresión físico de 1,00x (0,0 % de reducción de parámetros).

El modelo está pensado como artefacto de investigación sobre compresión de modelos: la model card documenta una evaluación multi-rango (`k=256, 128, 64, 32`) frente a un profesor de referencia con 91,63 % de exactitud en SST-2. El resultado del checkpoint publicado es de 52,52 % de exactitud en validación SST-2, lo que supone una degradación de 39,11 puntos respecto al profesor, y el propio autor indica que no se aplicó recuperación LoRA (`LoRA Recovery Applied: False`).

Su relevancia es metodológica más que práctica: sirve como ejemplo reproducible de un pipeline de poda ADMM con reconstrucción por destilación capa a capa, sparsity semi-estructurada 2:4 y gradientes STE, además de mostrar el coste real de aplicar compresión agresiva sin un paso de recuperación efectivo. La librería es `neuralops` y el formato de pesos empaquetado es `pytorch_model.bin`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base BERT-base: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); assets de tokenizer BERT-base-uncased (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

Datos adicionales del checkpoint: ratio de compresion fisico 1,00x (0,0 % de reduccion), rango de showcase `k=32`, tamano del repositorio 0,2 GB, pesos empaquetados 208,9 MB, tarea `text-classification`, dataset `nyu-mll/glue` (config `sst2`).

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un encoder transformer de 12 capas con 768 dimensiones ocultas y 109.483.778 parametros, preentrenado por Google y ajustado aqui para clasificacion binaria de sentimiento sobre GLUE SST-2. Sobre esa base se aplica el compresor `admm_pruner` (`ADMMPruner`, familia `pruning`) de NeuralOps, que segun la model card implementa poda ADMM con destilacion de reconstruccion capa a capa, sparsity semi-estructurada 2:4, gradientes STE (straight-through estimator) y planificacion dinamica de rho.

El pipeline de evaluacion se ejecuto fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). La politica de recuperacion descrita aplica LoRA `r=8` (50 pasos, lr=2e-4, presupuesto de 45 s) cuando la compresion zero-shot degrada la exactitud mas de 2,0 puntos con una reduccion superior a 1,10x. En el checkpoint publicado, el rango `k=32` se serializa sin recuperacion LoRA aplicada. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si hubo RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Clasificacion de sentimiento binaria en ingles (0 = negativo, 1 = positivo) sobre textos de tipo SST-2.
- Clasificacion de texto generica via `BertForSequenceClassification` con `num_labels=2` (la cabeza esta fijada a 2 clases en este checkpoint).
- Inferencia en ingles exclusivamente; el tokenizer es `bert-base-uncased`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles (solo ingles).
- No es un modelo generativo: no produce texto libre, solo logits de clasificacion.

## Casos de uso

- Analisis de sentimiento en resenas de producto en ingles: el modelo devuelve una etiqueta binaria por texto; es adecuado para lotes pequenos de evaluacion interna o para validar pipelines de compresion, no para produccion con requisitos de calidad.
- Referencia reproducible de compresion: sirve para comparar el efecto de distintos rangos `k` (256, 128, 64, 32) del motor `admm_pruner` sobre una misma tarea y un mismo split de validacion.
- Banco de pruebas de recuperacion LoRA: al estar documentada la politica de healing (`r=8`, 50 pasos, lr=2e-4), permite medir cuanto recupera el ajuste LoRA frente a la degradacion zero-shot de 39,11 puntos.
- Validacion de infraestructura NeuralOps: el ejemplo de carga con `load_surgeried_model` y `compress_model` permite verificar que la reconstruccion de topologia comprimida y la carga de `pytorch_model.bin` funcionan en un entorno dado.
- Docencia sobre poda ADMM: ilustra sparsity semi-estructurada 2:4, gradientes STE y planificacion dinamica de rho sobre un transformer pequeno y bien conocido.
- Filtrado preliminar de resenas en un corpus de investigacion: con 52,52 % de exactitud, solo es util como etiquetador de baja exigencia o como linea base negativa en estudios de ablacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation | 52,52 % |

Evaluacion multi-rango documentada en la model card (RTX 3090, 872 muestras de validacion SST-2):

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con healing | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 51,38 % | 51,38 % | -40,25 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 51,03 % | 51,03 % | -40,60 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 50,92 % | 50,92 % | -40,71 % |
| 32 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0 %) | 52,52 % | 52,52 % | -39,11 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 109,5 M de parametros en fp32 el peso ocupa aproximadamente 0,42 GB, y el repositorio declara 208,9 MB de pesos empaquetados, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; la evaluacion del autor se realizo en una NVIDIA GeForce RTX 3090 (24 GB), muy por encima de lo necesario para este tamano.
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090 y similares; tambien en CPU.
- Opciones de despliegue: la carga requiere `neuralops` (`compress_model` con `admm_pruner` y `rank=32`, o `load_surgeried_model`) mas `transformers` y `torch`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato `pytorch_model.bin` no es GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El unico dato temporal es el presupuesto de 45 s para el paso de healing LoRA, que no es una medida de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 validation | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-admm-pruner-sst2` | 109.483.778 | no disponible (base BERT-base: 512) | 52,52 % | MIT | Hugging Face, requiere `neuralops` |
| Profesor de referencia citado en la model card (BERT-base ajustado a SST-2) | 109.483.778 | no disponible (base BERT-base: 512) | 91,63 % | no disponible | no disponible como artefacto en esta ficha |
| `google-bert/bert-base-uncased` | 109.483.778 | 512 | no disponible (modelo base sin ajuste SST-2) | Apache 2.0 | Hugging Face, `transformers` |

La comparativa se limita a estos tres elementos porque la informacion proporcionada no incluye otros modelos de la misma categoria con metricas declaradas. El checkpoint comprimido pierde 39,11 puntos de exactitud frente al profesor sin ganar ratio de compresion (1,00x), por lo que no es competitivo en calidad frente a un BERT-base ajustado estandar.

## Limitaciones y advertencias

- Degradacion severa de calidad: 52,52 % de exactitud en SST-2 frente al 91,63 % del profesor; en una tarea binaria equilibrada equivale practicamente a azar.
- Sin reduccion real de parametros: el ratio de compresion es 1,00x y la reduccion de parametros es del 0,0 %, por lo que el checkpoint no aporta ahorro de memoria ni de computo.
- El resultado de 52,52 % esta marcado como `verified: false` en el `model-index`; no ha sido verificado de forma independiente.
- Recuperacion LoRA no aplicada en el checkpoint publicado (`LoRA Recovery Applied: False`), pese a que la politica del pipeline la contempla.
- Solo ingles: no hay soporte multilingue ni evaluacion en otros idiomas.
- Clasificacion binaria fija: la cabeza esta configurada con `num_labels=2`; no es reutilizable directamente para otras tareas sin reentrenamiento.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si hay riesgo de etiquetas erroneas sistematicas dado el bajo rendimiento.
- Carga no estandar: requiere reconstruir la topologia con `neuralops` antes de cargar el state dict con `strict=False`, lo que puede ocultar discrepancias de claves si no se revisa.
- Licencia MIT declarada en el repositorio, con enlace al fichero `LICENSE` del proyecto NeuralOps en GitHub; conviene verificar que la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) se respeta en el uso comercial.
- Repositorio con 35 descargas y 0 likes: sin senales de adopcion ni mantenimiento comunitario.
- No se documentan sesgos especificos, datos de entrenamiento ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-admm-pruner-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/admm_pruner.py
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
