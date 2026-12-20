# tahamajs/qwen-2.5-0.5b-soa-attn-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-soa-attn-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Mohammad Taha Majlesi / Hoosha AI) ha sustituido quirurgicamente los bloques de atencion de 18 de las 24 capas del decoder por el modulo `soa_attn` (Shared Orthogonal Attention) del registro `ATTENTION_REGISTRY` de NeuralOps, un mecanismo de atencion subcuadratica con cuellos de botella latentes por proyeccion inicializados mediante SVD truncado de los pesos preentrenados.

El modelo se ha recuperado tras la cirugia mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), pasando de una perplejidad causal de 231381.18 en el estado posterior a la cirugia (stage 0, sin entrenamiento) a 108.86 tras 451 pasos de optimizacion (180.4 s de entrenamiento). Es relevante como experimento reproducible de investigacion sobre atencion subcuadratica aplicada a un transformer denso pequeno, no como modelo listo para produccion.

El repositorio publica unicamente los pesos de atencion (`attention_weights.safetensors`, 79.27 MB) junto con el tokenizador y la configuracion; para usarlo hay que cargar el modelo base Qwen2.5-0.5B y aplicar sobre el la cirugia de atencion antes de cargar el state dict con `strict=False`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida: 18/24 capas con `soa_attn` y 6/24 capas con atencion cuadratica completa en los indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | ~0.5B (heredados de Qwen2.5-0.5B; no se detalla el recuento tras la cirugia) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 79.27 MB); requiere el modelo base Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) y aplica el patron de cirugia `hybrid_3_1`: una disposicion intercalada 3:1 en la que 18 de las 24 capas transplantan `Qwen2Attention` por `SOAAttention` mediante el adaptador `QwenAttentionAdapter`, con expansion automatica de cabezas KV (7x) cuando es necesario y contrato de bypass de `o_proj` unico. Las 6 capas restantes conservan atencion cuadratica completa como anclas. `SOAAttention` factoriza las proyecciones densas Q, K y V en pares de cuellos de botella de bajo rango inicializados con SVD truncado de los pesos originales. Segun la model card, el modulo soporta atencion causal, bidireccional, cross-attention, GQA nativo y es un operador de atencion personalizado; el soporte de RoPE figura como "N/A".

El entrenamiento es una destilacion de conocimiento en dos etapas sobre `wikitext-2-raw-v1`: la etapa 1 (alineamiento con backbone congelado, 137 pasos, 54.4 s) omite `lm_head` y optimiza MSE y coseno por capa de estados ocultos con peso 0.25; la etapa 2 (destilacion de representaciones multicapa, 314 pasos, 125.7 s) usa los mismos objetivos con peso 0.50. En total, 451 pasos en 180.4 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 15788 MB en autocast FP16 y parametros maestros FP32. La perplejidad causal cae de 231381.18 (baseline zero-shot tras la cirugia) a 108.86.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Soporte de atencion bidireccional y cross-attention a nivel de modulo (`SOAAttention`), aunque el pipeline publicado es `text-generation`.
- Soporte nativo de GQA en el modulo de atencion.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: solo ingles declarado.
- El conocimiento del modelo base Qwen2.5-0.5B (codigo, matematicas basicas, conversacion) no esta verificado tras la cirugia y la destilacion sobre WikiText-2; la model card no reporta evaluaciones de esas tareas.

## Casos de uso

- Investigacion sobre atencion subcuadratica: banco de pruebas reproducible para medir el coste de recuperacion (perplejidad) al sustituir atencion cuadratica por `SOAAttention` en un transformer pequeno, comparando el patron `hybrid_3_1` con el modelo base.
- Experimentos de destilacion de conocimiento: la telemetria publicada (PPL pre y post-KD, pasos, tiempos, VRAM) sirve como linea base para probar otras recetas de alineamiento por capas.
- Prototipado de modulos de atencion en NeuralOps: el checkpoint permite validar el contrato del adaptador `QwenAttentionAdapter` y la carga mediante `load_surgeried_model` antes de escalar a modelos mayores.
- Evaluacion de perplejidad en lenguaje: uso como modelo de referencia para medir PPL en WikiText-2 con `seq_len=512`, util en comparativas de mecanismos de atencion.
- Docencia y divulgacion: ejemplo completo y ligero (pesos de 79 MB, entrenamiento de 180 s) para explicar cirugia de arquitecturas y destilacion por capas.
- Generacion de texto exploratoria en ingles: el modelo puede generar continuaciones de texto, pero con una perplejidad de 108.86 en WikiText-2 no es adecuado para tareas de calidad en produccion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplexity | 108.86 |

