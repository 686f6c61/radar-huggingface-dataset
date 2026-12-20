# tahamajs/qwen-2.5-0.5b-qcqa-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-qcqa-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs / Hoosha AI) ha sustituido quirúrgicamente los bloques de atencion del decodificador por el operador `QCQAAttention` (Quality and Capacity-Aware Grouped Query Attention), perteneciente al registro `ATTENTION_REGISTRY` de la libreria NeuralOps. El modelo conserva la arquitectura base de Qwen2.5-0.5B (transformer causal con GQA, 14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) pero reemplaza 18 de sus 24 capas de atencion por atencion subcuadratica hibrida, manteniendo 6 capas de atencion cuadratica completa como anclas.

El objetivo del proyecto es doble: por un lado, validar que un operador de atencion subcuadratico puede injertarse en un modelo preentrenado sin destruir su calidad linguistica; por otro, demostrar que una destilacion de conocimiento en dos etapas puede recuperar la perplexidad tras la cirugia. El resultado publicado es una perplexidad de 25,35 en el split de validacion de WikiText-2, frente a 139,14 inmediatamente despues de la sustitucion de capas (antes de la destilacion).

Es relevante ahora porque forma parte de una tendencia creciente de investigacion en atencion eficiente (subquadratic attention) aplicada sobre modelos ya entrenados, en lugar de reentrenar desde cero. No obstante, se trata de un artefacto de investigacion con un caso de uso muy acotado (evaluacion de perplexidad en ingles), no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5) con atencion hibrida `qcqa_attention` en 18/24 capas y atencion cuadratica completa en 6/24 (patron `hybrid_3_1`) |
| Parametros totales | No disponible de forma explicita; el modelo base Qwen2.5-0.5B tiene ~0,49B parametros y el checkpoint de atencion pesa 161,51 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento de destilacion uso `seq_len=512`; el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (pesos en FP16/safetensors) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (161,51 MB), `config.json`, `tokenizer.json`, `training_metrics.json` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia" de atencion mediante `QwenAttentionAdapter`: se sustituyen 18 de las 24 capas de atencion por el operador `QCQAAttention`, que soporta atencion causal, bidireccional, cross-attention, GQA nativo y RoPE. Las capas preservadas como anclas cuadraticas son los indices 3, 7, 11, 15, 19 y 23, lo que da un patron intercalado 3:1. El adaptador gestiona la proyeccion de 14 cabezas de consulta y 2 cabezas KV con una expansion automatica de 7x cuando es necesario, y respeta el contrato de salida con una unica proyeccion `o_proj`.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`). La etapa 1 (alineamiento con backbone congelado) ejecuto 130 pasos en 54,5 segundos, con `lm_head` desactivado y perdida MSE y coseno por capa (peso 0,25). La etapa 2 (destilacion de representaciones multicapa) ejecuto 298 pasos en 125,5 segundos con el mismo tipo de perdida (peso 0,50). En total, 428 pasos y 180,2 segundos de optimizacion con `seq_len=512`, `grad_accum=4` y `topk=64`. El pico de VRAM fue de 15.970 MB en FP16 con parametros maestros en FP32. La perplexidad paso de 139,14 (linea base post-cirugia) a 25,35 tras la destilacion, una mejora de 113,79 puntos.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Modelado de lenguaje causal con perplexidad medida en WikiText-2 (25,35).
- Atencion hibrida subcuadratica en 18 capas, con soporte nativo de GQA y RoPE.
- Soporte de atencion bidireccional y cross-attention a nivel de operador (aunque el uso principal es causal).
- No se declaran capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Evaluacion de operadores de atencion eficiente: el checkpoint sirve como referencia para medir el impacto de sustituir atencion cuadratica por subcuadratica en un transformer preentrenado, comparando la perplexidad pre y post cirugia.
- Investigacion en destilacion de conocimiento: el pipeline de dos etapas (alineamiento con backbone congelado y destilacion multicapa) es reproducible y sirve como plantilla para otros modelos del registro `ATTENTION_REGISTRY`.
- Experimentos de cirugia modular: el adaptador `QwenAttentionAdapter` permite probar patrones hibridos alternativos (por ejemplo, 2:1 o 4:1) sobre el mismo modelo base y comparar resultados.
- Benchmark de perplexidad en WikiText-2: util como linea base en estudios comparativos de atencion subcuadratica, dado que el autor publica telemetria detallada de cada etapa.
- Prototipado de inferencia con la API `neuralops.hub.load_surgeried_model`, que carga modelo y tokenizador en una linea para pruebas rapidas.
- Docencia y divulgacion tecnica: el repositorio ilustra de forma concreta como se injerta un operador de atencion nuevo en un modelo existente sin reentrenar desde cero.

