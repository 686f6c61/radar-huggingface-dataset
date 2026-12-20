# tahamajs/qwen-2.5-0.5b-landmark-local-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-landmark-local-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs, dentro del proyecto NeuralOps / Hoosha AI) ha sustituido quirurgicamente los bloques de atencion del decoder por el operador `landmark_local_attention` (LEKAv2: Linear-time Efficient Kernel Attention with Landmark Distillation), una atencion subcuadratica de coste lineal. El modelo mantiene el tokenizador, el `lm_head` y la configuracion base de Qwen2.5-0.5B, pero reemplaza 18 de las 24 capas de atencion por el nuevo operador y conserva 6 capas de atencion cuadratica completa como anclas.

El checkpoint se ha recuperado mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), partiendo de una perplejidad post-cirugia de 49 261,89 y llegando a 242,57 en validacion tras 294 pasos de optimizacion (180,6 s). Es relevante como pieza de investigacion sobre atencion subcuadratica aplicada a modelos ya entrenados, no como modelo de produccion: la perplejidad final sigue siendo muy superior a la del Qwen2.5-0.5B original y el entrenamiento se limita a un unico dataset en ingles.

La licencia es MIT y el repositorio ocupa 1,1 GB. El modelo esta pensado para experimentacion con la libreria `neuralops` y el registro de mecanismos de atencion del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida: 18/24 capas con `landmark_local_attention` (LEKAv2) y 6/24 capas con atencion cuadratica completa |
| Parametros totales | 0,5 B (heredados de Qwen2.5-0.5B; `hidden_size=896`, 14 cabezas de query, 2 cabezas KV, `head_dim=64`, 24 capas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`; el contexto nativo de Qwen2.5-0.5B no se declara en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en FP16/BF16; no se publican versiones GGUF ni cuantizaciones) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (920,90 MB) y `attention_weights.safetensors` (73,14 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia" de atencion con patron `hybrid_3_1`: de las 24 capas del decoder, 18 se transplantan con el operador `landmark_local_attention` mediante el `QwenAttentionAdapter` (que gestiona la expansion 14:2 de cabezas GQA y el contrato de proyeccion `o_proj` unica) y 6 se mantienen como anclas cuadraticas en los indices `[3, 7, 11, 15, 19, 23]`. El operador declara soporte para atencion causal, bidireccional, cross-attention y GQA nativo; el soporte de RoPE aparece como "N/A" en la tabla de capacidades del modulo.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre WikiText-2. La etapa 0 (post-cirugia, sin entrenar) arroja una perplejidad causal de 49 261,89. La etapa 1 (alineamiento con backbone congelado, `lm_head` bypassado, MSE y coseno por capa con peso 0,25) dura 89 pasos (54,2 s). La etapa 2 (destilacion de representaciones multicapa, MSE y coseno con peso 0,50) dura 205 pasos (126,0 s). En total, 294 pasos y 180,6 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 21 885 MB en autocast FP16 y parametros maestros en FP32. El resultado final es una perplejidad de validacion de 242,57 (delta de -49 019,32).

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`, etiqueta `conversational`).
- Atencion causal con coste lineal en las 18 capas transplantadas, mas 6 capas de atencion cuadratica completa como anclas.
- Soporte declarado del operador para atencion bidireccional y cross-attention (a nivel de modulo, no necesariamente expuesto en el pipeline de generacion).
- Soporte nativo de GQA en el adaptador de Qwen.
- No se declaran capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como referencia reproducible de como transplantar un operador de atencion lineal en un transformer preentrenado y medir la recuperacion de perplejidad con destilacion en dos etapas.
- Experimentos de cirugia de atencion en la libreria NeuralOps: permite validar el `QwenAttentionAdapter`, el patron `hybrid_3_1` y el contrato de `o_proj` unica sobre un modelo pequeno de 0,5 B.
- Benchmarking de operadores de atencion: util para comparar `landmark_local_attention` frente a atencion cuadratica completa en WikiText-2 con una metrica estandar (perplejidad de validacion).
- Docencia y prototipado de destilacion de conocimiento: el telemetraje de las dos etapas (pasos, tiempos, delta de perplejidad) es un ejemplo concreto de pipeline KD sobre un modelo pequeno.
- Pruebas de infraestructura de inferencia con modelos de 0,5 B: el checkpoint cabe en GPUs de consumo y sirve para validar pipelines de carga con `neuralops.hub.load_surgeried_model`.
- Baseline negativo controlado: al tener una perplejidad muy superior a la del Qwen2.5-0.5B original, puede usarse como referencia de "modelo degradado" en estudios de sensibilidad a la atencion.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Perplejidad (causal LM) | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | 242,57 |

