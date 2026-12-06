# tahamajs/bert-comp-liftr-sst2

## Resumen

`bert-comp-liftr-sst2` es un checkpoint experimental de BERT-base comprimido fisicamente mediante la tecnica LIFTR del proyecto NeuralOps y publicado por el usuario tahamajs. Parte de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado sobre GLUE SST-2 y lo reduce a 59.901.698 parametros (una reduccion del 45,29 %, equivalente a un ratio de compresion fisico de 1,828x) en el rango de compresion k=32. Sobre el modelo comprimido se aplica un "healing" con adaptadores LoRA de rango r=8 para intentar recuperar parte de la precision perdida.

El modelo es relevante no por su calidad predictiva —el resultado declarado en la particion de validacion de SST-2 es de 50,92 % de accuracy, practicamente equivalente a una prediccion aleatoria en una tarea binaria— sino como artefacto de investigacion sobre compresion de modelos. La propia model card reconoce una "parity delta" de -40,71 puntos frente al profesor original (91,63 %), lo que lo situa muy lejos de ser utilizable en produccion.

Se trata de un modelo de clasificacion de texto (analisis de sentimiento binario) para ingles, con licencia MIT, distribuido como `pytorch_model.bin` y pensado para cargarse a traves de la libreria `neuralops`, no de `transformers` de forma directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base) comprimido con LIFTR + LoRA healing |
| Parametros totales | 59.901.698 (comprimido); modelo base original: 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-base admite 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstruccion de topologia via `neuralops` |

## Arquitectura y entrenamiento

El modelo base es BERT-base uncased: un transformer encoder de 12 capas con dimension oculta 768 y 109.483.778 parametros, afinado originalmente sobre GLUE SST-2. Sobre ese checkpoint, NeuralOps aplica el compresor `liftr` (`liftr_compressor_entry`, familia experimental), que factoriza los pesos en componentes de bajo rango y reduce fisicamente el numero de parametros a 59.901.698 en el rango k=32.

Cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos con una reduccion superior a 1,10x, el pipeline aplica un healing con LoRA de rango r=8 (50 pasos, learning rate 2e-4, presupuesto de 45 segundos). En este checkpoint el healing eleva la accuracy de 49,08 % (zero-shot) a 50,92 %. La model card reporta que el rango k=128 fallo con `FAIL_CRASH` durante la evaluacion. No se documentan detalles sobre el dataset de entrenamiento mas alla de GLUE SST-2, ni el numero de tokens vistos, ni si hubo tecnicas de alineacion adicionales.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles.
- Inferencia sobre la particion de validacion de GLUE SST-2 (872 muestras) segun la model card.
- Carga mediante la API `neuralops.hub.load_surgeried_model` o reconstruccion manual con `compress_model`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta generacion de texto, codigo ni matematicas (es un clasificador, no un modelo generativo).
- No dispone de vision, audio ni modo de pensamiento.
- Capacidad multilingue: limitada al ingles.

## Casos de uso

- Investigacion en compresion de modelos: servir como referencia reproducible de la tecnica LIFTR y del pipeline de healing LoRA sobre BERT-base, comparando el checkpoint comprimido con el profesor original.
- Experimentos de Pareto en rankings de compresion: el repositorio incluye `compression_summary.json` con telemetria de los rangos k=256, 128, 64 y 32, util para estudiar el trade-off entre ratio de compresion y accuracy.
- Docencia sobre tecnicas de compresion: ilustrar como una reduccion del 45,3 % de parametros puede destruir la precision de una tarea si no se acompana de un proceso de recuperacion adecuado.
- Pruebas de integracion de la libreria `neuralops`: validar el flujo `compress_model` + `load_state_dict` en pipelines internos antes de aplicar la tecnica a modelos mayores.
- Benchmarking de infraestructura: medir latencia y throughput de un BERT comprimido en GPUs de consumo (RTX 3090, 24 GB) como base para comparaciones con otros compressors.
- Analisis de robustez de adaptadores LoRA: estudiar por que un healing de 50 pasos y r=8 no recupera la precision del profesor en este regimen de compresion.
- No se recomienda su uso en produccion para analisis de sentimiento real, dado el 50,92 % de accuracy.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2 validation accuracy (checkpoint final) | 50,92 % |
| GLUE SST-2 validation accuracy (zero-shot, sin LoRA) | 49,08 % |
| GLUE SST-2 accuracy del profesor (BERT-base original) | 91,63 % |
| Parity delta frente al profesor | -40,71 puntos |
| Ratio de compresion fisico | 1,828x |
| Reduccion de parametros | -45,29 % |

Evaluacion multi-rango reportada por el autor (RTX 3090, 872 muestras de validacion):

| Rank (k) | Ratio fisico | Parametros comprimidos | Zero-shot | Healed |
|---|---|---|---|---|
| 256 | 1,83x | 59.901.698 | 49,08 % | 50,92 % (LoRA) |
| 128 | — | — | FAIL_CRASH | — |
| 64 | 1,83x | 59.901.698 | 49,08 % | 50,92 % (LoRA) |
| 32 | 1,83x | 59.901.698 | 49,08 % | 50,92 % (LoRA) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 59,9 M de parametros del checkpoint comprimido; el repositorio ocupa 0,1 GB.
- GPU evaluada por el autor: NVIDIA GeForce RTX 3090 (24 GB).
- Cabe holgadamente en cualquier GPU de consumo (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: la model card solo documenta carga via `neuralops` (`load_surgeried_model` o reconstruccion manual con `compress_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 val accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-liftr-sst2` | 59,9 M (comprimido) | No disponible | 50,92 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 tokens | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face |
| BERT-base afinado estandar en SST-2 | ~110 M | 512 tokens | ~92-93 % (referencia habitual, no verificada aqui) | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a su version sin comprimir, ya que la informacion proporcionada no incluye otros compressors de NeuralOps ni modelos de la misma categoria con los que contrastar. El checkpoint comprimido pierde mas de 40 puntos de accuracy frente al profesor, por lo que no es competitivo con alternativas no comprimidas.

## Limitaciones y advertencias

- Precision practicamente aleatoria en la tarea objetivo (50,92 % en clasificacion binaria), lo que invalida su uso en produccion.
- El rango k=128 fallo con `FAIL_CRASH` durante la evaluacion multi-rango, lo que sugiere inestabilidad del compresor en ciertos regimenes.
- La evaluacion se realizo sobre solo 872 muestras de validacion y no esta verificada (`verified: false`).
- Requiere la libreria `neuralops` para reconstruir la topologia comprimida; no es cargable directamente con `transformers` sin ese paso previo.
- Solo soporta ingles y clasificacion binaria de sentimiento; no es un modelo generativo.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si de predicciones sin valor predictivo.
- Licencia MIT permite uso comercial, pero el modelo no es funcionalmente util para ello.
- No se documentan sesgos especificos del checkpoint comprimido; el modelo base BERT-base uncased tiene sesgos conocidos de genero y raza en ingles.
- La model card esta marcada como `experimental`; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-liftr-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor LIFTR: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/liftr.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE (config sst2): https://huggingface.co/datasets/nyu-mll/glue
