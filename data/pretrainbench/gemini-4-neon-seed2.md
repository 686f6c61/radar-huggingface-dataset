# PreTrainBench/gemini-4-neon-seed2

## Resumen

Gemini 4 Neon (seed 2) es un modelo de lenguaje de 5.379.498.812 parámetros entrenado desde cero por un agente autonomo denominado Gemini 4 Neon (Antigravity CLI, modo de razonamiento xhigh) en el marco del proyecto PreTrainBench. El modelo se desarrollo en una unica ejecucion sobre dos maquinas de 8 GPU H100 cada una durante 24 horas, sin usar pesos preentrenados. El resultado es el directorio `final_model` tal como lo dejo el agente, con la model card anadida posteriormente.

Arquitectonicamente es un transformer decoder de tipo mezcla de expertos (MoE) que el autor denomina ApexLM: 24 capas, anchura 2.048, atencion de consultas agrupadas (GQA) con QK-norm y una compuerta por cabeza, capa 0 densa y capas 1 a 23 con 32 expertos cada una (4 seleccionados por token) mas un experto compartido. Emplea embeddings no atados y un vocabulario de 65.536 tokens con BPE a nivel de byte entrenado por el propio agente.

Su relevancia es doble: por un lado, demuestra la viabilidad de entrenar un MoE de ~5.400 millones de parametros (1.190 millones activos por token) desde cero en 24 horas con 16 H100, alcanzando un test BPB de 0,730; por otro, es un artefacto de investigacion sobre entrenamiento autonomo de modelos, con la traza completa del agente publicada. El contexto es de 8.192 tokens y el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE (ApexLM): 24 capas, anchura 2.048, GQA con QK-norm y compuerta por cabeza |
| Parametros totales | 5.379.498.812 |
| Parametros activos | 1.190.000.000 (aprox., 4 de 32 expertos + 1 experto compartido por token) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (bf16), con codigo propio (`modeling_apexlm.py`, `configuration_apexlm.py`) |
| Vocabulario | 65.536 tokens, BPE a nivel de byte |
| Tokens de entrenamiento | 37.000 millones |
| Tamano del repositorio | 10,8 GB |

## Arquitectura y entrenamiento

El modelo es un decoder transformer con mezcla de expertos. Consta de 24 capas con anchura 2.048; la capa 0 es densa y las capas 1 a 23 contienen 32 expertos cada una, de los que se seleccionan 4 por token, mas un experto compartido siempre activo. La atencion es de consultas agrupadas (GQA) con normalizacion QK y una compuerta por cabeza. Los embeddings de entrada y salida no estan atados. El tokenizador es un BPE a nivel de byte de 65.536 tokens entrenado por el propio agente, y requiere Transformers 5 para cargarse.

El entrenamiento se realizo desde cero, sin pesos preentregados, sobre 37.000 millones de tokens en una ejecucion de 24 horas con 16 H100 (dos maquinas de 8 GPU). La ejecucion se interrumpio a las 21 h 10 min por un fallo de la maquina lanzadora y se reanudo tres horas despues en maquinas nuevas con el mismo espacio de trabajo, durante el tiempo restante del reloj. El modelo final es una mezcla de dos cooldowns de un checkpoint de la etapa 1 (80 % y 20 %). No se documenta el uso de RLHF ni DPO; el entrenamiento es puramente de modelado de lenguaje autoregresivo. No se detalla la composicion del dataset mas alla de que fue generado o seleccionado por el agente.

## Capacidades

- Generacion de texto autoregresiva en ingles, con modelado de lenguaje de proposito general.
- Razonamiento de cadena de pensamiento limitado: el modelo fue entrenado con datos generados por un agente en modo reasoning xhigh, aunque no se documenta un modo de pensamiento explicito ni etiquetas think en la inferencia.
- Codigo y matematicas: no hay evaluacion especifica publicada; el rendimiento en few-shot (36,3 en v3 y 33,6 en v2) sugiere capacidad limitada en tareas de conocimiento.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado como capacidad del modelo; el caracter agentivo corresponde al proceso de entrenamiento, no al modelo resultante.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Contexto de 8.192 tokens, adecuado para documentos cortos y conversaciones de varios turnos.

## Casos de uso