## Benchmarks y rendimiento

| Modelo | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| qwen-2.5-0.5b-qcqa-attention-wikitext2 | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | Perplexity | 25,35 |
| qwen-2.5-0.5b-qcqa-attention-wikitext2 (post-cirugia, pre-destilacion) | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | Perplexity | 139,14 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los valores de perplexidad son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de atencion pesa 161,51 MB en FP16; sumado al modelo base Qwen2.5-0.5B (~1 GB en FP16), la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- VRAM de entrenamiento: el pico registrado durante la destilacion fue de 15.970 MB en FP16 con parametros maestros en FP32, lo que requiere una GPU de 16 GB o superior (RTX 4090, A100 40GB, H100).
- GPU recomendadas para entrenamiento: RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB).
- GPU consumer: si cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs integradas con 4-8 GB para inferencia.
- Opciones de despliegue: la model card documenta carga via `neuralops.hub.load_surgeried_model` y via `transformers` + `safetensors` con `apply_qwen_attention_surgery`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el operador `qcqa_attention` es personalizado y requiere la libreria NeuralOps.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-qcqa-attention-wikitext2 | ~0,49B | No disponible | 25,35 | MIT | Hugging Face (76 descargas) |
| Qwen/Qwen2.5-0.5B (base) | ~0,49B | 32.768 tokens | No disponible en la informacion | Apache 2.0 (segun el modelo base) | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,49B | 32.768 tokens | No disponible en la informacion | Apache 2.0 (segun el modelo base) | Hugging Face |

La comparativa se limita al modelo base y su variante instruct porque no se dispone de datos de perplexidad de esos modelos en la informacion proporcionada. El checkpoint destilado no es directamente comparable en capacidades genericas: es un artefacto de investigacion centrado en validar el operador `qcqa_attention`, no un modelo instruct o chat.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado para produccion ni para tareas genericas de generacion de texto; su unico benchmark publicado es perplexidad en WikiText-2.
- Entrenado exclusivamente en ingles y sobre un unico dataset (WikiText-2), lo que limita su generalizacion a otros dominios o idiomas.
- Riesgo de alucinacion alto: la destilacion se hizo sobre un corpus enciclopedico pequeno y no se aplico RLHF ni DPO.
- Requiere la libreria NeuralOps y el adaptador `QwenAttentionAdapter` para cargar los pesos; no es compatible con pipelines estandar de `transformers` sin aplicar la cirugia de atencion.
- El operador `qcqa_attention` es personalizado, por lo que no funciona con kernels de atencion estandar (FlashAttention, SDPA) ni con motores de inferencia habituales como vLLM, llama.cpp u Ollama.
- La licencia MIT del checkpoint no exime de respetar la licencia del modelo base Qwen2.5-0.5B (Apache 2.0 segun la informacion del modelo base), que puede imponer condiciones adicionales.
- Los resultados de perplexidad estan marcados como no verificados en el model-index.
- La longitud de contexto efectiva tras la cirugia no esta documentada; el entrenamiento de destilacion uso `seq_len=512`, por lo que el rendimiento en contextos largos es incierto.
- El repositorio tiene 0 likes y 76 descargas, lo que indica un uso muy limitado y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-qcqa-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
