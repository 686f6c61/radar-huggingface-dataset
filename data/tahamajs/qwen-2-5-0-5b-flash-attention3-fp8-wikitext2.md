# tahamajs/qwen-2.5-0.5b-flash-attention3-fp8-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-flash-attention3-fp8-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atencion del decodificador por el operador `FlashAttention3FP8` de la libreria NeuralOps, con un patron hibrido 3:1 que conserva 6 capas con la atencion GQA original de Qwen2. Tras la cirugia se aplico una destilacion de conocimiento en dos etapas sobre WikiText-2 para recuperar la calidad del modelo original.

El modelo mantiene la arquitectura Qwen2 (transformer causal autoregresivo, 24 capas, dimension oculta 896, 14 cabezas de consulta y 2 de clave/valor con GQA, RoPE con theta 1.000.000) y un total de 535.364.224 parametros segun los metadatos del Hub. Su interes es fundamentalmente de investigacion: sirve como banco de pruebas reproducible para evaluar el impacto de sustituir atencion softmax por atencion FP8 acelerada en hardware Hopper y para medir cuanto se puede recuperar mediante destilacion de representaciones ocultas.

La relevancia practica es limitada: la perplejidad final en WikiText-2 es de 426,76 frente a 15,38 del modelo base, lo que indica que la destilacion recupera una fraccion minima de la calidad original. Debe tratarse como un artefacto de experimentacion de arquitectura, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal autoregresivo Qwen2 con atencion hibrida 3:1 (18 capas `FlashAttention3FP8` + 6 capas GQA nativas) |
| Parametros totales | 535.364.224 (metadatos del Hub); la model card cita 494M para el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens; no se especifica en esta ficha) |
| Tipos de cuantizacion | FP8 (e4m3fn) en los kernels de atencion; pesos completos en FP16 (1021,18 MB) mas adapter |
| Idiomas soportados | ingles (etiqueta `language: en` en la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia de atencion" determinista con ratio `hybrid_3_1`: las capas con indices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` (18 de 24, el 75%) usan `FlashAttention3FP8` envuelto en `QwenAttentionAdapter`, mientras que las capas `[3, 7, 11, 15, 19, 23]` (6 de 24, el 25%) conservan la atencion softmax GQA preentrenada para mantener el enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador `FlashAttention3FP8` usa precision FP8 (e4m3fn) con kernels FlashAttention-3 en GPU Hopper (SM 9.0+) y hace fallback a PyTorch SDPA en hardware anterior o CPU; el despacho de kernels es de tres niveles (CUDA / Triton / PyTorch) y el adapter gestiona RoPE.

El entrenamiento consistio en una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de cacheado offline de representaciones de NeuralOps:

1. **Etapa 1 (30% del presupuesto, 121 pasos):** alineacion de subespacio con backbone congelado. Solo se entrenan los modulos de atencion y las normalizaciones de capa; embeddings, MLPs y `lm_head` permanecen congelados. Se usa AdamW (`lr=2.0e-4`, `weight_decay=0.01`, clipping de gradiente 1.0) con pesos maestros FP32 y AMP FP16, minimizando la MSE por capa de los estados ocultos mas `0.25 * (1 - cos(h_s, h_t))`.
2. **Etapa 2 (70% del presupuesto, 279 pasos):** destilacion de representaciones de extremo a extremo (la model card se corta antes de detallar la configuracion completa).

## Capacidades

- Generacion de texto causal autoregresiva en ingles, heredada del modelo base Qwen2.5-0.5B.
- Conversacion y generacion de texto segun las etiquetas del Hub (`text-generation`, `conversational`).
- Atencion con GQA y RoPE, con soporte de mascara causal.
- Aceleracion de atencion en FP8 sobre GPU Hopper mediante kernels FlashAttention-3, con fallback automatico a PyTorch SDPA.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido; la calidad efectiva tras la cirugia y la destilacion es muy inferior a la del modelo base (perplejidad 426,76 frente a 15,38).

## Casos de uso

- **Investigacion de arquitecturas de atencion:** banco de pruebas reproducible para medir el efecto de sustituir atencion softmax por atencion FP8 en un transformer pequeno, comparando perplejidad antes y despues de la destilacion.
- **Evaluacion de kernels FlashAttention-3 en FP8:** permite validar el despacho CUDA/Triton/PyTorch y el fallback a SDPA en hardware Hopper frente a pre-Hopper, usando una topologia hibrida 3:1 concreta.
- **Experimentos de destilacion de representaciones:** la telemetria publicada (perplejidad pre-KD de 1.198.067,61 y post-KD de 426,76) sirve como linea base para comparar protocolos de destilacion en dos etapas con backbone congelado.
- **Pruebas de cirugia de pesos y adaptadores:** util para verificar la herencia de tensores `q_proj`/`k_proj`/`v_proj`/`o_proj`, la expansion de cabezas KV de 2 a 14 y la serializacion determinista de pesos.
- **Docencia y prototipado de bajo coste:** con 535M de parametros y formato safetensors de 1,3 GB, cabe en una GPU de consumo para demostrar conceptos de atencion subcuadratica y cuantizacion FP8.
- **No recomendado para atencion al cliente, generacion de codigo en produccion ni tareas conversacionales reales:** la degradacion de perplejidad respecto al modelo base hace que la salida no sea fiable para esos escenarios.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false`) sobre WikiText-2 (`wikitext-2-raw-v1`, split de validacion), secuencia de 512, `batch_size=8`, `grad_accum=4`, en una NVIDIA GeForce RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con atencion softmax GQA exacta |
| Perplejidad del estudiante pre-KD (zero-shot) | 1.198.067,61 | Inmediatamente tras el transplante de 18/24 capas |
| Perplejidad del estudiante post-KD | 426,76 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | -1.197.640,85 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,96% | Recuperacion respecto al pico post-cirugia |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- **VRAM estimada para inferencia:** aproximadamente 1,0-1,1 GB en FP16 para los pesos (1021,18 MB declarados), mas el adapter y las activaciones; en torno a 1,5-2 GB en total para secuencias cortas.
- **GPU recomendadas:** NVIDIA Hopper (H100, H200) para aprovechar los kernels FlashAttention-3 en FP8 (SM 9.0+). En GPU pre-Hopper o CPU el operador hace fallback a PyTorch SDPA y se pierde la aceleracion FP8.
- **GPU de consumo:** cabe en cualquier GPU con 4 GB o mas de VRAM (RTX 3060, RTX 4090, etc.); el autor realizo la destilacion en una RTX 3090 de 24 GB.
- **Opciones de despliegue:** la libreria declarada es `neuralops`, por lo que la carga requiere ese runtime para resolver el operador `flash_attention3_fp8`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato safetensors es estandar, pero la arquitectura modificada exige el adapter de NeuralOps.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-flash-attention3-fp8-wikitext2` | 535.364.224 | no disponible | 426,76 (post-KD, no verificado) | MIT | Hugging Face, requiere NeuralOps |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 494M | hasta 32.768 tokens | 15,38 (referencia del autor) | Apache 2.0 (segun el modelo base; no confirmado en esta ficha) | Hugging Face, ampliamente soportado |
| Alternativas de ~0,5B (p. ej. SmolLM2-360M, Llama-3.2-1B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base muestra una degradacion de perplejidad de mas de 27 veces (426,76 frente a 15,38) a cambio de usar atencion FP8 en 18 de 24 capas.

## Limitaciones y advertencias

- **Degradacion severa de calidad:** la perplejidad post-KD (426,76) sigue siendo muy superior a la del profesor (15,38); el modelo no es apto para generacion fiable en produccion.
- **Metrica no verificada:** el resultado de 426,76 esta marcado como `verified: false` en el model-index; no hay evaluacion independiente.
- **Idioma:** solo se declara ingles; no hay datos de rendimiento multilingue.
- **Dependencia de runtime:** el operador `flash_attention3_fp8` pertenece a NeuralOps; sin esa libreria y su adapter no se puede cargar la topologia hibrida correctamente.
- **Aceleracion condicionada al hardware:** los kernels FP8 FlashAttention-3 solo se activan en GPU Hopper (SM 9.0+); en otros entornos se usa el fallback SDPA, con comportamiento distinto al entrenado.
- **Riesgo de alucinacion:** elevado por la degradacion de la distribucion de probabilidad tras la cirugia y la destilacion parcial.
- **Licencia:** MIT para este checkpoint; el modelo base Qwen2.5-0.5B tiene su propia licencia que debe respetarse al redistribuir.
- **Documentacion incompleta:** la model card se corta durante la descripcion de la etapa 2 de destilacion; faltan detalles de hiperparametros, datos de contexto y evaluaciones adicionales.
- **Sesgos:** no se documentan analisis de sesgos; al derivar de Qwen2.5-0.5B y entrenarse sobre WikiText-2, hereda los sesgos del corpus y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-flash-attention3-fp8-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/flash_attention3_fp8.py
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
