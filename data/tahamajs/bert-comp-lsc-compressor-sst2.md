# tahamajs/bert-comp-lsc-compressor-sst2

## Resumen

`bert-comp-lsc-compressor-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` fine-tuneado sobre GLUE SST-2 y comprimido con el motor `lsc_compressor` (familia `lsc_factory`, compresor espectral de Fourier de bajo rango) de la libreria NeuralOps, desarrollada por tahamajs. El modelo aplica una compresion fisica de rango `k=128` que reduce los parametros de 109,48 M a 45,78 M (un 58,2 % menos, ratio 2,39x) y anade un proceso de "LoRA healing" (`r=8`, 50 pasos, `lr=2e-4`) para recuperar parte de la precision perdida tras la compresion.

El modelo resuelve un problema muy concreto: servir clasificacion de sentimiento binaria en ingles con una huella de parametros notablemente menor que BERT-base, a costa de una perdida de precision significativa. Frente al profesor original (91,63 % de accuracy en SST-2), el checkpoint comprimido y curado alcanza 69,04 %, lo que lo situa como una pieza de investigacion sobre compresion mas que como un clasificador listo para produccion. Es relevante ahora porque documenta de forma transparente la curva Pareto de compresion en cuatro rangos (`k=256, 128, 64, 32`) con telemetria reproducible sobre una RTX 3090.

La arquitectura subyacente es un transformer BERT-base (12 capas, `D=768`), con cabecera de clasificacion de 2 etiquetas. El contexto efectivo es el estandar de BERT-base (512 tokens). El repositorio ocupa 0,1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (encoder, 12 capas, `D=768`) con compresion espectral de bajo rango (`lsc_compressor`) y adaptadores LoRA de recuperacion |
| Parametros totales | 45.782.786 (checkpoint comprimido, `k=128`); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredado de BERT-base; no se especifica otro valor en la model card) |
| Tipos de cuantizacion | no disponible (la model card no documenta cuantizaciones; el artefacto se distribuye en `pytorch_model.bin`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); tokenizer en formato `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` fine-tuneado sobre GLUE SST-2. Sobre ese checkpoint se aplica `lsc_compressor`, un compresor de la familia `low_rank` implementado en `neuralops/compression/low_rank/lsc_compressor.py`, descrito como "LSC Fourier spectral compressor factory". La compresion es fisica: el state dict resultante contiene los factores de bajo rango y los buffers asociados, no una mascara sobre el modelo original. En el rango `k=128` el recuento baja a 45.782.786 parametros, con un ratio de compresion de 2,391x y una reduccion del 58,18 %.

Sobre la compresion se aplica un "LoRA healing" condicional: cuando la caida zero-shot supera el 2,0 % de accuracy con una reduccion superior a 1,10x, NeuralOps entrena adaptadores LoRA de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos. En el checkpoint publicado, el healing eleva la accuracy de 68,12 % (zero-shot) a 69,04 %. La model card no detalla el numero de tokens de entrenamiento del fine-tuning original de SST-2 ni la composicion del dataset mas alla de la referencia a `nyu-mll/glue` (config `sst2`, split de validacion con 872 muestras para la evaluacion). No se documenta RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Clasificacion de sentimiento binaria en ingles (0 = negativo, 1 = positivo) sobre textos de hasta 512 tokens.
- Clasificacion de texto generica por transferencia, ya que la topologia es BERT-base con cabecera de 2 etiquetas, aunque el checkpoint solo esta fine-tuneado para SST-2.
- Inferencia en CPU o GPU de gama baja gracias a su reducido numero de parametros (45,78 M).
- Carga mediante la API universal de NeuralOps (`load_surgeried_model`) o mediante reconstruccion manual con `compress_model` y `load_state_dict`.
- No soporta tool calling ni function calling: es un encoder de clasificacion, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo thinking.
- Capacidad multilingue limitada: solo ingles, y el vocabulario `uncased` de BERT-base no cubre bien otros idiomas.

## Casos de uso

