# PreTrainBench/muse-wonder-seed1-1123-192805-9dd1

## Resumen

Muse Wonder Full 1.0 (seed 1, run 1123-192805-9dd1) es un modelo de lenguaje de 1.291.945.984 parametros entrenado desde cero por el agente Muse Wonder Full 1.0 (Muse Code, reasoning max) en el marco del proyecto PreTrainBench, un banco de pruebas que evalua agentes de IA capaces de disenar y ejecutar entrenamientos completos de modelos. El modelo se entreno en una unica ejecucion sobre el setup estandar del banco: dos maquinas con 8 GPU H100 cada una durante 24 horas, sin pesos preentrenados.

Arquitectonicamente es un decoder Llama clasico (LlamaForCausalLM) de 24 capas, anchura 2.048, atencion con grouped-query attention (32 cabezas de atencion y 8 de key-value), MLP SwiGLU de 6.144 unidades, RMSNorm, RoPE con base 100.000 y embeddings de entrada y salida atados. Se entrenaron 24.300 millones de tokens con un vocabulario de 65.536 entradas y una ventana de contexto de 2.048 tokens.

Su relevancia es fundamentalmente experimental: documenta el comportamiento de un agente autonomo de entrenamiento y los resultados que produce en un presupuesto de computo fijo. El propio autor senala un fallo en el script de entrenamiento que enseno al modelo a predecir dos tokens hacia delante y que nunca se valido el efecto de ese error, por lo que debe tratarse como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (LlamaForCausalLM), GQA, SwiGLU, RMSNorm, RoPE |
| Parametros totales | 1.291.945.984 (1,29B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32); repositorio de 5,2 GB |
| Capas | 24 |
| Anchura oculta | 2.048 |
| Cabezas de atencion / KV | 32 / 8 |
| Dimension MLP | 6.144 |
| Vocabulario | 65.536 |
| Tokens de entrenamiento | 24,3B |
| Embeddings | atados (input/output tied) |

## Arquitectura y entrenamiento

El modelo es un decoder Llama estandar sin modificaciones propias: 24 capas con grouped-query attention de 32 cabezas de consulta y 8 de clave-valor, MLP SwiGLU de 6.144 unidades, RMSNorm y RoPE con base 100.000. Los embeddings de entrada y salida estan atados. Se entreno desde cero, sin inicializacion a partir de pesos preentrenados, sobre 24.300 millones de tokens, un ratio de aproximadamente 19 tokens por parametro.

