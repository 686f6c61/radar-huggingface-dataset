# tahamajs/bert-comp-rotational-slicegpt-int4-sst2

## Resumen

`bert-comp-rotational-slicegpt-int4-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109,48 M de parametros, 12 capas, dimension oculta 768) afinado en GLUE SST-2 y comprimido fisicamente con el motor `rotational_slicegpt_int4` (`RotationalSliceGPTINT4Compressor`) de la libreria NeuralOps, desarrollada por tahamajs. El checkpoint empaquetado corresponde al rango Pareto `k=256` y reduce los parametros a 24.549.122 (-77,58%, ratio de compresion fisica de 4,46x), con adaptadores LoRA de recuperacion (`r=8`, 50 pasos, `lr=2e-4`) aplicados tras la compresion.

El interes del modelo es metodologico mas que de rendimiento: sirve como caso de estudio de compresion agresiva (rotacional + SliceGPT + cuantizacion INT4) y de "cura" posterior mediante LoRA sobre un transformer encoder clasico. El resultado es un clasificador de sentimiento binario en ingles (0=negativo, 1=positivo) con una exactitud declarada de 56,08% en la validacion de SST-2, muy por debajo del profesor sin comprimir (91,63%), lo que refleja la perdida de prestaciones asociada a este nivel de reduccion. El repositorio ocupa 0,1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768), con topologia comprimida Rotational-SliceGPT-INT4 |
| Parametros totales | 24.549.122 (checkpoint comprimido empaquetado, k=256); profesor base: 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de bert-base-uncased, no se explicita) |
| Tipos de cuantizacion | INT4 (motor `rotational_slicegpt_int4`, hibrido rotacional + SliceGPT + INT4) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de bajo rango, buffers de cuantizacion y adaptadores LoRA integrados); requiere reconstruccion previa de la topologia con NeuralOps |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder transformer de 12 capas y 768 dimensiones, afinado para clasificacion de secuencias con `num_labels=2` sobre GLUE SST-2. Sobre ese checkpoint se aplica el compresor `RotationalSliceGPTINT4Compressor` de NeuralOps, que combina rotaciones de espacio de activaciones (estilo SliceGPT), eliminacion de componentes de bajo rango y cuantizacion a 4 bits. El rango seleccionado para el checkpoint empaquetado es `k=256`, con un ratio de compresion fisica de 4,46x y una reduccion de parametros del 77,58%.

Tras la compresion se aplica un proceso de "LoRA healing" con adaptadores de rango `r=8`, 50 pasos de entrenamiento y tasa de aprendizaje `2e-4`, con un presupuesto de 45 segundos, activado cuando la compresion zero-shot degrada mas de 2,0 puntos de exactitud con una reduccion superior a 1,10x. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). El repositorio incluye `compression_summary.json` con la telemetria de todos los rangos evaluados (256, 128, 64 y 32).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0=negativo, 1=positivo) sobre textos cortos tipo SST-2.
- Inferencia de un solo paso (encoder discriminativo), sin generacion de texto.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (vocabulario `bert-base-uncased`).
- No incluye modo thinking, vision ni audio.
- Requiere reconstruir la topologia comprimida con NeuralOps (`compress_model` + `rotational_slicegpt_int4`, `rank=256`) antes de cargar el state dict.

## Casos de uso

- Clasificacion de resenas cortas en ingles: el modelo puede etiquetar polaridad positiva/negativa en productos o servicios; es adecuado cuando el coste de inferencia y el tamano del artefacto (0,1 GB) priman sobre la exactitud, aunque la precision declarada (56,08%) limita su uso en produccion real.
- Filtrado previo en pipelines de datos: usar el clasificador como primera etapa de descarte de textos claramente negativos o positivos antes de pasar a un modelo mayor, aprovechando su bajo coste de memoria.
- Investigacion en compresion de modelos: sirve como referencia reproducible para comparar tecnicas de cuantizacion INT4 y SliceGPT sobre BERT, con telemetria completa en `compression_summary.json` para los rangos 256, 128, 64 y 32.
- Benchmark de tecnicas de "healing": permite medir el efecto de los adaptadores LoRA de rango 8 aplicados tras la compresion, comparando zero-shot frente a healed en el mismo checkpoint.
- Despliegue en entornos con recursos muy limitados: al ocupar 0,1 GB en disco y reducir parametros un 77,6%, puede ejecutarse en CPU o en GPU de gama baja para tareas de demostracion o prototipado.
- Educacion y divulgacion: ejemplo practico de como se encadena compresion rotacional, SliceGPT y cuantizacion INT4 en un transformer encoder, con codigo de reconstruccion e inferencia incluido en la model card.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint empaquetado, k=256, healed) | 56,08% |
| Profesor sin comprimir (bert-base-uncased afinado en SST-2) | 91,63% |
| Zero-shot k=256 | 50,92% |
| Parity delta frente al profesor | -35,55% |

Evaluacion multi-rango declarada por el autor (mismas 872 muestras de validacion SST-2):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot acc | Healed acc | Parity vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (empaquetado) | 4,46x | 24.549.122 (-77,6%) | 50,92% | 56,08% (LoRA) | -35,55% |
| 128 | 4,46x | 24.549.122 (-77,6%) | 49,08% | 50,92% (LoRA) | -40,71% |
| 64 | 4,46x | 24.549.122 (-77,6%) | 49,08% | 50,92% (LoRA) | -40,71% |
| 32 | 4,46x | 24.549.122 (-77,6%) | 49,08% | 50,92% (LoRA) | -40,71% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 24,5 M de parametros en INT4 mas adaptadores LoRA y buffers, el checkpoint es del orden de decenas de MB, por lo que cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: la evaluacion del autor se realizo en NVIDIA GeForce RTX 3090 (24 GB); por tamano, el modelo cabe en GPUs consumer de gama baja (por ejemplo, RTX 3060 o inferiores) e incluso en CPU.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: la model card documenta carga mediante `neuralops.hub.load_surgeried_model` y reconstruccion manual con `neuralops.core.compression_pipeline.compress_model` + `transformers.BertForSequenceClassification`. No se documentan exportaciones a GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-rotational-slicegpt-int4-sst2` (este) | 24.549.122 (comprimido) | No disponible | 56,08% (declarado, no verificado) | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (profesor) | 109.483.778 | No disponible en esta ficha | 91,63% (baseline del autor) | Apache 2.0 | Hugging Face, transformers |
| Otros modelos BERT comprimidos (SliceGPT, LoRA) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Exactitud muy baja: 56,08% en SST-2 frente a 91,63% del profesor, con una caida de 35,55 puntos; no es apto para produccion sin una evaluacion adicional.
- El resultado de benchmark esta marcado como `verified: false` en el `model-index`; los numeros proceden del propio autor y no han sido verificados de forma independiente.
- El checkpoint no es cargable directamente con `transformers` (`AutoModelForSequenceClassification.from_pretrained` fallaria): exige reconstruir la topologia comprimida con NeuralOps y cargar el state dict con `strict=False`, lo que anade dependencia de una libreria concreta.
- El repositorio ocupa 0,1 GB y almacena `pytorch_model.bin` (formato pickle), con las implicaciones de seguridad habituales al cargar pesos de terceros.
- Solo soporta ingles y clasificacion binaria de sentimiento; no es un modelo generativo ni multilingue.
- La model card esta truncada en el fragmento proporcionado (el ejemplo de `load_surgeried_model` aparece cortado), por lo que puede faltar documentacion adicional de uso.
- Sesgos conocidos: no se documentan en la informacion proporcionada; al heredar de `bert-base-uncased` y SST-2, es esperable el sesgo de dominio de resenas de cine en ingles.
- Riesgo de alucinacion: no aplica como tal (clasificador discriminativo), pero si riesgo de predicciones erroneas por la degradacion de exactitud.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-rotational-slicegpt-int4-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/rotational_slicegpt_int4.py
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue

Nota: los resultados de la busqueda web proporcionados no guardan relacion con el modelo (foros sobre cuentas de Instagram) y no se han utilizado.
