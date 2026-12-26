# tahamajs/bert-comp-faq-quantizer-sst2

## Resumen

`tahamajs/bert-comp-faq-quantizer-sst2` es un checkpoint de `google-bert/bert-base-uncased` ajustado a la tarea de analisis de sentimiento binario de GLUE SST-2 y posteriormente comprimido con el motor `faq_quantizer` (FAQQuantizer, Feature-Activation-Aware Quantization) de la libreria NeuralOps. Lo publica el usuario tahamajs dentro del proyecto NeuralOps Compressed & LoRA-Healed Model Zoo, con licencia MIT.

La relevancia del modelo no esta en su precision, sino en su funcion como caso de estudio de compresion: el autor documenta una evaluacion Pareto en varios rangos (`k=256, 128, 64, 32`) sobre la particion de validacion de SST-2 (872 muestras), medida fisicamente en una NVIDIA GeForce RTX 3090. El checkpoint serializado corresponde a `k=32` y reporta 76,03 % de accuracy frente al 91,63 % del modelo profesor, es decir, una perdida de paridad de 15,60 puntos porcentuales.

El resultado es un artefacto pequeno (0,2 GB de repositorio, 214,0 MB de pesos serializados) orientado a experimentacion con tecnicas de cuantizacion consciente de activaciones, no a despliegue en produccion con requisitos de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, dimension oculta D=768 |
| Parametros totales | 112.137.986 en el checkpoint comprimido; 109.483.778 en el modelo base `google-bert/bert-base-uncased` |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FAQQuantizer (Feature-Activation-Aware Quantization), rango de evaluacion `k=256, 128, 64, 32`, con escalado de cuantizacion por canal guiado por estadisticas de activacion; sin LoRA healing aplicado en el checkpoint final |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch serializado), mas `config.json`, `compression_summary.json` y activos de tokenizador (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: 12 capas de encoder transformer bidireccional con D=768 y 109.483.778 parametros, adaptada a clasificacion de secuencias con `num_labels=2`. El ajuste original se realizo sobre GLUE SST-2 (`nyu-mll/glue`, configuracion `sst2`), el corpus estandar de analisis de sentimiento en frases en ingles.

La innovacion tecnica es el compresor `FAQQuantizer` (`neuralops/compression/quantization/faq_quantizer.py`): recoge estadisticas de activacion para escalar los pasos de cuantizacion por canal, minimizando la distorsion de reconstruccion ponderada por activacion. El pipeline de NeuralOps aplica, cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos con una reduccion superior a 1,10x, un LoRA healing dirigido de rango `r=8`, 50 pasos y `lr=2e-4` con un presupuesto de 45 segundos. En este checkpoint la reduccion fisica es de solo 0,976x (-2,42 % de parametros), por debajo del umbral de 1,10x, y los resultados de las cuatro configuraciones de rango son identicos (76,03 % zero-shot y 76,03 % healed), por lo que el LoRA healing no llega a modificar la evaluacion. El repo no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el ajuste se limita a la tarea supervisionada de SST-2.

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo/negativo) en ingles sobre un maximo de dos etiquetas (`0=Negative`, `1=Positive`).
- Generacion de logits por secuencia, apta para extraer probabilidades y aplicar umbrales personalizados.
- Inferencia supervisada de una sola pasada; no dispone de modo de razonamiento ni de generacion autoregresiva.
- Sin soporte de tool calling ni function calling.
- Sin capacidad agentica ni de razonamiento multi-paso.
- Multilingue limitado: el tokenizador es `bert-base-uncased` (vocabulario WordPiece en ingles), por lo que el rendimiento fuera del ingles no esta garantizado.
- No dispone de capacidades de vision, audio ni modo thinking.

## Casos de uso

- Clasificacion de resenas y comentarios en ingles: el modelo devuelve dos logits que permiten etiquetar criticas de producto o resenas como positivas o negativas, integrable en un pipeline de analisis de opinion por lotes.
- Filtrado de feedback en formularios: uso como clasificador rapido de primera linea para enrutar mensajes de clientes segun polaridad antes de pasarlos a un modelo mayor.
- Monitorizacion de menciones en redes sociales: procesado de volumen alto de frases cortas en ingles con un coste computacional minimo gracias a sus 112 millones de parametros.
- Benchmark de tecnicas de compresion: reproduccion de la evaluacion Pareto sobre SST-2 para comparar el efecto de la cuantizacion consciente de activaciones frente a otros metodos del registro `COMPRESSOR_REGISTRY`.
- Docencia e investigacion sobre cuantizacion: ejemplo ejecutable de reconstruccion de topologia comprimida con `compress_model` y carga de pesos con `strict=False`, util para estudiar la degradacion por compresion.
- Clasificacion en entornos sin GPU dedicada: al caber en CPU y en GPUs de gama media, sirve para prototipos de clasificacion de sentimiento en local.
- Base para LoRA healing experimental: punto de partida para aplicar adaptadores de recuperacion sobre un checkpoint ya comprimido y medir la recuperacion de accuracy.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset / Split | Valor |
|---|---|---|
| GLUE SST-2 Validation Accuracy | `nyu-mll/glue`, config `sst2`, split `validation` (872 muestras) | 76,03 |
| Teacher Baseline SST-2 Accuracy | GLUE SST-2 | 91,63 |
| Parity Delta frente al profesor | GLUE SST-2 | -15,60 |

