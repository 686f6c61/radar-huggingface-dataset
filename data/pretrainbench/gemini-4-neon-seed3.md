# PreTrainBench/gemini-4-neon-seed3

## Resumen

Gemini 4 Neon, seed 3, es un modelo de lenguaje de 2,24 mil millones de parámetros entrenado desde cero (sin pesos preentrenados) por el agente Gemini 4 Neon (Antigravity CLI, modo de razonamiento xhigh) en una única ejecución del banco de pruebas PreTrainBench. El objetivo del proyecto no es producir un modelo competitivo en producción, sino medir la capacidad de un agente de IA para diseñar, iterar y ejecutar un pipeline completo de preentrenamiento en un presupuesto fijo de cómputo: dos máquinas de 8 H100 cada una durante 24 horas.

El modelo es un transformer decoder-only denso de 26 capas con anchura 2.816, atención de consultas agrupadas (GQA), normalización QK, MLP con activación ReLU² y dos variantes de conexiones residuales aprendidas (value residual y x0 residual). Se entrenó sobre 41.500 millones de tokens con multiplicaciones de matrices en FP8 en tres etapas, con un vocabulario de 49.152 tokens y una ventana de contexto de 8.192 tokens.

Es relevante ahora como artefacto de investigación sobre automatización del preentrenamiento: la model card documenta la traza completa del agente, las siete oleadas de pilotos ejecutadas en 3,3 horas y la decisión arquitectónica de descartar una mezcla de expertos en favor de un modelo denso. Su utilidad práctica directa es limitada; su interés es metodológico y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, 26 capas, anchura 2.816 |
| Parametros totales | 2.237.817.088 (2,24B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), con codigo propio (`configuration_nova.py`, `modeling_nova.py`) |

## Arquitectura y entrenamiento

Transformer decoder-only denso con 26 capas y anchura 2.816. Cada capa usa atención de consultas agrupadas con 22 cabezas de consulta y 2 cabezas clave-valor de dimensión 128, con QK-norm (RMSNorm sobre consultas y claves de cada cabeza antes de RoPE) y RoPE con base 500.000. El MLP tiene anchura 11.264 (4 veces la anchura del modelo) con activación ReLU². Incorpora dos mecanismos de residuales aprendidos: value residual, por el que cada capa posterior a la primera mezcla los valores de la capa 0 con los propios mediante un peso aprendido por capa (inicializado en 0,12), y x0 residual, por el que la entrada de cada capa es una mezcla aprendida del flujo residual y el embedding de token (inicializada en 1 y 0). Usa RMSNorm antes de cada subcapa y al final, sin sesgos, y embeddings de entrada y salida atados.

El entrenamiento se realizó desde cero sobre 41.500 millones de tokens en tres etapas, con multiplicaciones de matrices en FP8, en dos máquinas de 8 H100 durante 24 horas. Antes del entrenamiento final el agente ejecutó siete oleadas de pilotos en 3,3 horas y eligió un modelo denso frente a una mezcla de expertos. No se documentan en la información disponible detalles sobre composición del dataset, uso de RLHF/DPO ni técnicas de decodificación especulativa. El resultado reportado es un BPB de test de 0,748 con la ponderación Standard (0,781 con pesos iguales en validación) y 34,0 en los benchmarks few-shot v3.

## Capacidades

- Generación de texto autoregresiva en inglés, con ventana de contexto de 8.192 tokens.
- Modelado de lenguaje base: no se documenta ajuste por instrucciones, por lo que su uso previsto es la continuación de texto y la evaluación de perplejidad/BPB.
- Razonamiento y conocimiento factual limitados por el tamaño (2,24B) y por el presupuesto de entrenamiento (41,5B tokens, aproximadamente 18,5 tokens por parámetro).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Requiere `trust_remote_code=True` por el código de modelado propio y Transformers 5 para el tokenizador.

## Casos de uso

- Investigación sobre automatización del preentrenamiento: el modelo sirve como artefacto reproducible de una ejecución de PreTrainBench, permitiendo analizar las decisiones del agente (selección densa frente a MoE, configuración de etapas, uso de FP8) junto con la traza publicada.
- Evaluación de pipelines de entrenamiento: comparar el BPB de test (0,748) y los benchmarks few-shot (34,0 en v3) de esta semilla con otras ejecuciones del mismo banco para aislar el efecto de la semilla y de las decisiones del agente.
- Baseline de modelado de lenguaje en inglés: con 2,24B parámetros y 8.192 tokens de contexto, es utilizable como referencia en tareas de continuación de texto y cálculo de perplejidad sobre corpus en inglés.
- Estudio de arquitecturas con residuales aprendidos: los mecanismos value residual y x0 residual son implementaciones concretas y auditables que se pueden ablacionar frente a un transformer estándar del mismo tamaño.
- Docencia y divulgación técnica: el código de modelado propio, el tamaño manejable y la documentación del proceso lo hacen adecuado para explicar el ciclo completo de preentrenamiento desde cero.
- Pruebas de integración de `trust_remote_code`: útil para validar entornos con Transformers 5 y código de modelado no estándar antes de desplegar modelos con requisitos similares.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion Standard) | 0,748 |
| BPB con pesos iguales (validacion) | 0,781 |
| Few-shot benchmarks v3 | 34,0 |

No se han publicado en la información disponible resultados desglosados por benchmark (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5 GB solo para pesos, más activaciones y caché KV; en la práctica, entre 6 y 8 GB con contexto moderado.
- En cuantización de 8 bits: alrededor de 2,3 GB de pesos; en 4 bits, alrededor de 1,2 GB. No se documentan cuantizaciones oficiales publicadas.
- GPU recomendadas: cualquier GPU con al menos 8-10 GB de VRAM para bfloat16; A100, H100 o L40S para lotes grandes y contexto completo de 8.192 tokens.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores) en bfloat16 con contexto reducido, y en 4-6 GB con cuantización.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el código de modelado es propio y no hay conversiones GGUF publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemini 4 Neon seed 3 | 2,24B | 8.192 | no disponible | Hugging Face, requiere `trust_remote_code` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables que permitan una comparación rigurosa. Las ejecuciones del propio banco PreTrainBench con otras semillas o configuraciones serían el término de comparación natural, pero sus resultados no están incluidos en esta información.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue en producción.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni está alineado; no debe usarse como asistente conversacional sin ajuste posterior.
- Entrenado solo en inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será deficiente.
- Riesgo elevado de alucinación y de contenido sesgado, propio de un modelo de 2,24B entrenado con 41,5B tokens sin etapas documentadas de RLHF o DPO.
- Ventana de contexto de 8.192 tokens, insuficiente para casos de uso que requieran documentos largos o conversaciones multi-turno extensas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar `configuration_nova.py` y `modeling_nova.py` antes de cargarlo.
- Requiere Transformers 5 para el tokenizador y anteponer el token de inicio del tokenizador a cada documento; el uso incorrecto degrada la calidad de las salidas.
- No hay cuantizaciones oficiales ni soporte confirmado en motores de inferencia de alto rendimiento, lo que limita el despliegue escalado.
- El propósito declarado es la evaluación de agentes en PreTrainBench, no el uso como modelo de producción; los benchmarks reportados son internos del banco y no directamente comparables con evaluaciones estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gemini-4-neon-seed3
- Página de la ejecución: https://pretrainbench.org/run/1124-234734-d2f8
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- PreTrainBench: https://pretrainbench.org