- Moderacion de comentarios en ingles: el modelo puede etiquetar resenas o comentarios como positivos o negativos en un pipeline de pre-filtrado, con un coste de inferencia muy bajo al tener 45,78 M de parametros. La precision del 69,04 % obliga a combinarlo con revision humana o con un segundo modelo en los casos ambiguos.
- Clasificacion de resenas de producto a gran escala: util para enriquecer catalogos con un sentimiento aproximado cuando el volumen es alto y el presupuesto de computo es limitado; su contexto de 512 tokens cubre resenas cortas y medias.
- Deteccion de sentimiento en redes sociales para monitorizacion de marca: se puede desplegar en CPU en varios workers y procesar flujos de tweets o posts en ingles, aceptando el ruido del clasificador a cambio de throughput.
- Etiquetado de datos para entrenamiento: sirve como etiquetador preliminar en un proceso de weak supervision, donde las predicciones se revisan o se ponderan antes de incorporarse a un dataset mayor.
- Investigacion sobre compresion de modelos: el checkpoint y su `compression_summary.json` permiten reproducir la curva Pareto `k=256/128/64/32` y comparar el efecto del LoRA healing en un banco controlado (GLUE SST-2, 872 muestras de validacion, RTX 3090).
- Despliegue en entornos con restricciones de memoria: al ocupar 87,4 MB de pesos y 0,1 GB de repositorio, cabe en dispositivos edge o en contenedores con limites estrictos de RAM, siempre que se acepte la perdida de precision frente a BERT-base.
- Baseline de destilacion o pruning: puede actuar como punto de partida para experimentos de recuperacion de precision con mas pasos de LoRA o con destilacion desde el profesor de 91,63 %.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente; `verified: false` en el model-index). Evaluacion sobre GLUE SST-2, split de validacion (872 muestras), en NVIDIA GeForce RTX 3090 (24 GB).

| Rank (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA healing | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.016.450 (-38,8 %) | 67,20 % | 67,32 % | -24,31 % |
| **128** (publicado) | **2,39x** | **45.782.786 (-58,2 %)** | **68,12 %** | **69,04 %** | **-22,59 %** |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 49,66 % | 50,92 % | -40,71 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 49,08 % | 64,22 % | -27,41 % |

El checkpoint serializado en el repositorio es el de `k=128`, con 69,04 % de accuracy en validacion. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no esta disenado para esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (45,78 M de parametros, ~183 MB de pesos mas activaciones); los pesos empaquetados ocupan 87,4 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evalua en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobredimensionado para esa tarjeta.
- Cabe en GPU de consumo sin problema: RTX 3060, RTX 4060, GTX 1650, e incluso en iGPU con suficiente memoria compartida.
- Despliegue: al ser un `BertForSequenceClassification` estandar con topologia comprimida, requiere la libreria NeuralOps para reconstruir la topologia y cargar el state dict con `strict=False`. No hay artefactos GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la model card. Por el tamano, se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 (val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-lsc-compressor-sst2` (k=128) | 45,78 M | 512 | 69,04 % | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (profesor fine-tuneado SST-2) | 109,48 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, transformers estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face, transformers estandar |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face, transformers estandar |

La comparativa con DistilBERT y con el BERT fine-tuneado de textattack se ofrece como referencia de categoria (clasificacion SST-2 en ingles), pero no se dispone de sus cifras exactas en la informacion proporcionada; no se inventan. El checkpoint de NeuralOps destaca por su menor numero de parametros, pero queda muy por debajo del profesor en precision.

## Limitaciones y advertencias

- Perdida de precision severa: 69,04 % frente al 91,63 % del profesor, una diferencia de -22,59 puntos. No es apto para produccion sin validacion adicional.
- El healing LoRA no recupera la precision en `k=256` (67,32 %) ni en `k=64` (50,92 %), lo que sugiere que la compresion espectral degrada la representacion de forma no trivial.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas sistematicas en textos largos o con negaciones, ironia o dominio distinto de resenas de cine.
- Solo ingles; el vocabulario `uncased` y el fine-tuning en SST-2 limitan la generalizacion a otros dominios y idiomas.
- Contexto limitado a 512 tokens; textos mas largos requieren truncado o chunking.
- Dependencia de la libreria NeuralOps para cargar el modelo: no es un checkpoint `transformers` estandar y no se puede usar con `AutoModelForSequenceClassification.from_pretrained` directamente.
- Licencia MIT permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` tiene su propia licencia (Apache 2.0) que conviene revisar; la model card enlaza a la licencia del repositorio NeuralOps.
- Resultados de benchmarks marcados como `verified: false`; no hay evaluacion independiente.
- El repositorio tiene 108 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-lsc-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/lsc_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
