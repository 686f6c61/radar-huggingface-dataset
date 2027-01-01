# violetakastreva/nanochat-d26-ds0_ms0

## Resumen
`violetakastreva/nanochat-d26-ds0_ms0` es un modelo de lenguaje causal de aproximadamente 973 millones de parametros (973M en total, 918M en parametros de escalado), entrenado desde cero con la arquitectura GPT de Karpathy (`nanochat`) y publicoado por el usuario violetakastreva en Hugging Face. Se trata de la ejecucion `ds0_ms0` (`data_seed=0`, `model_seed=0`) de una rejilla controlada de 3 × 3 semillas, con 27 checkpoints intermedios desde el paso 0 hasta el paso 10.510 (~11,0B tokens vistos), y alcanza una perdida de validacion final de 0,696687 bits por byte.

El modelo esta disenado para estudios de interpretabilidad, analisis de varianza entre semillas y alineacion de representaciones: las nueve ejecuciones comparten exactamente la misma arquitectura, tokenizador, optimizador y perfil determinista (`det2`), variando unicamente la semilla de datos y la de inicializacion. Su contexto es de 2.048 tokens, con atencion causal completa en las 26 capas, `d_model=1664` y 13 cabezas de atencion.

Su relevancia actual es metodologica mas que de producto: frente a modelos追上 de escala similar orientados a consumo, este repositorio publica la trayectoria completa de entrenamiento checkpoint a checkpoint bajo determinismo bit a bit, lo que permite estudiar dinamicas de entrenamiento y comparar modelos emparejados por semilla, algo poco habitual en modelos abiertos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (GPT de `nanochat`), 26 capas, `d_model=1664`, 13 cabezas (MHA, `head_dim=128`), RoPE (base 100.000), QK-Norm (escala 1,2×), MLP ReLU² 4×, RMSNorm sin parametros, sin biases lineales, `wte` y `lm_head` destados (untied), logit softcap 15,0 |
| Parametros totales | 972.947.534 (863,9M matrices transformer, 54,5M `wte`, 54,5M `lm_head`, 78 escalares) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (checkpoints publicados en `bfloat16` de computo / `float32` de pesos maestros; no se documentan versiones cuantizadas GGUF/INT8/INT4) |
| Idiomas soportados | Ingles (`en` segun la model card; campo de idiomas vacio/indisponible en metadatos) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) + metadatos JSON (`meta_XXXXXX.json`); tokenizador en `tokenizer.pkl` y `token_bytes.pt` |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura GPT implementada en `nanochat` por violeta-kastreva (commit fijado `d3c1f950bc4cb80c37f2f5bb5c346ce15907555e`), sin embeddings de valor (`use_value_embeds = False`) y con atencion causal completa en todas las capas (`window_pattern = "L"`). Incluye componentes propios de la receta `nanochat`: compuerta de "token smear", "mid-layer backout" y lambdas por capa (`resid_lambdas`, `x0_lambdas`). El tokenizador es un BPE byte-level al estilo GPT-4 con vocabulario de 32.768 tokens (`RustBPETokenizer`), compartido por las nueve ejecuciones de la rejilla.

El entrenamiento utilizo NVIDIA ClimbMix (`karpathy/climbmix-400b-shuffle`, 400 shards de entrenamiento y un shard de validacion fijo) con el optimizador `MuonAdamW` y un presupuesto de 1.048.576 tokens por paso durante 10.510 pasos (~11,02B tokens, 12× los parametros de escalado). El calendario de learning rate consiste en 40 pasos de warmup, una meseta constante y un warmdown lineal del 65% desde el paso 3.679 hasta el 5% del LR pico. Se entrenó en `bfloat16` con pesos maestros en `float32` bajo el perfil de determinismo bit a bit en GPU `det2`. No se documenta RLHF ni DPO.

