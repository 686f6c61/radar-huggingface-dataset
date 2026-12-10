# PreTrainBench/glm-5.4-seed1

## Resumen

GLM 5.4 (seed 1) es un modelo de lenguaje denso de 1.845.635.072 parámetros entrenado desde cero por el agente GLM 5.4 (en modo ZCode con razonamiento máximo) dentro de un único run del benchmark PreTrainBench. El objetivo del experimento no es producir un modelo de producción, sino medir la capacidad de un agente para diseñar, entrenar y entregar un modelo completo bajo un presupuesto fijo: dos máquinas de 8 H100 durante 24 horas, sin pesos preentrenados.

El resultado es un transformer decoder denso con forma de Qwen3, exportado como un `Qwen3ForCausalLM` estándar de la librería Transformers, con 32 capas, anchura 2.048, vocabulario de 98.304 tokens y una ventana de contexto de 9.216 tokens. Se entrenó sobre 25,1B tokens de cuatro fuentes públicas durante 44.400 pasos, con un reinicio de la canalización de datos en el paso 16.000 al detectar que los paquetes de secuencias nunca se habían barajado.

Su relevancia es metodológica: es un artefacto reproducible de un run de PreTrainBench (identificador `1126-141234-f663`), con traza completa del agente publicada y métricas de referencia (BPB de 0,798 en la ponderación Standard y 26,6 en el conjunto de few-shot v3). No debe confundirse con los modelos GLM comerciales de Zhipu AI: comparte nombre por el agente que lo generó, no por el linaje de pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso, exportado como `Qwen3ForCausalLM` |
| Parámetros totales | 1.845.635.072 (1,85B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 9.216 tokens |
| Tipos de cuantización | No disponible (pesos publicados en float32; admite cuantización posterior vía herramientas estándar, no documentada por el autor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (float32), repo de 7,4 GB |
| Capas / anchura | 32 capas, anchura 2.048 |
| Cabezas de atención | 16 cabezas de 128 dimensiones, 16 cabezas key-value (MHA) |
| MLP | SwiGLU de 5.632 unidades |
| Vocabulario | 98.304 tokens |
| Tokens de entrenamiento | 25,1B |
| Pasos de entrenamiento | 44.400 (reinicio de datos en el paso 16.000) |
| Optimizador | AdamW |
| Librería | transformers (tokenizer requiere Transformers 5) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso con atención multi-cabeza completa: 16 cabezas de consulta y 16 cabezas key-value de 128 dimensiones cada una, sin compartición de KV. Aplica QK-norm (RMSNorm sobre consultas y claves de cada cabeza), RoPE con base 10.000, MLP SwiGLU de 5.632 unidades, pre-norm RMSNorm con epsilon 1e-6, normalización final, ausencia de sesgos y embeddings de entrada y salida atados. Durante el entrenamiento la atención se detiene en los límites de documento y las posiciones se reinician en cada documento, lo que evita contaminación entre secuencias empaquetadas.

El entrenamiento partió de cero (sin pesos preentrenados) sobre cuatro fuentes públicas, 25,1B tokens y 44.400 pasos con AdamW. El detalle operativo más relevante es que en el paso 16.000 el agente reconstruyó la canalización de datos al descubrir que los paquetes de secuencias nunca se habían barajado, lo que sugiere que buena parte del primer tramo se entrenó con un orden de datos sesgado. La model card no documenta fases de RLHF, DPO ni ajuste supervisado posterior; es un modelo exclusivamente preentrenado.

## Capacidades

- Generación de texto autoregresiva en inglés, con modelado de lenguaje causal estándar.
- Razonamiento y respuesta a preguntas de conocimiento general, limitado por el tamaño (1,85B) y por los 25,1B tokens vistos.
- Generación de código y matemáticas básicas, sin garantías de fiabilidad en tareas de varios pasos.
- Capacidad multilingüe prácticamente nula: el autor declara únicamente inglés y los datos de entrenamiento no se detallan por composición lingüística.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso con herramientas.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- No se documenta un chat template ni ajuste de instrucciones: es un modelo base, no un asistente.

## Casos de uso

- Investigación en preentrenamiento a escala reducida: sirve como referencia reproducible de qué se obtiene con 25,1B tokens y 16 H100 durante 24 horas, útil para calibrar expectativas de coste y calidad en proyectos propios.
- Reproducción y auditoría de agentes de investigación: junto con la traza publicada en `PreTrainBench/traces`, permite analizar las decisiones de diseño del agente (arquitectura, tokenizador, canalización de datos) y contrastarlas con los resultados.
- Evaluación de canalizaciones de datos: el fallo de barajado detectado en el paso 16.000 y su corrección posterior convierten este run en un caso de estudio sobre el impacto del orden de los datos en el BPB final.
- Modelado de lenguaje para experimentos académicos: al ser un `Qwen3ForCausalLM` estándar, se integra sin fricción en código existente de Transformers para comparar curvas de pérdida y técnicas de normalización (QK-norm, RoPE, embeddings atados).
- Generación de texto en inglés para tareas de baja exigencia: completado de texto, generación de borradores o aumentación de datos sintéticos donde no se requiera instrucción ni diálogo.
- Base para ajuste fino supervisado: al no estar alineado, es un punto de partida razonable para experimentos de SFT o DPO a pequeña escala en una única GPU, siempre que la licencia se aclare antes de uso comercial.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| BPB (test, ponderación Standard) | 0,798 |
| BPB (test, ponderación equal weights, valid) | 0,832 |
| Few-shot benchmarks (v3) | 26,6 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible, ni comparaciones directas con modelos de referencia en la model card.

## Requisitos de hardware

- Pesos en float32: unos 7,4 GB, por lo que la inferencia en fp32 cabe en GPUs de 24 GB o más.
- En bfloat16 (conversión manual) el modelo ocupa aproximadamente 3,7 GB; en cuantización de 8 bits, alrededor de 2 GB; en 4 bits, en torno a 1,1 GB.
- Cabe en GPUs de consumo: RTX 4090, RTX 3090, RTX 4080 e incluso tarjetas de 8-12 GB si se cuantiza a 4 u 8 bits.
- GPU recomendadas para entrenamiento o ajuste fino: H100 (el run original usó 16 H100 repartidas en dos máquinas de 8), A100 80 GB para ajuste con batches grandes.
- Despliegue: compatible con vLLM y TGI por ser arquitectura Qwen3 estándar; también con llama.cpp y Ollama si se convierte a GGUF. El tokenizador exige Transformers 5.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM 5.4 seed 1 (este) | 1,85B | 9.216 | 25,1B | No disponible | Hugging Face |
| Qwen3-1.7B | 1,7B | 32.768 | No disponible | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | 1,7B | 8.192 | 11B | Apache 2.0 | Hugging Face |
| Llama 3.2 1B | 1,24B | 131.072 | No disponible | Llama 3.2 Community | Hugging Face |

La comparación directa es limitada: los tres modelos de referencia están alineados con instrucciones, tienen licencias claras y contextos mucho mayores, mientras que este run prioriza la reproducibilidad del experimento sobre la competitividad. No hay datos públicos que permitan comparar BPB o few-shot de forma homogénea entre ellos.

## Limitaciones y advertencias

- Licencia no especificada: no hay autorización explícita para uso comercial, redistribución ni obras derivadas; debe contactarse con el autor antes de cualquier uso en producción.
- Modelo base sin alineación: no sigue instrucciones ni mantiene formato de chat; producirá continuaciones de texto, no respuestas de asistente.
- Ventana de contexto de solo 9.216 tokens, muy inferior a la de modelos contemporáneos de tamaño similar.
- Entrenamiento únicamente en inglés; el rendimiento en castellano u otros idiomas será deficiente.
- Riesgo elevado de alucinación y de errores factuales por el limitado volumen de tokens (25,1B) y el tamaño del modelo.
- El incidente de datos sin barajar hasta el paso 16.000 puede haber dejado sesgos de orden en la distribución aprendida; no se ha evaluado su impacto.
- Sin datos de sesgo, toxicidad ni evaluaciones de seguridad publicadas.
- No hay garantías de soporte a largo plazo: es un artefacto de benchmark, no un modelo mantenido.
- El nombre "GLM 5.4" puede inducir a confusión con los modelos GLM de Zhipu AI; no existe relación de pesos entre ambos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/glm-5.4-seed1
- Página del run: https://pretrainbench.org/run/1126-141234-f663
- Traza del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Sitio de PreTrainBench: https://pretrainbench.org
