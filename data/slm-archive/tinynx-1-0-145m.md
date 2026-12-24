# SLM-Archive/TinyNX-1.0-145M

## Resumen

TinyNX-1.0-145M es un modelo de lenguaje pequeno (SLM) de tipo base, desarrollado por SLM-Archive (repositorio original en TinyNX), pensado como modelo fundacional para investigacion y despliegue en entornos con recursos muy limitados. Con 144.721.277 parametros fisicos y una arquitectura hibrida GatedDeltaNet + Gated GQA de 28 capas, el modelo combina mecanismos de estado recurrente con atencion agrupada, una apuesta tecnica poco comun en la franja de los 100-200 millones de parametros.

El modelo fue entrenado desde cero sobre 59.000 millones de tokens en un unico GPU RTX PRO 6000 Blackwell (96 GB), lo que lo convierte en un caso de estudio de eficiencia en tokens y de entrenamiento de bajo presupuesto. Su ventana de contexto es de 4.096 tokens y el vocabulario es un BPE propio de 36.864 entradas. La relevancia actual reside en dos aspectos: la arquitectura hibrida (que podria ofrecer mejor escalado de contexto y memoria que un transformer puro a este tamano) y la licencia Apache 2.0, que permite uso comercial sin restricciones.

Se distribuye en formato safetensors con codigo personalizado (`trust_remote_code=True`), solo soporta ingles y se publica como modelo base, sin ajuste instructivo ni alineamiento declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida GatedDeltaNet + Gated GQA, transformer con 28 capas fisicas |
| Parametros totales | 144.721.277 (metadatos del Hub: 144.983.437) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; las cuantizaciones GGUF/AWQ/GPTQ no estan documentadas por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo personalizado, `custom_code`) |
| Vocabulario | BPE propio, 36.864 entradas |
| Tamano del repositorio | 0.6 GB |

## Arquitectura y entrenamiento

TinyNX-1.0-145M es un modelo hibrido que combina capas GatedDeltaNet (mecanismo de atencion lineal con estado recurrente) con capas de atencion Gated GQA (Grouped Query Attention), repartidas en 28 capas fisicas y con un vocabulario BPE personalizado de 36.864 tokens. El contexto maximo es de 4.096 tokens. Este diseno busca reducir el coste cuadratico de la atencion clasica manteniendo capacidad de recuperacion de informacion a corta distancia, y es el principal punto de diferenciacion frente a transformers densos del mismo tamano.

El entrenamiento se realizo en tres fases sobre una unica GPU RTX PRO 6000 Blackwell de 96 GB, con un total de 59.000 millones de tokens: (1) preentrenamiento base con 30.000 millones de tokens sobre un corpus mixto de ClimbMix, Nemotron-CC-Math y FinePhrase; (2) una fase de autoentrenamiento de 4.000 millones de tokens usando datos generados por el propio modelo y depurados por un pipeline propietario; y (3) un cooldown final de 25.000 millones de tokens. Las fuentes de datos listadas en la model card incluyen ademas Nemotron-ClimbMix, FinePhrase, Nemotron-CC-Math-v1, TinyPython, TxT360-v2 y FineMath. No se documenta el uso de RLHF, DPO ni de ninguna tecnica de alineamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles con continuidad de contexto hasta 4.096 tokens.
- Modelo base: completa texto y patrones, pero no esta ajustado para seguir instrucciones ni para conversacion multi-turno.
- Razonamiento basico y sentido comun: obtiene 42,31 en HellaSwag y 66,10 en PIQA, dentro del rango esperado para un modelo de ~145M.
- Aritmetica y matematicas basicas: 46,40 de precision normalizada en ArithMark 3.0, con parte del corpus de entrenamiento dedicado (Nemotron-CC-Math, FineMath).
- Codigo en Python: el dataset TinyPython apunta a capacidades de codigo basicas, aunque no hay benchmarks de codigo publicados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: no; solo ingles declarado.
- Capacidades especiales: ninguna documentada (sin modo think, vision ni audio).

## Casos de uso

- Experimentacion academica en arquitecturas hibridas: util para reproducir y comparar frente a transformers densos del mismo tamano bajo restricciones de presupuesto (59B tokens, una sola GPU), ya que la model card incluye scripts de benchmark y una comparativa de eficiencia por tokens.
- Fine-tuning ligero para tareas de dominio en ingles: con 145M de parametros cabe en una GPU de gama media para LoRA o ajuste completo, ideal para clasificacion, resumen o correccion de estilo sobre corpus pequenos.
- Prototipado de motores de autocompletado y generacion en entornos embebidos: el peso total del repo (0.6 GB) y el bajo numero de parametros permiten desplegarlo en CPU o en GPUs de consumo sin infraestructura dedicada.
- Evaluacion comparativa de mecanismos de atencion: el modelo sirve como baseline publico para medir el impacto de GatedDeltaNet en tareas de sentido comun (HellaSwag, PIQA) y de aritmetica (ArithMark 3.0).
- Base para destilacion hacia modelos aun mas pequenos: al estar entrenado con un pipeline de autoentrenamiento documentado, es un punto de partida para destilar su comportamiento en modelos de 50-100M.
- Generacion de continuaciones de texto de dominio tecnico en ingles: los corpus matematicos (Nemotron-CC-Math, FineMath) y de codigo (TinyPython) permiten uso en completado de formulas, enunciados y fragmentos de codigo, siempre con post-procesado y validacion.
- Investigacion sobre epocas y cooldown en SLMs: el desglose publico en tres fases (30B + 4B + 25B tokens) permite estudiar experimentalmente el efecto del cooldown de 25B tokens en modelos de este tamano.

