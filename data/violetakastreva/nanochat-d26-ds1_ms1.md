# violetakastreva/nanochat-d26-ds1_ms1

## Resumen

`violetakastreva/nanochat-d26-ds1_ms1` es un modelo de lenguaje causal de ~1.000 millones de parametros (973M) entrenado desde cero con la implementacion PyTorch de `nanochat` de Karpathy. Forma parte de una matriz controlada de 3 x 3 semillas (tres `data_seed` x tres `model_seed`) liberada por la autora violetakastreva con 27 checkpoints intermedios del entrenamiento, desde el paso 0 hasta el paso 10.510 (~11,02B tokens vistos). Esta run concreta corresponde a `data_seed=1` y `model_seed=1`.

El interes no reside en el rendimiento bruto, sino en el diseno experimental: los nueve modelos de la matriz comparten arquitectura, tokenizador, optimizador, calendario de learning rate y perfil de determinismo bit a bit en GPU (`det2`), variando unicamente el orden de los fragmentos de datos y la semilla de inicializacion. Esto lo convierte en un recurso para estudios de varianza entre semillas, alineamiento de representaciones, model stitching y analisis de dinamica de entrenamiento.

La arquitectura es un transformer denso con 26 capas, `d_model=1664` y 13 cabezas de atencion (MHA, `head_dim=128`), con atencion causal completa en todas las capas, RoPE y QK-Norm. El contexto es de 2.048 tokens y el tokenizador es un BPE byte-level de 32.768 entradas compartido por toda la matriz. La loss final de validacion es de 0,696870 bits por byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`nanochat` GPT), 26 capas, atencion completa (`window_pattern = "L"`) |
| Parametros totales | 972.947.534 (863,9M en matrices del transformer, 54,5M en `wte`, 54,5M en `lm_head`, 78 escalares); 918.421.504 como parametros de escalado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en `bfloat16`/`float32`; la model card no menciona cuantizaciones GGUF ni de otro tipo) |
| Idiomas soportados | Ingles (segun la model card; el campo `language` de la ficha declara `en`) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch `.pt` por rama (`model_{step}.pt`) mas `meta_{step}.json` y tokenizador en `tokenizer/tokenizer.pkl` y `tokenizer/token_bytes.pt` |

Datos adicionales de arquitectura relevantes:

| Componente | Valor |
|---|---|
| `d_model` / cabezas / `head_dim` | 1664 / 13 / 128 (MHA) |
| Posicional / normalizacion | RoPE con `base = 100.000`, QK-Norm con escala 1,2x, RMSNorm sin parametros |
| MLP y residuales | MLP ReLU^2 de factor 4x, sin sesgos lineales, `wte` y `lm_head` sin atar (*untied*) |
| Extras de `nanochat` | Token smear gate, mid-layer backout, `resid_lambdas` y `x0_lambdas` por capa, logit softcap 15,0; *value embeddings* desactivados |
| Tokenizador | BPE byte-level estilo GPT-4, vocabulario de 32.768 (`RustBPETokenizer`) |

## Arquitectura y entrenamiento

El modelo sigue la receta `nanochat` GPT en su variante `nove`/`cm12`/`det2`, es decir, sin *value embeddings* (`use_value_embeds = False`) y con atencion causal completa en las 26 capas, sin ventana deslizante. Incorpora QK-Norm, RoPE con base 100.000, MLP con activacion ReLU al cuadrado, normalizacion RMS sin parametros, ausencia de sesgos lineales, logit softcap de 15,0 y matrices de embedding de entrada y salida sin compartir. Ademas anade los componentes propios de `nanochat`: token smear gate, mid-layer backout y lambdas de residual por capa (`resid_lambdas`, `x0_lambdas`).

El entrenamiento se realizo sobre NVIDIA ClimbMix (`karpathy/climbmix-400b-shuffle`, pool de 400 fragmentos de entrenamiento mas un fragmento fijo de validacion), con 1.048.576 tokens por paso y un total de 10.510 pasos, lo que equivale a ~11,02B tokens y una relacion de ~12x respecto a los parametros de escalado. El optimizador es `MuonAdamW` con 40 pasos de warmup, una meseta constante y un decaimiento lineal del 65% iniciado en el paso 3.679 hasta llegar al 5% del LR maximo. El computo se hizo en `bfloat16` con pesos maestros en `float32`, bajo el perfil de determinismo bit a bit en GPU `det2`. La loss final de validacion es de 0,696870 bits por byte, medida sobre 41.943.040 tokens fijos de validacion.

