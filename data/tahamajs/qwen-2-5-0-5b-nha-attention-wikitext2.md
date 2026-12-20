# tahamajs/qwen-2.5-0.5b-nha-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-nha-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs, vinculado a Hoosha AI) ha sustituido quirúrgicamente los bloques de atencion del decoder por el operador `nha_attention` (NativeHybridAttention) del registro de NeuralOps. El objetivo declarado es explorar atencion subcuadratica hibrida en un modelo pequeno (0,5B parametros) mediante un patron de sustitucion `hybrid_3_1`: 18 de las 24 capas usan `nha_attention` y 6 capas conservan atencion cuadratica completa como anclas.

El modelo se ha entrenado con un esquema de destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), con 389 pasos de optimizacion en total (unos 180 segundos de entrenamiento) y un pico de VRAM de 18.046 MB en FP16. La perplexity final declarada en validacion es `inf`, lo que indica que el checkpoint no ha convergido a un estado funcional de generacion de texto.

Su relevancia es fundamentalmente metodologica: sirve como banco de pruebas reproducible para investigar la sustitucion modular de mecanismos de atencion en transformers existentes, mas que como modelo listo para produccion. El repositorio ocupa 0,1 GB y solo contiene los pesos de atencion (`attention_weights.safetensors`, 87 MB), no un modelo completo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con sustitucion hibrida de atencion (`hybrid_3_1`: 18/24 capas con `nha_attention`, 6/24 capas con atencion cuadratica completa) |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; no se reporta recuento tras la cirugia) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | No disponible (solo se documenta FP16 autocast durante el entrenamiento) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 87,00 MB) + `config.json` (2,2 KB) + `tokenizer.json` (10,89 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de query y 2 cabezas KV (`head_dim=64`, GQA 14:2). Sobre esa base se aplica una "cirugia" de atencion mediante `QwenAttentionAdapter`, que mapea las proyecciones de `Qwen2Attention` y aplica una expansion automatica de 7x de las cabezas KV cuando es necesario, respetando el contrato de `o_proj` unico. El patron `hybrid_3_1` intercala 3 capas con `nha_attention` por cada capa de atencion cuadratica completa, conservando las capas `[3, 7, 11, 15, 19, 23]` como anclas cuadraticas.

El operador `nha_attention` (`NativeHybridAttention`) soporta atencion causal autorregresiva, bidireccional, cross-attention, GQA nativo y RoPE, y se registra como operador de atencion personalizado. El entrenamiento consistio en destilacion de conocimiento en dos etapas sobre WikiText-2: una etapa 1 de alineacion con backbone congelado (118 pasos, 54,3 s, con `lm_head` bypassado y perdida MSE + coseno por capa a peso 0,25) y una etapa 2 de destilacion de representaciones multicapa (271 pasos, 125,5 s, peso 0,50). En total, 389 pasos con `seq_len=512`, `grad_accum=4` y `topk=64`, en 180,1 s y con 18.046 MB de VRAM pico.

## Capacidades

- Generacion de texto autorregresiva causal (pipeline `text-generation`), en teoria heredada de la arquitectura Qwen2.5-0.5B.
- Atencion hibrida con soporte de GQA, RoPE, atencion bidireccional y cross-attention a nivel de operador.
- Destilacion de representaciones por capas (utilidad para investigacion, no como capacidad de inferencia).
- Capacidades conversacionales y de tool calling: no verificadas en este checkpoint; la model card no las documenta y la perplexity `inf` sugiere que la generacion no es funcional.
- Capacidades multilingues: solo ingles declarado.
- No se documentan modos de razonamiento extendido, vision, audio ni otras capacidades especiales.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint permite reproducir el pipeline de sustitucion `hybrid_3_1` y comparar el efecto de `nha_attention` frente a atencion cuadratica completa en un modelo de 0,5B, usando las 6 capas ancla como referencia interna.
- Banco de pruebas de "cirugia" modular de transformers: sirve para validar adaptadores como `QwenAttentionAdapter` y contratos de proyeccion (`o_proj` unico, expansion GQA) antes de aplicarlos a modelos mayores.
- Reproducibilidad de destilacion de conocimiento en dos etapas: los hiperparametros (pesos 0,25 y 0,50, `topk=64`, `seq_len=512`) y las metricas de tiempo/VRAM permiten replicar el experimento en una unica GPU de 24 GB.
- Desarrollo de la libreria NeuralOps: el checkpoint se carga con `load_surgeried_model` y sirve como caso de prueba de la API de hub y del registro `ATTENTION_REGISTRY`.
- Evaluacion de perplexity en WikiText-2: util como ejemplo de telemetria de entrenamiento (aunque el resultado actual es `inf`) y para depurar el pipeline de evaluacion.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni despliegues reales, dado que la perplexity declarada es `inf` y no hay evidencia de generacion coherente.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Causal Language Modeling | `Salesforce/wikitext` (`wikitext-2-raw-v1`, validation) | Perplexity | `inf` | No |

Telemetria de entrenamiento declarada por el autor:

| Metrica / etapa | Valor | Notas |
|---|---|---|
| Pre-KD Causal PPL (etapa 0) | `inf` | Baseline zero-shot tras la cirugia |
| Post-KD Causal PPL | `inf` | Perplexity final de validacion |
| Delta de perplexity | `+nan` | Delta negativo indicaria recuperacion |
| Etapa 1 (alineacion con backbone congelado) | 118 pasos (54,3 s) | `lm_head` bypassado; MSE + coseno por capa (0,25) |
| Etapa 2 (KD de representaciones multicapa) | 271 pasos (125,5 s) | MSE + coseno por capa (0,50) |
| Pasos / tiempo totales | 389 pasos / 180,1 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico | 18.046 MB | FP16 autocast con parametros maestros FP32 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano (0,5B parametros) cabria en torno a 1-2 GB en FP16, pero el checkpoint requiere cargar el modelo base Qwen2.5-0.5B y aplicar la cirugia antes de cargar los pesos de atencion.
- VRAM observada en entrenamiento: 18.046 MB pico (FP16 autocast + parametros maestros FP32), compatible con GPU de 24 GB.
- GPU recomendadas: no disponible; para entrenamiento, una GPU de 24 GB (RTX 3090/4090 o A10) seria suficiente segun el pico reportado. Para inferencia, cualquier GPU consumer con 2-4 GB bastaria en teoria.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay mediciones publicadas.
- Opciones de despliegue: `neuralops.hub.load_surgeried_model` o el flujo manual con `transformers` + `apply_qwen_attention_surgery` + `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no hay pesos GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-nha-attention-wikitext2` | 0,5B | No disponible | `inf` | MIT | Hugging Face (66 descargas, 0 likes) |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de "attention zoo" con `nha_attention` | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada; el unico dato objetivo es que el modelo base es Qwen2.5-0.5B y que este checkpoint declara una perplexity de validacion de `inf`.

## Limitaciones y advertencias

- Perplexity de validacion `inf`: el checkpoint no ha convergido a un estado funcional; no debe usarse para generacion de texto en produccion.
- Solo contiene pesos de atencion (`attention_weights.safetensors`): requiere cargar primero `Qwen/Qwen2.5-0.5B` y aplicar la cirugia con `apply_qwen_attention_surgery` antes de cargar el estado; no es un modelo autonomo.
- Dependencia de codigo externo (`scripts.benchmarks.qwen_zoo_train_mix`, libreria `neuralops`): el flujo de carga no es estandar de `transformers` y puede romperse si cambia la API.
- Entrenado solo en WikiText-2 en ingles: dominio y idioma muy limitados; no hay evidencia de capacidades conversacionales, de codigo ni multilingues.
- Riesgo de alucinacion: no evaluado, pero dado el estado no convergido del modelo, la generacion sera incoherente.
- Sin datos de sesgos: no se ha publicado ninguna evaluacion de sesgo o seguridad.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero el modelo base Qwen2.5-0.5B tiene sus propias condiciones que deben verificarse por separado.
- Descargas y adopcion muy bajas (66 descargas, 0 likes): proyecto experimental sin validacion comunitaria.
- La model card incluye una cita con un enlace a `Hooshaai/qwen-2.5-0.5b-nha-attention-wikitext2`, distinto del ID del repositorio; conviene verificar cual es la referencia canonica.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-nha-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
