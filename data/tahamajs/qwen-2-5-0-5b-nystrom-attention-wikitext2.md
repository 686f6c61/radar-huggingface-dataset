# tahamajs/qwen-2.5-0.5b-nystrom-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-nystrom-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs, vinculado a Hoosha AI) ha sustituido quirúrgicamente los bloques de atencion del decoder por una implementacion de atencion Nystrom (`nystrom_attention`) del registro `ATTENTION_REGISTRY` de NeuralOps. El objetivo no es ofrecer un asistente conversacional competitivo, sino validar una receta de cirugia de atencion subcuadratica seguida de destilacion de conocimiento en dos etapas sobre WikiText-2.

El modelo conserva la topologia del Qwen2.5-0.5B original (24 capas, `hidden_size=896`, 14 cabezas de consulta y 2 cabezas KV con GQA), pero 18 de las 24 capas usan atencion Nystrom en patron `hybrid_3_1` y solo 6 capas mantienen atencion cuadratica completa como anclas. Tras la cirugia, la perplejidad en validacion de WikiText-2 baja de 434,12 (linea base cero-shot) a 34,02 tras 421 pasos de destilacion, lo que documenta que la recuperacion funcional es posible.

Su relevancia es metodologica: demuestra un flujo reproducible para injertar operadores de atencion alternativos en modelos preentrenados pequenos y medir el coste de recuperacion en perplejidad, con pesos de atencion de solo 86,28 MB y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion Nystrom hibrida `hybrid_3_1` |
| Parametros totales | No disponible explicitamente (modelo base Qwen2.5-0.5B, aproximadamente 0,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en FP16 en los ejemplos de la model card) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 86,28 MB) mas `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de query y 2 cabezas KV (`head_dim=64`, GQA). Sobre esa base se aplica una cirugia de atencion mediante `QwenAttentionAdapter`, que sustituye 18 de las 24 capas por `NystromAttention` (Nystromformer con Nystrom causal por chunks) siguiendo el patron intercalado `hybrid_3_1`; las capas `[3, 7, 11, 15, 19, 23]` se mantienen como anclas cuadraticas completas. El adaptador gestiona la expansion 14:2 de cabezas KV y el contrato de `o_proj` unico.

El entrenamiento es una destilacion de conocimiento en dos etapas sobre `wikitext-2-raw-v1`. La etapa 1 (alineacion con backbone congelado, 128 pasos, 54,5 s) omite `lm_head` y usa MSE y coseno por capa con peso 0,25. La etapa 2 (destilacion de representaciones multicapa, 293 pasos, 125,3 s) usa peso 0,50. En total, 421 pasos y 180,1 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 14.818 MB en FP16 con parametros maestros en FP32. La perplejidad pasa de 434,12 antes de la destilacion a 34,02 al final.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`, etiqueta `conversational`).
- Atencion causal subcuadratica Nystrom en 18 de las 24 capas, con soporte declarado de atencion causal, bidireccional, cross-attention y GQA nativo.
- Capacidad conversacional heredada del modelo base Qwen2.5-0.5B, aunque el ajuste se ha realizado solo sobre WikiText-2.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- Multilingue: solo ingles declarado.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint sirve como referencia reproducible para comparar perplejidad de WikiText-2 entre atencion cuadratica completa y Nystrom hibrida `hybrid_3_1` con la misma base Qwen2.5-0.5B.
- Validacion de recetas de cirugia de atencion: permite probar el flujo `apply_qwen_attention_surgery` + carga de `attention_weights.safetensors` en un entorno controlado antes de escalar a modelos mayores.
- Destilacion de conocimiento como linea base: los datos de telemetria (perplejidad pre y post KD, pasos, tiempos, VRAM) sirven para calibrar hiperparametros de destilacion en modelos pequenos.
- Experimentos de eficiencia en inferencia: al reducir el coste de atencion en 18 capas, es util para medir latencia y memoria en secuencias largas frente al Qwen2.5-0.5B original, siempre que se valide la perdida de calidad.
- Docencia y formacion tecnica: ejemplo minimo y autocontenido (86,28 MB de pesos de atencion) para explicar inyeccion de operadores de atencion en transformers preentrenados.
- Prototipado de pipelines con NeuralOps Hub: la API `load_surgeried_model` permite cargar el modelo quirurgico en una linea para pruebas de integracion del ecosistema NeuralOps.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling | `Salesforce/wikitext` (`wikitext-2-raw-v1`, validation) | Perplexity | 34,02 |

Telemetria de entrenamiento declarada:

| Metrica / etapa | Valor |
|---|---|
| Perplejidad causal pre-KD (etapa 0) | 434,12 |
| Perplejidad causal post-KD | 34,02 |
| Delta de perplejidad | -400,10 |
| Etapa 1 (alineacion con backbone congelado) | 128 pasos, 54,5 s |
| Etapa 2 (KD de representaciones multicapa) | 293 pasos, 125,3 s |
| Pasos y tiempo totales | 421 pasos, 180,1 s |
| VRAM pico | 14.818 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento con destilacion alcanzo 14.818 MB en FP16 con parametros maestros en FP32, por lo que la inferencia en FP16 de un modelo de ~0,5B deberia ser muy inferior.
- GPU recomendadas: no disponibles en la informacion proporcionada; el entrenamiento se realizo en una GPU con al menos 14,8 GB de VRAM.
- Cabe en GPU de consumo: si, el modelo base de 0,5B en FP16 ocupa aproximadamente 1 GB de pesos, mas el estado de atencion; cualquier GPU de consumo con 4 GB o mas deberia poder ejecutarlo.
- Opciones de despliegue: `transformers` con `apply_qwen_attention_surgery` y carga manual de `attention_weights.safetensors`, o la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-nystrom-attention-wikitext2` | ~0,5B | No disponible | 34,02 (declarada, no verificada) | MIT | Hugging Face, 77 descargas |
| `Qwen/Qwen2.5-0.5B` | ~0,5B | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Otros modelos de ~0,5B con atencion subcuadratica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre WikiText-2 en ingles; la capacidad conversacional heredada del modelo base no esta validada tras la cirugia.
- La perplejidad de 34,02 es un dato declarado por el autor y marcado como no verificado en el model-index.
- La perplejidad post-cirugia (434,12) indica una degradacion severa antes de la destilacion; el modelo depende criticamente de las 6 capas cuadraticas ancla y del proceso de KD.
- Solo admite ingles; no hay evaluacion multilingue.
- Riesgo de alucinacion no evaluado; al ser un modelo de 0,5B ajustado a un corpus pequeno, no es adecuado para produccion sin validacion adicional.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado.
- Requiere codigo externo (`scripts.benchmarks.qwen_zoo_train_mix` o el paquete `neuralops`) para aplicar la cirugia; no es un checkpoint autonomo cargable solo con `transformers`.
- No se documentan cuantizaciones GGUF ni soporte en motores de inferencia habituales.
- La model card mezcla referencias a `tahamajs` y a `Hooshaai`; conviene verificar la procedencia antes de integrarlo en pipelines.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-nystrom-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