## Capacidades

- Generacion de texto autoregresiva en ingles, con decodificacion en modo greedy (`temperature=0.0`) u otro esquema muestral, como demuestra el codigo de la model card.
- Modelo base de preentrenamiento: no se documenta ajuste por instrucciones, RLHF ni DPO, por lo que no hay capacidades de chat o seguimiento de instrucciones garantizadas.
- Razonamiento y generacion de codigo: no documentados; no hay evaluacion que los respalde.
- Tool calling y function calling: no soportados de forma documentada.
- Uso de agentes y razonamiento multi-paso: no documentados.
- Capacidades multilingues: no disponibles; el unico idioma declarado es el ingles.
- Capacidades especiales: dispone de 27 checkpoints intermedios y una matriz de 9 runs con control de semillas, lo que le habilita para experimentos de alineamiento de representaciones, model stitching y analisis de dinamica de entrenamiento. No dispone de modo de razonamiento ni de capacidades de vision o audio.

## Casos de uso

- Estudio de varianza entre semillas: las nueve runs de la matriz (3 x 3) comparten todos los hiperparametros y difieren solo en `data_seed` y `model_seed`, por lo que se pueden comparar directamente checkpoints de igual paso para cuantificar la variabilidad atribuible a inicializacion y a orden de datos.
- Alineamiento de representaciones y model stitching: al existir runs con `model_seed` identico pero `data_seed` distinto, es posible coser capas de un modelo en otro y medir la compatibilidad de las representaciones intermedias sin confundir el efecto con diferencias de inicializacion.
- Analisis de dinamica de entrenamiento: los 27 checkpoints (paso 0, potencias de 2, multiplos de 1.000, inicio del decaimiento en 3.679 y paso final 10.510) permiten trazar la evolucion de metricas internas y de la loss de validacion a lo largo de las fases de warmup, meseta y decaimiento.
- Investigacion de interpretabilidad: los tags incluyen `interpretability` y la arquitectura desactiva *value embeddings* y usa atencion completa en todas las capas, lo que simplifica el analisis de patrones de atencion y de residuales en un modelo de tamano manejable.
- Linea base de preentrenamiento para experimentos de scaling: con 973M parametros, 11,02B tokens vistos y una relacion de 12x, funciona como referencia controlada de receta `nanochat` para comparar nuevas variantes de optimizador, atencion o datos.
- Prototipado de inferencia y generacion de texto en ingles: el modelo se carga con el loader nativo (`nanochat.checkpoint_manager.build_model`), lo que permite ejecutar pruebas de forward y decodificacion greedy sobre un checkpoint de 973M en GPU unica o en CPU, segun el ejemplo de la model card.
- Reproducibilidad determinista: el entrenamiento se ejecuto bajo el perfil `det2` de determinismo bit a bit en GPU, de modo que los resultados sirven de referencia reproducible para validar implementaciones propias de la receta.

## Benchmarks y rendimiento

La unica metrica de rendimiento publicada en la informacion disponible es la loss de validacion en bits por byte (BPB) del propio modelo, frente a la de los otros runs de la matriz. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

| Metrica | Valor |
|---|---|
| Validation BPB final (`ds1_ms1`, paso 10.510) | 0,696870 |
| Tokens de validacion usados para la medida | 41.943.040 |
| Tokens de entrenamiento vistos | ~11,02B |
| Relacion tokens/parametros de escalado | ~12x |
| Perfil de calculo | `bfloat16` con pesos maestros en `float32`, determinismo `det2` |

La model card indica que el archivo `validation_bpb.csv` contiene los 27 pasos de las nueve runs, pero los valores concretos de los demas runs no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB en `bfloat16` para los pesos (973M x 2 bytes), mas el consumo de activaciones y caché KV para 2.048 tokens de contexto; el repositorio completo ocupa 102,1 GB, pero eso corresponde a los 27 checkpoints, no a la inferencia de uno solo.
- GPU recomendadas para el checkpoint completo en `bfloat16`: cualquiera con 8 GB o mas de VRAM; una RTX 4090, A100 40/80 GB o H100 son suficientes y dejan margen amplio de batcheado.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM en `bfloat16`, y previsiblemente en tarjetas mas pequenas si se cuantiza, aunque la model card no documenta cuantizaciones.
- Opciones de despliegue: no se anuncia soporte de vLLM, TGI, llama.cpp ni Ollama; la model card indica explicitamente que el modelo usa la implementacion PyTorch `GPT` de `nanochat` y no `transformers`. El flujo documentado es clonar el repositorio `violeta-kastreva/nanochat` en el commit `d3c1f950bc4cb80c37f2f5bb5c346ce15907555e`, instalar con `uv sync --extra gpu` (o `--extra cpu`), descargar el checkpoint con `huggingface_hub.hf_hub_download` indicando `revision="step-XXXXXX"` y cargarlo con `nanochat.checkpoint_manager.build_model`.
- Latencia y throughput estimados: no disponibles. En CPU hay que definir `NANOCHAT_DTYPE=float32` antes de importar `nanochat` para que la ejecucion sea limpia en `float32`.
- Nota de carga: cada checkpoint vive en su propia rama (`step-000000` a `step-010510`); la rama `main` solo contiene metadatos, metricas y el tokenizador compartido.