Telemetria de destilacion reportada por el autor:

| Etapa | Metrica | Valor |
|---|---|---|
| Stage 0 (post-cirugia) | Perplejidad causal | 49 261,89 |
| Post-KD | Perplejidad de validacion | 242,57 |
| Delta | Reduccion de perplejidad | -49 019,32 |
| Stage 1 | Pasos / tiempo | 89 / 54,2 s |
| Stage 2 | Pasos / tiempo | 205 / 126,0 s |
| Total | Pasos / tiempo | 294 / 180,6 s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, los pesos ocupan aproximadamente 1 GB (`pytorch_model.bin` 920,90 MB + `attention_weights.safetensors` 73,14 MB); con activaciones y cache KV para contextos cortos, el consumo realista es de 1,5-2,5 GB.
- El pico de VRAM durante el entrenamiento reportado por el autor fue de 21 885 MB (FP16 autocast con parametros maestros FP32), lo que indica que el reentrenamiento requiere una GPU de 24 GB o superior.
- GPU recomendadas para inferencia: cualquier GPU consumer con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090); para entrenamiento, A100/H100 o RTX 4090 con 24 GB.
- Cabe en GPU consumer: si, en cualquier tarjeta con al menos 4 GB de VRAM.
- Opciones de despliegue: la model card documenta `neuralops.hub.load_surgeried_model` y el flujo con `transformers` + `apply_qwen_attention_surgery`. No se publican instrucciones para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF.
- Latencia y throughput: no disponibles. El operador de atencion es de coste lineal en las 18 capas transplantadas, pero no se reportan mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-landmark-local-attention-wikitext2` | 0,5 B | no disponible | 242,57 (validation) | MIT | Hugging Face (78 descargas) |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 0,5 B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| Otros modelos de 0,5 B con atencion subcuadratica | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada: no se declaran perplejidades de referencia del Qwen2.5-0.5B original ni de otros checkpoints del Attention Zoo de NeuralOps. El dato clave es que el modelo parte de una perplejidad post-cirugia de 49 261,89 y la reduce a 242,57 tras destilacion, sin que se reporte la perplejidad del modelo base sin cirugia.

## Limitaciones y advertencias

- Perplejidad muy alta: 242,57 en WikiText-2 es un valor elevado para un modelo de 0,5 B; el checkpoint no es apto para generacion de texto de calidad en produccion.
- Entrenamiento limitado a WikiText-2 en ingles: no hay evidencia de generalizacion a otros dominios ni a otros idiomas.
- Idiomas: la model card declara unicamente ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se han evaluado tasas de alucinacion ni comportamiento en tareas de facto; el modelo no ha pasado por RLHF/DPO segun la informacion disponible.
- Dependencia de la libreria `neuralops`: la carga requiere el adaptador `QwenAttentionAdapter` y el flujo de cirugia de atencion; no hay pesos GGUF ni rutas de despliegue estandar (vLLM, llama.cpp, Ollama).
- Contexto de entrenamiento corto (`seq_len=512`): no se declara el contexto efectivo maximo tras la cirugia.
- Soporte de RoPE marcado como "N/A" en la tabla de capacidades del modulo: conviene verificar el comportamiento posicional antes de usar secuencias largas.
- Licencia MIT: permite uso comercial, pero el checkpoint hereda las condiciones del modelo base Qwen2.5-0.5B, cuya licencia no se detalla en la informacion proporcionada.
- Datos de benchmarks no verificados (`verified: false` en el `model-index`): la perplejidad de 242,57 es un dato declarado por el autor.
- Repositorio con 78 descargas y 0 likes: ecosistema muy reducido, sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-landmark-local-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Enlace de citacion en la model card (apunta a un repositorio distinto del ficha): https://huggingface.co/Hooshaai/qwen-2.5-0.5b-landmark-local-attention-wikitext2
