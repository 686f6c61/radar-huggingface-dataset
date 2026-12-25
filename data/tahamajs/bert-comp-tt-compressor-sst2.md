# tahamajs/bert-comp-tt-compressor-sst2

## Resumen

`bert-comp-tt-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificacion de sentimiento (GLUE SST-2) y comprimido fisicamente mediante el motor `tt_compressor` (clase `TTCompressor`) de la libreria NeuralOps, desarrollada por tahamajs. El modelo reduce el numero de parametros un 41,66 % (de 109.483.778 a 63.870.722) manteniendo una arquitectura Transformer de 12 capas y dimension oculta 768.

La relevancia practica del checkpoint es que demuestra una tuberia de compresion fisica con recuperacion posterior mediante LoRA: la compresion en zero-shot degrada la exactitud del profesor (91,63 %) hasta el 71,44 %, y un ajuste LoRA de rango 8 durante 50 pasos eleva la exactitud a 75,69 % en la particion de validacion de GLUE SST-2. Es decir, se documenta de forma transparente el compromiso entre ratio de compresion y precision resultante.

El repositorio ocupa 0,1 GB e incluye pesos serializados, configuracion, resumen de compresion y los activos del tokenizador `bert-base-uncased`. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT-base (12 capas, D=768) con capas lineales sustituidas por `TTLinearLayer` (descomposicion tensorial en tren) o `SVDLinearLayer` cuando la descomposicion TT no cumple el presupuesto de error |
| Parametros totales | 63.870.722 (checkpoint comprimido en rango k=256); modelo base original: 109.483.778 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; la compresion es por descomposicion tensorial (TT/SVD), no por cuantizacion de enteros |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch) |

## Arquitectura y entrenamiento

El checkpoint parte de `google-bert/bert-base-uncased`, un encoder Transformer de 12 capas y 109.483.778 parametros, afinado sobre la tarea de clasificacion de sentimiento de GLUE SST-2. Sobre esa base, la libreria NeuralOps aplica `tt_compressor` en rango k=256: sustituye capas `Linear`/`Conv1D` por `TTLinearLayer` cuando la descomposicion tensorial en tren satisface el presupuesto de error, y recurre a `SVDLinearLayer` cuando TT falla; las capas que ninguna de las dos tecnicas comprime dentro del presupuesto quedan intactas. El resultado fisico es de 63.870.722 parametros, con un ratio de compresion de 1,714x.

La evaluacion se realizo sobre la particion de validacion de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. Cuando la compresion en zero-shot provoca una caida de exactitud superior al 2,0 % junto con una reduccion superior a 1,10x, NeuralOps aplica un "healing" con LoRA de rango 8 (50 pasos, learning rate 2e-4, presupuesto de 45 segundos). En el rango k=256 desplegado, la exactitud pasa de 71,44 % en zero-shot a 75,69 % tras LoRA. El autor publica ademas la curva Pareto para k=256, 128, 64 y 32, donde los rangos mas agresivos caen por debajo del 51 % de exactitud. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion de sentimiento binaria en ingles (etiquetas 0 = negativo, 1 = positivo) sobre textos tipo critica.
- Clasificacion de texto general como encoder BERT fine-tuneado para una tarea especifica; no esta orientado a generacion de texto.
- Inferencia rapida en CPU o GPU por el reducido tamano del checkpoint (63,9 M de parametros).
- Compatible con la API `load_surgeried_model` de NeuralOps Hub para carga en una linea.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis de resenas de productos en comercio electronico: clasificar polaridad de criticas de clientes en ingles; el modelo es ligero (63,9 M de parametros) y puede procesar lotes grandes en CPU sin GPU dedicada.
- Monitorizacion de menciones en redes sociales: filtrado de sentimiento negativo en tiempo casi real sobre flujos de texto en ingles con un coste de inferencia minimo por la compression 1,71x respecto al BERT-base completo.
- Investigacion academica sobre compresion de modelos: referencia reproducible para comparar la metodologia TTCompressor frente a poda, cuantizacion o destilacion en la misma tarea SST-2 con las curvas Pareto publicadas.
- Docencia universitaria en despliegue de modelos: ejemplo funcional y bien documentado de como recontruir un modelo comprimido con `compress_model` de NeuralOps y cargar el state dict en Hugging Face.
- Clasificacion de encuestas de satisfaccion: procesar respuestas abiertas en ingles y etiquetar como positivas o negativas en un pipeline de analitica de negocio.
- Extraccion de senal en investigacion de opinion publica: pre-clasificador barato para tamizar grandes volumenes de texto antes de aplicar modelos mas caros a los casos ambiguos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente, `verified: false`):

| Modelo / Variante | Ratio de compresion | Parametros | GLUE SST-2 Accuracy (val) | Delta vs profesor |
|---|---:|---:|---:|---:|
| Profesor `bert-base-uncased` afinado | 1,00x | 109.483.778 | 91,63 % | 0,00 % |
| `tt_compressor` k=256 (checkpoint publicado) | 1,71x | 63.870.722 | 75,69 % (tras LoRA) | -15,94 % |
| `tt_compressor` k=256 zero-shot | 1,71x | 63.870.722 | 71,44 % | -20,19 % |
| `tt_compressor` k=128 tras LoRA | 2,48x | 44.209.922 | 72,59 % | -19,04 % |
| `tt_compressor` k=64 tras LoRA | 3,19x | 34.379.522 | 50,92 % | -40,71 % |
| `tt_compressor` k=32 tras LoRA | 3,72x | 29.464.322 | 50,92 % | -40,71 % |

Evaluado sobre la particion de validacion de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 (24 GB). El autor no publica benchmarks de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: el checkpoint en FP32 ocupa aproximadamente 0,25 GB (63,9 M * 4 bytes); en FP16 aproximadamente 0,13 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU de 4 GB o superior; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en toda la gama (GTX 1650, RTX 3060, 3090, 4090); tambien funciona en CPU.
- Opciones de despliegue: la carga requiere reconstruir la topologia comprimida con `compress_model` de NeuralOps y cargar el state dict; inferencia via PyTorch o la API `load_surgeried_model` de NeuralOps Hub. No se documentan exportaciones a ONNX, GGUF ni despliegues en vLLM/TGI.
- Latencia y throughput: no disponibles; el entrenamiento de LoRA de healing se documento en 45 segundos como presupuesto maximo, sin cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 val | Licencia | Notas |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-tt-compressor-sst2` | 63,9 M | No disponible | 75,69 % | MIT | Comprimido, requiere NeuralOps para carga |
| `google-bert/bert-base-uncased` (profesor afinado SST-2) | 109,5 M | 512 tokens (arquitectura BERT-base) | 91,63 % | Apache 2.0 | Referencia de la propia ficha |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens (arquitectura DistilBERT) | No disponible en la informacion proporcionada | Apache 2.0 | Destilacion de BERT-base; alternativa madura y ampliamente desplegada |
| `roberta-base` afinado SST-2 | 125 M | 512 tokens (arquitectura RoBERTa) | No disponible en la informacion proporcionada | MIT | Referencia de estado del arte en SST-2 |

