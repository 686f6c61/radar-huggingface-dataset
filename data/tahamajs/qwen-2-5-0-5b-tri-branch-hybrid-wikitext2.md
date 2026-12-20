# tahamajs/qwen-2.5-0.5b-tri-branch-hybrid-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-tri-branch-hybrid-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Mohammad Taha Majlesi / Hoosha AI) ha sustituido quirurgicamente los bloques de atencion del decodificador por un operador propio denominado `TriBranchHybridAttention` (clave de registro `tri_branch_hybrid`), perteneciente al proyecto NeuralOps "Attention Zoo". El objetivo no es ofrecer un modelo de proposito general mejorado, sino validar que una atencion hibrida subcuadratica puede injertarse en una arquitectura Qwen2.5 existente y recuperar calidad tras un proceso de destilacion de conocimiento en dos etapas.

El checkpoint se entrena sobre WikiText-2 (`Salesforce/wikitext`, split `wikitext-2-raw-v1`) y alcanza una perplejidad de validacion de 221,30, partiendo de una linea base post-cirugia de 43.434,69. Se distribuye unicamente como pesos de atencion (`attention_weights.safetensors`, 87,05 MB) que deben cargarse sobre el modelo base Qwen2.5-0.5B aplicando antes la cirugia de atencion mediante el codigo de NeuralOps. La licencia es MIT y el unico idioma declarado es el ingles.

Su relevancia es fundamentalmente de investigacion: sirve como referencia reproducible de una tecnica de "attention surgery" combinada con destilacion por capas, y como banco de pruebas para estudiar el equilibrio entre coste computacional subcuadratico y degradacion de perplejidad en modelos pequenos (0,5B parametros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen2.5-0.5B con atencion hibrida `tri_branch_hybrid` (patron `hybrid_3_1`: 18/24 capas sustituidas, 6/24 capas cuadraticas ancla en indices [3, 7, 11, 15, 19, 23]) |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; no se declara recuento exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente FP16) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 87,05 MB) mas `config.json` (2,2 KB) y `tokenizer.json` (10,89 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) y aplica una cirugia de atencion con patron `hybrid_3_1`: 18 de las 24 capas del decodificador se reemplazan por `TriBranchHybridAttention` mediante el adaptador `QwenAttentionAdapter`, que expande las cabezas KV 7x cuando es necesario y respeta el contrato de proyeccion de salida unica (`o_proj`). Las 6 capas restantes conservan atencion cuadratica completa como anclas. El modulo declara soporte para atencion causal, bidireccional, cross-attention, GQA nativo y RoPE, y se describe como operador de atencion subcuadratico personalizado.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre WikiText-2. La etapa 1 (alineacion con backbone congelado) ejecuta 97 pasos (54,5 s) con `lm_head` puenteado y perdida de MSE y coseno entre estados ocultos por capa, con peso 0,25. La etapa 2 (destilacion de representaciones multicapa) ejecuta 222 pasos (125,3 s) con peso 0,50. En total, 319 pasos en 180,3 s con `seq_len=512`, `grad_accum=4` y `topk=64`, usando autocast FP16 y parametros maestros FP32 del estudiante, con un pico de VRAM de 21.640 MB. La perplejidad causal pasa de 43.434,69 (linea base cero-shot tras la cirugia) a 221,30 tras la destilacion.

## Capacidades

- Generacion de texto autoregresiva causal en ingles, heredada de la arquitectura Qwen2.5-0.5B.
- Soporte de atencion causal y bidireccional a nivel de modulo, segun la ficha del operador.
- Soporte de cross-attention y GQA nativo en el operador `TriBranchHybridAttention`.
- Soporte de RoPE (rotary position embeddings) segun la ficha del modulo.
- No se declara soporte de tool calling, function calling ni de agentes multi-paso en la informacion proporcionada.
- No se declara modo thinking, vision, audio ni capacidades multimodales.
- Capacidad multilingue: solo ingles declarado.

## Casos de uso