- Investigacion sobre entrenamiento autonomo de modelos: el modelo sirve como artefacto reproducible para estudiar como un agente disena arquitectura, tokenizador y receta de entrenamiento en 24 horas; la traza completa esta publicada en el dataset `PreTrainBench/traces`.
- Generacion de texto en ingles para prototipos: con 5.400 millones de parametros y 1.190 millones activos, es viable para tareas de continuacion de texto y redaccion basica en entornos de desarrollo, siempre que se acepte su calidad limitada.
- Experimentos de eficiencia MoE: su relacion de activacion (4 de 32 expertos + 1 compartido) lo convierte en un banco de pruebas para estudiar enrutamiento, balanceo de carga y coste de inferencia en GPUs de consumo.
- Evaluacion de tokenizadores BPE a nivel de byte: el tokenizador de 65.536 tokens entrenado por el agente permite comparar su comportamiento frente a tokenizadores estandar en tareas de compression y perplejidad.
- Reproduccion de pipelines de entrenamiento: el codigo propio (`modeling_apexlm.py`, `configuration_apexlm.py`) y los checkpoints permiten replicar el flujo de carga y evaluacion con Transformers 5.
- Docencia y divulgacion: como ejemplo didactico de un MoE entrenado desde cero con presupuesto fijo de computo, util para explicar compromisos entre tamano total, parametros activos y contexto.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion estandar) | 0,730 |
| Test BPB (pesos iguales, validacion) | 0,769 |
| Few-shot v3 | 36,3 |
| Few-shot v2 | 33,6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los valores anteriores son las unicas metricas reportadas por el autor y no son directamente comparables con benchmarks convencionales.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 10,8 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se recomienda al menos 16-24 GB.
- Cuantizacion: no se documentan pesos GGUF ni otras cuantizaciones; habria que generarlas a partir de los safetensors bf16.
- GPU recomendadas: H100 o A100 para entrenamiento y evaluacion a gran escala; para inferencia, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberia bastar en bf16 para contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas, siempre que se gestione la cache KV para el contexto de 8.192 tokens.
- Opciones de despliegue: Transformers 5 con `trust_remote_code=True` (unica via documentada); no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es personalizada y requiere el codigo propio del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemini 4 Neon (seed 2) | 5,38 B | ~1,19 B | 8.192 | No disponible | Hugging Face |
| Modelos MoE abiertos de ~5-7 B (p. ej. variantes tipo Qwen MoE) | ~5-7 B | ~1-2 B | 32.000+ | Apache 2.0 / otras | Hugging Face |
| Modelos densos de ~7 B (p. ej. Llama 3.1 8B, Mistral 7B) | 7-8 B | 7-8 B | 32.000+ | Licencias abiertas | Hugging Face |

La comparativa directa es limitada: no se dispone de resultados de benchmarks estandar del modelo ni de alternativas evaluadas con la misma metodologia (BPB y few-shot v2/v3). El contexto de 8.192 tokens es inferior al de los modelos abiertos actuales de tamano similar, y la licencia no esta declarada, lo que impide confirmar uso comercial.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion; tratar como no apto para produccion hasta aclararlo.
- Solo ingles: no hay soporte multilingue declarado ni evaluado.
- Contexto limitado a 8.192 tokens, inferior al de modelos abiertos contemporaneos de tamano similar.
- Entrenado sobre 37.000 millones de tokens, un volumen bajo para un modelo de 5,4 B; es probable un rendimiento limitado en conocimiento factual y riesgo elevado de alucinacion.
- Few-shot de 36,3 (v3) y 33,6 (v2) son valores bajos en comparacion con modelos abiertos consolidados; no usar como sustituto de modelos de produccion.
- Arquitectura personalizada: requiere `trust_remote_code=True` y Transformers 5; no hay garantia de soporte en frameworks de inferencia optimizados (vLLM, TGI, llama.cpp).
- El modelo es un artefacto de investigacion generado por un agente autonomo; la model card no documenta sesgos, filtros de seguridad ni evaluaciones de alineacion.
- La ejecucion se interrumpio y reanudo, y el modelo final es una mezcla de dos cooldowns; esto puede introducir artefactos no documentados.
- No se han publicado evaluaciones de seguridad, toxicidad ni robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gemini-4-neon-seed2
- Traza del agente (dataset): https://huggingface.co/datasets/PreTrainBench/traces
- Pagina de la ejecucion: https://pretrainbench.org/run/1123-192759-70e0
