# PreTrainBench/gemini-4-neon-seed3-1124-234734-d2f8

## Resumen

Gemini 4 Neon (seed 3) es un modelo de lenguaje entrenado desde cero por el agente Gemini 4 Neon (Antigravity CLI, modo de razonamiento xhigh) en el marco del benchmark PreTrainBench. No se partió de pesos preentrenados: el agente diseñó la arquitectura, ejecutó siete oleadas de pilotos en 3,3 horas y completó el entrenamiento final en un entorno fijo de 16 GPU H100 (dos máquinas de 8 H100) durante 24 horas. El resultado es un transformer denso decoder-only de 2.237.817.088 parámetros (2,24B) que procesó 41.500 millones de tokens.

El modelo emplea 26 capas con anchura 2.816, atención de consultas agrupadas (22 cabezas de consulta y 2 de clave-valor de dimensión 128), QK-norm con RMSNorm por cabeza antes de RoPE, base RoPE de 500.000 y un MLP ReLU² de 11.264 unidades. Incorpora dos innovaciones estructurales: *value residual* (cada capa posterior a la primera mezcla los valores de la capa 0 con los propios mediante un peso aprendido por capa, inicializado en 0,12) y *x0 residual* (la entrada de cada capa es una mezcla aprendida del flujo residual y del embedding de token, inicializada en 1 y 0). El vocabulario es de 49.152 tokens y el contexto de 8.192 tokens.

Su relevancia es fundamentalmente metodológica: documenta qué arquitectura y qué receta de entrenamiento elige un agente autónomo cuando se le da un presupuesto fijo de cómputo y un objetivo de bits-per-byte (BPB). Alcanzó un BPB de test de 0,748 en la ponderación estándar (0,781 con pesos iguales en validación) y 34,0 en los benchmarks few-shot v3. Los pesos están en bfloat16 y el repositorio ocupa 4,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (código propio, `modeling_nova.py`) |
| Parametros totales | 2.237.817.088 (2,24B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |
| Capas / anchura | 26 capas / 2.816 |
| Cabezas de atención | 22 de consulta, 2 de clave-valor (GQA), dimensión 128 |
| MLP | ReLU², anchura 11.264 (4x la anchura del modelo) |
| Vocabulario | 49.152 tokens |
| Tokens de entrenamiento | 41.500 millones (41,5B) |
| Precisión de entrenamiento | bfloat16 con multiplicaciones de matriz en FP8 |
| Librería | transformers (requiere `trust_remote_code=True` y Transformers 5 para el tokenizador) |

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only de 26 capas y anchura 2.816. Cada capa usa atención de consultas agrupadas con 22 cabezas de consulta y 2 cabezas de clave-valor de dimensión 128, con QK-norm (RMSNorm aplicado a consultas y claves de cada cabeza antes de RoPE). RoPE emplea base 500.000, lo que favorece la estabilidad en contextos largos. El MLP es de tipo ReLU² con anchura 11.264 (cuatro veces la anchura del modelo). No hay sesgos y los embeddings de entrada y salida están atados.

Dos mecanismos destacan sobre una arquitectura convencional. El primero, *value residual*: todas las capas posteriores a la primera mezclan los valores de la capa 0 con los suyos mediante un peso aprendido por capa, inicializado en 0,12. El segundo, *x0 residual*: la entrada de cada capa es una mezcla aprendida entre el flujo residual y el embedding de token, con inicialización 1 y 0. Ambos buscan mejorar la propagación de señal a lo largo de la profundidad sin coste apreciable de parámetros.

El entrenamiento se realizó desde cero, sin pesos preentrenados, en tres etapas, sobre 41,5B tokens y con multiplicaciones de matriz en FP8. El agente ejecutó previamente siete oleadas de pilotos en 3,3 horas y descartó una mezcla de expertos en favor de un modelo denso. No se documenta en la información disponible el uso de RLHF, DPO ni datos sintéticos, ni la composición del corpus más allá del idioma inglés.

## Capacidades

- Generación de texto en inglés: el modelo está entrenado exclusivamente con datos en inglés y su tokenizador está pensado para ese idioma.
- Modelado de lenguaje y continuación de documentos: la model card indica explícitamente que debe anteponerse el token de inicio del tokenizador a cada documento.
- Razonamiento de siguiente token a escala de 2,24B parámetros y 41,5B tokens, con métricas de BPB y benchmarks few-shot v3 como referencia de calidad.
- Contexto de 8.192 tokens, suficiente para documentos técnicos, fragmentos de código y conversaciones multi-turno moderadas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explícito.
- No se documenta modo de pensamiento (thinking), visión, audio ni otras modalidades.
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- Investigación en recetas de entrenamiento: el modelo sirve como referencia reproducible de qué arquitectura y qué hiperparámetros elige un agente autónomo bajo un presupuesto fijo de 16 H100 durante 24 horas, comparando su BPB de 0,748 con el de otras ejecuciones del mismo benchmark.
- Estudio de arquitecturas con *value residual* y *x0 residual*: al estar el código en `modeling_nova.py`, permite aislar el efecto de estos mecanismos en la propagación de señal frente a un transformer convencional de tamaño similar.
- Experimentos de continuación de texto en inglés: con 8.192 tokens de contexto y un tokenizador de 49.152 entradas, es adecuado para tareas de modelado de documentos y evaluación de perplejidad.
- Docencia y divulgación: un modelo de 2,24B parámetros que cabe en una GPU de consumo en bfloat16 o en cuantizaciones de 8 bits es útil para explicar el ciclo completo de entrenamiento desde cero.
- Evaluación comparativa de agentes de AutoML: la traza completa está publicada en `PreTrainBench/traces`, lo que permite reproducir decisiones de diseño y contrastarlas con otras semillas.
- Prototipado de pipelines de inferencia con `trust_remote_code`: sirve para validar integraciones con Transformers 5 y código de modelo personalizado antes de trasladarlas a modelos mayores.
- Generación de texto creativo o técnico en inglés en entornos con recursos limitados, siempre que se acepte la ausencia de ajuste por instrucciones.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderación estándar) | 0,748 |
| Test BPB (pesos iguales, validación) | 0,781 |
| Benchmarks few-shot v3 | 34,0 |
| Tokens de entrenamiento | 41,5B |
| Parámetros | 2,24B |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son las únicas reportadas por el autor y corresponden a las métricas internas del benchmark PreTrainBench, por lo que no son directamente comparables con evaluaciones convencionales.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 6 y 8 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,3 GB de pesos; en 4 bits, alrededor de 1,2 GB (no se publican cuantizaciones oficiales, habría que generarlas).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en bfloat16 con lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en bfloat16 con contexto completo de 8.192 tokens.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o más en cuantizaciones de 8 o 4 bits.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada; al ser un transformer denso estándar con GQA y RoPE, es compatible con vLLM y TGI siempre que se importe el código personalizado, y con llama.cpp/Ollama si se convierte a GGUF (no se proporciona conversión oficial).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemini 4 Neon seed 3 | 2,24B | 8.192 | no disponible | Entrenado desde cero en 24 h con 16 H100; BPB 0,748; solo inglés |
| Gemma 2 2B | 2,6B | 8.192 | Gemma Terms of Use | Entrenado con datos multilingües y ajuste por instrucciones; ampliamente evaluado |
| Qwen2.5 1.5B | 1,54B | 32.768 | Apache 2.0 | Multilingüe, con versiones instruct y base; contexto cuatro veces mayor |
| SmolLM2 1.7B | 1,7B | 8.192 | Apache 2.0 | Entrenado con ~11 billones de tokens; orientado a despliegue en dispositivo |

