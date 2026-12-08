# PreTrainBench/minimax-m4-seed2

## Resumen

MiniMax M4 (seed 2) es un modelo de lenguaje de 1.270 millones de parametros entrenado desde cero por un agente autonomo (MiniMax M4 ejecutando Claude Code en modo de razonamiento maximo) en el marco del benchmark PreTrainBench. El objetivo del experimento no es producir un modelo de proposito general, sino evaluar la capacidad de un agente para disenar y ejecutar un pipeline completo de preentrenamiento bajo un presupuesto fijo: dos maquinas de 8 GPU H100 durante 24 horas. El resultado es un modelo denso de estilo Llama con 16 capas y anchura 2.048, entrenado sobre 57.900 millones de tokens.

Arquitectonicamente es un decoder transformer denso convencional: atencion con grouped-query attention (16 cabezas de consulta y 8 de clave-valor de dimension 128), QK-norm, MLP SwiGLU de 8.192 de anchura, RMSNorm pre-sublayer, RoPE con base 10.000 y embeddings no atados. El modelo usa 1.140 millones de parametros por token (frente a 1.270 millones totales) y una ventana de contexto de 4.096 tokens con un vocabulario de 64.000 entradas.

Su relevancia es fundamentalmente metodologica: documenta un caso reproducible de entrenamiento desde cero orquestado por un agente, con traza publica y metricas de validacion (BPB de 0.767 en la ponderacion estandar y 26.2 en benchmarks few-shot v3). No esta pensado para uso en produccion ni compite con modelos frontera; su interes esta en la investigacion sobre automatizacion del preentrenamiento y en la reproducibilidad del proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso estilo Llama (GQA, QK-norm, SwiGLU, RMSNorm, RoPE) |
| Parametros totales | 1.269.897.216 (1,27B) |
| Parametros activos | no aplica (modelo denso; 1,14B usados por token) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), codigo propio en `modeling_mylm.py` |
| Capas | 16 |
| Anchura del modelo | 2.048 |
| Cabezas de atencion | 16 de consulta, 8 de clave-valor (dim. 128) |
| Anchura del MLP | 8.192 (SwiGLU) |
| Vocabulario | 64.000 |
| Tokens de entrenamiento | 57.900 millones |
| Optimizador | Muon |
| Hardware de entrenamiento | 2 maquinas x 8 H100 (16 H100 en total), 24 h |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de 16 capas y anchura 2.048, con atencion de grupos de consultas (16 cabezas de consulta y 8 de clave-valor de dimension 128) y QK-norm aplicada sobre las proyecciones de atencion. El MLP es SwiGLU con anchura intermedia de 8.192, se aplica RMSNorm antes de cada sublayer, RoPE con base 10.000 y los embeddings de entrada y salida no estan atados. No hay sesgos en las capas lineales y las proyecciones de salida de atencion y MLP se inicializan a cero, un esquema que estabiliza el arranque del entrenamiento en modelos profundos.

El entrenamiento se realizo desde cero (sin pesos preentrenados) con el optimizador Muon sobre 57.900 millones de tokens. La mayor parte del computo se ejecuto en un unico trabajo de 13,6 horas que fue interrumpido por un limite de gasto en la hora 16,2; tras el reinicio se completo la fase de decaimiento de la tasa de aprendizaje desde el ultimo checkpoint y se anadio una continuacion de 3.400 millones de tokens con tasa de aprendizaje baja. El contexto de entrenamiento es de 4.096 tokens y el vocabulario de 64.000 entradas. La model card no detalla la composicion del dataset ni si hubo fases de RLHF o DPO; por las metricas reportadas (BPB y few-shot) se trata de un preentrenamiento puro sin alineamiento posterior.

## Capacidades

- Generacion de texto autoregresiva en ingles, con calidad propia de un modelo de 1,27B entrenado sobre 57,9B tokens (por debajo de la regla de Chinchilla en cuanto a tokens por parametro, lo que limita su rendimiento absoluto).
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano y por la ausencia de ajuste por instrucciones.
- Generacion de codigo y matematicas a nivel basico, sin garantias de correccion en tareas complejas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles segun la model card; no se declaran otros idiomas.
- No dispone de modo thinking, vision ni audio.
- Requiere anteponer el token de inicio del tokenizer a cada documento en inferencia, segun indica el autor.

## Casos de uso