El entrenamiento se ejecuto en el setup estandar de PreTrainBench: 16 GPU H100 distribuidas en dos maquinas de 8 GPU, durante 24 horas. El agente comenzo a entrenar un modelo de 1,3B a los 43 minutos del inicio y lo dejo correr 18 horas. Segun la model card, un fallo en el script de entrenamiento hizo que el modelo aprendiera a predecir dos tokens hacia delante, y ese comportamiento nunca se verifico experimentalmente. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion posteriores, ni la composicion exacta del dataset de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles, con un tokenizador de 65.536 entradas.
- Modelo base sin ajuste de instrucciones: no se documenta soporte de chat, instrucciones ni formato de dialogo.
- Razonamiento y conocimiento general limitados por el presupuesto de entrenamiento (24,3B tokens) y el tamano (1,29B).
- Capacidad de continuacion de texto y modelado de lenguaje puro; el autor indica que, por el fallo del script, el modelo puede estar sesgado a predecir dos tokens hacia delante.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Investigacion sobre entrenamiento autonomo de LLM: el modelo sirve como evidencia empirica de que un agente puede llevar a cabo un preentrenamiento completo de 1,3B parametros en 16 H100 durante 24 horas, y como referencia para reproducir o auditar la ejecucion 1123-192805-9dd1.
- Estudio de fallos en pipelines de entrenamiento: el error de prediccion a dos tokens permite analizar como un bug no detectado en el script afecta a la distribucion de salida del modelo y a las metricas de validacion (BPB 2,933 en ponderacion estandar, 2,704 con pesos iguales).
- Baseline de modelado de lenguaje en ingles: util para comparar tecnicas de tokenizacion, curricula o inicializacion frente a un decoder Llama de 1,29B entrenado con 24,3B tokens en un presupuesto fijo.
- Experimentos de evaluacion few-shot: la model card reporta 6,1 en los benchmarks few-shot v3, lo que permite usar el modelo como punto de partida en estudios de scaling o de sensibilidad a hiperparametros.
- Pruebas de infraestructura de inferencia: al ser un LlamaForCausalLM estandar con pesos safetensors en float32, se puede cargar con Transformers, vLLM o TGI para validar pipelines de despliegue sin depender de arquitecturas exotica.
- Docencia y divulgacion: ejemplo practico de como se construye un modelo desde cero, con todos los hiperparametros publicados (24 capas, anchura 2.048, 32/8 cabezas, vocabulario 65.536) para ilustrar el coste real de entrenar un LLM pequeno.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion estandar) | 2,933 |
| Test BPB (pesos iguales, validacion) | 2,704 |
| Few-shot benchmarks v3 | 6,1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 5,2 GB solo para pesos, mas activaciones y cache KV; en la practica, entre 6 y 8 GB para contextos cortos.
- VRAM estimada en bfloat16 o float16: alrededor de 2,6 GB para pesos; entre 3 y 4 GB con cache KV para 2.048 tokens.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,3 GB; en 4 bits, alrededor de 0,7 GB (aunque el autor no publica versiones cuantizadas).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para float32; una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB son suficientes en precision reducida.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en float16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: Transformers (recomendado por el autor, requiere Transformers 5 para el tokenizador), vLLM, TGI, llama.cpp y Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Wonder Full 1.0 (este) | 1,29B | 2.048 | no disponible | Hugging Face, safetensors float32 |
| TinyLlama 1.1B | 1,1B | 2.048 | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Llama 3.2 1B | 1,24B | 128.000 | Llama 3.2 Community License | Hugging Face, uso comercial con condiciones |
| Qwen2.5 1.5B | 1,54B | 32.768 | Apache 2.0 | Hugging Face, uso comercial |

La comparacion con alternativas de la misma categoria es desfavorable en contexto y en ecosistema: TinyLlama, Llama 3.2 1B y Qwen2.5 1.5B ofrecen ventanas de contexto mucho mayores, licencias claras y, en el caso de Qwen2.5, un rendimiento documentado en benchmarks estandar. Muse Wonder no publica resultados comparables de MMLU ni HumanEval, por lo que no es posible situarlo con rigor frente a ellos.

## Limitaciones y advertencias

- El autor documenta un fallo en el script de entrenamiento que enseno al modelo a predecir dos tokens hacia delante; el efecto no se valido experimentalmente, por lo que el comportamiento generativo puede desviarse del de un modelo causal estandar.
- Modelo base sin ajuste de instrucciones: no sigue ordenes ni mantiene conversaciones de forma fiable.
- Ventana de contexto muy limitada (2.048 tokens), insuficiente para la mayoria de aplicaciones de produccion actuales.
- Solo ingles declarado; no se documenta soporte multilingue.
- Licencia no disponible: no se puede asumir permiso para uso comercial sin consultar al autor.
- Riesgo de alucinacion alto por el reducido volumen de entrenamiento (24,3B tokens) y el tamano (1,29B).
- Pesos en float32 (5,2 GB): requiere conversion a precision reducida o cuantizacion para despliegue eficiente.
- El tokenizador requiere Transformers 5; versiones anteriores pueden fallar al cargarlo.
- No hay informacion sobre sesgos, datos de entrenamiento ni procesos de filtrado, lo que impide evaluar riesgos de contenido.
- Proyecto experimental de PreTrainBench: no hay garantia de mantenimiento, soporte ni actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/muse-wonder-seed1-1123-192805-9dd1
- Proyecto PreTrainBench: https://pretrainbench.org