## Benchmarks y rendimiento

Metrica empleada: precision normalizada (`acc_norm`) en evaluacion zero-shot.

| Benchmark | Metrica | Puntuacion | Herramienta |
|---|---|---:|---|
| ARC-Challenge | acc_norm | 31,31 | lm-evaluation-harness 0.4.13 |
| HellaSwag | acc_norm | 42,31 | lm-evaluation-harness 0.4.13 |
| PIQA | acc_norm | 66,10 | lm-evaluation-harness 0.4.13 |
| ARC-Easy | acc_norm | 56,27 | lm-evaluation-harness 0.4.13 |
| ArithMark-3 | acc_norm | 46,40 | Script oficial ArithMark 3.0 |
| Media de los cinco | acc_norm | 48,48 | Media aritmetica |

Notas de reproducibilidad: la model card indica `lm_eval` 0.4.13 con `dtype=float16`, `batch_size=32`, `device=cuda:0` para HellaSwag, ARC-Challenge, ARC-Easy y PIQA, y ArithMark 3.0 con `dtype=float32`, `batch_size=8` y `max_context=1024`. La precision bruta de ArithMark-3 es 46,10. Ninguna de las metricas esta marcada como verificada por un tercero en el `model-index`.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,3 GB de pesos, mas activaciones y cache KV, lo que situa el uso realista por debajo de 1 GB para contexto corto.
- VRAM estimada en int8: alrededor de 0,15 GB de pesos; en int4, unos 0,08 GB (cuantizaciones no publicadas oficialmente, a estimar por el usuario).
- GPU recomendadas: cualquiera con 2 GB o mas; el entrenamiento se realizo en una RTX PRO 6000 Blackwell de 96 GB.
- GPU de consumo: cabe sin problema en GTX 1650, RTX 2060, RTX 3060, RTX 4060 y superiores; tambien funciona en CPU y en Apple Silicon.
- Opciones de despliegue: Hugging Face `transformers` con `trust_remote_code=True` es la ruta oficial; vLLM, llama.cpp, Ollama y TGI no estan confirmados por el autor, y al ser una arquitectura hibrida con codigo personalizado pueden requerir portes especificos.
- Latencia y throughput: no se publican medidas. Con 145M de parametros y 4.096 tokens de contexto se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras verificables en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Idiomas |
|---|---|---|---|---|---|
| TinyNX-1.0-145M | 144,7M | 4.096 | HellaSwag 42,31; ARC-C 31,31; ARC-E 56,27; PIQA 66,10; ArithMark-3 46,40 | Apache 2.0 | en |
| SmolLM2-135M | ~135M | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | en (ampliable) |
| Pythia-160M | ~160M | 2.048 (segun documentacion conocida del modelo) | no disponible en esta ficha | Apache 2.0 | en |
| Qwen2.5-0.5B | ~0,5B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (versiones base) | multilingue |

La comparativa cuantitativa frente a estas alternativas no se puede establecer con la informacion disponible: la model card de TinyNX no incluye la tabla numerica de comparacion (la grafica `assets/benchmarks.svg` menciona "Peer SLMs", pero los valores de los pares no estan incluidos en los datos proporcionados). El diferencial objetivo es la arquitectura hibrida y el bajo presupuesto de entrenamiento (59B tokens en una sola GPU), que la card representa en la grafica de eficiencia por tokens.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no debe usarse como asistente conversacional ni para seguir instrucciones sin fine-tuning previo.
- Solo ingles: el vocabulario y los datos de entrenamiento no cubren castellano; el rendimiento en otros idiomas sera deficiente.
- Ventana de contexto corta: 4.096 tokens, insuficiente para documentos largos, RAG con muchos fragmentos o conversaciones extensas.
- Riesgo de alucinacion: al ser un modelo de 145M entrenado con 59B tokens, la precision factual es baja; cualquier uso en produccion exige validacion y filtros.
- Benchmarks no verificados: todas las puntuaciones del `model-index` tienen `verified: false` y proceden del propio autor.
- Codigo personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de desplegar en produccion.
- Fase de autoentrenamiento con pipeline propietario: la model card menciona un pipeline de autoentrenamiento cerrado cuyos detalles no se detallan; la composicion exacta de esos 4B tokens no es verificable.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, con las obligaciones habituales de atribucion y notificacion de cambios. No se declaran restricciones adicionales, aunque la card recomienda consultar la seccion de licencia sobre el pipeline de autoentrenamiento.
- Madurez: el repositorio tiene 0 descargas y 1 "like" en el momento de la consulta; se trata de un modelo muy reciente, sin ecosistema ni soporte comunitario consolidado.
- Compatibilidad limitada: al no publicarse pesos GGUF ni soporte en motores de inferencia populares, el despliegue eficiente depende de `transformers` y del codigo personalizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Archive/TinyNX-1.0-145M
- Repositorio original citado en la card: https://huggingface.co/TinyNX/TinyNX-1.0-145M/
- lm-evaluation-harness 0.4.13: https://github.com/EleutherAI/lm-evaluation-harness
- ArithMark 3.0 (dataset): https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset nvidia/Nemotron-ClimbMix (referenciado en la card)
- Dataset HuggingFaceFW/finephrase (referenciado en la card)
- Dataset nvidia/Nemotron-CC-Math-v1 (referenciado en la card)
- Dataset BertilBraun/TinyPython (referenciado en la card)
- Dataset IFM/TxT360-v2 (referenciado en la card)
- Dataset HuggingFaceTB/finemath (referenciado en la card)
