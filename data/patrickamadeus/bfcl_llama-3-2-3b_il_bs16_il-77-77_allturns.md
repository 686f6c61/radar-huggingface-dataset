# patrickamadeus/bfcl_Llama-3.2-3B_IL_bs16_IL.77.77_allturns

## Resumen

El modelo `bfcl_Llama-3.2-3B_IL_bs16_IL.77.77` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario patrickamadeus en el marco del proyecto *imagined-experience*. Su propósito no es el uso general, sino servir como artefacto de investigación para evaluar el aprendizaje por imitación (imitation learning) sobre datos de *early experience* en tareas de function calling multi-turno del benchmark BFCL (Berkeley Function Calling Leaderboard) de Gorilla.

El modelo parte de la arquitectura Llama 3.2 (transformer decoder-only denso, 3.212.749.824 parámetros) y se ha entrenado con SFT de LlamaFactory sobre 1.224 filas expertas del dataset `osunlp/early-experience`, durante una sola época (77 pasos de optimizador con batch efectivo de 16). Es, por tanto, un experimento de reproducibilidad y no un modelo pensado para producción.

Su relevancia es acotada pero específica: permite comparar empíricamente los resultados del paper *Early Experience* sobre el mismo modelo base, con mejoras notables en las splits de Long-Context y Miss-Function. El repositorio tiene un volumen de descargas muy bajo (5) y no está orientado a uso comercial general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 12.288 tokens (longitud máxima usada en entrenamiento; el modelo base Llama 3.2 soporta 128K) |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors en bf16) |
| Idiomas soportados | No disponible (heredados del modelo base Llama 3.2, sin confirmar por el autor) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3,2 mil millones de parámetros con atención por causalidad estándar. No se introducen cambios arquitectónicos: se conserva la tokenización, el vocabulario y la estructura del modelo base. El entrenamiento se realizó con LlamaFactory en modo SFT, learning rate 1e-5, scheduler coseno con 3% de warmup, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 12.288 tokens y semilla 0.

El régimen de entrenamiento es deliberadamente pequeño: 1.224 filas expertas del split `bfcl/` de `osunlp/early-experience`, correspondientes a 123 casos de `multi_turn_base`, recorridas en 1,01 épocas (77 pasos de optimizador con batch efectivo de 16). La pérdida se calcula sobre todos los turnos del asistente (comportamiento por defecto de LlamaFactory), una decisión que el paper original no especifica. El nombre del modelo codifica el pipeline: `IL` indica imitation learning sobre pares (estado → acción) expertos, y `IL.77.77` indica una etapa finalizada (paso 77 de 77). No hay RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Llama 3.2 3B Instruct.
- Function calling / tool calling en formato BFCL (Gorilla v4), que es el objetivo específico del ajuste.
- Razonamiento multi-paso orientado a agentes: el entrenamiento se centra en episodios multi-turno de llamadas a funciones con estado.
- Manejo de contexto largo dentro de episodios de function calling (hasta 12.288 tokens en entrenamiento).
- Capacidades multilingües: no confirmadas por el autor; se asumen las del modelo base, sin validación específica.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Investigación en aprendizaje por imitación para function calling: el modelo sirve como punto de comparación reproducible frente a los resultados del paper *Early Experience* (Tabla 7) sobre Llama-3.2-3B, con las mismas splits y el mismo checker de Gorilla.
- Evaluación de robustez en escenarios de error: la split Miss-Function (15,6% frente al 0,0% del paper) lo hace útil para estudiar cómo el ajuste con pocos datos expertos mejora la recuperación ante llamadas fallidas.
- Reproducción de experimentos BFCL: al estar el pipeline documentado en `github.com/patrickamadeus/imagined-experience` (rama `repro/baseline`), permite replicar el entrenamiento y las métricas paso a paso.
- Estudio de currículos con datos escasos: con solo 77 pasos de optimizador, es un caso de referencia para analizar qué aprende un modelo pequeño con un dataset mínimo de filas expertas.
- Baseline para comparativas de fine-tuning: útil como punto de partida para probar otras estrategias (DPO, RL, más épocas) sobre el mismo modelo base y el mismo dataset.
- Docencia y divulgación: ejemplo didáctico de cómo se codifica un run de entrenamiento en el nombre del modelo y cómo se documenta la procedencia de los datos y las decisiones de diseño.