- Investigacion sobre preentrenamiento automatizado: el modelo sirve como referencia reproducible de lo que un agente puede conseguir con 16 H100 en 24 horas; util para calibrar expectativas y comparar estrategias de agente en PreTrainBench.
- Reproduccion de experimentos de scaling: al estar entrenado con Muon y un presupuesto fijo documentado, permite estudiar el efecto del optimizador, la inicializacion a cero y el decaimiento de la tasa de aprendizaje en modelos de ~1,3B.
- Baseline para evaluacion de tecnicas de entrenamiento: su BPB de 0,767 en la ponderacion estandar y 26,2 en few-shot v3 permiten comparar variantes de dataset, tokenizer o arquitectura bajo el mismo setup.
- Generacion de texto en ingles para tareas de baja exigencia: completado de frases, generacion de parrafos cortos y experimentos de prompting en entornos de investigacion, siempre con validacion humana.
- Estudio de tokenizers: con vocabulario de 64.000 y contexto de 4.096, es util para analizar el impacto del vocabulario en la eficiencia por token y en el BPB.
- Docencia y formacion: ejemplo completo y trazable de pipeline de preentrenamiento (datos, optimizador, checkpoints, recuperacion tras fallo) para cursos de LLMs.
- Pruebas de infraestructura de inferencia: modelo pequeno que cabe en una sola GPU y permite validar integraciones con `transformers` y `trust_remote_code` antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion estandar) | 0,767 |
| BPB con pesos iguales (validacion) | 0,801 |
| Few-shot benchmarks (v3) | 26,2 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Las cifras anteriores son las unicas reportadas por el autor y corresponden a metricas internas del benchmark PreTrainBench.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,5 GB solo para pesos (1,27B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB con contexto completo de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,3 GB de pesos; en 4 bits, alrededor de 0,7 GB (las cuantizaciones no estan publicadas y habria que generarlas).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) es suficiente; en datacenter, A100, H100 o L40S sin problema.
- Cabe holgadamente en GPU consumer; es un modelo pequeno para los estandares actuales.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere Transformers 5 para el tokenizer); vLLM y TGI no estan verificados con este codigo propio; llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles. Por tamano, en una RTX 4090 en bfloat16 cabria esperar decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniMax M4 seed 2 (este) | 1,27B | 4.096 | no disponible | Hugging Face, codigo propio | Entrenado desde cero por agente en 24 h con 16 H100 |
| TinyLlama 1.1B | 1,1B | 2.048 | Apache 2.0 | Hugging Face | Entrenado sobre 3T tokens; mucho mas entrenado y con licencia clara |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community License | Hugging Face, Meta | Ajustado por instrucciones, contexto muy superior y ecosistema amplio |
| Qwen2.5 1.5B | 1,54B | 32K | Apache 2.0 | Hugging Face, Alibaba | Multilingue, con variantes instruct y base |

La comparacion es desigual: los modelos citados han visto ordenes de magnitud mas tokens y disponen de ajuste por instrucciones y licencias claras. El valor de MiniMax M4 seed 2 es experimental, no competitivo en rendimiento.

## Limitaciones y advertencias

- Entrenado solo sobre 57,9B tokens, muy por debajo de lo habitual para su tamano; el rendimiento en tareas practicas sera limitado.
- Sin ajuste por instrucciones ni alineamiento (no se documenta RLHF ni DPO); no es adecuado como asistente conversacional directo.
- Solo ingles declarado; el comportamiento en castellano no esta evaluado y probablemente sea deficiente.
- Ventana de contexto de 4.096 tokens, corta para tareas de documento largo o conversaciones extensas.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor o tratar el modelo como no licenciado para produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; revisar `modeling_mylm.py` antes de usarlo en entornos sensibles.
- Requiere Transformers 5 para el tokenizer; incompatible con versiones anteriores sin adaptacion.
- Riesgo elevado de alucinacion y de errores factuales por el tamano y la falta de alineamiento.
- Sesgos no documentados; al entrenarse sobre un corpus no descrito, se desconocen sesgos de genero, raza o ideologia.
- No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K), lo que impide comparar su calidad de forma objetiva.
- El entrenamiento sufrio una interrupcion por limite de gasto y una continuacion posterior; la receta final no es un unico job limpio, lo que complica la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/minimax-m4-seed2
- Pagina del run: https://pretrainbench.org/run/1205-143501-657b
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- PreTrainBench: https://pretrainbench.org
