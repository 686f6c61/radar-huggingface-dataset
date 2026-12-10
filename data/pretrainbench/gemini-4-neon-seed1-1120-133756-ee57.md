# PreTrainBench/gemini-4-neon-seed1-1120-133756-ee57

## Resumen

Gemini 4 Neon (seed 1) es un modelo de lenguaje de 4.326 millones de parametros entrenado desde cero por el agente Gemini 4 Neon (Antigravity CLI, razonamiento xhigh) en el marco del benchmark PreTrainBench. No se emplearon pesos preentrenados: el agente diseno la arquitectura, tokenizo 83.000 millones de tokens y entreno el modelo final en tres etapas sobre 16 GPU H100 durante 24 horas, consumiendo 32.200 millones de tokens de entrenamiento efectivo.

Se trata de un decoder transformer de tipo mixture of experts (MoE) con 24 capas y anchura 1.792, que activa 990 millones de parametros por token de un total de 4.326 millones. Incorpora innovaciones poco habituales en modelos de este tamano, como residuales de valor, residuales de atencion por bloques con mezcla softmax aprendida y una compuerta sigmoide aprendida sobre la salida de cada cabeza de atencion.

Su relevancia es doble: por un lado, demuestra que un agente autonomo puede llevar a cabo un pipeline completo de preentrenamiento en un presupuesto fijo (16 H100 durante 24 horas); por otro, publica el trace completo del agente y la pagina del run, lo que permite auditar cada decision de diseno. El contexto es de 8.192 tokens y el modelo esta orientado exclusivamente al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer MoE (atlas), GQA con QK-norm, RoPE base 500.000 |
| Parametros totales | 4.326.299.918 |
| Parametros activos | 990 millones por token |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), codigo custom en `configuration_atlas.py` y `modeling_atlas.py` |
| Capas | 24, anchura 1.792 |
| Cabezas de atencion | 14 query, 2 key-value de 128 dimensiones |
| Vocabulario | 49.152 |
| Tokens de entrenamiento | 32.200 millones |
| Tamano del repo | 8,7 GB |

## Arquitectura y entrenamiento

El modelo es un decoder MoE con atencion de consultas agrupadas (14 cabezas query y 2 cabezas key-value de 128 dimensiones), normalizacion QK y una compuerta sigmoide aprendida sobre la salida de cada cabeza de atencion. Emplea RoPE con base 500.000. La capa 0 contiene un MLP denso ReLU² de anchura 7.168; las capas 1 a 23 contienen un MoE con 32 expertos ReLU² de anchura 1.408, de los cuales se seleccionan 4 por token mediante un router sigmoide con sesgo de equilibrado, mas un experto compartido siempre activo de anchura 2.816. Las embeddings no estan atadas.

Dos innovaciones destacan sobre el diseno estandar. La primera son los residuales de valor: cada capa posterior a la primera mezcla los valores de la capa 0. La segunda son los residuales de atencion por bloques, en los que la entrada de cada subcapa es una mezcla softmax aprendida de la embedding, las salidas de bloques anteriores de 4 capas y la suma parcial del bloque actual, en lugar de una suma acumulada convencional. Se aplica RMSNorm antes de cada subcapa.

El entrenamiento fue realizado por el agente en tres etapas sobre 16 H100 (dos maquinas de 8 GPU) durante 24 horas, con seis oleadas de pilotos mientras se tokenizaban 83.000 millones de tokens. Los pesos finales resultan del promedio de los dos ultimos checkpoints. El modelo alcanzo 0,728 BPB en la ponderacion estandar del test de PreTrainBench (0,765 con pesos iguales en validacion) y 36,6 en los benchmarks few-shot de la version v3.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico y respuesta a preguntas de conocimiento general (evaluado en benchmarks few-shot con 36,6 puntos en v3).
- Modelado de lenguaje puro: no se documentan capacidades de codigo, matematicas avanzadas ni vision.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso explicito (no hay modo thinking documentado).
- Multilingue limitado: el modelo card declara unicamente ingles.
- Contexto util de 8.192 tokens, adecuado para documentos cortos y conversaciones de varios turnos.
- Requiere `trust_remote_code=True` y Transformers 5 para cargar el tokenizador.

## Casos de uso