## Comparativa con modelos similares

No dispongo de datos de benchmarks publicados en la informacion proporcionada para modelos comparables, por lo que la comparativa se limita a caracteristicas estructurales. Los modelos candidatos de la misma categoria (transformer denso de ~1B parametros con licencia permisiva y tokenizador BPE de ~32K) serian familias como Llama 3.2 1B, Qwen2.5 0.5B/1.5B o SmolLM2 1.7B, pero sus cifras concretas de contexto, licencia y disponibilidad no se han facilitado en esta busqueda y no se inventan aqui.

| Aspecto | `nanochat-d26-ds1_ms1` | Alternativas ~1B (datos no disponibles en la fuente) |
|---|---|---|
| Parametros | 973M | No disponible |
| Contexto | 2.048 tokens | No disponible |
| Licencia | MIT | No disponible |
| Idiomas | Ingles | No disponible |
| Formato de pesos | `.pt` de PyTorch (nanochat), no `transformers` | No disponible |
| Checkpoints intermedios | 27 pasos, matriz de 9 runs con semillas controladas | No disponible |
| Benchmarks publicados | Solo validation BPB | No disponible |

## Limitaciones y advertencias

- Es un modelo base de preentrenamiento sin ajuste por instrucciones ni RLHF/DPO: no debe esperarse comportamiento de asistente ni cumplimiento fiable de consignas.
- Ventana de contexto reducida: 2.048 tokens, lo que limita tareas de recuperacion en contexto largo, resumen de documentos extensos o conversaciones multi-turno largas.
- Idioma: solo se declara ingles, sin datos de cobertura multilingue; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea pobre.
- Riesgo de alucinacion: por su tamano y porque solo se ha medido BPB, no existe evaluacion de factualidad, sesgo ni seguridad; debe asumirse riesgo de generacion facticamente incorrecta.
- Sesgos conocidos: no documentados por la autora; los modelos entrenados con corpus web tipo ClimbMix heredan los sesgos del dataset, pero no se han publicado analisis especificos.
- Restricciones de licencia: MIT, por lo que el uso comercial esta permitido sin restricciones relevantes, si bien la licencia se aplica al modelo y no cubre necesariamente los terminos del dataset de entrenamiento, que no se detallan.
- Caveat de produccion: no hay integracion con `transformers`; requiere el repositorio `nanochat` en un commit concreto (`d3c1f950...`) y su loader nativo, lo que anade una dependencia no estandar y no hay soporte documentado en servidores de inferencia habituales (vLLM, TGI, Ollama).
- Carga de checkpoints: hay que especificar la rama correcta con `revision="step-XXXXXX"`; cargar desde `main` no da pesos.
- Baremo de prestaciones: la unica metrica disponible es validation BPB del propio entrenamiento; no hay benchmarks externos que permitan compararlo objetivamente con modelos comerciales o academicos.
- Repositorio sin traccion: 0 descargas y 0 likes en la fecha de consulta, sin comunidad ni mantenimiento externo demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/violetakastreva/nanochat-d26-ds1_ms1
- Repositorio de codigo `nanochat` (commit fijado en la model card): https://github.com/violeta-kastreva/nanochat/tree/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e
- Dataset de entrenamiento mencionado (`karpathy/climbmix-400b-shuffle`): no se ha proporcionado URL concreta en la informacion disponible.
- Checkpoint intermedio de ejemplo (rama `step-000000`): https://huggingface.co/violetakastreva/nanochat-d26-ds1_ms1/tree/step-000000 (rama citada en la model card; la URL se construye a partir del ID del repositorio).

No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
