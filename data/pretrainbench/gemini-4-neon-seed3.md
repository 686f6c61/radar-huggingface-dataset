# PreTrainBench/gemini-4-neon-seed3

## Resumen

Gemini 4 Neon (seed 3) es un modelo de lenguaje denso de 2.237.817.088 parámetros entrenado desde cero por un agente autonomo (Gemini 4 Neon, via Antigravity CLI en modo de razonamiento xhigh) dentro del benchmark PreTrainBench. El modelo se entreno en una unica ejecucion sobre el setup estandar del benchmark: dos maquinas con 8 GPU H100 cada una (16 H100 en total) durante 24 horas, sin usar pesos preentrenados. El resultado es un transformer decoder-only de 26 capas y anchura 2.816, con 41.500 millones de tokens vistos y una ventana de contexto de 8.192 tokens.

El interes de esta ficha no reside en un rendimiento de estado del arte, sino en su valor como experimento reproducible de entrenamiento autonomo: documenta que un agente puede disenar, pilotar y entregar un modelo de 2,2B parámetros en un presupuesto fijo de computo, eligiendo arquitectura densa frente a mezcla de expertos tras siete rondas de pilotos en 3,3 horas. La model card reporta un Test BPB de 0,748 (ponderacion estandar) y 34,0 en el benchmark few-shot v3.

El modelo esta pensado para generacion de texto en ingles, con pesos en bfloat16 y codigo de modelado propio (`configuration_nova.py`, `modeling_nova.py`), lo que obliga a cargarlo con `trust_remote_code=True`. La licencia no esta declarada, lo que limita su uso comercial sin aclaracion previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (custom, `novalm`) |
| Parametros totales | 2.237.817.088 (2,24B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |
| Capas | 26 |
| Anchura del modelo | 2.816 |
| Cabezas de atencion | 22 query heads, 2 KV heads de 128 (GQA) |
| MLP | ReLU² de 11.264 de anchura (4x la anchura) |
| Vocabulario | 49.152 |
| Tokens entrenados | 41.500 millones |
| Tamano del repo | 4,5 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con 26 capas. Cada capa usa grouped-query attention con 22 cabezas de query y 2 cabezas clave-valor de 128 dimensiones, con QK-norm (RMSNorm sobre queries y claves de cada cabeza antes de RoPE) y RoPE con base 500.000. El MLP emplea activacion ReLU² con anchura 11.264 (cuatro veces la anchura del modelo). Se anaden dos mecanismos residuales: una *value residual* que mezcla los valores de la capa 0 en cada capa posterior mediante un peso aprendido por capa (inicializado en 0,12), y una *x0 residual* que mezcla el residual stream con el embedding de token de entrada (inicializaciones 1 y 0). Lleva RMSNorm antes de cada sublayer y al final, sin sesgos, y embeddings de entrada y salida atados.

El entrenamiento se realizo desde cero en tres etapas sobre 41.500 millones de tokens, usando multiplicaciones de matrices en FP8. El agente ejecuto siete oleadas de pilotos en 3,3 horas antes de fijar la configuracion final y opto por un modelo denso en lugar de una mezcla de expertos. No se documenta en la informacion disponible la composicion del dataset, el uso de RLHF/DPO ni detalles de decodificacion especulativa. La model card indica que el tokenizador requiere Transformers 5 y que debe anteponerse el token de inicio del tokenizador a cada documento.

## Capacidades

- Generacion de texto autoregresiva en ingles, con soporte de prompt de continuacion y decodificacion estandar de `transformers`.
- Razonamiento basico y modelado de lenguaje a nivel de token, segun el resultado de Test BPB de 0,748.
- Capacidad few-shot limitada: 34,0 en el benchmark v3 reportado por el autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Multilingue: solo ingles declarado; no hay evidencia de otros idiomas.
- No se documentan capacidades especiales como modo de razonamiento explicito, vision o audio.

## Casos de uso

- Experimentacion en investigacion de preentrenamiento: sirve como referencia reproducible de un modelo de 2,2B entrenado en 24 horas con 16 H100, util para estudiar decisiones de arquitectura (denso frente a MoE, GQA, QK-norm) en entornos de computo acotado.
- Fine-tuning academico: su tamano de 2,24B y pesos en bfloat16 permiten ajuste supervisado en una sola GPU de 80 GB (A100/H100) o con cuantizacion en GPUs de consumo, adecuado para trabajos de investigacion que necesitan una base entrenada desde cero.
- Generacion de texto en ingles para tareas de continuacion y completado: con 8.192 tokens de contexto puede procesar documentos de longitud media para resumen o reescritura, aunque su calidad en tareas complejas no esta validada.
- Evaluacion de pipelines de carga con codigo remoto: util para probar integraciones de `trust_remote_code` y tokenizadores de Transformers 5 en entornos controlados.
- Baseline en benchmarks de eficiencia: su configuracion concreta (FP8, GQA, value residual) permite comparar tecnicas de entrenamiento a igualdad de presupuesto de computo.
- Docencia y divulgacion: ejemplo didactico de arquitectura transformer moderna con mecanismos residuales poco habituales (value residual, x0 residual) para explicar disenos alternativos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Test BPB (ponderacion estandar) | 0,748 | Conjunto de validacion |
| Test BPB (pesos iguales) | 0,781 | Conjunto de validacion |
| Few-shot v3 | 34,0 | Benchmark del autor |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica, entre 6 y 10 GB segun longitud de contexto.
- GPU recomendadas para bfloat16 sin cuantizar: A100 40/80 GB, H100 80 GB; tambien cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y similares con al menos 10-12 GB de VRAM; en GPUs de 8 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unica via documentada); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF limita el despliegue en esos entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemini 4 Neon seed 3 | 2,24B | 8.192 | no disponible | Hugging Face, `trust_remote_code` |
| Modelos densos de ~2B de referencia (p. ej. familia Qwen2.5-1.5B/3B) | 1,5-3B | 32.768 o mas | Apache 2.0 en variantes abiertas | Hugging Face, amplio ecosistema |
| Modelos de ~2B de referencia (p. ej. Gemma 2 2B) | 2,6B | 8.192 | Gemma Terms of Use | Hugging Face, gated |

