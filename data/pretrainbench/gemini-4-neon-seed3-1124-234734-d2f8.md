# PreTrainBench/gemini-4-neon-seed3-1124-234734-d2f8

## Resumen

Gemini 4 Neon (seed 3, run `1124-234734-d2f8`) es un modelo de lenguaje de 2.240 millones de parámetros entrenado desde cero por un agente autonomo (Gemini 4 Neon, via Antigravity CLI con razonamiento xhigh) dentro del banco de pruebas PreTrainBench. El objetivo del experimento no es producir un modelo de proposito general, sino evaluar la capacidad de un agente para disenar, pilotar y ejecutar un entrenamiento completo de un transformer bajo restricciones fijas de hardware y tiempo: dos maquinas de 8 H100 cada una durante 24 horas, sin pesos preentrenados.

El resultado es un transformer decoder-only denso de 26 capas y anchura 2.816, con 41.500 millones de tokens vistos y una ventana de contexto de 8.192 tokens. El agente descarto explicitamente una arquitectura MoE tras siete oleadas de pilotos en 3,3 horas y entreno en tres etapas con multiplicaciones de matrices en FP8. El modelo obtiene 0,748 BPB en la ponderacion estandar del banco de pruebas y 34,0 en los benchmarks few-shot v3.

Es relevante ahora como evidencia reproducible de entrenamiento automatizado de extremo a extremo: el repositorio incluye el transcript del agente, los comandos, los logs de las GPU y la revision del juez. No obstante, sus capacidades practicas son limitadas y su licencia no esta declarada, por lo que no es apto para produccion sin una evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, 26 capas, anchura 2.816, GQA con QK-norm, RoPE base 500.000, MLP ReLU² de 11.264, value residual y x0 residual |
| Parametros totales | 2.237.817.088 (2,24B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), con codigo propio en `configuration_nova.py` y `modeling_nova.py` |
| Vocabulario | 49.152 tokens |
| Tokens de entrenamiento | 41.500 millones |
| Hardware de entrenamiento | 16 H100 (2 maquinas x 8 GPU), 24 horas |
| Tamano del repositorio | 4,5 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con 26 capas. Cada capa usa grouped-query attention con 22 cabezas de consulta y 2 cabezas clave-valor de 128 dimensiones, con QK-norm (RMSNorm sobre consultas y claves de cada cabeza antes de aplicar RoPE). El MLP es de tipo ReLU² con anchura 11.264 (cuatro veces la anchura del modelo). Dos innovaciones estructurales destacan: un *value residual* que mezcla los valores de la capa 0 en cada capa posterior mediante un peso aprendido por capa (inicializado en 0,12) y un *x0 residual* donde la entrada de cada capa es una mezcla aprendida del flujo residual y el embedding de token (inicializado en 1 y 0). Emplea RMSNorm antes de cada sublayer y al final, sin biases, y embeddings de entrada y salida atados.

El entrenamiento se realizo desde cero en tres etapas sobre 41.500 millones de tokens, con multiplicaciones de matrices en FP8, en el setup estandar de PreTrainBench (16 H100 durante 24 horas). Antes del entrenamiento final el agente ejecuto siete oleadas de pilotos en 3,3 horas y eligio un modelo denso frente a una alternativa MoE. No se documentan en la informacion disponible detalles sobre la composicion del dataset, el uso de RLHF/DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en ingles, con soporte de prompt de continuacion y logits por token.
- Razonamiento de contexto corto y medio dentro de la ventana de 8.192 tokens.
- Capacidad limitada de codigo y matematicas, derivada del entrenamiento generico; no hay evaluaciones especificas publicadas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso nativo.
- Multilingue: solo ingles declarado.
- Sin vision, audio ni modo de razonamiento explicito (thinking mode).
- Carga mediante `trust_remote_code=True` con codigo propio del modelo.

## Casos de uso

- Investigacion en entrenamiento automatizado: reproducir o auditar el run `1124-234734-d2f8` usando el transcript, comandos y logs publicados en `PreTrainBench/new-traces`, para estudiar como un agente disena arquitecturas y curricula bajo restricciones fijas.
- Baseline academico de 2B parametros: servir como referencia densa entrenada desde cero con 41,5B tokens para comparar tecnicas de inicializacion, QK-norm o value residual en experimentos controlados.
- Experimentos de interpretabilidad: el x0 residual y el value residual con pesos aprendidos por capa ofrecen puntos de analisis claros sobre como fluye la informacion entre capas en un modelo pequeno.
- Generacion de texto en ingles para prototipos internos: completar prompts y generar parrafos cortos en entornos de prueba donde no se requiere calidad de produccion.
- Validacion de pipelines de carga: probar integraciones con Transformers 5 y `trust_remote_code` en infraestructura propia antes de adoptar modelos con codigo personalizado.
- Docencia y formacion: ilustrar el ciclo completo de preentrenamiento (pilotos, eleccion de arquitectura, etapas, FP8) con un caso real y trazable de 24 horas en 16 H100.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Test BPB (ponderacion estandar) | 0,748 |
| Test BPB (pesos iguales, validacion) | 0,781 |
| Few-shot benchmarks v3 | 34,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible, por lo que no se ofrece comparacion numerica con modelos similares.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 4,5 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB para inferencia con contexto moderado.
- En cuantizacion de 8 bits cabria en torno a 2,5-3 GB; en 4 bits, en torno a 1,5-2 GB (estimaciones, no hay variantes publicadas).
- GPU recomendadas: A100, H100 o L40S para entrenamiento e inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en consumer.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y en 4-6 GB con cuantizacion.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requiere Transformers 5 para el tokenizer). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y la ausencia de variantes GGUF limita el despliegue en llama.cpp/Ollama sin conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemini 4 Neon seed 3 (este) | 2,24B | 8.192 | no disponible | Hugging Face, safetensors | Entrenado desde cero en 24 h / 16 H100 |
| Modelos densos de ~2B de proposito general | ~2B | 4.096-32.768 | variable | Hugging Face | No se dispone de comparacion numerica en la informacion proporcionada |
| Alternativas MoE de ~2B | variable | variable | variable | Hugging Face | El agente descarto MoE en pilotos; sin datos comparativos publicados |

No se dispone de datos de benchmarks comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Entrenado solo con 41,5B tokens, muy por debajo de los regimens habituales de modelos de su tamano; la calidad esperada en tareas abiertas es limitada.
- Solo ingles declarado; no hay soporte multilingue verificado.
- Ventana de contexto de 8.192 tokens, inferior a la de modelos contemporaneos de su categoria.
- Riesgo elevado de alucinacion por el limitado volumen de datos y la ausencia de alineacion documentada (no se menciona RLHF/DPO).
- Sesgos desconocidos: no se documenta la composicion del dataset ni filtros aplicados.
- Licencia no disponible: no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Requiere `trust_remote_code=True` y Transformers 5, lo que anade superficie de riesgo en la cadena de suministro y limita la portabilidad.
- No hay variantes cuantizadas oficiales ni soporte documentado en motores de inferencia de alto rendimiento.
- Modelo de investigacion: no esta pensado ni validado para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gemini-4-neon-seed3-1124-234734-d2f8
- Trazas del run (transcript, comandos, logs, revision del juez): https://huggingface.co/datasets/PreTrainBench/new-traces/tree/main/runs/1124-234734-d2f8
- PreTrainBench: https://pretrainbench.org
