# PreTrainBench/gemini-4-neon-seed3-1124-234734-d2f8

## Resumen

Gemini 4 Neon es un modelo de lenguaje denso de 2.240 millones de parametros entrenado desde cero por un agente autonomo (Gemini 4 Neon, via Antigravity CLI con razonamiento extendido) dentro del banco de pruebas PreTrainBench. El objetivo del experimento no es tanto producir un modelo de proposito general como evaluar la capacidad de un agente para disenar y ejecutar un pipeline completo de preentrenamiento bajo restricciones fijas de hardware (16 GPU H100 repartidas en dos maquinas de 8 GPU durante 24 horas).

El modelo emplea una arquitectura transformer decoder-only densa de 26 capas y anchura 2.816, con attention de consultas agrupadas (GQA), QK-norm, RoPE con base 500.000 y una MLP con activacion ReLU al cuadrado. Se entrenó sobre 41.500 millones de tokens en tres etapas con multiplicaciones de matrices en FP8, partiendo exclusivamente de pesos aleatorios (sin inicializacion desde modelos preentrenados) y con un vocabulario de 49.152 tokens.

Su relevancia es fundamentalmente metodologica: documenta un caso reproducible de diseno arquitectonico y entrenamiento automatizado, con traza completa del agente publicada, y ofrece un punto de referencia de 0,748 BPB en el conjunto de validacion estandar de PreTrainBench. No es un modelo pensado para produccion ni para uso comercial; es una pieza de investigacion sobre automatizacion del preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con GQA, QK-norm, RoPE (base 500.000), MLP ReLU², value residual y x0 residual |
| Parametros totales | 2.237.817.088 (2,24 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16), con codigo propio (`configuration_nova.py`, `modeling_nova.py`) |
| Capas | 26 |
| Anchura (d_model) | 2.816 |
| Cabezas de atencion | 22 query heads, 2 key-value heads de 128 dimensiones |
| MLP | 11.264 de anchura (4x la anchura del modelo), activacion ReLU² |
| Vocabulario | 49.152 tokens |
| Tokens de entrenamiento | 41.500 millones |
| Tamano del repo | 4,5 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 26 capas con attention de consultas agrupadas: 22 cabezas de consulta y 2 cabezas clave-valor de 128 dimensiones. Antes de aplicar RoPE se normaliza cada cabeza de consulta y de clave con RMSNorm (QK-norm), lo que estabiliza el entrenamiento en precision reducida. La posicion se codifica con RoPE de base 500.000, coherente con una ventana de 8.192 tokens. La MLP tiene anchura 11.264 (cuatro veces la anchura del modelo) con activacion ReLU al cuadrado, una eleccion mas barata computacionalmente que SwiGLU y habitual en recetas de preentrenamiento recientes.

Dos innovaciones estructurales destacan. Primero, un mecanismo de *value residual*: cada capa posterior a la primera mezcla los valores de la capa 0 con los propios mediante un peso aprendido por capa, inicializado en 0,12. Segundo, una *x0 residual*: la entrada de cada capa es una mezcla aprendida entre el flujo residual y el embedding de token, con inicializacion en 1 y 0 respectivamente. Ambas tecnicas buscan mejorar la propagacion de informacion a lo largo de la profundidad sin coste adicional en parametros significativo. No hay sesgos en las capas y los embeddings de entrada y salida estan atados.

El entrenamiento se realizo en tres etapas sobre 41.500 millones de tokens con multiplicaciones de matrices en FP8, dentro de una unica ejecucion de 24 horas sobre 16 H100. Antes del entrenamiento final el agente ejecuto siete oleadas de pilotos en 3,3 horas y descarto una variante de mezcla de expertos en favor de un modelo denso. No se documenta en la informacion disponible el uso de RLHF, DPO ni datos de preferencias; se trata de un preentrenamiento puro evaluado por bits por byte (BPB) y benchmarks few-shot.

## Capacidades

- Generacion de texto autoregresiva en ingles, con un tokenizador de 49.152 entradas y token de inicio obligatorio al frente de cada documento.
- Modelado de lenguaje base: el modelo se evalua mediante BPB (0,748 en la ponderacion estandar) y un agregado few-shot de 34,0 en la version v3, no mediante tareas de instruccion.
- Razonamiento de contexto corto y medio, limitado a 8.192 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la model card.
- No dispone de modo de pensamiento, vision ni audio.
- No se ha sometido a alineacion por instrucciones; no es un modelo de chat.

