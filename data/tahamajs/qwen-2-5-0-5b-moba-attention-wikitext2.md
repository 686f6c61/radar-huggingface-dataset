# tahamajs/qwen-2.5-0.5b-moba-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-moba-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs, vinculado a Hoosha AI) ha sustituido quirurgicamente parte de los bloques de atencion del decoder por el operador `moba_attention` (Mixture of Block Attention, atencion subcuadratica por bloques) del registro `ATTENTION_REGISTRY` de NeuralOps, y ha recuperado el rendimiento mediante destilacion de conocimiento en dos etapas sobre WikiText-2.

El modelo conserva la arquitectura base de Qwen2.5-0.5B (transformer causal con GQA, 24 capas, 14 cabezas de consulta y 2 cabezas KV, `head_dim=64`, `hidden_size=896`) pero aplica un patron hibrido 3:1: 18 de las 24 capas usan `moba_attention` y 6 capas (indices 3, 7, 11, 15, 19 y 23) mantienen atencion cuadratica completa como anclas. La perplexity de validacion en WikiText-2 pasa de 151,45 (linea base cero-shot tras la cirugia) a 32,15 tras 240 pasos de destilacion (180,6 s, `seq_len=512`, `topk=64`).

Su relevancia es fundamentalmente de investigacion: sirve como referencia reproducible para evaluar si la sustitucion de atencion densa por atencion por bloques dispersa puede recuperarse con destilacion de representaciones en modelos pequenos, y como ejemplo de integracion del ecosistema NeuralOps con el Hub de Hugging Face. No es un modelo pensado para produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con atencion hibrida 3:1 (`moba_attention` subcuadratica por bloques en 18/24 capas + atencion cuadratica completa en 6/24 capas ancla) |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; no se detalla recuento exacto en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explicitamente; el entrenamiento de destilacion uso `seq_len=512` y `topk=64` bloques |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de carga usa `torch.float16`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 944,45 MB; `attention_weights.safetensors` 86,24 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia" de atencion mediante `QwenAttentionAdapter`, que mapea las proyecciones de `Qwen2Attention` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con expansion automatica 7x de cabezas KV donde es necesario y un contrato de bypass con una unica `o_proj`. El patron `hybrid_3_1` intercala tres capas con `moba_attention` por cada capa con atencion densa completa, dejando las capas 3, 7, 11, 15, 19 y 23 como anclas cuadraticas. `MoBAAttention` calcula, para cada bloque de consultas, puntuaciones de centroide a nivel de bloque, selecciona los `top-k` bloques de claves mas relevantes y ejecuta atencion densa dentro de los bloques seleccionados mas el bloque diagonal visible causalmente. El modulo declara soporte causal, bidireccional, cross-attention y GQA nativo, y no declara soporte RoPE.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`). La etapa 0 (cero-shot tras la cirugia) parte de una perplexity causal de 151,45. La etapa 1 (alineacion con backbone congelado) ejecuta 73 pasos en 54,3 s con `lm_head` desactivado y perdida MSE + coseno por capa con peso 0,25. La etapa 2 (destilacion de representaciones multicapa) ejecuta 167 pasos en 125,9 s con MSE + coseno por capa con peso 0,50. En total, 240 pasos en 180,6 s con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando una perplexity final de 32,15 (delta de -119,30). El pico de VRAM durante el entrenamiento fue de 16.049 MB en FP16 con parametros maestros del estudiante en FP32.

## Capacidades