## Limitaciones y advertencias

- La exactitud del checkpoint es 15,94 puntos inferior a la del modelo base afinado (75,69 % frente a 91,63 %); no es apto para produccion donde se requiera precision al nivel de BERT-base.
- La carga requiere la libreria NeuralOps y un paso explicito de reconstruccion de topologia (`compress_model` antes de `load_state_dict`); no funciona con un simple `from_pretrained` de transformers.
- Solo soporta ingles; no esta entrenado para otros idiomas.
- La metrica declarada (`verified: false`) no ha sido verificada de forma independiente.
- Los rangos de compresion mas agresivos (k=64, k=32) apenas superan el 50 % de exactitud, cerca del azar en una tarea binaria; el autor no recomienda su uso.
- No hay documentacion sobre sesgos de genero, raza o etnia heredados del corpus de entrenamiento de BERT; asumir los sesgos tipicos de `bert-base-uncased`.
- El modelo no esta diseñado para generacion, razonamiento multi-paso ni uso en agentes.
- La licencia MIT solo aplica a los artefactos de NeuralOps; consultar la licencia Apache 2.0 del modelo base al ampliar el uso.
- El tag `LoRA Recovery Applied: True` indica que los adaptadores de healing estan ya integrados en los pesos serializados; no se documenta el proceso para retirarlos.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-tt-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de TTCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/tensor_decomp/tt_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
