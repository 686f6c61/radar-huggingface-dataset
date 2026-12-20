# tahamajs/qwen-2.5-0.5b-svd-compressed-wikitext2

## Resumen

`qwen-2.5-0.5b-svd-compressed-wikitext2` es un checkpoint experimental publicado por tahamajs (Hoosha AI) que parte de `Qwen/Qwen2.5-0.5B` y sustituye 18 de sus 24 bloques de atencion por una implementacion propia denominada `svd_compressed` (`SVDCompressedAttention`), basada en proyecciones SVD truncadas con adaptadores LoRA entrenables, soporte GQA y RoPE. El objetivo es explorar atencion subcuadratica y compresion de bajo rango dentro del ecosistema NeuralOps, manteniendo 6 capas de atencion cuadratica completa como anclas en un patron hibrido 3:1.

El modelo se ha ajustado con un proceso de destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), partiendo de una perplejidad post-cirugia de 335.030,92 y reduciendola a 195,39 tras 291 pasos de optimizacion. Es relevante ahora como pieza de investigacion reproducible sobre cirugia de atencion y recuperacion de calidad mediante KD, no como un modelo listo para produccion: la perplejidad final sigue siendo muy alta frente al modelo base original.

El repositorio pesa 0,1 GB y solo contiene los pesos de atencion (`attention_weights.safetensors`, 64,25 MB), no el modelo completo. La libreria declarada es `neuralops`, con licencia MIT e idioma declarado ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 con atencion hibrida 3:1 (`svd_compressed` + capas cuadraticas ancla) |
| Parametros totales | 0,5B (heredados de Qwen/Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 64,25 MB) |
| Libreria | neuralops |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Patron de cirugia | `hybrid_3_1` (18/24 capas con `svd_compressed`, 6/24 anclas en indices 3, 7, 11, 15, 19, 23) |
| Configuracion de atencion | 14 query heads, 2 KV heads, `head_dim=64`, `hidden_size=896` (GQA 7x) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen2.5-0.5B, un transformer decoder-only de 24 capas con GQA (14 cabezas de query y 2 de KV, `head_dim=64`, `hidden_size=896`). Sobre esa base se aplica una cirugia que reemplaza 18 capas de atencion por el modulo `SVDCompressedAttention` del registro `ATTENTION_REGISTRY` de NeuralOps, mediante el adaptador `QwenAttentionAdapter`. El modulo usa proyecciones SVD truncadas, adaptadores LoRA entrenables, soporte GQA, soporte RoPE y residuales dispersos opcionales; declara soporte causal, bidireccional y cross-attention. Se preservan 6 capas cuadraticas completas como anclas en los indices 3, 7, 11, 15, 19 y 23.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre `wikitext-2-raw-v1`. La etapa 1 (alineacion con backbone congelado) duro 88 pasos (54,4 s) con `lm_head` desactivado y perdida MSE y coseno por capa con peso 0,25. La etapa 2 (KD de representacion multicapa) duro 203 pasos (125,4 s) con peso 0,50. En total, 291 pasos en 180,2 s con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando un pico de 17.729 MB de VRAM en FP16 autocast con parametros maestros en FP32. La perplejidad causal paso de 335.030,92 antes de la KD a 195,39 despues.

## Capacidades