- Investigacion sobre preentrenamiento autonomo: el modelo sirve como referencia reproducible para estudiar que decisiones toma un agente al disenar una arquitectura MoE bajo un presupuesto fijo de computo, comparando el trace publicado con los resultados obtenidos.
- Experimentos de arquitectura MoE: sus residuales de valor, residuales por bloques y compuertas por cabeza permiten aislar el efecto de cada componente frente a un transformer estandar de tamano similar.
- Generacion de texto en ingles para prototipos: con 4.326 millones de parametros y pesos en bfloat16 (unos 8,7 GB), puede desplegarse en una unica GPU para tareas de continuacion de texto y generacion creativa de baja exigencia.
- Evaluacion de tecnicas de entrenamiento: al promediar los dos ultimos checkpoints y publicar el BPB de validacion, es util para estudiar el efecto del model averaging y de la tokenizacion previa en modelos pequenos.
- Base para fine-tuning ligero: su tamano contenido permite ajustarlo con LoRA en una GPU consumer de gama alta para tareas especificas en ingles, siempre que la licencia lo permita (no disponible).
- Docencia y divulgacion: el codigo custom (`configuration_atlas.py`, `modeling_atlas.py`) y el trace del agente son material didactico para explicar como se construye un MoE desde cero.
- Analisis de sesgos y alucinacion en modelos entrenados con datos web: al ser un modelo de investigacion con contexto corto, es un banco de pruebas controlado para medir estos fenomenos.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Test BPB (ponderacion estandar) | 0,728 |
| Test BPB (pesos iguales, validacion) | 0,765 |
| Few-shot benchmarks v3 | 36,6 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones numericas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8,7 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GB para contexto completo de 8.192 tokens.
- En cuantizacion de 8 bits: unos 4,5 GB de pesos; en 4 bits, unos 2,5 GB (no se publican artefactos cuantizados oficiales).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento e inferencia de referencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bfloat16.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 e incluso GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada); vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura custom y requeririan soporte especifico del codigo `atlas`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Gemini 4 Neon seed 1 | 4,33B | 0,99B | 8.192 | no disponible | MoE from-scratch, solo ingles |
| Qwen2.5-3B | 3,09B | denso | 32.768 | Apache 2.0 | denso, multilingue, ampliamente desplegable |
| Llama 3.2-3B | 3,21B | denso | 131.072 | Llama 3.2 Community | denso, multilingue, ecosistema maduro |
| Phi-3.5-mini | 3,82B | denso | 131.072 | MIT | denso, multilingue, orientado a razonamiento |

La comparacion es orientativa: los tres alternativas son modelos densos con contexto mucho mayor, licencias claras y soporte en los principales frameworks de inferencia, mientras que Gemini 4 Neon es un MoE de investigacion con codigo custom y sin licencia publicada. No hay datos de benchmarks comparables que permitan una comparacion de rendimiento directa.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse permiso para uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Modelo de investigacion generado por un agente en 24 horas: la calidad del texto y la coherencia en contextos largos probablemente sean inferiores a las de modelos densos del mismo tamano entrenados con pipelines convencionales.
- Solo ingles: no se garantiza un comportamiento aceptable en castellano ni en otros idiomas.
- Contexto limitado a 8.192 tokens, muy inferior al de los modelos actuales de su categoria.
- Riesgo elevado de alucinacion: no se documenta RLHF, DPO ni ajuste de instrucciones; el modelo es un modelo base de continuacion de texto.
- Sesgos desconocidos: no se publica composicion del dataset ni evaluaciones de sesgo, toxicidad o seguridad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio; conviene auditar `configuration_atlas.py` y `modeling_atlas.py` antes de cargarlo.
- Compatibilidad limitada: el tokenizador exige Transformers 5 y el codigo custom puede no funcionar en vLLM, llama.cpp, Ollama o TGI sin adaptaciones.
- El identificador del repositorio en el ejemplo de carga (`PreTrainBench/gemini-4-neon-seed1`) no coincide con el ID completo del modelo (`PreTrainBench/gemini-4-neon-seed1-1120-133756-ee57`); verificar la ruta antes de usarlo.
- No hay garantias de soporte ni mantenimiento del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gemini-4-neon-seed1-1120-133756-ee57
- Pagina del run: https://pretrainbench.org/run/1120-133756-ee57
- Trace del agente: https://huggingface.co/datasets/PreTrainBench/traces
- PreTrainBench: https://pretrainbench.org