Telemetria de entrenamiento publicada por el autor:

| Metrica / etapa | Valor |
|---|---|
| PPL causal pre-KD (stage 0) | 231381.18 |
| PPL causal post-KD | 108.86 |
| Delta de perplejidad | -231272.32 |
| Stage 1 (alineamiento con backbone congelado) | 137 pasos (54.4 s), peso coseno 0.25 |
| Stage 2 (KD de representaciones multicapa) | 314 pasos (125.7 s), peso coseno 0.50 |
| Pasos y tiempo totales | 451 pasos / 180.4 s |
| Pico de VRAM | 15788 MB |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas estandar, ni comparativas con el modelo base Qwen2.5-0.5B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~0.5B parametros en FP16 el modelo ocupa del orden de 1 GB de pesos, mas overhead de activaciones y cache KV. El entrenamiento reportado alcanzo 15788 MB de pico en FP16 con parametros maestros FP32.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPU consumer (RTX 3060, RTX 4090) en FP16.
- Opciones de despliegue: la carga oficial es mediante `neuralops.hub.load_surgeried_model` o cargando `Qwen/Qwen2.5-0.5B` con `transformers` y aplicando `apply_qwen_attention_surgery` antes de cargar `attention_weights.safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser una atencion personalizada no es esperable que funcione en motores estandar sin adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-soa-attn-wikitext2` | ~0.5B (denso) | No disponible (entrenado con `seq_len=512`) | PPL WikiText-2 val: 108.86 | MIT | Hugging Face (81 descargas, 0 likes) |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 0.5B (denso) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Alternativas de ~0.5B (p. ej. modelos de la familia Qwen2.5 o SmolLM) | ~0.5B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible |

La comparativa con el modelo base no puede cuantificarse porque la informacion proporcionada no incluye la perplejidad de `Qwen/Qwen2.5-0.5B` en WikiText-2; el unico punto de referencia es la PPL post-cirugia sin entrenamiento (231381.18), que no es comparable con el modelo original.

## Limitaciones y advertencias

- La perplejidad de 108.86 en WikiText-2 es alta para un modelo de 0.5B; indica que la destilacion solo recupera parcialmente el comportamiento del modelo base. No usar en produccion sin evaluacion adicional.
- El checkpoint contiene unicamente los pesos de atencion; no es un modelo autonomo: requiere descargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugia con `apply_qwen_attention_surgery`. Cargar el state dict con `strict=False` puede ocultar claves no cargadas.
- La atencion `soa_attn` es un operador personalizado y el modulo declara soporte de RoPE como "N/A"; la compatibilidad con motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI) no esta documentada.
- Entrenado exclusivamente sobre WikiText-2 en ingles; no hay evidencia de capacidades multilingues, de codigo, de matematicas ni de tool calling tras la cirugia.
- Riesgo de alucinacion no evaluado; no hay benchmarks de fidelidad ni de seguridad.
- Sesgos: no documentados por el autor; al derivar de Qwen2.5-0.5B y ajustarse sobre Wikipedia en ingles, hereda los sesgos del corpus y del modelo base.
- Licencia MIT declarada en la model card, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse antes de uso comercial.
- Los resultados del model-index estan marcados como `verified: false`; son datos declarados por el autor.
- La cita de la model card apunta a un repositorio distinto (`Hooshaai/qwen-2.5-0.5b-soa-attn-wikitext2`) y el enlace de la seccion de benchmark aparece truncado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-soa-attn-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
