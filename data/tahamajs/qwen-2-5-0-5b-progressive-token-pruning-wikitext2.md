# tahamajs/qwen-2.5-0.5b-progressive-token-pruning-wikitext2

## Resumen

`qwen-2.5-0.5b-progressive-token-pruning-wikitext2` es un checkpoint experimental publicado por el usuario `tahamajs` dentro del proyecto NeuralOps (Attention Zoo). Se trata de una cirugia de atencion sobre el modelo base `Qwen/Qwen2.5-0.5B`: 18 de las 24 capas del decoder han sido sustituidas por el modulo `ProgressiveTokenPruning` (PTP v2), una atencion subcuadratica que reduce el conjunto de claves/valores antes de calcular la atencion, mientras que 6 capas (indices 3, 7, 11, 15, 19 y 23) conservan atencion cuadratica completa como anclas.

El checkpoint se ha recuperado mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validacion), reduciendo la perplejidad causal de 58,69 (baseline post-cirugia) a 15,61. El modelo no se distribuye como pesos completos, sino como un artefacto de pesos de atencion (`attention_weights.safetensors`, 163,48 MB) que debe cargarse sobre el Qwen2.5-0.5B original aplicando previamente la cirugia con el adaptador `QwenAttentionAdapter`.

Su relevancia es principalmente de investigacion: sirve como referencia reproducible para evaluar si una atencion subcuadratica con poda progresiva de tokens puede mantener calidad de lenguaje en un modelo pequeno, y como banco de pruebas para el ecosistema NeuralOps. No es un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida 3:1: 18/24 capas con `ProgressiveTokenPruning` y 6/24 capas con atencion cuadratica completa en indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explicita en la model card; el modelo base `Qwen/Qwen2.5-0.5B` tiene aproximadamente 0,5 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el entrenamiento de destilacion uso `seq_len=512`. El modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en FP16/safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (`en` declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (163,48 MB), `config.json` (2,2 KB), `tokenizer.json` (10,89 MB), `training_metrics.json` (375 B). No es un checkpoint completo: requiere cargar el Qwen2.5-0.5B base y aplicar la cirugia antes de cargar los pesos |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de query, 2 cabezas KV (GQA 7:1) y `head_dim=64`. La cirugia reemplaza la atencion en 18 capas mediante `QwenAttentionAdapter`, que gestiona la expansion de cabezas KV (14:2) y aplica el contrato de `o_proj` unico. El modulo `ProgressiveTokenPruning` (PTP v2) puntua cada token con una red de puntuacion por capa, fuerza a conservar el primer token (BOS/CLS) y selecciona `k = ceil(L * keep_ratio)` tokens: en modo causal mantiene el primer token y los `k-1` ultimos, de forma que no hay fuga de futuro ni perdida de claves en el paso 0. Despues calcula la atencion sobre el conjunto reducido de claves/valores y devuelve la forma original `(B, L, D)`. Soporta atencion causal, bidireccional y cross-attention; no soporta GQA nativo ni RoPE nativo segun la tabla de capacidades del modulo.

El entrenamiento consistio en destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`). La etapa 0 (baseline zero-shot tras la cirugia) arrojo una perplejidad causal de 58,69. La etapa 1 (alineamiento con backbone congelado) duro 104 pasos (54,4 s) con `lm_head` desactivado y perdida de MSE y coseno por capa (peso 0,25). La etapa 2 (destilacion de representaciones multicapa) duro 241 pasos (125,5 s) con MSE y coseno por capa (peso 0,50). En total, 345 pasos de optimizacion en 180,1 s con `seq_len=512`, `grad_accum=4` y `topk=64`. El pico de VRAM fue de 15.063 MB en FP16 con autocast y parametros maestros del estudiante en FP32.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Razonamiento basico y generacion de codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por la cirugia y la destilacion limitada a WikiText-2.
- Soporte de atencion causal, bidireccional y cross-attention a nivel de modulo, lo que permite reutilizar el bloque en configuraciones encoder-decoder.
- Poda progresiva de tokens con `keep_ratio` configurable por capa, con modo causal seguro (sin fuga de futuro).
- Compatibilidad con el ecosistema NeuralOps (`load_surgeried_model`) y con `transformers` mediante el flujo manual de cirugia + carga de pesos.
- No se documenta soporte de tool calling, function calling, modo thinking, vision, audio ni agentes multi-paso.

## Casos de uso

- Investigacion en atencion subcuadratica: banco de pruebas reproducible para medir el impacto de PTP v2 frente a atencion cuadratica completa en un modelo de 0,5B, usando la perplejidad en WikiText-2 como metrica de referencia.
- Comparativa de patrones de cirugia: el patron `hybrid_3_1` (18 capas podadas, 6 anclas cuadraticas) permite estudiar cuantas capas cuadraticas son necesarias para mantener calidad, variando el patron en experimentos controlados.
- Validacion de tecnicas de destilacion: las dos etapas documentadas (alineamiento con backbone congelado y destilacion multicapa) sirven como receta para recuperar modelos tras cirugias agresivas de atencion.
- Prototipado de inferencia con memoria reducida: la poda de tokens reduce el coste de atencion en secuencias largas, util para experimentos de eficiencia en GPUs consumer pequenas.
- Educacion y divulgacion: ejemplo practico de como sustituir bloques de atencion en un modelo Hugging Face y cargar pesos parciales con `strict=False`.
- Base para fine-tuning posterior: al estar bajo licencia MIT y mantener la arquitectura Qwen2, puede servir de punto de partida para experimentos de ajuste en tareas especificas en ingles.
- Evaluacion de robustez de GQA tras expansion de cabezas KV: el adaptador expande 2 cabezas KV a 14, lo que permite medir el coste de esa expansion en calidad.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| WikiText-2 (`wikitext-2-raw-v1`, validation) | Perplejidad | 15,61 |

Telemetria de destilacion declarada por el autor:

| Metrica / Etapa | Valor | Notas |
|---|---|---|
| Perplejidad causal pre-KD (etapa 0) | 58,69 | Baseline zero-shot tras la cirugia |
| Perplejidad causal post-KD | 15,61 | Perplejidad final de validacion |
| Delta de perplejidad | -43,08 | Recuperacion tras destilacion |
| Etapa 1 (alineamiento con backbone congelado) | 104 pasos (54,4 s) | `lm_head` desactivado; MSE y coseno por capa (0,25) |
| Etapa 2 (destilacion de representaciones multicapa) | 241 pasos (125,5 s) | MSE y coseno por capa (0,50) |
| Pasos totales / tiempo | 345 pasos / 180,1 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| Pico de VRAM | 15.063 MB | FP16 autocast con parametros maestros en FP32 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B en FP16 ocupa aproximadamente 1 GB de pesos; con el checkpoint cirugio y overhead de atencion, se estima entre 1,5 y 2,5 GB en FP16 para secuencias cortas. No se documenta una cifra oficial de inferencia.
- VRAM para entrenamiento/destilacion: 15.063 MB de pico en FP16 con autocast y parametros maestros en FP32, segun la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16 (RTX 3050, RTX 4060, RTX 4090, A100, H100). Para reproducir la destilacion se necesita al menos una GPU de 16 GB (RTX 4090, A100 40GB, H100).
- Cabe en GPU consumer: si, en GPUs consumer con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` con el flujo manual de cirugia (`apply_qwen_attention_surgery` + carga de `attention_weights.safetensors`), o la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el checkpoint no es un modelo completo y requiere el adaptador de atencion.
- Latencia y throughput estimados: no disponibles. La model card solo reporta tiempos de entrenamiento (180,1 s para 345 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-progressive-token-pruning-wikitext2` | ~0,5B (base) | No disponible (entrenado a 512) | 15,61 (declarado) | MIT | Hugging Face, requiere cirugia |
| `Qwen/Qwen2.5-0.5B` (base) | ~0,5B | 32.768 tokens | No disponible en la informacion | Apache 2.0 (segun el modelo base) | Hugging Face, checkpoint completo |
| `Qwen/Qwen2.5-0.5B-Instruct` | ~0,5B | 32.768 tokens | No disponible en la informacion | Apache 2.0 (segun el modelo base) | Hugging Face, checkpoint completo |

La comparativa con otras alternativas de atencion subcuadratica (por ejemplo, modelos con attention linear o SSM) no esta disponible en la informacion proporcionada. La diferencia clave frente al Qwen2.5-0.5B original es que este checkpoint no es autonomo: necesita el modelo base y el codigo de NeuralOps para funcionar.

## Limitaciones y advertencias

- El checkpoint no es un modelo completo: solo contiene pesos de atencion (`attention_weights.safetensors`). Cargarlo sin aplicar antes la cirugia con `QwenAttentionAdapter` produce un modelo incorrecto.
- La destilacion se ha realizado exclusivamente sobre WikiText-2, un corpus de articulos enciclopedicos en ingles; el rendimiento en otros dominios (codigo, matematicas, conversacion) no esta evaluado y probablemente sea pobre.
- Solo se declara soporte de ingles; el comportamiento multilingue no esta documentado.
- La perplejidad de 15,61 esta declarada por el autor y marcada como `verified: false` en el `model-index`; no ha sido verificada de forma independiente.
- La perplejidad post-cirugia sin destilacion (58,69) indica que la cirugia degrada gravemente el modelo antes de la recuperacion, lo que sugiere fragilidad del modulo PTP v2 en configuraciones no destiladas.
- El modulo no soporta GQA nativo ni RoPE nativo segun la tabla de capacidades, y el adaptador expande las cabezas KV de 2 a 14, lo que anula la ventaja de eficiencia de GQA en memoria de claves/valores.
- La longitud de contexto efectiva no esta documentada; el entrenamiento se hizo a 512 tokens, por lo que el comportamiento mas alla de esa longitud es incierto.
- Riesgo de alucinacion: alto, propio de un modelo de 0,5B con destilacion limitada a un corpus enciclopedico.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun la informacion del modelo base) que debe respetarse al redistribuir.
- No se documentan sesgos conocidos; al estar entrenado solo en WikiText-2 en ingles, hereda los sesgos del corpus y del modelo base.
- El proyecto NeuralOps es experimental y de un unico autor; no hay garantias de mantenimiento ni de estabilidad de la API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-progressive-token-pruning-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