## Casos de uso

- Investigacion sobre automatizacion del preentrenamiento: sirve como artefacto reproducible para estudiar como un agente disena arquitectura, elige hiperparametros y ejecuta un pipeline completo; la traza publicada en `PreTrainBench/traces` permite auditar cada decision.
- Punto de referencia (baseline) para experimentos de scaling: con 2,24 B de parametros y 41,5 B de tokens, es un candidato util para comparar recetas alternativas bajo el mismo presupuesto de 16 H100 durante 24 horas.
- Estudio de tecnicas arquitectonicas: el *value residual* y la *x0 residual* pueden ablacionarse sobre este modelo para medir su impacto en BPB frente a un transformer convencional del mismo tamano.
- Evaluacion de estabilidad en FP8: al haberse entrenado con multiplicaciones de matrices en FP8 y QK-norm, es un caso practico para analizar perdida de calidad y estabilidad numerica en precision reducida.
- Analisis de tokenizacion y vocabulario: con 49.152 tokens y requisito de token de inicio por documento, permite estudiar el efecto del preprocesado en el BPB de validacion.
- Docencia y divulgacion: un modelo pequeno (4,5 GB en bfloat16) que cabe en una sola GPU consumer permite ilustrar el ciclo completo de preentrenamiento, carga con `trust_remote_code` y evaluacion por BPB en un curso o taller.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Test BPB (ponderacion estandar) | 0,748 |
| Test BPB (pesos iguales, validacion) | 0,781 |
| Few-shot benchmarks v3 | 34,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en bfloat16: aproximadamente 4,5 GB de pesos mas overhead de activaciones y cache KV, en torno a 6-8 GB de VRAM para contextos moderados.
- GPU recomendadas para el entrenamiento original: 16 H100 (dos nodos de 8 GPU) durante 24 horas.
- Inferencia en GPU consumer: cabe con holgura en RTX 4090 (24 GB), RTX 4080 (16 GB) e incluso en GPUs de 8 GB si se aplica cuantizacion, aunque no se publican pesos cuantizados.
- Despliegue: la via documentada es `transformers` con `trust_remote_code=True` y Transformers 5 para el tokenizador. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF lo hace improbable sin conversion manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Gemini 4 Neon (este) | 2,24 B | 8.192 | No disponible | Preentrenamiento desde cero por agente, evaluacion BPB |
| SmolLM2-1.7B | 1,7 B | 8.192 | Apache 2.0 | Modelo pequeno alineado para uso general |
| Qwen2.5-1.5B | 1,5 B | 32.768 | Apache 2.0 | Modelo pequeno multilingue con instruccion |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Preentrenamiento abierto de referencia |

La comparacion es solo orientativa: los tres alternativos estan alineados por instrucciones y publican benchmarks estandar, mientras que Gemini 4 Neon es un artefacto de investigacion sin alineacion y evaluado unicamente con BPB y un agregado few-shot propio de PreTrainBench. No hay datos que permitan una comparacion directa de rendimiento en tareas.

## Limitaciones y advertencias

- Modelo sin alineacion: no ha pasado por RLHF, DPO ni ajuste por instrucciones, por lo que no debe usarse como asistente conversacional.
- Riesgo elevado de alucinacion y de generar texto incoherente fuera de dominios bien representados en el corpus de entrenamiento.
- Ventana de contexto de solo 8.192 tokens, insuficiente para tareas de documento largo o agentes con historial extenso.
- Solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia no disponible: no puede asumirse permiso de uso comercial. Cualquier despliegue en produccion requiere aclarar antes los terminos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo; conviene auditar `configuration_nova.py` y `modeling_nova.py` antes de cargarlo en entornos sensibles.
- Dependencia de Transformers 5 para el tokenizador y de un token de inicio por documento; un preprocesado incorrecto degrada la calidad de forma notable.
- Sesgos no evaluados: no se documenta ninguna evaluacion de sesgo, toxicidad o seguridad.
- Entrenado en una unica ejecucion de 24 horas con presupuesto fijo; el propio autor lo presenta como resultado de un experimento, no como modelo final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gemini-4-neon-seed3-1124-234734-d2f8
- Pagina de la ejecucion: https://pretrainbench.org/run/1124-234734-d2f8
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- PreTrainBench: https://pretrainbench.org