La comparacion cuantitativa de rendimiento no esta disponible: el autor solo reporta BPB y few-shot v3, sin resultados en benchmarks estandar que permitan contrastar con alternativas. Las alternativas citadas se incluyen por categoria y tamano, no por rendimiento verificado frente a este modelo.

## Limitaciones y advertencias

- Licencia no declarada: no hay permiso explicito para uso comercial ni condiciones de redistribucion; debe contactarse con el autor antes de cualquier uso en produccion.
- Modelo entrenado en una unica ejecucion de 24 horas con 41,5B tokens: el volumen de datos es bajo para 2,24B parametros (ratio de aproximadamente 18,5 tokens por parametro), lo que sugiere infraentrenamiento y riesgo elevado de alucinacion y baja fluidez en dominios especializados.
- Solo ingles declarado; no hay evidencia de capacidad multilingue.
- Contexto de 8.192 tokens, inferior al de alternativas contemporaneas de su tamano.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; debe auditarse `modeling_nova.py` y `configuration_nova.py` antes de usarlo en entornos sensibles.
- Dependencia de Transformers 5 para el tokenizador; incompatible con versiones anteriores.
- No se documentan sesgos, evaluaciones de seguridad ni filtros de contenido; no apto para produccion sin evaluacion adicional.
- El nombre "Gemini 4 Neon" corresponde al agente que entreno el modelo, no a un producto de Google; no debe confundirse con modelos comerciales de esa familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gemini-4-neon-seed3
- Pagina de la ejecucion: https://pretrainbench.org/run/1124-234734-d2f8
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- PreTrainBench: https://pretrainbench.org