## Benchmarks y rendimiento

Resultados de accuracy (%) con el checker multi-turno de Gorilla (commit `aed2de1`), un episodio por caso, temperatura 0,4, top_p 1,0, sobre los 77 casos no presentes en el conjunto de entrenamiento (valid / 77):

| Split | Accuracy del modelo | Paper (Early Experience, Tabla 7, Llama-3.2-3B) |
|---|---|---|
| Base | 37,7 (29 / 77) | 21,3 |
| Long-Context | 36,4 (28 / 77) | 9,3 |
| Miss-Function | 15,6 (12 / 77) | 0,0 |
| Miss-Parameters | 10,4 (8 / 77) | 6,7 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos; en la práctica, 8-10 GB contando KV cache y overhead.
- En cuantización de 8 bits: alrededor de 3,5-4 GB de VRAM; en 4 bits: alrededor de 2-2,5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con `AutoModelForCausalLM`. El formato publicado es safetensors; para llama.cpp/Ollama habría que convertir a GGUF.
- Latencia y throughput: no disponibles (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bfcl_Llama-3.2-3B_IL_bs16_IL.77.77 | 3,21B | 12.288 (entrenamiento) | Function calling BFCL multi-turno | llama3.2 | Hugging Face (5 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K | Instrucciones generales | llama3.2 | Hugging Face (amplia) |
| Qwen2.5-3B-Instruct | 3,09B | 32K | Instrucciones generales y tool calling | Apache 2.0 | Hugging Face (amplia) |
| Phi-3.5-mini-instruct | 3,82B | 128K | Instrucciones generales y razonamiento | MIT | Hugging Face (amplia) |

La comparación de rendimiento con estas alternativas no está disponible en la información proporcionada; solo se dispone de la comparación directa con el modelo base y con los resultados del paper en las cuatro splits BFCL.

## Limitaciones y advertencias

- Modelo de investigación, no de producción: entrenado con 1.224 filas y 77 pasos de optimizador, con una única semilla y sin validación cruzada.
- Riesgo alto de sobreajuste al formato BFCL: el ajuste está especializado en el formato Gorilla v4 y puede degradar el comportamiento conversacional general del modelo base.
- Rendimiento bajo en términos absolutos: accuracy del 37,7% en la split Base, insuficiente para aplicaciones reales de function calling.
- Sesgos: no documentados por el autor; se heredan los del modelo base Llama 3.2, no evaluados en esta ficha.
- Alucinación: no evaluada específicamente; el entrenamiento con pérdida sobre todos los turnos del asistente puede favorecer respuestas plausibles aunque incorrectas.
- Idiomas: no confirmados; el dataset de entrenamiento es en inglés y no se ha validado el comportamiento multilingüe.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial (límite de 700 millones de usuarios mensuales para productos derivados, entre otras); revisar antes de cualquier despliegue.
- Longitud de contexto: aunque el modelo base soporta 128K, el ajuste se realizó con máximo de 12.288 tokens, por lo que el comportamiento más allá de esa longitud no está garantizado.
- Reproducibilidad: el autor documenta las decisiones que el paper no especifica (1 época, longitud máxima, pérdida en todos los turnos), lo que facilita la réplica pero no elimina la variabilidad del muestreo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/bfcl_Llama-3.2-3B_IL_bs16_IL.77.77
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Benchmark BFCL (Gorilla): https://gorilla.cs.berkeley.edu/leaderboard.html
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
