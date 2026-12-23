# tahamajs/bert-comp-svd-llm-compressor-sst2

## Resumen

`bert-comp-svd-llm-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109,48 M de parametros, 12 capas, dimension oculta 768) afinado en GLUE SST-2 y posteriormente comprimido mediante la tecnica SVD-LLM con recuperacion LoRA. Lo publica el autor tahamajs dentro del proyecto NeuralOps, una libreria de compresion de modelos que agrupa compresores bajo el registro `COMPRESSOR_REGISTRY`. El checkpoint serializado corresponde al rango k=32, que reduce el modelo a 32,59 M de parametros (una reduccion del 70,24 % y una ratio de compresion fisica de 3,36x).

El interes practico del modelo no esta en su precision absoluta, sino en que sirve como caso de estudio reproducible de compresion agresiva por descomposicion en valores singulares con calibracion mediante blanqueado de activaciones (Cholesky) y ajuste fino secuencial con adaptadores LoRA de rango 8. La model card documenta una evaluacion Pareto sobre los rangos k=256, 128, 64 y 32, lo que permite comparar el compromiso entre ratio de compresion y exactitud en SST-2.

La exactitud final declarada en el split de validacion de GLUE SST-2 es del 68,81 %, frente al 91,63 % del modelo profesor sin comprimir, es decir, una perdida de 22,82 puntos porcentuales. El modelo se distribuye con licencia MIT y pesos en formato `pytorch_model.bin`, con un tamano de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional), base de `google-bert/bert-base-uncased` con compresion SVD-LLM y recuperacion LoRA |
| Parametros totales | 32.585.474 en el checkpoint comprimido (base original: 109.483.778) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (estandar de BERT-base; no se indica otro valor en la model card) |
| Tipos de cuantizacion | No disponible; el checkpoint se publica en punto flotante estandar (`pytorch_model.bin`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch), mas `config.json`, `compression_summary.json` y activos de tokenizador de `bert-base-uncased` |
| Libreria | `neuralops` |
| Pipeline | `text-classification` |
| Tamano del repositorio | 0,1 GB |
| Compresor | `svd_llm_compressor` (clase `SVDLLMCompressor`, familia `low_rank`) |
| Rango de compresion (k) | 32 |
| Ratio de compresion | 3,36x (70,24 % de reduccion de parametros) |
| LoRA healing | Aplicado (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y dimension 768 con 109,48 M de parametros, afinado para clasificacion de sentimiento binaria (2 etiquetas) sobre GLUE SST-2. Sobre ese punto de partida se aplica el compresor `svd_llm_compressor`, implementado en `neuralops/compression/low_rank/svd_llm_compressor.py`, que sigue la tecnica SVD-LLM presentada en ICLR 2025. La tecnica descompone las matrices de peso en factores de bajo rango, usando blanqueado de activaciones basado en Cholesky para preservar las direcciones mas relevantes de la representacion, y ratios de parametros de rango fijo.

Tras la compresion, NeuralOps aplica una recuperacion LoRA cuando la exactitud zero-shot cae mas de 2,0 puntos porcentuales junto con una reduccion superior a 1,10x. En el rango k=32 la exactitud zero-shot fue del 50,00 % (equivalente a azar en clasificacion binaria) y el ajuste LoRA la elevo hasta el 68,81 %. El ajuste se realizo con adaptadores de rango 8, 50 pasos, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. La evaluacion Pareto se ejecuto fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de SST-2 (872 muestras). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion de texto binaria de sentimiento (positivo/negativo) para resenas en ingles, tarea para la que fue afinado y comprimido.
- Generacion de representaciones contextuales de texto mediante el encoder BERT subyacente, aprovechables como extractor de caracteristicas.
- Procesamiento de entradas de hasta 512 tokens con el tokenizador WordPiece de `bert-base-uncased`.
- No dispone de modo de razonamiento explicito, tool calling, capacidades de agente, vision, audio ni generacion de texto libre: es un modelo encoder de clasificacion.
- Capacidad multilingue limitada al ingles, ya que el vocabulario de `bert-base-uncased` es en ingles.

## Casos de uso

- Clasificacion de resenas de producto en ingles a gran escala: el modelo ocupa solo 32,59 M de parametros, por lo que puede desplegarse en CPU o GPU de gama baja para puntuar lotes de resenas en pipelines de analisis de opinion.
- Filtrado de comentarios en foros o plataformas de contenido: la ventana de 512 tokens permite clasificar comentarios completos en una sola pasada y descartar o priorizar segun polaridad.
- Monitorizacion de sentimiento en redes sociales: su baja huella de memoria (62,3 MB de pesos) lo hace apto para despliegues en contenedores pequenos o en el borde con throughput alto.
- Investigacion sobre compresion de modelos: sirve como referencia reproducible para comparar tecnicas de compresion (SVD-LLM con y sin LoRA healing) frente al profesor original en SST-2.
- Docencia y experimentacion: el repositorio incluye `compression_summary.json` con telemetria de los rangos 256, 128, 64 y 32, util para estudiar el compromiso entre ratio de compresion y exactitud.
- Clasificacion previa en pipelines de moderacion o triaje: como primera etapa barata que descarta contenido claramente positivo o negativo antes de pasar a un modelo mayor.
- Evaluacion comparativa de despliegue: permite medir latencia y memoria en RTX 3090 u otras GPUs frente al BERT-base sin comprimir, dado que la model card reporta la evaluacion fisica en esa GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente) sobre GLUE SST-2, split de validacion (872 muestras):

| Modelo / rango | Ratio fisico | Parametros comprimidos | Exactitud zero-shot | Exactitud tras LoRA | Diferencia vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| BERT-base profesor (sin comprimir) | 1,00x | 109.483.778 | 91,63 % | — | 0,00 % |
| k=256 | 1,56x | 70.260.482 (-35,8 %) | 59,52 % | 53,56 % | -38,07 % |
| k=128 | 2,25x | 48.731.906 (-55,5 %) | 52,41 % | 50,92 % | -40,71 % |
| k=64 | 2,88x | 37.967.618 (-65,3 %) | 51,38 % | 50,92 % | -40,71 % |
| k=32 (checkpoint publicado) | 3,36x | 32.585.474 (-70,2 %) | 50,00 % | 68,81 % | -22,82 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en punto flotante de 32 bits (32,59 M de parametros, ~130 MB de pesos) y del orden de 62,3 MB en el artefacto serializado; el pico real depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; la evaluacion del autor se realizo en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo cabe sobradamente en tarjetas de 4 GB o menos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La model card proporciona dos rutas: reconstruccion manual con `transformers` (`BertForSequenceClassification`) mas `neuralops.core.compression_pipeline.compress_model`, y carga directa con `neuralops.hub.load_surgeried_model`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor menciona un presupuesto de 45 segundos para el ajuste LoRA, pero no reporta latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-svd-llm-compressor-sst2` (k=32) | 32,59 M | 512 tokens | 68,81 % | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` (profesor, afinado en SST-2) | 109,48 M | 512 tokens | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face, `transformers` |
| BERT-base comprimido con otros metodos (poda, cuantizacion) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados de otros modelos comparables de la misma categoria (BERT comprimido) para una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- La exactitud final (68,81 %) esta 22,82 puntos porcentuales por debajo del profesor (91,63 %), por lo que el modelo no es adecuado para aplicaciones donde la precision de sentimiento sea critica.
- En los rangos k=256, 128 y 64 el ajuste LoRA empeora la exactitud zero-shot segun la propia tabla del autor (por ejemplo, de 59,52 % a 53,56 % en k=256), lo que indica que el procedimiento de recuperacion no es monotono ni estable en todos los rangos.
- Solo soporta ingles y clasificacion binaria de sentimiento; no es un modelo generativo ni multilingue.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluacion independiente.
- La licencia MIT aplica al codigo de NeuralOps y al checkpoint, pero el modelo base `google-bert/bert-base-uncased` tiene su propia licencia (Apache 2.0) que debe respetarse al redistribuir.
- El checkpoint usa un formato propietario de la libreria `neuralops` (`pytorch_model.bin` con factores de bajo rango y adaptadores LoRA integrados): no es cargable directamente con `transformers` sin reconstruir primero la topologia comprimida con `compress_model` y cargar con `strict=False`.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas por la degradacion de exactitud y por sesgos heredados del corpus de resenas de SST-2.
- No se documentan sesgos especificos ni evaluaciones de robustez o calibracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-svd-llm-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/svd_llm_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE (SST-2): https://huggingface.co/datasets/nyu-mll/glue