Evaluacion multi-rango reportada por el autor:

| Rank (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy healed | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 0,98x | 112.137.986 (-2,4 %) | 76,03 % | 76,03 % | -15,60 % |
| 128 | 0,98x | 112.137.986 (-2,4 %) | 76,03 % | 76,03 % | -15,60 % |
| 64 | 0,98x | 112.137.986 (-2,4 %) | 76,03 % | 76,03 % | -15,60 % |
| 32 (checkpoint publicado) | 0,98x | 112.137.986 (-2,4 %) | 76,03 % | 76,03 % | -15,60 % |

No hay resultados publicados de MMLU, HumanEval ni GSM8K: el modelo es un clasificador especifico de SST-2 y no se ha evaluado en esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 112 millones de parametros en precision de 32 bits el checkpoint ronda los 448 MB, y el archivo de pesos serializado ocupa 214,0 MB, por lo que la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer es suficiente; el autor realizo la evaluacion en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validacion de SST-2.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas (GTX 1650, RTX 3050, RTX 4090) y tambien en CPU.
- Opciones de despliegue: no hay rutas oficiales para vLLM, llama.cpp, Ollama o TGI, ya que el checkpoint no usa formatos GGUF ni safetensors. La carga oficial se realiza con `transformers` (`BertForSequenceClassification`) mas la libreria NeuralOps (`compress_model` y `load_surgeried_model`).
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El unico dato temporal es el presupuesto de 45 segundos del LoRA healing en la RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/bert-comp-faq-quantizer-sst2` | 112.137.986 (comprimido) | no disponible | 76,03 % (validacion) | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` (profesor segun la card) | 109.483.778 | no disponible | 91,63 % (referencia del autor) | Apache 2.0 (modelo base de Google) | Hugging Face, `transformers` |
| `textattack/bert-base-uncased-SST-2` | ~110 millones | 512 tokens (estandar BERT) | no disponible en la informacion proporcionada | Apache 2.0 (modelo base) | Hugging Face, `transformers` |

La comparativa muestra el compromiso principal: el checkpoint comprimido ocupa un 2,4 % menos de parametros y requiere una reconstruccion especifica con NeuralOps, a cambio de una caida de 15,60 puntos de accuracy respecto al profesor reportado. Los modelos BERT ajustados a SST-2 con `transformers` estandar son mas faciles de desplegar y conservan mayor precision.

## Limitaciones y advertencias

- Precision muy inferior a la del modelo profesor: 76,03 % frente a 91,63 %, una perdida de paridad de -15,60 puntos. No es apto para produccion sensible a la calidad de clasificacion.
- La ganancia de compresion es marginal (0,976x, -2,42 % de parametros) y no cumple el umbral de 1,10x que activaria el LoRA healing; en la practica no hay beneficio claro de tamano frente al coste de precision.
- Los resultados son declarados por el autor y figuran con `verified: false` en el `model-index`.
- Solo ingles: el tokenizador `bert-base-uncased` esta orientado a texto en ingles.
- Riesgo de alucinacion bajo como clasificador, pero sesgos de dominio y de genero/raza propios de BERT-base sin filtrar pueden persistir en las etiquetas.
- No se documenta el numero de tokens de entrenamiento ni el proceso de ajuste, lo que dificulta la reproducibilidad.
- La carga requiere reconstruir la topologia comprimida con `compress_model` antes de aplicar el state dict con `strict=False`; cargar el checkpoint directamente con `transformers` no reproduce el comportamiento.
- Dependencia de la libreria NeuralOps, cuyo codigo y mantenimiento estan fuera de los ecosistemas estandar de despliegue.
- Licencia MIT en el modelo, con enlace a la licencia del repositorio NeuralOps en GitHub; el uso comercial esta permitido, pero conviene verificar los terminos del modelo base `google-bert/bert-base-uncased` (Apache 2.0).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tahamajs/bert-comp-faq-quantizer-sst2
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/faq_quantizer.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset: https://huggingface.co/datasets/nyu-mll/glue