- Investigacion de atencion subcuadratica: el checkpoint permite medir el coste en perplejidad de sustituir 18 de 24 capas de atencion cuadratica por un operador hibrido, usando WikiText-2 como referencia reproducible.
- Reproduccion de experimentos de "attention surgery": al publicarse solo los pesos de atencion, el flujo de carga (aplicar `apply_qwen_attention_surgery` sobre Qwen2.5-0.5B y cargar el safetensors) permite replicar exactamente el injerto en un entorno de laboratorio.
- Validacion de tecnicas de destilacion por capas: las metricas de las dos etapas (97 y 222 pasos, con pesos de MSE/coseno 0,25 y 0,50) sirven como linea base para comparar otras estrategias de recuperacion tras cirugia.
- Prototipado de modelos ligeros en ingles: con 0,5B parametros y pesos de atencion de 87 MB, es viable para pruebas de generacion de texto en entornos con recursos muy limitados, siempre que se asuma la perplejidad elevada.
- Benchmark de eficiencia de atencion: el patron `hybrid_3_1` (3 capas hibridas por cada capa cuadratica ancla) permite estudiar el compromiso entre coste de atencion y calidad en modelos pequenos.
- Docencia y formacion: ejemplo practico de adaptador de atencion (`QwenAttentionAdapter`), contrato de proyeccion de salida unica y carga de pesos parciales con `strict=False`.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| WikiText-2 (`wikitext-2-raw-v1`, validation) | Perplejidad | 221,30 |

Telemetria adicional del proceso de destilacion, segun la model card:

| Etapa | Valor |
|---|---|
| Perplejidad causal pre-KD (Stage 0, cero-shot post-cirugia) | 43.434,69 |
| Perplejidad causal post-KD | 221,30 |
| Delta de perplejidad | -43.213,38 |
| Stage 1 (alineacion con backbone congelado) | 97 pasos, 54,5 s |
| Stage 2 (destilacion de representaciones multicapa) | 222 pasos, 125,3 s |
| Pasos y tiempo totales | 319 pasos, 180,3 s |
| VRAM pico en GPU | 21.640 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,5B parametros en FP16 el modelo base ronda 1 GB de pesos, mas overhead de activaciones y cache KV.
- VRAM observada en entrenamiento (destilacion): 21.640 MB en FP16 con parametros maestros FP32, lo que indica que el proceso de destilacion requiere una GPU de gama alta (A100/H100 o similar).
- GPU recomendadas para inferencia: cualquier GPU consumer con al menos 2-4 GB de VRAM deberia poder ejecutar el modelo base de 0,5B en FP16; no se especifican modelos concretos en la informacion.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque el dato no esta confirmado en la ficha.
- Opciones de despliegue: el flujo documentado usa `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) junto con el codigo de NeuralOps (`apply_qwen_attention_surgery`) y la API `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al no publicarse pesos en GGUF, la cuantizacion y el despliegue en llama.cpp no estan soportados de forma nativa segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-tri-branch-hybrid-wikitext2` | 0,5B | no disponible | 221,30 | MIT | Hugging Face (solo pesos de atencion) |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 0,5B | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| Otros checkpoints de NeuralOps Attention Zoo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de perplejidad del modelo base Qwen2.5-0.5B en WikiText-2 dentro de la informacion proporcionada, por lo que no es posible cuantificar la degradacion exacta frente al original. Tampoco se han identificado en la informacion otros modelos comparables de la misma categoria (checkpoints con atencion hibrida subcuadratica injertada).

## Limitaciones y advertencias

- Perplejidad muy elevada (221,30 en WikiText-2), lo que sugiere una calidad de generacion notablemente inferior a la del modelo base Qwen2.5-0.5B original; no es adecuado para produccion sin una evaluacion adicional.
- El checkpoint no contiene pesos completos: solo se publican los pesos de atencion (`attention_weights.safetensors`). Es obligatorio aplicar la cirugia con el codigo de NeuralOps y cargar sobre Qwen2.5-0.5B; sin ese paso el modelo no funciona.
- Dependencia de la libreria `neuralops` y de scripts externos (`scripts.benchmarks.qwen_zoo_train_mix`), lo que anade riesgo de mantenimiento y de compatibilidad de versiones.
- Solo ingles declarado; no hay soporte multilingue confirmado.
- El entrenamiento se realizo con `seq_len=512` y sobre WikiText-2, por lo que el comportamiento en contextos largos o dominios distintos no esta validado.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de seguridad, sesgo ni alineacion; el proceso de destilacion no incluye RLHF ni DPO segun la informacion.
- La metrica de perplejidad esta marcada como `verified: false` en el `model-index`; los resultados son declarados por el autor.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado.
- Repositorio con 77 descargas y 0 likes; comunidad muy reducida y soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-tri-branch-hybrid-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
