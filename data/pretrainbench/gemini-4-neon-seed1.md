# PreTrainBench/gemini-4-neon-seed1

## Resumen

Gemini 4 Neon (seed 1) es un modelo de lenguaje de 4.330 millones de parametros totales desarrollado por PreTrainBench, un proyecto que entrena modelos desde cero de forma automatizada. El modelo fue generado por un agente (Gemini 4 Neon, via Antigravity CLI) en una unica ejecucion de PreTrainBench sobre un setup estandar de dos maquinas con 8 GPU H100 cada una durante 24 horas, sin usar pesos preentrenados. El resultado es un transformer decoder de tipo mixture-of-experts (MoE) con 0,99 mil millones de parametros activos por token.

El modelo emplea una arquitectura con innovaciones tecnicas destacables: grouped-query attention con QK-norm, value residual, block attention residuals y un MoE con 32 expertos ReLU² mas un experto compartido siempre activo. Entreno 32.200 millones de tokens con un contexto de 8.192 tokens y un vocabulario de 49.152 entradas. Es relevante como ejemplo de entrenamiento automatizado de LLMs desde cero en un presupuesto acotado de computo.

La licencia no esta disponible y el modelo solo esta documentado para ingles. Su interes es principalmente de investigacion y evaluacion de pipelines de preentrenamiento automatizados, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE con grouped-query attention, QK-norm, value residual, block attention residuals, RoPE (base 500.000), RMSNorm |
| Parametros totales | 4.326.299.918 (4,33B) |
| Parametros activos | 0,99B por token |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), codigo custom en configuration_atlas.py y modeling_atlas.py |

## Arquitectura y entrenamiento

El modelo es un decoder MoE de 24 capas con anchura 1.792. La capa 0 tiene un MLP denso ReLU² de anchura 7.168; las capas 1 a 23 contienen un MoE con 32 expertos ReLU² de anchura 1.408, de los cuales se seleccionan 4 por token mediante un router sigmoide con sesgo de equilibrado, mas un experto compartido siempre activo de anchura 2.816. La atencion usa grouped-query attention con 14 cabezas de consulta y 2 cabezas clave-valor de 128 dimensiones, con QK-norm y una puerta sigmoide aprendida sobre la salida de cada cabeza de atencion. Cada capa posterior a la primera mezcla los valores de la capa 0 (value residual). Emplea block attention residuals: la entrada de cada subcapa es una mezcla softmax aprendida del embedding, las salidas de bloques anteriores de 4 capas y la suma parcial del bloque actual, en lugar de una suma acumulada simple. Las embeddings no estan atadas (untied) y hay RMSNorm antes de cada subcapa.

El entrenamiento se hizo desde cero sin pesos preentrenados. Se tokenizaron 83.000 millones de tokens y se ejecutaron seis oleadas de pilotos antes del entrenamiento final, que se realizo en tres etapas sobre las 16 GPU H100 y promediando las dos ultimas. El modelo entreno 32.200 millones de tokens. No se indica en la informacion disponible si hubo RLHF, DPO u otra fase de alineacion posterior.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico y continuacion de texto (el modelo fue evaluado con benchmarks few-shot, resultado 36,6 en v3).
- Capacidad MoE con 0,99B de parametros activos por token, lo que reduce el coste de inferencia frente a un denso del mismo tamano total.
- No hay evidencia en la informacion disponible de soporte de tool calling / function calling.
- No hay evidencia de capacidades de agente o razonamiento multi-paso.
- Soporte multilingue limitado al ingles.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Investigacion en preentrenamiento automatizado: el modelo sirve como referencia reproducible (run `1120-133756-ee57`) para estudiar que arquitectura y receta produce un agente de entrenamiento en un presupuesto fijo de 16 H100 durante 24 horas.
- Experimentos de arquitectura MoE: permite evaluar el comportamiento de block attention residuals, value residual y el router sigmoide con experto compartido en un modelo de 4,33B con 0,99B activos.
- Generacion de texto en ingles para tareas de continuacion y completado: util para pruebas de perplexity y BPB (0,728 en la ponderacion Standard) en corpus de validacion.
- Base para fine-tuning supervisado en dominios acotados en ingles, dado el tamano manejable del checkpoint (8,7 GB en bfloat16).
- Evaluacion de pipelines de tokenizacion: el modelo entreno con un tokenizador de 49.152 entradas y requiere Transformers 5, lo que lo hace util para probar flujos de tokenizacion a escala.
- Docencia y divulgacion: ejemplo didactico de arquitectura transformer MoE moderna con trucos como QK-norm y value residual, con codigo de modelado incluido en el repositorio.
- Estudio de estabilidad de entrenamiento: las tres etapas y el promediado de las dos ultimas permiten analizar el efecto del model averaging en modelos desde cero.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Test BPB (ponderacion Standard) | 0,728 |
| Test BPB (ponderacion equal weights, valid) | 0,765 |
| Few-shot benchmarks (v3) | 36,6 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 10-12 GB para contexto corto.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2,2-2,5 GB para pesos, aunque no se documentan cuantizaciones oficiales en la informacion disponible.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para inferencia en bfloat16 sin cuantizar con contexto completo de 8.192 tokens.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bfloat16; en GPUs de 12-16 GB requeriria cuantizacion no documentada.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere Transformers 5 para el tokenizador). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible, y el uso de codigo custom (`modeling_atlas.py`) complica el despliegue en motores alternativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemini 4 Neon seed 1 | 4,33B | 0,99B (MoE) | 8.192 | no disponible | Hugging Face |
| Qwen2.5-3B | 3,09B | denso | 32.768 | Apache 2.0 | Hugging Face |
| Phi-3.5-mini | 3,8B | denso | 128.000 | MIT | Hugging Face |
| Llama 3.2 3B | 3,2B | denso | 128.000 | Llama 3.2 Community | Hugging Face |

La comparativa es orientativa: no se dispone de resultados de benchmarks estandar del modelo de PreTrainBench para contrastar rendimiento frente a estas alternativas. Los modelos citados son densos, mientras que Gemini 4 Neon es MoE con menor coste de inferencia por token pero mayor complejidad de despliegue.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion; tratar como no apto para produccion hasta aclararlo.
- Solo entrenado en ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Contexto limitado a 8.192 tokens, inferior a alternativas contemporaneas de su tamano.
- Riesgo de alucinacion propio de un modelo preentrenado sin fase de alineacion documentada (no se menciona RLHF/DPO).
- Requiere `trust_remote_code=True` y Transformers 5, lo que introduce dependencia de codigo custom y riesgo de seguridad al ejecutar codigo del repositorio.
- El tokenizador exige anteponer el token de inicio a cada documento; su omision puede degradar la calidad de salida.
- Resultados de benchmarks limitados a BPB y few-shot v3; no hay evaluaciones estandar (MMLU, HumanEval, GSM8K) que permitan comparaciones fiables.
- Modelo generado por un agente en una unica ejecucion de 24 horas; no hay garantia de calidad de datos ni de curacion del corpus de entrenamiento.
- No se documentan sesgos especificos, pero un corpus de 83.000 millones de tokens sin curacion detallada puede arrastrar sesgos del rastreo web.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gemini-4-neon-seed1
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Pagina de la ejecucion: https://pretrainbench.org/run/1120-133756-ee57
- PreTrainBench: https://pretrainbench.org
