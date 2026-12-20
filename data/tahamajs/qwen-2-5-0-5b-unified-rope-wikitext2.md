# tahamajs/qwen-2.5-0.5b-unified-rope-wikitext2

## Resumen

`qwen-2.5-0.5b-unified-rope-wikitext2` es un checkpoint experimental publicado por tahamajs (Hoosha AI) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirurgicamente los bloques de atencion del decodificador por el modulo `unified_rope` del registro `ATTENTION_REGISTRY` de la libreria NeuralOps. El objetivo no es ofrecer un modelo conversacional nuevo, sino validar una tecnica de cirugia arquitectonica: reemplazar atencion cuadratica por un operador de atencion subcuadratica con RoPE universal, conservando anclas cuadraticas en una proporcion 3:1, y recuperar la calidad perdida mediante destilacion de conocimiento en dos etapas sobre WikiText-2.

El modelo resultante se distribuye como pesos de atencion en `safetensors` (161,50 MB) que deben cargarse sobre el modelo base de Qwen con el adaptador `QwenAttentionAdapter` y el patron `hybrid_3_1`. La perplexity de validacion en WikiText-2 pasa de 17,57 tras la cirugia en frio a 15,14 tras 429 pasos de destilacion, lo que demuestra que la adaptacion es viable con un presupuesto de entrenamiento muy reducido (180,4 segundos en GPU).

Su relevancia es metodologica: sirve como referencia reproducible para investigar atencion subcuadratica sobre modelos pequenos, y como ejemplo de como integrar operadores de atencion personalizados en la familia Qwen2.5 sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2.5-0.5B) con atencion hibrida 3:1: 18/24 capas con `unified_rope` y 6/24 capas cuadraticas ancla en indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5 mil millones (heredados de Qwen/Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; el repo ocupa 0,2 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 161,50 MB), solo pesos de atencion; requiere el modelo base Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El checkpoint modifica la atencion de Qwen2.5-0.5B mediante el adaptador `QwenAttentionAdapter`, que mapea las proyecciones de `Qwen2Attention` (14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con una expansion automatica de 7x en las cabezas KV y un contrato de proyeccion de salida unica (`Single-o_proj`). El modulo `UnifiedRoPE` soporta atencion causal, bidireccional, cross-attention, GQA nativo y RoPE, y se registra como operador de atencion personalizado. El patron `hybrid_3_1` intercala tres capas subcuadraticas por cada capa cuadratica ancla, de modo que la red conserva puntos de atencion exacta que estabilizan el entrenamiento.

El proceso de entrenamiento es una destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`). La etapa 1 (alineamiento con backbone congelado, 130 pasos, 54,3 s) omite `lm_head` y minimiza MSE y coseno por capa con peso 0,25. La etapa 2 (destilacion de representaciones multicapa, 299 pasos, 125,8 s) repite el esquema con peso 0,50. En total: 429 pasos, 180,4 s, `seq_len=512`, `grad_accum=4`, `topk=64`, con autocast FP16 y parametros maestros del estudiante en FP32, alcanzando un pico de 16.250 MB de VRAM.

## Capacidades

- Generacion de texto autoregresiva causal en ingles.
- Razonamiento y comprension de lenguaje basicos heredados de Qwen2.5-0.5B, degradados parcialmente por la sustitucion de atencion.
- Soporte de atencion bidireccional y cross-attention a nivel de modulo (`UnifiedRoPE`), util para experimentos de encoder-decoder.
- Soporte nativo de GQA y RoPE en las capas sustituidas.
- Capacidad de ejecutarse como sustituto experimental de Qwen2.5-0.5B con la misma interfaz de `transformers` tras aplicar la cirugia.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint permite medir el impacto de sustituir atencion cuadratica por `unified_rope` en un modelo de 0,5B con un coste de entrenamiento de 180 segundos, ideal para iterar rapidamente sobre variantes del operador.
- Validacion de la libreria NeuralOps: sirve como test de integracion de `load_surgeried_model` y del registro `ATTENTION_REGISTRY`, comprobando que el adaptador `QwenAttentionAdapter` carga correctamente pesos parciales con `strict=False`.
- Benchmarking de perplexity en WikiText-2: referencia reproducible para comparar tecnicas de destilacion (etapa 1 frente a etapa 2) y patrones hibridos (3:1 frente a otras proporciones).
- Prototipado de modelos ligeros en ingles: al ocupar 0,2 GB y heredar la tokenizacion de Qwen2.5, puede usarse en entornos de desarrollo con recursos limitados para tareas de generacion de texto simple.
- Educacion y divulgacion: ejemplo didactico de cirugia de atencion y destilacion de conocimiento paso a paso, con telemetria publicada (pasos, tiempos, VRAM, delta de perplexity).
- Base para experimentos de adaptacion a dominio: el flujo de destilacion sobre un corpus concreto (aqui WikiText-2) es replicable sobre otros datasets en ingles para estudiar la recuperacion de calidad tras la cirugia.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| qwen-2.5-0.5b-unified-rope-wikitext2 | wikitext-2-raw-v1 (validation) | Perplexity | 15,14 |
| qwen-2.5-0.5b-unified-rope-wikitext2 (Stage 0, post-cirugia) | wikitext-2-raw-v1 | Perplexity | 17,57 |

El autor declara una mejora de -2,43 puntos de perplexity tras la destilacion (429 pasos, 180,4 s). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en FP16: aproximadamente 1 GB de VRAM para los pesos de Qwen2.5-0.5B mas el checkpoint de atencion (161,50 MB); el modelo cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090).
- Entrenamiento/destilacion: el autor reporta un pico de 16.250 MB de VRAM con autocast FP16, `seq_len=512` y `grad_accum=4`, compatible con GPUs de 24 GB (RTX 3090/4090, A10, L4) y con A100/H100.
- Despliegue: la carga requiere `transformers` mas la libreria NeuralOps (`neuralops.hub.load_surgeried_model`) o el script `apply_qwen_attention_surgery`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-unified-rope-wikitext2 | 0,5B | No disponible | 15,14 | MIT | Hugging Face (76 descargas) |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible | No disponible | Apache 2.0 (segun el modelo base; no confirmado en la informacion proporcionada) | Hugging Face |
| Otros modelos de 0,5B con atencion subcuadratica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El checkpoint contiene unicamente pesos de atencion; no es un modelo autonomo y exige cargar Qwen2.5-0.5B y aplicar la cirugia antes de la inferencia.
- El entrenamiento se limita a WikiText-2 en ingles con `seq_len=512`; no hay evidencia de generalizacion a otros dominios o idiomas.
- La perplexity de 15,14 no esta verificada (`verified: false` en el model-index) y no se compara con la del modelo base, por lo que no puede afirmarse que iguale su calidad.
- Riesgo de alucinacion y sesgos heredados de Qwen2.5-0.5B, no evaluados en esta ficha.
- El modelo esta orientado a investigacion; no se documenta su uso en produccion ni soporte de tool calling o agentes.
- La licencia MIT aplica al checkpoint publicado; el uso del modelo base Qwen2.5-0.5B queda sujeto a su propia licencia.
- El repositorio tiene 76 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-unified-rope-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
- Citacion alternativa en la model card: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-unified-rope-wikitext2