La comparación es orientativa: los tres modelos de referencia han sido entrenados con presupuestos de cómputo muy superiores y con datos multilingües, mientras que Gemini 4 Neon seed 3 está limitado a 41,5B tokens y a un único idioma. No se dispone de resultados de benchmarks comunes que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés: no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Sin ajuste por instrucciones ni alineación documentada (RLHF, DPO): no es un modelo conversacional y puede producir continuaciones incoherentes ante prompts instructivos.
- Riesgo de alucinación y de reproducción de sesgos presentes en el corpus de entrenamiento, no evaluado por el autor.
- Contexto limitado a 8.192 tokens, inferior al de alternativas contemporáneas de tamaño similar.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Requiere `trust_remote_code=True` y Transformers 5 para el tokenizador, lo que implica ejecutar código del repositorio y complica la integración en pipelines con controles de seguridad estrictos.
- El identificador del repositorio en el ejemplo de carga (`PreTrainBench/gemini-4-neon-seed3`) no coincide con el identificador completo del modelo (`PreTrainBench/gemini-4-neon-seed3-1124-234734-d2f8`); verificar la ruta antes de descargar.
- Modelo de investigación: no hay evidencia de validación en producción, ni datos de latencia, throughput o robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gemini-4-neon-seed3-1124-234734-d2f8
- Página de la ejecución: https://pretrainbench.org/run/1124-234734-d2f8
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Sitio del benchmark: https://pretrainbench.org
