# tahamajs/bert-comp-fp8-sst2

## Resumen

`tahamajs/bert-comp-fp8-sst2` es un checkpoint de `google-bert/bert-base-uncased` ajustado a la tarea GLUE SST-2 (analisis de sentimiento binario) y posteriormente cuantizado a FP8 mediante el motor `FP8Compressor` de la libreria NeuralOps. Lo publica el usuario tahamajs como parte de su "Compressed & LoRA-Healed Model Zoo", un catalogo de experimentos de compresion de modelos. La relevancia no esta en la tarea en si (clasificacion de sentimiento, resuelta hace anos) sino en el ejercicio de cuantizacion: se trata de un ejemplo reproducible de como aplicar post-training quantization a FP8 sobre un transformer BERT clasico.

Arquitectura: transformer encoder BERT-base, 12 capas, dimension oculta 768 y 109.483.778 parametros totales, identicos al modelo base. El checkpoint empaquetado ocupa 208,9 MB y se serializa como `pytorch_model.bin`. La longitud de contexto es la estandar de BERT-base (512 tokens), aunque la model card no la explicita.

El detalle llamativo es que, segun la propia model card, la compresion fisica declarada es de 1,00x (0,0 % de reduccion de parametros), es decir, la cuantizacion FP8 no reduce el numero de parametros sino su precision. El modelo alcanza un 91,86 % de accuracy en la validacion de SST-2, frente al 91,63 % del profesor, una diferencia de +0,23 puntos que el autor atribuye a la evaluacion zero-shot del checkpoint cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), 12 capas, D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (estandar de BERT-base; no explicitado en la model card) |
| Tipos de cuantizacion | FP8 (formatos `e4m3` y `e5m2`; escalado `per_tensor` o `per_channel`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas y 768 dimensiones ocultas, preentrenado con enmascaramiento de tokens y prediccion de siguiente frase sobre corpus en ingles. Sobre esa base se realizo un fine-tuning supervisado para clasificacion binaria de sentimiento en GLUE SST-2, con dos etiquetas de salida (negativo/positivo).

La innovacion tecnica consiste en la aplicacion de `FP8Compressor`, un compresor de cuantizacion post-entrenamiento que convierte los pesos a `torch.float8_e4m3fn` (o `e5m2`) y usa kernels nativos FP8 en GPUs con compute capability SM >= 8.9 (por ejemplo, RTX 4070) con emulacion en CPU y GPUs anteriores. La model card describe un protocolo de "LoRA healing" (adaptadores `r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) que se activa automaticamente cuando la compresion zero-shot degrada mas de 2,0 puntos con una reduccion superior a 1,10x. En este checkpoint concreto, el autor indica `LoRA Recovery Applied: False`, es decir, no se aplico healing porque la cuantizacion FP8 no provoco degradacion medible en SST-2. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validacion de SST-2.

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) en ingles, tarea para la que fue ajustado (SST-2).
- Extraccion de representaciones contextuales de frases en ingles mediante el encoder BERT subyacente.
- Inferencia en precision FP8 con emulacion en CPU y GPUs sin soporte nativo.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo "thinking", vision ni audio.
- Capacidad multilingue limitada al ingles (vocabulario `bert-base-uncased`).

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica resenas cortas en ingles en positivas o negativas con un 91,86 % de accuracy en SST-2, suficiente para sistemas de monitorizacion de opinion a gran escala.
- Moderacion de comentarios: filtrado previo de toxicidad o polaridad en foros y redes en ingles, usando el clasificador como primera etapa antes de modelos mas costosos.
- Enrutamiento de tickets de soporte: clasificar el tono de un mensaje entrante (frustrado/satisfecho) para priorizar la cola de atencion al cliente.
- Analisis de encuestas NPS: procesar respuestas abiertas cortas y agregar la polaridad por segmento de cliente.
- Pipeline de etiquetado semi-automatico: usar el modelo como etiquetador debil para generar datos de entrenamiento en tareas de sentimiento, con revision humana posterior.
- Despliegue en hardware modesto: gracias a la cuantizacion FP8 y a los 109 M de parametros, puede ejecutarse en GPUs de consumo (RTX 4070 o superior con soporte nativo FP8) o en CPU con emulacion, lo que permite clasificacion de baja latencia en entornos sin aceleradores dedicados.
- Investigacion en compresion de modelos: sirve como referencia reproducible para comparar tecnicas de cuantizacion FP8 frente a otros compresores del zoo de NeuralOps.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| GLUE SST-2 validation accuracy (checkpoint empaquetado, k=32) | 91,86 % |
| GLUE SST-2 validation accuracy (profesor, BERT-base fine-tuned) | 91,63 % |
| Delta de paridad frente al profesor | +0,23 % |
| Accuracy zero-shot tras cuantizacion FP8 | 91,86 % |
| Muestras de evaluacion | 872 (split de validacion SST-2) |
| Hardware de evaluacion | NVIDIA GeForce RTX 3090 (24 GB) |

La tabla multi-rank de la model card (k=256, 128, 64, 32) muestra resultados identicos en todos los rangos (91,86 % en zero-shot y tras healing), lo que es coherente con una compresion de 1,00x que no elimina parametros.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 208,9 MB en FP8; en inferencia con el modelo base reconstruido en FP32 se necesita aproximadamente 0,5 GB, y en FP8 nativo alrededor de 0,25 GB.
- GPUs recomendadas: cualquier GPU con SM >= 8.9 para aprovechar kernels FP8 nativos (RTX 4070, RTX 4080, RTX 4090, L4, L40S, H100). En GPUs anteriores (RTX 3090, A100) el compresor emula FP8 y el rendimiento es menor.
- Cabe holgadamente en cualquier GPU de consumo, incluida una GTX 1650 de 4 GB, y en CPU.
- Opciones de despliegue: la libreria `neuralops` (metodo `load_surgeried_model` o reconstruccion manual con `compress_model` + `load_state_dict`) y PyTorch estandar. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-fp8-sst2` | 109,5 M | 512 | 91,86 % (declarado) | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | 109,5 M | 512 | 91,63 % (profesor del autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| `roberta-base` fine-tuned SST-2 | 125 M | 512 | no disponible en la informacion | MIT | Hugging Face |

## Limitaciones y advertencias

- Solo ingles: el vocabulario y el fine-tuning estan restringidos a `bert-base-uncased`; no se espera un rendimiento aceptable en castellano ni en otros idiomas.
- Tarea unica: es un clasificador binario de sentimiento, no un modelo generativo; no admite instrucciones, tool calling ni razonamiento.
- Riesgo de alucinacion bajo en sentido estricto (no genera texto), pero puede producir clasificaciones erroneas en dominios alejados de SST-2 (resenas de pelicula), especialmente con sarcasmo, negaciones complejas o texto muy largo.
- Sesgos heredados del corpus de preentrenamiento de BERT (principalmente texto web en ingles) y del dataset SST-2, que proviene de resenas de pelicula.
- La compresion declarada es de 1,00x: el checkpoint no reduce el numero de parametros, solo la precision. No debe presentarse como un modelo "comprimido" en terminos de tamano efectivo.
- El resultado de 91,86 % esta marcado como `verified: false` en el model-index; no hay evaluacion independiente publicada.
- La licencia MIT se aplica al checkpoint, pero el modelo base `google-bert/bert-base-uncased` se distribuye bajo Apache 2.0; conviene revisar ambas al usar comercialmente.
- Dependencia de la libreria `neuralops` para reconstruir la topologia comprimida; la carga directa con `transformers` sin ese paso puede fallar por el formato del state dict.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-fp8-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `FP8Compressor`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/fp8_compressor.py
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