- Generacion de texto autoregresiva causal en ingles, heredada del modelo base Qwen2.5-0.5B.
- Atencion subcuadratica por bloques (`moba_attention`) con seleccion top-k de bloques de claves, orientada a modelado de contexto largo.
- Soporte declarado por el modulo de atencion para modo causal, bidireccional, cross-attention y GQA nativo.
- Capacidad conversacional y de generacion de texto (`pipeline_tag: text-generation`, tags `conversational`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio, modo thinking ni matematicas avanzadas en la informacion disponible; al derivar de Qwen2.5-0.5B podrian estar parcialmente presentes, pero no estan verificadas para este checkpoint.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint permite reproducir la comparacion entre atencion densa y `moba_attention` en un modelo de 0,5B con un protocolo de destilacion documentado (240 pasos, 180,6 s, `topk=64`), util para validar variantes del operador antes de escalar a modelos mayores.
- Evaluacion de tecnicas de recuperacion tras cirugia de atencion: sirve como caso de estudio de cuanto rendimiento se pierde al sustituir 18/24 capas (PPL 151,45) y cuanto se recupera con destilacion de representaciones en dos etapas (PPL 32,15).
- Banco de pruebas de integracion con NeuralOps: el ejemplo `load_surgeried_model` del Hub permite verificar el flujo de carga de pesos quirurgicos (`model.safetensors` + `attention_weights.safetensors`) en pipelines de investigacion.
- Prototipado de modelos ligeros en ingles: con 0,5B de parametros y licencia MIT, es adecuado para experimentos de generacion de texto en entornos con recursos limitados donde no se requiere calidad de produccion.
- Educacion y docencia: la topologia `hybrid_3_1` con anclas cuadraticas en indices fijos y las metricas de telemetria por etapa lo convierten en un ejemplo didactico de destilacion de conocimiento y de atencion dispersa por bloques.
- Baseline para experimentos de contexto largo: al declarar soporte de atencion por bloques con seleccion top-k, puede usarse como punto de partida para medir latencia y perplexity en secuencias mas alla de los 512 tokens usados en entrenamiento, siempre que se valide su comportamiento fuera de distribucion.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Perplexity (validacion) | `Salesforce/wikitext` / `wikitext-2-raw-v1` / validation | 32,15 |
| Perplexity pre-destilacion (etapa 0) | `wikitext-2-raw-v1` | 151,45 |
| Delta de perplexity | `wikitext-2-raw-v1` | -119,30 |

Telemetria de entrenamiento declarada:

| Etapa | Pasos | Tiempo | Perdida |
|---|---|---|---|
| Etapa 1 (alineacion con backbone congelado) | 73 | 54,3 s | MSE + coseno por capa, peso 0,25 |
| Etapa 2 (destilacion de representaciones multicapa) | 167 | 125,9 s | MSE + coseno por capa, peso 0,50 |
| Total | 240 | 180,6 s | `seq_len=512`, `grad_accum=4`, `topk=64` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 para los pesos (`model.safetensors` 944,45 MB mas `attention_weights.safetensors` 86,24 MB), mas overhead de activaciones y cache KV; el pico de VRAM durante el entrenamiento fue de 16.049 MB en FP16 con parametros maestros en FP32.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente para inferencia en FP16; para entrenamiento o destilacion se requirio una GPU con al menos 16 GB (el autor reporta 16.049 MB de pico).
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en GPUs integradas o CPU con cuantizacion, aunque no se documentan pesos cuantizados en el repositorio.
- Opciones de despliegue: carga mediante `transformers` (`AutoModelForCausalLM`) aplicando antes `apply_qwen_attention_surgery` con `attn_key="moba_attention"` y `pattern="hybrid_3_1"`, o mediante la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-moba-attention-wikitext2` | 0,5B | no disponible (`seq_len=512` en entrenamiento) | 32,15 (validacion, declarado por el autor) | MIT | Hugging Face (71 descargas, 0 likes) |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 0,5B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints del NeuralOps Qwen Attention Zoo | 0,5B | no disponible | no disponible | MIT (segun el repositorio NeuralOps) | Hugging Face / GitHub |

La comparativa se limita a estos datos porque la informacion proporcionada no incluye resultados de benchmarks del modelo base Qwen2.5-0.5B ni de otros modelos de 0,5B, por lo que no es posible establecer una comparacion cuantitativa mas alla de la perplexity declarada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`en`); no hay evidencia de capacidades multilingues en este checkpoint.
- La perplexity de 32,15 esta declarada por el autor y marcada como no verificada en el `model-index`; no hay benchmarks independientes de razonamiento, codigo o matematicas.
- El entrenamiento de destilacion se realizo unicamente sobre WikiText-2 con `seq_len=512`; el comportamiento en contextos mas largos o en dominios distintos a Wikipedia no esta validado.
- La atencion `moba_attention` no declara soporte RoPE (`supports_rope: N/A`), lo que puede afectar a la extrapolacion posicional respecto al modelo base.
- El modulo de atencion es un operador personalizado (`is_custom_attention: Yes`) que requiere el paquete NeuralOps y el adaptador `QwenAttentionAdapter`; no es un checkpoint estandar cargable solo con `transformers` sin aplicar la cirugia.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de seguridad; al derivar de Qwen2.5-0.5B y entrenarse solo en WikiText-2, es esperable un rendimiento conversacional degradado respecto al modelo base.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye como artefacto de investigacion sin garantias de calidad para produccion.
- El repositorio tiene 71 descargas y 0 likes, y la model card incluye enlaces a una organizacion (`Hooshaai`) distinta del autor del repositorio (`tahamajs`); conviene verificar la procedencia antes de reutilizarlo en entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-moba-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmarks (referencia truncada en la model card): Hooshaai/neuralops-resu (nombre incompleto en la informacion disponible)
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