- Generacion de texto autoregresiva causal en ingles, heredada del modelo base Qwen2.5-0.5B.
- Soporte de atencion bidireccional y cross-attention a nivel de modulo, segun la tabla de capacidades del modulo.
- Soporte nativo de GQA y RoPE en el modulo de atencion.
- Capacidad conversacional declarada en los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir capas de atencion por variantes SVD comprimidas y evaluar la recuperacion de perplejidad mediante KD en dos etapas.
- Experimentos de cirugia de atencion en modelos pequenos: util para validar adaptadores como `QwenAttentionAdapter` y el contrato de `o_proj` unico antes de escalar a modelos mayores.
- Desarrollo de la libreria NeuralOps: permite probar la API `load_surgeried_model` y el flujo de carga de pesos de atencion parciales desde el Hub.
- Benchmarking de destilacion de conocimiento: los datos de telemetria (perplejidad pre y post KD, pasos, tiempos, VRAM) sirven como linea base para comparar tecnicas de KD con MSE y coseno por capa.
- Docencia y divulgacion tecnica: ejemplo concreto de como se aplica una cirugia modular sobre un transformer y como se mide su recuperacion con una metrica estandar como WikiText-2.
- Prototipado de compresion de bajo rango: permite estudiar el compromiso entre rango SVD, numero de capas reemplazadas y calidad resultante en un modelo de 0,5B que cabe en GPU de consumo.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni agentes, dado el deterioro de calidad reflejado en la perplejidad.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Perplejidad (Causal LM) | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | 195,39 |

Telemetria interna del entrenamiento:

| Metrica / etapa | Valor |
|---|---|
| Perplejidad causal pre-KD (etapa 0, zero-shot post-cirugia) | 335.030,92 |
| Perplejidad causal post-KD | 195,39 |
| Delta de perplejidad | -334.835,54 |
| Etapa 1 (alineacion con backbone congelado) | 88 pasos, 54,4 s, peso coseno 0,25 |
| Etapa 2 (KD de representacion multicapa) | 203 pasos, 125,4 s, peso coseno 0,50 |
| Pasos y tiempo totales | 291 pasos, 180,2 s |
| Configuracion de entrenamiento | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico | 17.729 MB (FP16 autocast, maestros FP32) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explicita; el modelo base tiene 0,5B parametros, por lo que en FP16 ronda 1 GB de pesos mas overhead de activaciones. El pico de 17.729 MB corresponde al entrenamiento, no a inferencia.
- GPU recomendadas para entrenamiento: la telemetria indica 17.729 MB de VRAM pico, compatible con una RTX 4090 (24 GB) o GPUs de datacenter como A100 o H100.
- GPU de consumo para inferencia: un modelo de 0,5B cabe con holgura en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU.
- Opciones de despliegue: la model card documenta carga via `neuralops.hub.load_surgeried_model` y via `transformers` + `apply_qwen_attention_surgery` + `safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-svd-compressed-wikitext2 | 0,5B | No disponible | 195,39 (declarada por el autor) | MIT | Hugging Face, pesos de atencion parciales |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| Alternativas de 0,5B con atencion subcuadratica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de perplejidad del modelo base ni de otros modelos comparables en la informacion proporcionada, por lo que no es posible cuantificar la degradacion exacta frente a Qwen2.5-0.5B original.

## Limitaciones y advertencias

- Perplejidad de 195,39 en WikiText-2, un valor muy alto para un modelo de 0,5B; la calidad de generacion es previsiblemente pobre y no apta para produccion.
- El repositorio solo contiene pesos de atencion (`attention_weights.safetensors`); es necesario descargar el modelo base y aplicar la cirugia con el codigo de NeuralOps para poder ejecutarlo.
- Dependencia de codigo externo (`scripts.benchmarks.qwen_zoo_train_mix`, `neuralops`) no incluido en el repositorio, lo que complica la reproducibilidad.
- Entrenado exclusivamente en WikiText-2 en ingles; no hay evidencia de capacidades multilingues ni de generalizacion fuera de ese dominio.
- Solo se declara el idioma ingles.
- El resultado de perplejidad esta marcado como `verified: false` en el model-index.
- Riesgo de alucinacion elevado por el deterioro de calidad; no recomendado para tareas factuales.
- No se documentan evaluaciones de sesgo ni de seguridad.
- La licencia MIT permite uso comercial, pero la calidad del checkpoint lo desaconseja en cualquier escenario de produccion.
- No se documenta la longitud de contexto efectiva tras la cirugia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-svd-compressed-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
