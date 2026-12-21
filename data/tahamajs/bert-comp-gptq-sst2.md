# tahamajs/bert-comp-gptq-sst2

## Resumen

`tahamajs/bert-comp-gptq-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado para clasificacion de sentimiento binaria en GLUE SST-2 y empaquetado como ejemplo de la "Compressor Zoo" de la libreria NeuralOps. El autor aplica el compresor `GPTQCompressor` (clave de registro `gptq`) con rango de showcase `k=32` y evalua el resultado en el split de validacion de SST-2 (872 muestras) sobre una NVIDIA GeForce RTX 3090 de 24 GB.

El dato clave es que la compresion es nominal: el ratio fisico declarado es `1.00x` con `-0.0%` de reduccion de parametros (109.483.778 parametros comprimidos frente a 109.483.778 del modelo base), es decir, el checkpoint no reduce el tamano del modelo pese a estar etiquetado como GPTQ. La accuracy final en SST-2 es del 90,48% frente a un baseline del profesor del 91,63% (delta de paridad de -1,15 puntos). El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible de un pipeline de compresion y evaluacion multi-rango (k=256, 128, 64, 32) dentro de NeuralOps, no como un modelo de produccion optimizado. Para tareas reales de clasificacion de sentimiento en ingles conviene partir del BERT-base original o de un modelo afinado equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768), cabeza de clasificacion de secuencia con 2 etiquetas |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BERT-base admite 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | GPTQ (compresor `gptq` de NeuralOps, con soporte de compressed-tensors); rango de showcase `k=32`; el ratio fisico declarado es 1.00x, sin reduccion efectiva de parametros |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), `config.json`, `compression_summary.json`, assets de tokenizer (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `google-bert/bert-base-uncased`: un transformer encoder de 12 capas con dimension oculta 768 y 109.483.778 parametros, adaptado a clasificacion de secuencias con dos clases (negativo/positivo) para GLUE SST-2. El checkpoint se genera mediante el pipeline de compresion de NeuralOps, que envuelve el modelo con `GPTQCompressor` (familia `quantization`, implementado en `neuralops/compression/quantization/gptq.py`) y evalua varios rangos `k` (256, 128, 64 y 32).

El procedimiento de evaluacion descrito en la model card aplica "LoRA healing" con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos con una reduccion superior a 1,10x. En este checkpoint, el campo `LoRA Recovery Applied` figura como `False` y los cuatro rangos evaluados producen identicos resultados (90,48% zero-shot y 90,48% tras healing), coherente con que no haya reduccion fisica de parametros. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de afinado ni si se emplearon tecnicas de RLHF o DPO; el dataset referenciado es `nyu-mll/glue` (configuracion `sst2`).

## Capacidades

- Clasificacion de texto binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo).
- Inferencia sobre el split de validacion de GLUE SST-2 con 90,48% de accuracy declarada.
- Carga mediante la API universal de NeuralOps Hub (`load_surgeried_model`) y reconstruccion manual del topologia comprimida con `compress_model`.
- Compatibilidad con el ecosistema `transformers` para tokenizer y configuracion (`AutoTokenizer`, `BertForSequenceClassification`).
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, function calling, capacidades de agente, vision, audio ni modo de pensamiento: es un clasificador discriminativo.
- Soporte multilingue limitado al ingles, heredado de `bert-base-uncased`.

## Casos de uso

- Clasificacion de resenas y comentarios en ingles en un pipeline offline: el modelo devuelve logits de dos clases y puede integrarse en un job batch para etiquetar grandes volumenes de texto de producto o soporte, aprovechando su tamano contenido (0,2 GB en disco) y su coste de inferencia bajo en GPU de gama media.
- Filtrado previo de tickets de soporte: usar la prediccion de sentimiento como senal para priorizar colas de atencion (por ejemplo, enrutar las predicciones negativas a un equipo humano), siempre que el dominio se parezca al de SST-2 (resenas de peliculas).
- Baseline de referencia en experimentos de compresion: el checkpoint sirve para validar la reproducibilidad de un pipeline NeuralOps (rango `k`, ratio fisico, accuracy) antes de aplicar tecnicas de cuantizacion o poda mas agresivas.
- Evaluacion comparativa de metodos de cuantizacion: al declarar accuracy zero-shot y accuracy tras healing para cuatro rangos, permite contrastar el impacto de GPTQ frente a otros compresores del zoo sobre una tarea estandar y un split fijo de 872 muestras.
- Modulo de analisis de opinion en prototipos de investigacion: util como componente rapido en notebooks o demos academicas donde se requiere un clasificador de sentimiento en ingles entrenado sobre GLUE y con licencia permisiva MIT.
- Pruebas de integracion de la libreria `neuralops`: el codigo de la model card muestra la reconstruccion del modelo comprimido y la carga del state dict con `strict=False`, lo que sirve como test de humo para verificar que la version instalada de la libreria y el formato de checkpoint son compatibles.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (metrica no verificada, `verified: false`):

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| bert-comp-gptq-sst2 | Sentiment Classification | GLUE SST-2 (validation) | Accuracy | 90,48% |
| Baseline del profesor (referencia del autor) | Sentiment Classification | GLUE SST-2 (validation) | Accuracy | 91,63% |
| Delta de paridad frente al profesor | - | GLUE SST-2 (validation) | Accuracy | -1,15 puntos |

Evaluacion multi-rango reportada por el autor (RTX 3090 de 24 GB, 872 muestras de validacion):

| Rango (`k`) | Ratio fisico | Parametros comprimidos | Zero-shot Acc | Healed Acc | Paridad vs profesor (91,63%) |
|---|---|---|---|---|---|
| 256 | 1.00x | 109.483.778 (-0,0%) | 90,48% | 90,48% | -1,15% |
| 128 | 1.00x | 109.483.778 (-0,0%) | 90,48% | 90,48% | -1,15% |
| 64 | 1.00x | 109.483.778 (-0,0%) | 90,48% | 90,48% | -1,15% |
| 32 (checkpoint empaquetado) | 1.00x | 109.483.778 (-0,0%) | 90,48% | 90,48% | -1,15% |

No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo MMLU, HumanEval o GSM8K), que ademas no aplican a un clasificador BERT-base.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint empaquetado ocupa 0,2 GB en disco; en FP32 los 109,5 millones de parametros requieren aproximadamente 0,44 GB de pesos, mas activaciones y overhead del runtime. Con lotes pequenos cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor evaluo en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo no necesita ese perfil. GPUs de gama de entrada como RTX 3060, RTX 4060 o incluso T4 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer con al menos 4 GB de VRAM, y tambien en CPU para inferencia batch.
- Opciones de despliegue: el flujo documentado usa `transformers` (`AutoTokenizer`, `BertForSequenceClassification`) junto con la libreria `neuralops` para reconstruir la topologia comprimida y cargar el state dict con `strict=False`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un clasificador BERT-base con pesos en `pytorch_model.bin`, el despliegue natural es un servidor de inferencia PyTorch/TorchServe o un endpoint de `transformers`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy GLUE SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-comp-gptq-sst2 | 109.483.778 | No disponible | 90,48% (validation, declarado por el autor, no verificado) | MIT | Hugging Face, 45 descargas, 0 likes |
| google-bert/bert-base-uncased | 109.483.778 | 512 tokens (modelo base) | No disponible en la informacion proporcionada | Apache 2.0 (modelo base) | Hugging Face |
| Baseline del profesor citado por el autor | No disponible | No disponible | 91,63% (validation) | No disponible | No disponible |

La comparativa se limita a estas referencias porque la informacion proporcionada no incluye otros modelos de la misma categoria. Cabe senalar que el checkpoint comprimido rinde 1,15 puntos por debajo del baseline del profesor sin lograr reduccion fisica de parametros (ratio 1.00x), por lo que no ofrece ventaja de eficiencia frente al modelo base.

## Limitaciones y advertencias

- La compresion declarada no reduce el numero de parametros (ratio 1.00x, -0,0%); el checkpoint pesa practicamente lo mismo que el modelo base, por lo que no aporta ahorro de memoria ni de almacenamiento.
- La accuracy de 90,48% esta marcada como no verificada (`verified: false`) y procede unicamente del autor; no hay evaluacion independiente.
- El modelo esta afinado exclusivamente para clasificacion de sentimiento binaria en ingles sobre GLUE SST-2; generaliza mal a otros dominios o idiomas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos fuera de dominio, con especial sensibilidad a negaciones, sarcasmo y resenas largas.
- La licencia MIT cubre el checkpoint, pero el modelo base `google-bert/bert-base-uncased` tiene su propia licencia (Apache 2.0); conviene revisar ambas antes de uso comercial.
- La carga requiere reconstruir la topologia con `compress_model` y cargar el state dict con `strict=False`, lo que puede ocultar discrepancias entre pesos y arquitectura si la version de NeuralOps no coincide con la usada al empaquetar.
- El repositorio tiene un uso muy bajo (45 descargas, 0 likes) y no consta mantenimiento activo ni soporte del autor.
- No se documentan sesgos especificos, pero al derivar de BERT-base-uncased hereda los sesgos del corpus de preentrenamiento en ingles.
- Los resultados de busqueda web asociados a esta consulta no guardan relacion con el modelo (hablan de tipos de deposito bancario) y no aportan informacion tecnica adicional.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-gptq-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor GPTQ: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/gptq.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