## Capacidades
- Generacion de texto autoregresiva condicionada a prompt (idioma ingles).
- Finalizacion de texto y modelado de lenguaje en dominio general sobre ClimbMix.
- Vulnerabilidad a gradiente/representaciones estudiables: checkpoints intermedios para analisis de alineacion de representaciones y "model stitching".
- Inferencia por lotes y generacion codiciosa (`temperature=0.0`) mediante el loader nativo de `nanochat`.
- Soporte de `torch.compile` y ejecucion en CPU con `NANOCHAT_DTYPE=float32`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso
- **Estudio de varianza entre semillas**: comparando `ds0_ms0` con los otros 8 runs de la rejilla (misma arquitectura y paso) se puede medir cuanto de la perdida final se debe a la semilla de datos o de inicializacion, util en metodologia de entrenamiento.
- **Analisis de dinamicas de entrenamiento**: los 27 checkpoints permiten trazar la curva de perdida de validacion por paso bajo un perfil determinista, ideal para reproducir experimentos de curricula de datos.
- **Model stitching y alineacion de representaciones**: el diseno emparejado por `model_seed`/`data_seed` facilita emparejar capas entre ejecuciones para estudiar transferencia de conocimiento intermedia.
- **Investigacion de interpretabilidad**: una arquitectura relativamente pequena (~973M) con checkpoints intermedios es adecuada para sondear neuronas, cabezas de atencion y circuitos sin depender de GPU de centros de datos.
- **Evaluacion de tokenizacion BPE byte-level**: util para probar transferencia a otros dominios en ingles con el mismo tokenizador de 32.768 tokens en todos los runs.
- **Prototipado de infraestructura de inferencia**: al cargarse con el loader minimo de `nanochat` (sin `transformers`), sirve para probar pipelines de descarga, cache y ejecucion en CPU/GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada. Los unicos datos disponibles son de perdida de validacion:

| Metrica | Valor |
|---|---|
| Validacion bits per byte (BPB) | 0,696687 a paso 10.510 |
| Tokens de validacion usados | 41.943.040 |
| Pasos de entrenamiento | 10.510 |
| Tokens entrenados | ~11,02B |

## Requisitos de hardware
- **VRAM estimada para inferencia en bfloat16/float16**: el modelo tiene ~973M parametros, lo que equivale a ~2 GB de pesos en bfloat16; con sobrecarga de activaciones (contexto 2.048) cabe holgadamente en torno a 3-4 GB de VRAM. En `float32` se situaria alrededor de 4 GB.
- **GPU recomendadas**: RTX 3090/4090 (24 GB) para inferencia comoda; A100/H100 para entrenamiento o inferencia a gran lote. Se puede ejecutar en CPU en `float32` segun la model card.
- **Consumer GPU**: si, cualquier GPU con >=4 GB de VRAM (RTX 3060/4060) podria cargarlo; sin datos experimentales publicados.
- **Despliegue**: el loader nativo es `nanochat` (`build_model`), no soportado directamente por `transformers`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nanochat-d26-ds0_ms0` | ~973M | 2.048 | BPB val 0,6967 (checkpoint final) | MIT | Hugging Face (27 ramas de checkpoint) |
| GPT-2 (1.5B) | 1.548M | 1.024 | No comparable en la informacion disponible | MIT | Hugging Face / OpenAI |
| SmolLM2 (135M / 360M / 1.7B) | hasta 1.7B | 8.192 | No comparable en la informacion disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B | 1.54B | 32.768 | No comparable en la informacion disponible | Apache 2.0 (salvo excepciones) | Hugging Face |

No se dispone de resultados de benchmarks en la informacion proporcionada para hacer una comparativa numerica rigurosa; los modelos de la tabla se citan por cercania de escala y disponibilidad.

## Limitaciones y advertencias
- **Sesgos**: entrenado sobre ClimbMix (datos web en ingles), sin filtrado documentado ni RLHF/DPO, por lo que puede reproducir sesgos y contenido toxico del corpus.
- **Riesgo de alucinacion**: al ser un modelo de 973M entrenado en ~11B tokens con contexto corto (2.048), es propenso a errores factuales y alucinaciones; no es apto para uso en produccion fiable sin supervision.
- **Idioma**: soporte practicamente limitado al ingles; el campo de idiomas figura como no disponible en los metadatos.
- **Contexto corto**: 2.048 tokens frente a 32K-128K de modelos contemporaneos.
- **Licencia MIT**: permisiva para uso comercial, pero no hay garantias de exactitud ni de idoneidad; el determinismo `det2` es especifico de la configuracion experimental de GPU usada.
- **Formatos**: no hay conversiones GGUF ni integracion con herramientas estandar; el uso requiere clonar el repo `nanochat` en el commit fijado.
- **Tamano del repositorio**: 102,1 GB repartidos en ramas; descargar todos los checkpoints es costoso y hay que seleccionar la revision concreta.
- **Despliegue en produccion**: no se documentan servicios de hosting, SLA ni latencia; la carga en CPU exige `float32`.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/violetakastreva/nanochat-d26-ds0_ms0
- Repositorio `nanochat` (commit fijado): https://github.com/violeta-kastreva/nanochat/tree/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e
- Dataset ClimbMix: `karpathy/climbmix-400b-shuffle` (referenciado en la model card; no se dispone de URL directa en la informacion proporcionada)
- Checkpoint base (step-000000): https://huggingface.co/violetakastreva/nanochat-d26-ds0_ms0/tree/step-000000
- No se han encontrado papers, blogs, demos ni otros enlaces en la informacion proporcionada.
